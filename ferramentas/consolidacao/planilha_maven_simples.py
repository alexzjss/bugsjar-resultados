#!/usr/bin/env python3
"""Planilha simples dos resultados Maven puro (nuvem): resultados/nuvem/resultados_maven_simples.xlsx

Duas abas:
  Resumo           totais por projeto (fórmulas sobre a aba de detalhes) e falhas por causa
  Maven (detalhes) uma linha por bug, com o resultado final da execução do Maven

Cobre os 1158 bugs: os 888 rodados na nuvem em 15/11/2026 (execução mais recente de cada um: flink sem root >
repetição > frente > sessão principal) e os 270 medidos antes (PC, rodadas antigas), com a coluna "origem".
Uso: python3 ferramentas/consolidacao/planilha_maven_simples.py [saida.xlsx]
"""
import glob, gzip, json, os, re, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'resultados/nuvem/resultados_maven_simples.xlsx')


def prioridade(lote):
    if lote.startswith('lote1_s'): return 4
    if lote.startswith('lote1_r'): return 3
    if lote.startswith('lote1_f'): return 2
    if lote == 'lote1': return 1
    return 0


def causa(d, j):
    if j['status'] == 'ok': return ''
    if j['status'] == 'timeout': return 'timeout'
    try:
        log = gzip.open(os.path.join(d, 'maven.log.gz'), 'rt', errors='replace').read()
    except OSError:
        return 'sem log'
    if 'COMPILATION ERROR' in log: return 'erro de compilação'
    if 'SNAPSHOT' in log and re.search(r'Could not|Non-resolvable|Failed to read artifact', log): return 'dependência inacessível (SNAPSHOT)'
    if re.search(r'Could not resolve|Non-resolvable|No versions are present', log): return 'dependência não resolvida'
    if '-javaagent failed' in log or 'VM terminated' in log: return 'JVM de teste abortou'
    return 'outro (pom/módulo)'


final = {}
for f in glob.glob(os.path.join(REPO, 'resultados/nuvem/*/*/*/result.json')):
    d = os.path.dirname(f)
    lote = os.path.relpath(d, os.path.join(REPO, 'resultados/nuvem')).split(os.sep)[0]
    if lote.startswith('teste'): continue
    j = json.load(open(f))
    j['_lote'], j['_d'] = lote, d
    if j['bug'] not in final or prioridade(lote) > prioridade(final[j['bug']]['_lote']):
        final[j['bug']] = j
bugs = sorted(final.values(), key=lambda j: (j['projeto'], j['bug']))
for j in bugs: j['_causa'] = causa(j['_d'], j)

# ---- bugs medidos antes (fora da rodada da nuvem)
import csv
lot = {r['bug']: r for r in csv.DictReader(open(os.path.join(REPO, 'resultados/maven_lotes/resultados.csv'), encoding='utf-8-sig'), delimiter=';')}
cat = {}
for l in open(os.path.join(REPO, 'resultados/matrizes_consolidadas/catalogo_bugs.jsonl'), encoding='utf-8'):
    r = json.loads(l); cat[r['bug']] = r
num = lambda v: int(float(v)) if v not in (None, '') else None
antes = []
for b, r in sorted(lot.items(), key=lambda x: (x[1]['projeto'], x[0])):
    if b in final: continue
    o = dict(projeto=r['projeto'], bug=b, modulos=r.get('modulos', ''), status='', causa='', testes=None, passaram=None,
             falhas=None, erros=None, pulados=None, ref_falhas=num(r.get('ref_falhas')), ref=r.get('ref_reproduzida'), seg=None, origem='')
    if r['origem'] == 'mvnlote':
        o.update(status='ok' if r['status'] == 'ok' else r['status'], origem='rodada anterior (PC)', testes=num(r['testes']),
                 falhas=num(r['falhas']), erros=num(r['erros']), pulados=num(r['pulados']), seg=num(r['segundos']),
                 ref={'True': 'sim', 'False': 'não'}.get(r['ref_reproduzida'], ''))
    elif r['origem'].startswith('anterior:maven_puro'):
        o['origem'] = 'rodada anterior (maven_puro)'; o['ref'] = ''
        d = glob.glob(os.path.join(REPO, 'resultados/maven_puro/*', b))
        if d:
            sm = open(os.path.join(d[0], 'summary.txt')).read()
            st = re.search(r'status=(\w+)', sm); sg = re.search(r'segundos=(\d+)', sm)
            o['status'] = 'ok' if st and st.group(1) == 'BUILD_SUCCESS' else (st.group(1).lower() if st else '')
            o['seg'] = int(sg.group(1)) if sg else None
            lg = os.path.join(d[0], 'maven.log')
            agg = re.findall(r'^Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)\s*$', open(lg, errors='replace').read(), re.M) if os.path.exists(lg) else []
            if agg:
                o['testes'] = sum(int(a[0]) for a in agg); o['falhas'] = sum(int(a[1]) for a in agg)
                o['erros'] = sum(int(a[2]) for a in agg); o['pulados'] = sum(int(a[3]) for a in agg)
    else:
        o['origem'] = 'rodada anterior (catálogo)'; o['ref'] = ''
        m = (cat.get(b) or {}).get('maven') or {}
        o['seg'] = num(m.get('segundos')); o['testes'] = m.get('testes'); o['falhas'] = m.get('falhas')
        o['status'] = {'ok_testes_falhando': 'ok', 'compilacao_falhou': 'compilação falhou (0 testes)'}.get(m.get('status'), '')
        if m.get('testes') is None and m.get('sucesso'): o['status'] = 'ok'
    if o['testes'] is not None and o['falhas'] is not None:
        o['passaram'] = o['testes'] - o['falhas'] - (o['erros'] or 0) - (o['pulados'] or 0)
    antes.append(o)

ARIAL = Font(name='Arial', size=10)
CAB = Font(name='Arial', size=10, bold=True, color='FFFFFF')
FILL = PatternFill('solid', fgColor='305496')
COR = {'ok': 'E2EFDA', 'falha_build': 'FCE4D6', 'timeout': 'FFF2CC'}

wb = Workbook()
rs = wb.active
rs.title = 'Resumo'
dt = wb.create_sheet('Maven (detalhes)')

# ---- detalhes
cab = ['projeto', 'bug', 'módulo', 'status', 'causa da falha', 'testes', 'passaram', 'falhas', 'erros', 'pulados',
       'falhas da referência', 'mesmas falhas da referência', 'tempo (s)', 'origem']
dt.append(cab)
for c in dt[1]:
    c.font, c.fill, c.alignment = CAB, FILL, Alignment(vertical='center', wrap_text=True)
for j in bugs:
    ref = j.get('ref_tests_run_final') or [None] * 4
    dt.append([j['projeto'], j['bug'], j['modulos'], j['status'], j['_causa'], j.get('testes'), j.get('passaram'),
               j.get('falhas'), j.get('erros'), j.get('pulados'), ref[1],
               {True: 'sim', False: 'não'}.get(j.get('ref_reproduzida'), ''), j.get('segundos_total'), 'nuvem 15/11/2026'])
for o in antes:
    dt.append([o['projeto'], o['bug'], o['modulos'], o['status'], o['causa'], o['testes'], o['passaram'], o['falhas'], o['erros'],
               o['pulados'], o['ref_falhas'], o['ref'], o['seg'], o['origem']])
for row in dt.iter_rows(min_row=2):
    for c in row: c.font = ARIAL
    cor = COR.get(row[3].value)
    if cor: row[3].fill = PatternFill('solid', fgColor=cor)
    for c in row[5:11] + row[12:13]: c.number_format = '#,##0'
for i, w in enumerate([15, 36, 30, 14, 32, 9, 9, 8, 8, 8, 12, 14, 10, 28], 1):
    dt.column_dimensions[get_column_letter(i)].width = w
dt.freeze_panes = 'C2'
dt.auto_filter.ref = dt.dimensions
n = len(bugs) + len(antes) + 1

# ---- resumo (fórmulas sobre a aba de detalhes)
D = "'Maven (detalhes)'"
P, S, T, K = f"{D}!$A$2:$A${n}", f"{D}!$D$2:$D${n}", f"{D}!$F$2:$F${n}", f"{D}!$E$2:$E${n}"
rs['A1'] = 'Resultados do Maven (execução dos testes, benchmark Bugs.jar)'
rs['A1'].font = Font(name='Arial', size=12, bold=True)
rs['A2'] = 'Uma linha por bug (1158); o detalhe está na aba "Maven (detalhes)", com a origem de cada resultado.'
rs['A2'].font = Font(name='Arial', size=9, italic=True)
rs.append([])
rs.append(['projeto', 'bugs', 'ok', 'falha de build', 'timeout', 'outros (sem contagem)', '% ok', 'testes executados'])
for c in rs[4]: c.font, c.fill = CAB, FILL
projetos = sorted({j['projeto'] for j in bugs} | {o['projeto'] for o in antes})
for i, p in enumerate(projetos):
    r = 5 + i
    rs.append([p, f'=COUNTIF({P},A{r})', f'=COUNTIFS({P},A{r},{S},"ok")', f'=COUNTIFS({P},A{r},{S},"falha_build")',
               f'=COUNTIFS({P},A{r},{S},"timeout")', f'=B{r}-C{r}-D{r}-E{r}', f'=IF(B{r}=0,0,C{r}/B{r})', f'=SUMIF({P},A{r},{T})'])
rt = 5 + len(projetos)
rs.append(['total'] + [f'=SUM({c}5:{c}{rt - 1})' for c in 'BCDEF'] + [f'=IF(B{rt}=0,0,C{rt}/B{rt})', f'=SUM(H5:H{rt - 1})'])
for row in rs.iter_rows(min_row=5, max_row=rt):
    for c in row: c.font = ARIAL
    row[6].number_format = '0.0%'
    row[7].number_format = '#,##0'
for c in rs[rt]: c.font = Font(name='Arial', size=10, bold=True)

r0 = rt + 2
rs.cell(r0, 1, 'falhas por causa').font = Font(name='Arial', size=10, bold=True)
for col, t in ((1, 'causa'), (2, 'bugs')):
    c = rs.cell(r0 + 1, col, t); c.font, c.fill = CAB, FILL
causas = sorted({j['_causa'] for j in bugs if j['_causa']})
for i, k in enumerate(causas):
    rs.cell(r0 + 2 + i, 1, k).font = ARIAL
    rs.cell(r0 + 2 + i, 2, f'=COUNTIF({K},A{r0 + 2 + i})').font = ARIAL
for col, w in zip('ABCDEFGH', [36, 9, 9, 15, 10, 14, 9, 18]):
    rs.column_dimensions[col].width = w

os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
wb.save(SAIDA)
print(f'{SAIDA}: {len(bugs)} da nuvem + {len(antes)} anteriores')
