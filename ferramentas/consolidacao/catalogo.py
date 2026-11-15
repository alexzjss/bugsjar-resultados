"""Gera catalogo_bugs.jsonl: uma linha por bug do Bugs.jar com o estado de Maven/Jaguar1/Jaguar2.
Fontes (somente leitura): git branches dos 8 projetos, E:/JFLP/home/jflp.db (+ run.json), relatorios_cobertura.
Uso: E:\\Documentos\\GitHub\\jflp\\.venv\\Scripts\\python.exe catalogo.py
"""
import json, re, sqlite3, subprocess, collections
from pathlib import Path

ROOT = Path(r"E:\Documentos\GitHub\bugs-dot-jar")
OUT = ROOT / "matrizes_consolidadas"
HOME = Path(r"E:\JFLP\home")
PROJS = ["accumulo", "camel", "commons-math", "flink", "jackrabbit-oak", "logging-log4j2", "maven", "wicket"]
OK = ("ok", "ok_testes_falhando")
KINDS = ("maven", "jaguar1", "jaguar2")


def git(p, *a):
    r = subprocess.run(["git", "-C", str(ROOT / p), *a], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout


bugs = collections.OrderedDict()
for p in PROJS:
    for b in git(p, "branch", "-a").splitlines():
        m = re.search(r"(bugs-dot-jar_([A-Z0-9]+-\d+)_([0-9a-f]+))\s*$", b)
        if m and (p, m.group(1)) not in bugs:
            bugs[(p, m.group(1))] = {"projeto": p, "bug": m.group(1), "issue": m.group(2), "commit_fix": m.group(3)}

# patch: arquivos alterados pelo developer-patch
for (p, bid), rec in bugs.items():
    d = git(p, "show", f"origin/{bid}:.bugs-dot-jar/developer-patch.diff")
    files = re.findall(r"^diff --git a/(\S+)", d, re.M)
    rec["patch_arquivos"] = files
    rec["patch_so_main"] = bool(files) and all("/src/test/" not in f and not f.startswith("src/test/") for f in files)

db = sqlite3.connect(f"file:{HOME.as_posix()}/jflp.db?mode=ro", uri=True)
runs = collections.defaultdict(list)
for path, proj, bug, kind, status, started, secs, nt, nf in db.execute(
        "select path,project,bug,kind,status,started,seconds,n_tests,n_failed from runs where benchmark='bugsjar'"):
    runs[(proj, bug, kind)].append(dict(path=path, status=status, started=started, seconds=secs, testes=nt, falhas=nf))
jobs = {}
for key, kind, state in db.execute("select bug_key,kind,state from jobs where batch_id=(select max(id) from batches)"):
    jobs[(key.split("/")[1], key.split("/")[2], kind)] = state

def run_json(path):
    f = HOME / "runs" / path / "run.json"
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return {}

def pipeline(p, bid):
    f = ROOT / "relatorios_cobertura" / p / bid / "summary.json"
    try:
        return json.loads(f.read_text(encoding="utf-8-sig"))
    except Exception:
        return None

for (p, bid), rec in bugs.items():
    for k in KINDS:
        rs = sorted(runs.get((p, bid, k), []), key=lambda r: r["started"] or "")
        ent = {"estado_fila": jobs.get((p, bid, k), "?"), "tentativas": len(rs)}
        good = [r for r in rs if r["status"] in OK]
        best = (good or rs or [None])[-1]
        if best:
            ent.update(status=best["status"], run=best["path"], quando=best["started"], segundos=round(best["seconds"] or 0),
                       testes=best["testes"], falhas=best["falhas"])
            if best["status"] in OK:
                fl = run_json(best["path"]).get("failures", [])
                ent["testes_falhando"] = [x.get("test") for x in fl][:30]
        ent["sucesso"] = bool(good)
        rec[k] = ent
    pl = pipeline(p, bid)
    if pl:
        rec["pipeline_ps"] = {
            "maven": pl.get("maven"), "maven_tests": pl.get("maven_tests"), "jaguar": pl.get("jaguar"),
            "rank_patch": pl.get("jaguar_best_rank_patched"), "linhas_ranqueadas": pl.get("jaguar_requirements")}
        if pl.get("maven") == "BUILD SUCCESS":
            rec["maven"]["sucesso"] = True
        if pl.get("jaguar") == "OK":
            rec["jaguar1"]["sucesso"] = True
    rec["jaguar2_tem_matriz"] = rec["jaguar2"]["sucesso"]

with open(OUT / "catalogo_bugs.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for rec in bugs.values():
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

# resumo
print(len(bugs), "bugs")
for p in PROJS:
    rs = [r for (pp, _), r in bugs.items() if pp == p]
    print(p, len(rs), {k: sum(r[k]["sucesso"] for r in rs) for k in KINDS})
