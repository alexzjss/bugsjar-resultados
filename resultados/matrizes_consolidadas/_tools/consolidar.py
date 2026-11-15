#!/usr/bin/env python3
"""Consolida as execucoes do JFLP Studio e do pipeline PowerShell em matrizes_consolidadas.

Uso:
    python consolidar.py            grava/atualiza matrizes_consolidadas
    python consolidar.py --dry-run  mostra o que seria feito, sem gravar nada

Fontes somente leitura. A saida fica somente em matrizes_consolidadas.
Idempotente: pode ser reexecutado quando chegarem novos dados.
Somente biblioteca padrao.
"""
import argparse
import collections
import csv
import ctypes
import datetime
import json
import os
import re
import shutil
import sqlite3
import sys
from ctypes import wintypes

JFLP_DB = "E:/JFLP/home/jflp.db"
JFLP_RUNS = "E:/JFLP/home/runs"
PIPE = "E:/Documentos/GitHub/bugs-dot-jar/relatorios_cobertura"
OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir))

TOOLS = ("maven", "jaguar1", "jaguar2")

# Arquivos da pasta outputs/ que precisam existir para um sucesso JFLP ser aproveitavel.
JFLP_EXIGIDOS = {
    "maven": (),
    "jaguar1": ("outputs/jaguar1.xml",),
    "jaguar2": ("outputs/jaguar2.csv", "outputs/jaguar2.xml"),
}
# (caminho na pasta da execucao, nome no destino)
JFLP_COPIAS = {
    "maven": (("run.json", "run.json"), ("outputs/maven-cauda.log", "maven-cauda.log")),
    "jaguar1": (("run.json", "run.json"), ("outputs/jaguar1.xml", "jaguar1.xml")),
    "jaguar2": (
        ("run.json", "run.json"),
        ("outputs/jaguar2.csv", "jaguar2.csv"),
        ("outputs/jaguar2.xml", "jaguar2.xml"),
    ),
}
PIPE_COPIAS = {
    "maven": (("summary.json", "summary.json"), ("maven_failed_tests.txt", "maven_failed_tests.txt")),
    "jaguar1": (("control-flow.xml", "jaguar1.xml"), ("summary.json", "summary.json")),
}
# Arquivos que so entram quando existem (sem eles a execucao continua valida).
OPCIONAIS = {"maven_failed_tests.txt", "outputs/maven-cauda.log"}

RE_BUG = re.compile(r"(bugs-dot-jar_.+?_[0-9a-f]{6,})")
RE_MVN = re.compile(r"Tests run:\s*(\d+),\s*Failures:\s*(\d+),\s*Errors:\s*(\d+)")
RE_CUR = re.compile(r"run=(\d+)\s+fail=(\d+)\s+err=(\d+)")


# ---------------------------------------------------------------- utilitarios de disco
class _FileDispInfoEx(ctypes.Structure):
    _fields_ = [("Flags", wintypes.DWORD)]


_K32 = None


def _force_delete(path):
    """Apaga um nome de arquivo mesmo com atributo somente leitura.

    Hard links compartilham o arquivo (e o atributo) com a fonte. A exclusao POSIX
    (FILE_DISPOSITION_IGNORE_READONLY_ATTRIBUTE) remove apenas este nome; a fonte
    nao e alterada.
    """
    global _K32
    if _K32 is None:
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        k.CreateFileW.restype = wintypes.HANDLE
        k.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                                  ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
        k.SetFileInformationByHandle.argtypes = [wintypes.HANDLE, ctypes.c_int,
                                                 ctypes.c_void_p, wintypes.DWORD]
        k.CloseHandle.argtypes = [wintypes.HANDLE]
        _K32 = k
    k = _K32
    h = k.CreateFileW(path, 0x00010000, 0x7, None, 3, 0, None)  # DELETE, OPEN_EXISTING
    if h is None or h == wintypes.HANDLE(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        info = _FileDispInfoEx(0x1 | 0x2 | 0x10)  # DELETE | POSIX_SEMANTICS | IGNORE_READONLY
        if not k.SetFileInformationByHandle(h, 21, ctypes.byref(info), ctypes.sizeof(info)):
            raise ctypes.WinError(ctypes.get_last_error())
    finally:
        k.CloseHandle(h)


def _del_file(path):
    try:
        os.remove(path)
    except PermissionError:
        _force_delete(path)


def remove_out(path):
    """Remove algo dentro de OUT (recusa qualquer caminho fora dele)."""
    ap = os.path.abspath(path)
    if not ap.lower().startswith(OUT.lower() + os.sep):
        raise RuntimeError("recusa remover fora da saida: " + ap)
    if os.path.isdir(ap) and not os.path.islink(ap):
        for root, dirs, files in os.walk(ap, topdown=False):
            for f in files:
                _del_file(os.path.join(root, f))
            for d in dirs:
                os.rmdir(os.path.join(root, d))
        os.rmdir(ap)
    elif os.path.lexists(ap):
        _del_file(ap)


def place(src, dst):
    """Hard link (sem custo extra de disco); se falhar, copia."""
    if os.path.lexists(dst):
        remove_out(dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try:
        os.link(src, dst)
        return "link"
    except OSError:
        shutil.copy2(src, dst)
        return "copia"


def write_text(dst, text):
    if os.path.lexists(dst):
        remove_out(dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


# ---------------------------------------------------------------- leitura das fontes
def canon_bug(name):
    m = RE_BUG.match(name)
    return m.group(1) if m else name.rstrip(")").strip()


def read_json(path):
    try:
        with open(path, encoding="utf-8-sig") as fh:
            return json.load(fh), None
    except FileNotFoundError:
        return None, "ausente"
    except (OSError, ValueError) as e:
        return None, "erro: %s" % e


def tests_of(r):
    j = r["json"]
    if j and isinstance(j.get("tests"), dict):
        t = j["tests"]
        return t.get("total"), (t.get("failed") or 0) + (t.get("error") or 0)
    return r["n_tests"], r["n_failed"]


def load_jflp(avisos):
    con = sqlite3.connect("file:%s?mode=ro" % JFLP_DB, uri=True)
    rows = con.execute(
        "SELECT path, project, bug, kind, status, started, seconds, n_tests, n_failed "
        "FROM runs WHERE benchmark = 'bugsjar'"
    ).fetchall()
    con.close()
    runs = collections.defaultdict(lambda: collections.defaultdict(list))
    for path, project, bug, kind, status, started, secs, nt, nf in rows:
        parts = path.split("/")
        proj = parts[1] if len(parts) > 2 else project
        raw = parts[2] if len(parts) > 2 else bug
        bugid = canon_bug(raw)
        if raw != bugid:
            avisos.append("JFLP: nome de pasta irregular normalizado: %s -> %s (%s)" % (raw, bugid, path))
        rdir = os.path.join(JFLP_RUNS, *parts)
        dir_ok = os.path.isdir(rdir)
        if dir_ok:
            j, _ = read_json(os.path.join(rdir, "run.json"))
        else:
            j = None
            avisos.append("JFLP: pasta da execucao ausente: %s" % rdir)
        outs_ok = dir_ok and all(os.path.isfile(os.path.join(rdir, *o.split("/")))
                                 for o in JFLP_EXIGIDOS.get(kind, ()))
        st = status or ""
        r = {
            "path": path, "dir": rdir, "kind": kind, "status": st, "started": started or "",
            "seconds": secs, "n_tests": nt, "n_failed": nf, "json": j,
            "imported": bool(j) and j.get("origem") == "importado",
            "outputs_ok": outs_ok,
            "success": st.startswith("ok") and outs_ok,
        }
        if st.startswith("ok") and not outs_ok and dir_ok:
            avisos.append("JFLP: status %s mas saida obrigatoria ausente: %s" % (st, rdir))
        runs[(proj, bugid)][kind].append(r)
    for k in runs:
        for kind in runs[k]:
            runs[k][kind].sort(key=lambda r: (r["started"], r["path"]), reverse=True)
    return runs


def load_pipe(avisos):
    pipe = {}
    for proj in sorted(os.listdir(PIPE)):
        pdir = os.path.join(PIPE, proj)
        if proj.startswith("_") or not os.path.isdir(pdir):
            continue
        for name in sorted(os.listdir(pdir)):
            bdir = os.path.join(pdir, name)
            if not os.path.isdir(bdir):
                continue
            if not name.startswith("bugs-dot-jar_"):
                avisos.append("pipeline: pasta ignorada (nao e um bug): %s" % bdir)
                continue
            key = (proj, canon_bug(name))
            summary, serr = read_json(os.path.join(bdir, "summary.json"))
            cf = os.path.join(bdir, "control-flow.xml")
            cf_ok = os.path.isfile(cf) and os.path.getsize(cf) > 0
            if serr and serr != "ausente":
                avisos.append("pipeline: summary.json com problema em %s (%s)" % (bdir, serr))
            p = {"dir": bdir, "summary": summary, "cf_ok": cf_ok}
            if key in pipe:
                avisos.append("pipeline: pasta duplicada para %s: %s (mantida a primeira)" % (key[1], bdir))
                continue
            pipe[key] = p
    return pipe


def pipe_maven_ok(p):
    return bool(p and p["summary"] and p["summary"].get("maven") == "BUILD SUCCESS")


def pipe_jaguar_ok(p):
    return bool(p and p["summary"] and p["summary"].get("jaguar") == "OK" and p["cf_ok"])


def parse_tests(s):
    if not isinstance(s, str):
        return None, None
    m = RE_MVN.search(s) or RE_CUR.search(s)
    if not m:
        return None, None
    t, f, e = (int(x) for x in m.groups())
    return t, f + e


# ---------------------------------------------------------------- plano
def arquivos_de(base, copias, notas):
    files = []
    for rel, dst in copias:
        src = os.path.join(base, *rel.split("/"))
        if os.path.isfile(src):
            files.append((src, dst))
        elif rel not in OPCIONAIS:
            notas.append("arquivo ausente: " + rel)
    return files


def montar_plano(keys, jflp, pipe, avisos):
    plan = {}
    for k in keys:
        proj, bug = k
        tools = {}
        for tool in TOOLS:
            rs = [r for r in jflp.get(k, {}).get(tool, []) if r["success"]]
            nao = [r for r in rs if not r["imported"]]
            imp = [r for r in rs if r["imported"]]
            esc = (nao or imp or [None])[0]
            if esc is not None:
                notas = []
                files = arquivos_de(esc["dir"], JFLP_COPIAS[tool], notas)
                if notas:
                    avisos.append("%s/%s/%s: %s (execucao %s)" % (proj, bug, tool, "; ".join(notas), esc["path"]))
                t, f = tests_of(esc)
                tools[tool] = {"fonte": "JFLP", "origem": esc["dir"], "status": esc["status"],
                               "testes": t, "falhas": f, "files": files, "notas": notas}
                continue
            p = pipe.get(k)
            if tool == "maven" and pipe_maven_ok(p):
                notas = []
                files = arquivos_de(p["dir"], PIPE_COPIAS["maven"], notas)
                t, f = parse_tests(p["summary"].get("maven_tests"))
                tools[tool] = {"fonte": "pipeline", "origem": p["dir"], "status": "BUILD SUCCESS",
                               "testes": t, "falhas": f, "files": files, "notas": notas}
            elif tool == "jaguar1" and pipe_jaguar_ok(p):
                notas = []
                files = arquivos_de(p["dir"], PIPE_COPIAS["jaguar1"], notas)
                tools[tool] = {"fonte": "pipeline", "origem": p["dir"], "status": "OK",
                               "testes": None, "falhas": None, "files": files, "notas": notas}
        if tools:
            p = pipe.get(k)
            dp = os.path.join(p["dir"], "developer-patch.diff") if p else None
            if dp and not os.path.isfile(dp):
                dp = None
            plan[k] = {"tools": tools, "devpatch": dp}
    return plan


# ---------------------------------------------------------------- aplicacao
def limpar_obsoletos(plan):
    if not os.path.isdir(OUT):
        return
    for proj in os.listdir(OUT):
        pdir = os.path.join(OUT, proj)
        if proj.startswith("_") or not os.path.isdir(pdir):
            continue
        for bug in os.listdir(pdir):
            bdir = os.path.join(pdir, bug)
            if os.path.isdir(bdir) and (proj, bug) not in plan:
                remove_out(bdir)


def rel_fonte(sel):
    base = JFLP_RUNS if sel["fonte"] == "JFLP" else PIPE
    tag = "JFLP" if sel["fonte"] == "JFLP" else "pipeline"
    return "%s: %s" % (tag, os.path.relpath(sel["origem"], base).replace("\\", "/"))


def aplicar(plan, erros):
    limpar_obsoletos(plan)
    for (proj, bug), pl in plan.items():
        bdir = os.path.join(OUT, proj, bug)
        os.makedirs(bdir, exist_ok=True)
        for tool in TOOLS:
            tdir = os.path.join(bdir, tool)
            if os.path.lexists(tdir):
                remove_out(tdir)
            sel = pl["tools"].get(tool)
            if not sel:
                continue
            try:
                os.makedirs(tdir)
                for src, dst in sel["files"]:
                    place(src, os.path.join(tdir, dst))
                linhas = [
                    "fonte: %s" % sel["fonte"],
                    "origem: %s" % os.path.normpath(sel["origem"]),
                    "status: %s" % sel["status"],
                ]
                if sel["notas"]:
                    linhas.append("observacoes: " + "; ".join(sel["notas"]))
                write_text(os.path.join(tdir, "origem.txt"), "\n".join(linhas) + "\n")
            except Exception as e:  # registra e segue para os demais bugs
                erros.append("%s/%s/%s: %s" % (proj, bug, tool, e))
        dpdst = os.path.join(bdir, "developer-patch.diff")
        if os.path.lexists(dpdst):
            remove_out(dpdst)
        if pl["devpatch"]:
            try:
                place(pl["devpatch"], dpdst)
            except Exception as e:
                erros.append("%s/%s/developer-patch.diff: %s" % (proj, bug, e))


def gerar_indice(plan):
    cab = ["projeto", "bug", "maven_ok", "maven_testes", "maven_falhas", "jaguar1_ok",
           "jaguar2_ok", "jaguar2_testes", "jaguar2_falhas", "fonte_maven", "fonte_jaguar1",
           "fonte_jaguar2"]

    def sim(x):
        return "sim" if x else "não"

    def num(x, campo):
        if not x or x[campo] is None:
            return ""
        return x[campo]

    def fonte(x):
        return rel_fonte(x) if x else ""

    linhas = [cab]
    for (proj, bug) in sorted(plan):
        tl = plan[(proj, bug)]["tools"]
        m, j1, j2 = tl.get("maven"), tl.get("jaguar1"), tl.get("jaguar2")
        linhas.append([proj, bug, sim(m), num(m, "testes"), num(m, "falhas"), sim(j1), sim(j2),
                       num(j2, "testes"), num(j2, "falhas"), fonte(m), fonte(j1), fonte(j2)])
    return linhas


def gravar_indice(linhas):
    dst = os.path.join(OUT, "indice.csv")
    if os.path.lexists(dst):
        remove_out(dst)
    with open(dst, "w", encoding="utf-8-sig", newline="") as fh:
        csv.writer(fh, delimiter=";").writerows(linhas)


# ---------------------------------------------------------------- listagem
def md(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def cel_jflp(runs):
    if not runs:
        return "—"
    r = runs[0]
    secs = "%.0fs" % r["seconds"] if isinstance(r["seconds"], (int, float)) else "—"
    t, f = tests_of(r)
    tests = "%st/%sf" % (t, f) if t is not None else "—"
    imp = " [importado]" if r["imported"] else ""
    extra = " (%d exec.)" % len(runs) if len(runs) > 1 else ""
    return "%s%s · %s · %s%s" % (r["status"] or "—", imp, secs, tests, extra)


def cel_pipe_maven(p):
    if p is None:
        return "—"
    if p["summary"] is None:
        return "sem summary.json"
    s = p["summary"]
    txt = s.get("maven") or "—"
    t, f = parse_tests(s.get("maven_tests"))
    if t is not None:
        txt += " · %st/%sf" % (t, f)
    if s.get("minutes") is not None:
        txt += " · %s min" % s["minutes"]
    return txt


def cel_pipe_jaguar(p):
    if p is None:
        return "—"
    if p["summary"] is None:
        return "sem summary.json"
    s = p["summary"]
    txt = s.get("jaguar") or "sem resultado jaguar"
    if s.get("jaguar") == "OK" and not p["cf_ok"]:
        txt += " (sem control-flow.xml)"
    return txt


def cel_consolidado(plan, k):
    if k not in plan:
        return "—"
    return " · ".join("%s: %s" % (t, plan[k]["tools"][t]["fonte"])
                      for t in TOOLS if t in plan[k]["tools"]) or "—"


def gerar_listagem(keys, jflp, pipe, plan, avisos, erros, ts):
    projetos = sorted({k[0] for k in keys})
    L = []
    L.append("# Listagem consolidada das execucoes\n")
    L.append("Gerado em: **%s**\n" % ts)
    L.append("Gerado por `_tools/consolidar.py` a partir de fontes somente leitura "
             "(JFLP Studio e pipeline PowerShell).\n")

    L.append("## Totais\n")
    L.append("- Bugs distintos listados (JFLP e pipeline): **%d**" % len(keys))
    L.append("- Bugs distintos com pelo menos um sucesso consolidado: **%d**" % len(plan))
    for tool in TOOLS:
        n = sum(1 for pl in plan.values() if tool in pl["tools"])
        L.append("  - %s: **%d**" % (tool, n))
    L.append("")

    # resumo JFLP
    rj = collections.defaultdict(lambda: [0, 0, 0])
    for k in keys:
        for tool in TOOLS:
            rs = jflp.get(k, {}).get(tool, [])
            if not rs:
                continue
            d = rj[(k[0], tool)]
            d[0] += 1
            d[2] += len(rs)
            if any(r["success"] for r in rs):
                d[1] += 1
    L.append("## Resumo JFLP Studio (bugs por projeto e ferramenta)\n")
    L.append("| Projeto | Ferramenta | Bugs tentados | Com sucesso | Sem sucesso | Execucoes |")
    L.append("|---|---|---:|---:|---:|---:|")
    tot = {t: [0, 0, 0] for t in TOOLS}
    for proj in projetos:
        for tool in TOOLS:
            t, s, e = rj[(proj, tool)]
            tot[tool][0] += t
            tot[tool][1] += s
            tot[tool][2] += e
            L.append("| %s | %s | %d | %d | %d | %d |" % (proj, tool, t, s, t - s, e))
    for tool in TOOLS:
        t, s, e = tot[tool]
        L.append("| **TOTAL** | %s | %d | %d | %d | %d |" % (tool, t, s, t - s, e))
    L.append("")

    # resumo pipeline
    rp = collections.defaultdict(lambda: [0, 0])
    sem = collections.Counter()
    for k in keys:
        p = pipe.get(k)
        if p is None:
            continue
        if p["summary"] is None:
            sem[k[0]] += 1
            continue
        if p["summary"].get("maven") is not None:
            rp[(k[0], "maven")][0] += 1
            rp[(k[0], "maven")][1] += pipe_maven_ok(p)
        if p["summary"].get("jaguar") is not None:
            rp[(k[0], "jaguar1")][0] += 1
            rp[(k[0], "jaguar1")][1] += pipe_jaguar_ok(p)
    L.append("## Resumo pipeline PowerShell (bugs por projeto e ferramenta)\n")
    L.append("Jaguar 2 nao existe no pipeline. Pastas sem summary.json nao entram na contagem de sucesso.\n")
    L.append("| Projeto | Ferramenta | Bugs tentados | Com sucesso | Sem sucesso | Pastas sem summary.json |")
    L.append("|---|---|---:|---:|---:|---:|")
    ptot = {"maven": [0, 0], "jaguar1": [0, 0]}
    for proj in projetos:
        for tool in ("maven", "jaguar1"):
            t, s = rp[(proj, tool)]
            ptot[tool][0] += t
            ptot[tool][1] += s
            L.append("| %s | %s | %d | %d | %d | %d |" % (proj, tool, t, s, t - s, sem[proj]))
    for tool in ("maven", "jaguar1"):
        t, s = ptot[tool]
        L.append("| **TOTAL** | %s | %d | %d | %d | %d |" % (tool, t, s, t - s, sum(sem.values())))
    L.append("")

    # detalhe por projeto
    L.append("## Detalhe por projeto\n")
    L.append("Celulas JFLP: status da execucao mais recente da ferramenta · segundos · testes/falhas. "
             "Celulas pipeline: resultado do summary.json.\n")
    for proj in projetos:
        L.append("### %s\n" % proj)
        L.append("| Bug | JFLP maven | JFLP jaguar1 | JFLP jaguar2 | Pipeline maven | Pipeline jaguar1 | Consolidado |")
        L.append("|---|---|---|---|---|---|---|")
        for k in sorted(x for x in keys if x[0] == proj):
            jr = jflp.get(k, {})
            p = pipe.get(k)
            L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
                md(k[1]),
                md(cel_jflp(jr.get("maven", []))),
                md(cel_jflp(jr.get("jaguar1", []))),
                md(cel_jflp(jr.get("jaguar2", []))),
                md(cel_pipe_maven(p)),
                md(cel_pipe_jaguar(p)),
                md(cel_consolidado(plan, k)),
            ))
        L.append("")

    L.append("## Avisos e itens ignorados\n")
    if not avisos and not erros:
        L.append("Nenhum.\n")
    for a in avisos:
        L.append("- " + md(a))
    for e in erros:
        L.append("- ERRO: " + md(e))
    L.append("")
    return "\n".join(L)


def gravar_texto(nome, texto):
    dst = os.path.join(OUT, nome)
    if os.path.lexists(dst):
        remove_out(dst)
    with open(dst, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(texto)


README = """# matrizes_consolidadas

Consolidacao das execucoes de bugs (BugsJar) feitas no JFLP Studio e no pipeline PowerShell
(`relatorios_cobertura`). Gerado por `_tools/consolidar.py`; nao editar a mao, reexecute o script.

## Layout

- `<projeto>/<BUG_ID>/` - uma pasta por bug com pelo menos um sucesso.
  - `maven/`, `jaguar1/`, `jaguar2/` - so as ferramentas que tiveram sucesso. Cada uma tem `origem.txt`
    com o caminho da fonte escolhida.
  - `developer-patch.diff` - copiado do pipeline quando existe.
- `indice.csv` - uma linha por bug com pelo menos um sucesso (separador `;`, UTF-8 com BOM).
- `LISTAGEM.md` - todas as execucoes, sucessos e falhas, com resumos por projeto e ferramenta.
- `_tools/consolidar.py` - o script.

## Fontes (somente leitura)

1. JFLP Studio: `E:\\JFLP\\home\\jflp.db` (tabela `runs`, benchmark `bugsjar`) e as pastas de
   execucao em `E:\\JFLP\\home\\runs`.
2. Pipeline PowerShell: `E:\\Documentos\\GitHub\\bugs-dot-jar\\relatorios_cobertura\\<projeto>\\bugs-dot-jar_<BUG>\\`.

## Criterio de sucesso

- JFLP: status comeca com `ok` e o arquivo de saida existe
  (maven: `outputs/maven-cauda.log`; jaguar1: `outputs/jaguar1.xml`; jaguar2: `outputs/jaguar2.csv` e `outputs/jaguar2.xml`).
- Pipeline maven: `summary.json` com `maven == "BUILD SUCCESS"`.
- Pipeline jaguar1: `summary.json` com `jaguar == "OK"` e `control-flow.xml` nao vazio.

## Regra de escolha (por bug e ferramenta)

1. Execucao JFLP bem-sucedida mais recente cujo `run.json` nao tem `origem: importado`.
2. Senao, a execucao JFLP importada bem-sucedida mais recente.
3. Senao, o resultado do pipeline PowerShell.

jaguar2 existe apenas no JFLP.

## Conteudo copiado

- maven: `run.json` + `maven-cauda.log` (JFLP) ou `summary.json` + `maven_failed_tests.txt` (pipeline).
- jaguar1: `jaguar1.xml` + `run.json` (JFLP) ou `control-flow.xml` renomeado para `jaguar1.xml` + `summary.json` (pipeline).
- jaguar2: `jaguar2.csv`, `jaguar2.xml`, `run.json` (JFLP).
- `jacoco.exec` e `surefire-reports/` nao sao copiados, para economizar espaco.

Os arquivos sao hard links (mesmo volume E:), sem custo extra de disco; se o link falhar, e feita copia.
As fontes sao somente leitura e o script nunca escreve nelas.

## Colunas de testes

`testes` = total de testes; `falhas` = falhas + erros.

## Como reexecutar

    E:\\Documentos\\GitHub\\jflp\\.venv\\Scripts\\python.exe E:\\Documentos\\GitHub\\bugs-dot-jar\\matrizes_consolidadas\\_tools\\consolidar.py --dry-run
    E:\\Documentos\\GitHub\\jflp\\.venv\\Scripts\\python.exe E:\\Documentos\\GitHub\\bugs-dot-jar\\matrizes_consolidadas\\_tools\\consolidar.py

A reexecucao substitui as pastas de bug, `indice.csv`, `LISTAGEM.md` e este `README.md`.
Pastas de bugs que deixaram de ter sucesso sao removidas.
"""


def medir_disco():
    aparente = extra = 0
    arquivos = links = 0
    for root, _, files in os.walk(OUT):
        for f in files:
            st = os.stat(os.path.join(root, f))
            aparente += st.st_size
            arquivos += 1
            if st.st_nlink == 1:
                extra += st.st_size
            else:
                links += 1
    return aparente, extra, arquivos, links


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="mostra o plano sem gravar nada")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    avisos, erros = [], []
    jflp = load_jflp(avisos)
    pipe = load_pipe(avisos)
    keys = sorted(set(jflp) | set(pipe))
    plan = montar_plano(keys, jflp, pipe, avisos)

    if args.dry_run:
        print("DRY-RUN: nada sera gravado.")
        for k in sorted(plan):
            cells = []
            for t in TOOLS:
                if t in plan[k]["tools"]:
                    s = plan[k]["tools"][t]
                    cells.append("%s=%s(%d arq)" % (t, s["fonte"], len(s["files"])))
            print("  %s/%s  %s%s" % (k[0], k[1], " ".join(cells),
                                    " +developer-patch" if plan[k]["devpatch"] else ""))
    else:
        aplicar(plan, erros)
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        gravar_indice(gerar_indice(plan))
        gravar_texto("LISTAGEM.md", gerar_listagem(keys, jflp, pipe, plan, avisos, erros, ts))
        gravar_texto("README.md", README)

    print("")
    print("Bugs distintos listados: %d" % len(keys))
    print("Bugs com >=1 sucesso consolidado: %d" % len(plan))
    for proj in sorted({k[0] for k in keys}):
        row = []
        for t in TOOLS:
            n = sum(1 for k, pl in plan.items() if k[0] == proj and t in pl["tools"])
            row.append("%s=%d" % (t, n))
        print("  %-16s %s" % (proj, "  ".join(row)))
    for t in TOOLS:
        print("  total %-10s %d" % (t, sum(1 for pl in plan.values() if t in pl["tools"])))
    print("Avisos: %d" % len(avisos))
    for a in avisos:
        print("  - " + a)
    if erros:
        print("ERROS: %d" % len(erros))
        for e in erros:
            print("  - " + e)
    if not args.dry_run:
        ap_, ex, n, ln = medir_disco()
        print("Saida: %d arquivos (%d hard links), tamanho aparente %.1f MB, espaco extra em disco %.1f MB"
              % (n, ln, ap_ / 1e6, ex / 1e6))


if __name__ == "__main__":
    main()
