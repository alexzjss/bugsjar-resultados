"""Gera relatorios_cobertura/bugs_maven_jaguar.xlsx: uma linha por bug do bugs.jar (todos os projetos),
com resultado do Maven, do Jaguar 1 e do repositorio (.bugs-dot-jar). Bugs nao executados ficam como 'nao executado'."""
import json, re, subprocess, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(r"E:\Documentos\GitHub\bugs-dot-jar")
REP = ROOT / "relatorios_cobertura"
PROJECTS = ["accumulo", "camel", "commons-math", "flink", "jackrabbit-oak", "logging-log4j2", "maven", "wicket"]
PREFIX = "origin/bugs-dot-jar_"


def branches(p):
    out = subprocess.run(["git", "-C", str(ROOT / p), "branch", "-r"], capture_output=True, text=True).stdout
    return sorted(l.strip() for l in out.splitlines() if l.strip().startswith(PREFIX))


def load_summary(p, name):
    f = REP / p / name / "summary.json"
    if not f.exists():
        return None
    try:
        return json.loads(f.read_text(encoding="utf-8-sig"))
    except Exception:
        return None


def backfill_rank(p, name, s):
    """Resumos do pipeline antigo (commons-math) nao tem posicao/linhas: calcula dos XMLs do Jaguar."""
    import xml.etree.ElementTree as ET
    d = REP / p / name
    xmls = sorted(d.glob("control-flow*.xml"))
    diff = d / "developer-patch.diff"
    if not xmls or not diff.exists():
        return
    ranges, cur = [], None
    for ln in diff.read_text(encoding="utf-8", errors="ignore").splitlines():
        m = re.match(r"\+\+\+ b/(.+)$", ln)
        if m:
            cur = m.group(1) if "src/main/java" in m.group(1) else None
            if cur:
                s.setdefault("patched_files", "")
                s["patched_files"] = (s["patched_files"] + ";" + cur).strip(";")
            continue
        m = re.match(r"@@ -(\d+)(?:,(\d+))? ", ln)
        if cur and m:
            a = int(m.group(1)); n = int(m.group(2) or 1)
            cls = re.sub(r"^.*src/main/java/", "", cur)[:-5].replace("/", ".")
            ranges.append((cls, a, a + n))
    rows = []
    for x in xmls:
        for _, el in ET.iterparse(x):
            if el.tag == "requirements":
                rows.append((el.get("name"), int(el.get("location")), float(el.get("suspicious-value"))))
                el.clear()
    rows.sort(key=lambda r: -r[2])
    s["jaguar_requirements"] = len(rows)
    s["jaguar_top3"] = " | ".join(f"{n}:{l}={v}" for n, l, v in rows[:3])
    for i, (n, l, v) in enumerate(rows, 1):
        if any(n == c and a <= l <= b for c, a, b in ranges):
            s["jaguar_best_line_rank"] = i
            break


def tests_tuple(s):
    m = re.search(r"run=(\d+) fail=(\d+) err=(\d+) skip=(\d+)", s or "")
    if m:
        return tuple(int(x) for x in m.groups())
    m = re.search(r"Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)", s or "")
    return tuple(int(x) for x in m.groups()) if m else (None,) * 4


def failed_list(p, name):
    f = REP / p / name / "maven_failed_tests.txt"
    return [l.strip() for l in f.read_text(encoding="utf-8", errors="ignore").splitlines() if l.strip()] if f.exists() else []


def diag(s):
    """Causa curta quando o Maven ou o Jaguar nao funcionou."""
    if s is None:
        return "nao executado"
    if s.get("maven") in ("SEM CHECKOUT",):
        return "falha no checkout"
    if s.get("maven") == "TIMEOUT":
        return "Maven estourou o tempo"
    t = tests_tuple(s.get("maven_tests"))
    if t[0] in (0, None):
        return "Maven nao executou testes (compilacao/dependencias)"
    if s.get("jaguar") not in ("OK",):
        return f"Jaguar: {s.get('jaguar')}"
    if not s.get("jaguar_best_line_rank"):
        return "Jaguar ok, linha do patch fora do ranking"
    return ""


HEAD = ["Projeto", "Bug (JIRA)", "Commit", "Executado", "Perfil build", "Maven",
        "Testes (Maven)", "Falhas (Maven)", "Erros (Maven)", "Ignorados (Maven)",
        "Testes (repo)", "Falhas (repo)", "Erros (repo)", "Testes que falharam (Maven)",
        "Arquivos do patch", "Jaguar", "Modulos Jaguar", "Linhas ranqueadas",
        "Posicao da 1a linha do patch", "Top-3 linhas Jaguar", "Diagnostico", "Minutos"]

wb = Workbook()
ws = wb.active
ws.title = "Bugs"
ws.append(HEAD)
n_exec = 0
for p in PROJECTS:
    for b in branches(p):
        name = b.replace("origin/", "")
        m = re.match(r"bugs-dot-jar_(.+)_([0-9a-f]+)$", name)
        jira, commit = (m.group(1), m.group(2)) if m else (name, "")
        s = load_summary(p, name)
        n_exec += s is not None
        if s and s.get("jaguar") == "OK" and "jaguar_best_line_rank" not in s:
            backfill_rank(p, name, s)
        mt = tests_tuple(s.get("maven_tests")) if s else (None,) * 4
        rt = tests_tuple(s.get("repo_tests")) if s else (None,) * 4
        ws.append([p, jira, commit, "sim" if s else "nao", s.get("profile") if s else None,
                   s.get("maven") if s else None, mt[0], mt[1], mt[2], mt[3], rt[0], rt[1], rt[2],
                   "; ".join(failed_list(p, name)[:5]) if s else None,
                   (s.get("patched_files") or "").replace(";", "; ") if s else None,
                   s.get("jaguar") if s else None, s.get("jaguar_modules") if s else None,
                   s.get("jaguar_requirements") if s else None, s.get("jaguar_best_line_rank") if s else None,
                   s.get("jaguar_top3") if s else None, diag(s), s.get("minutes") if s else None])

# estilo
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="305496")
    c.alignment = Alignment(wrap_text=True, vertical="center")
ws.freeze_panes = "C2"
ws.auto_filter.ref = ws.dimensions
widths = [14, 18, 10, 10, 9, 14, 10, 9, 9, 10, 10, 9, 9, 50, 50, 14, 28, 11, 14, 50, 40, 8]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
grey = PatternFill("solid", fgColor="F2F2F2")
for row in ws.iter_rows(min_row=2):
    if row[3].value == "nao":
        for c in row:
            c.fill = grey

# aba de resumo por projeto (formulas sobre a aba Bugs)
rs = wb.create_sheet("Resumo")
rs.append(["Projeto", "Bugs no repositorio", "Executados", "Maven rodou testes", "Jaguar gerou ranking",
           "Patch dentro do ranking", "Top-10 (linha do patch)"])
for i, p in enumerate(PROJECTS, 2):
    r = f'Bugs!$A:$A,$A{i}'
    rs.append([p, f'=COUNTIF(Bugs!$A:$A,A{i})', f'=COUNTIFS({r},Bugs!$D:$D,"sim")',
               f'=COUNTIFS({r},Bugs!$G:$G,">0")', f'=COUNTIFS({r},Bugs!$P:$P,"OK")',
               f'=COUNTIFS({r},Bugs!$S:$S,">0")', f'=COUNTIFS({r},Bugs!$S:$S,"<=10",Bugs!$S:$S,">0")'])
last = len(PROJECTS) + 1
rs.append(["TOTAL"] + [f"=SUM({get_column_letter(c)}2:{get_column_letter(c)}{last})" for c in range(2, 8)])
for c in rs[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="305496")
    c.alignment = Alignment(wrap_text=True)
for c in rs[last + 1]:
    c.font = Font(bold=True)
rs.column_dimensions["A"].width = 18
for i in range(2, 8):
    rs.column_dimensions[get_column_letter(i)].width = 18

out = REP / "bugs_maven_jaguar.xlsx"
wb.save(out)
print(f"{out} | linhas: {ws.max_row - 1} | executados: {n_exec}")
