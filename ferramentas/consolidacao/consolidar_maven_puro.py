"""Consolida TODOS os resultados Maven (JFLP/pipeline antigos + Maven puro novo) em um arquivo so.
Saidas (em matrizes_consolidadas/):
  maven_consolidado.jsonl  - 1 linha por bug (campos abaixo)
  maven_consolidado.csv    - mesma coisa, plana, abre no Excel (sep ';')
  maven_resumo.md          - agregados por projeto, status, causa de falha
Uso: E:\\Documentos\\GitHub\\jflp\\.venv\\Scripts\\python.exe -I consolidar_maven_puro.py
Reexecutavel a qualquer momento (le o que ja terminou; bugs em andamento aparecem como 'em_andamento').
"""
import csv, json, re, collections
from pathlib import Path

OUT = Path(r"E:\Documentos\GitHub\bugs-dot-jar\matrizes_consolidadas")
BASE = Path(r"E:\bugsjar-maven-puro")
cat = [json.loads(l) for l in open(OUT / "catalogo_bugs.jsonl", encoding="utf-8")]

CAUSAS = [  # (causa, regex) - a primeira que casar vence
    ("plugin_incompativel", r"A required class was missing|NoClassDefFoundError|NoSuchMethodError|AbstractMethodError|ClassNotFoundException.*plugin|incompatible with this version of Maven"),
    ("jdk_incompativel", r"Unsupported major\.minor|Source option \d+ is no longer supported|invalid (target|source) release|release version \d+ not supported|Fatal error compiling: (invalid|error)"),
    ("compilacao_falhou", r"COMPILATION ERROR|Compilation failure|compiler:.*:compile.*failed"),
    ("dependencia_nao_resolvida", r"Could not resolve dependencies|Could not find artifact|Non-resolvable parent POM|Failed to read artifact descriptor|Could not transfer artifact|Plugin .* or one of its dependencies could not be resolved"),
    ("rat_licenca", r"Too many files with unapproved license|apache-rat"),
    ("enforcer", r"maven-enforcer-plugin.*failed|Rule \d+: .* failed|RequireJavaVersion"),
    ("pom_invalido", r"Malformed POM|Non-parseable POM|Child module .* does not exist|'.*' contains an invalid"),
    ("sem_testes_ou_surefire", r"No tests to run|There are no tests to run"),
]
RE_SUM = re.compile(r"^\[(?:INFO|WARNING|ERROR)\] Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)\s*$", re.M)
RE_FAIL = re.compile(r"^(?:\[(?:ERROR|WARNING)\]\s+)?(.+?)\s+Time elapsed: [\d.,]+ s?\s*<<< (?:FAILURE|ERROR)!", re.M)
RE_GOAL = re.compile(r"Failed to execute goal ([\w.\-]+:[\w.\-]+(?::[\w.\-]+)+)")
RE_MOD = re.compile(r"^\[INFO\] .+?\.{3,}\s*(SUCCESS|FAILURE|SKIPPED)\b", re.M)


def parse_log(p: Path):
    try:
        t = p.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return {}
    d = {"log_bytes": len(t)}
    s = RE_SUM.findall(t)
    if s:
        a = [sum(int(x[i]) for x in s) for i in range(4)]
        d.update(testes=a[0], testes_falhas=a[1], testes_erros=a[2], testes_pulados=a[3])
    fl = []
    for m in RE_FAIL.findall(t):
        m = m.strip()
        if m not in fl:
            fl.append(m)
    if fl:
        d["testes_falhando"] = fl[:30]
        d["n_testes_falhando"] = len(fl)
    mods = RE_MOD.findall(t)
    if mods:
        c = collections.Counter(mods)
        d["modulos"] = {k: c.get(k, 0) for k in ("SUCCESS", "FAILURE", "SKIPPED")}
    g = RE_GOAL.search(t)
    if g:
        d["goal_falhou"] = g.group(1)
    errs = [l for l in t.splitlines() if l.startswith("[ERROR]")]
    if errs:
        d["primeiro_erro"] = next((l for l in errs if "Failed to execute" in l or "COMPILATION" in l or "Could not" in l), errs[0])[:400]
    d["cabecalho"] = None
    for nome, rx in CAUSAS:
        if re.search(rx, t):
            d["causa"] = nome
            break
    d["resolveu_deps_baixou"] = t.count("Downloaded from")
    return d


rows = []
for r in cat:
    p, b = r["projeto"], r["bug"]
    old = r["maven"]
    new_dir = BASE / p / b
    row = {"projeto": p, "bug": b, "issue": r["issue"], "patch_arquivos": r["patch_arquivos"]}
    if (new_dir / "summary.txt").exists():
        kv = dict(x.split("=", 1) for x in (new_dir / "summary.txt").read_text(encoding="utf-8").strip().split(";") if "=" in x)
        row.update(origem="maven_puro_2026-11", status=kv.get("status"), rc=kv.get("rc"), segundos=int(kv.get("segundos", 0) or 0))
        row.update(parse_log(new_dir / "maven.log"))
        if row["status"] == "BUILD_SUCCESS":
            row["sucesso"] = True
        else:
            row["sucesso"] = False
        row["log"] = str(new_dir / "maven.log")
    elif (new_dir / ".claim").exists():
        row.update(origem="maven_puro_2026-11", status="em_andamento", sucesso=False)
    elif "status" in old or old.get("sucesso"):
        row.update(origem="anterior(JFLP/pipeline)", status=old.get("status") or ("BUILD SUCCESS" if old.get("sucesso") else None),
                   sucesso=old.get("sucesso", False), segundos=old.get("segundos"), testes=old.get("testes"),
                   testes_falhas=old.get("falhas"), testes_falhando=old.get("testes_falhando"), run=old.get("run"))
        if r.get("pipeline_ps"):
            row["pipeline_ps"] = r["pipeline_ps"]
    else:
        row.update(origem="nao_executado", status=None, sucesso=False)
    row.pop("cabecalho", None)
    rows.append(row)

with open(OUT / "maven_consolidado.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for row in rows:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

cols = ["projeto", "bug", "origem", "status", "sucesso", "causa", "goal_falhou", "segundos", "testes", "testes_falhas",
        "testes_erros", "testes_pulados", "n_testes_falhando", "modulos", "primeiro_erro"]
with open(OUT / "maven_consolidado.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(cols)
    for row in rows:
        w.writerow([json.dumps(row.get(c), ensure_ascii=False) if isinstance(row.get(c), dict) else row.get(c, "") for c in cols])

# ---- resumo
def tab(rows_, key):
    c = collections.Counter(key(r) for r in rows_)
    return c

md = ["# Resumo Maven consolidado\n"]
tot = collections.Counter(r["origem"] for r in rows)
md.append(f"Bugs: **{len(rows)}** | " + " | ".join(f"{k}: {v}" for k, v in tot.items()) + "\n")
novos = [r for r in rows if r["origem"].startswith("maven_puro")]
fin = [r for r in novos if r["status"] != "em_andamento"]
md.append(f"## Maven puro (esta rodada): {len(fin)} concluidos, {len(novos)-len(fin)} em andamento\n")
md.append("| status | n |\n|---|--:|")
for k, v in tab(novos, lambda r: r["status"]).most_common():
    md.append(f"| {k} | {v} |")
md.append("\n### Causa da falha (apenas BUILD_FAILURE/timeout/desconhecido)\n")
md.append("| causa | n |\n|---|--:|")
for k, v in tab([r for r in fin if not r["sucesso"]], lambda r: r.get("causa", "outra/sem classificar")).most_common():
    md.append(f"| {k} | {v} |")
md.append("\n### Por projeto (Maven puro)\n")
md.append("| projeto | concluidos | BUILD_SUCCESS | falha | timeout | testes | falhas+erros | tempo medio (s) |\n|---|--:|--:|--:|--:|--:|--:|--:|")
for p in sorted({r["projeto"] for r in novos}):
    rs = [r for r in fin if r["projeto"] == p]
    if not rs:
        continue
    ok = sum(r["sucesso"] for r in rs)
    to = sum(r["status"] == "timeout" for r in rs)
    tt = sum(r.get("testes", 0) or 0 for r in rs)
    tf = sum((r.get("testes_falhas", 0) or 0) + (r.get("testes_erros", 0) or 0) for r in rs)
    tm = sum(r.get("segundos", 0) or 0 for r in rs) / len(rs)
    md.append(f"| {p} | {len(rs)} | {ok} | {len(rs)-ok-to} | {to} | {tt} | {tf} | {tm:.0f} |")
md.append("\n### Plugins/goals que mais derrubam\n")
md.append("| goal | n |\n|---|--:|")
for k, v in tab([r for r in fin if r.get("goal_falhou")], lambda r: r["goal_falhou"]).most_common(12):
    md.append(f"| {k} | {v} |")
md.append("\n## Todas as origens: bugs com Maven OK por projeto\n")
md.append("| projeto | bugs | Maven OK | nao executado |\n|---|--:|--:|--:|")
for p in sorted({r["projeto"] for r in rows}):
    rs = [r for r in rows if r["projeto"] == p]
    md.append(f"| {p} | {len(rs)} | {sum(r['sucesso'] for r in rs)} | {sum(r['origem']=='nao_executado' for r in rs)} |")
(OUT / "maven_resumo.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md[:30]))
