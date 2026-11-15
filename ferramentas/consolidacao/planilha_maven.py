#!/usr/bin/env python3
"""Gera resultados/nuvem/resultados_maven.xlsx com os resultados Maven puro das rodadas na nuvem.

Abas:
  Resumo           contagens por projeto (fórmulas sobre a aba Bugs)
  Bugs             um bug por linha, com o resultado final (a execução mais recente que conta)
  Execuções        todas as execuções de todos os lotes (histórico, inclusive as repetidas)
  Testes falhando  um teste falhando por linha (resultado final), marcando se também falha na referência
  Estado           cópia de dados/estado_bugs.csv

O teste a teste completo (1,4 mi de linhas) passa do limite do Excel; ele fica em cada tests.tsv do repositório.
Uso: python3 ferramentas/consolidacao/planilha_maven.py [saida.xlsx]
"""
import csv, glob, gzip, json, os, re, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'resultados/nuvem/resultados_maven.xlsx')


def prioridade(lote):
    # flink sem root > repetições > frentes > sessão principal > piloto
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
    if 'COMPILATION ERROR' in log: return 'compilação'
    if 'SNAPSHOT' in log and re.search(r'Could not|Non-resolvable|Failed to read artifact', log): return 'SNAPSHOT inacessível'
    if re.search(r'Could not resolve|Non-resolvable|No versions are present', log): return 'dependência'
    if 'jconsole' in log: return 'jconsole.jar ausente'
    if '-javaagent failed' in log or 'VM terminated' in log: return 'JVM de teste abortou'
    return 'outro'


def tentativas(d):
    p = os.path.join(d, 'tentativas.txt')
    return ' | '.join(l.strip() for l in open(p)) if os.path.exists(p) else ''


execs = []
for f in glob.glob(os.path.join(REPO, 'resultados/nuvem/*/*/*/result.json')):
    d = os.path.dirname(f)
    lote = os.path.relpath(d, os.path.join(REPO, 'resultados/nuvem')).split(os.sep)[0]
    if lote.startswith('teste'): continue
    j = json.load(open(f))
    j['_lote'], j['_d'] = lote, d
    j['_causa'] = causa(d, j)
    j['_tent'] = tentativas(d)
    j['_ref'] = (j.get('ref_tests_run_final') or [None] * 4)
    execs.append(j)

final = {}
for j in execs:
    k = j['bug']
    if k not in final or prioridade(j['_lote']) > prioridade(final[k]['_lote']):
        final[k] = j
bugs = sorted(final.values(), key=lambda j: (j['projeto'], j['bug']))

FONT, BOLD = Font(name='Arial', size=10), Font(name='Arial', size=10, bold=True, color='FFFFFF')
FILL = PatternFill('solid', fgColor='305496')
CORES = {'ok': 'E2EFDA', 'falha_build': 'FCE4D6', 'timeout': 'FFF2CC'}

wb = Workbook()


def aba(titulo, cab, linhas, larguras, status_col=None):
    ws = wb.create_sheet(titulo)
    ws.append(cab)
    for c in ws[1]:
        c.font, c.fill, c.alignment = BOLD, FILL, Alignment(vertical='center', wrap_text=True)
    for l in linhas:
        ws.append(l)
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = FONT
        if status_col is not None:
            cor = CORES.get(row[status_col].value)
            if cor: row[status_col].fill = PatternFill('solid', fgColor=cor)
    for i, w in enumerate(larguras, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = 'C2'
    ws.auto_filter.ref = ws.dimensions
    return ws


CAB_BUG = ['projeto', 'bug', 'módulos', 'lote', 'status', 'causa', 'testes', 'passaram', 'falhas', 'erros', 'pulados',
           'ref testes', 'ref falhas', 'ref erros', 'falhas = referência', 'falhas extras', 'ausentes da ref.',
           'segundos total', 'segundos maven', 'tentativas', 'java', 'maven']


def linha_bug(j):
    return [j['projeto'], j['bug'], j['modulos'], j['_lote'], j['status'], j['_causa'], j.get('testes'), j.get('passaram'),
            j.get('falhas'), j.get('erros'), j.get('pulados'), j['_ref'][0], j['_ref'][1], j['_ref'][2],
            {True: 'sim', False: 'não'}.get(j.get('ref_reproduzida'), ''), len(j.get('falhas_extras') or []),
            len(j.get('ref_ausentes') or []), j.get('segundos_total'), j.get('segundos_maven'), j['_tent'],
            (j.get('java') or '').replace('Java version: ', '').split(',')[0], (j.get('maven') or '').split(' (')[0]]


LARG = [15, 36, 28, 11, 12, 20, 9, 9, 8, 8, 8, 10, 10, 10, 12, 10, 10, 10, 10, 40, 12, 20]
ws_bugs = aba('Bugs', CAB_BUG, [linha_bug(j) for j in bugs], LARG, status_col=4)
n = len(bugs) + 1

# Resumo com fórmulas sobre a aba Bugs
ws = wb.active
ws.title = 'Resumo'
ws.append(['Resultados Maven puro (nuvem) — resultado final por bug'])
ws['A1'].font = Font(name='Arial', size=12, bold=True)
ws.append(['Fonte: resultados/nuvem/*/<projeto>/<bug>/result.json. A aba Bugs tem a execução que vale para cada bug '
           '(flink sem root > repetição > frente > sessão principal); a aba Execuções tem todas.'])
ws['A2'].font = Font(name='Arial', size=9, italic=True)
ws.append([])
cab = ['projeto', 'bugs', 'ok', 'falha_build', 'timeout', 'outros', '% ok', 'testes executados']
ws.append(cab)
for c in ws[4]:
    c.font, c.fill = BOLD, FILL
projetos = sorted({j['projeto'] for j in bugs})
B = f"Bugs!$A$2:$A${n}"; S = f"Bugs!$E$2:$E${n}"; T = f"Bugs!$G$2:$G${n}"
for i, p in enumerate(projetos):
    r = 5 + i
    ws.append([p, f'=COUNTIF({B},A{r})', f'=COUNTIFS({B},A{r},{S},"ok")', f'=COUNTIFS({B},A{r},{S},"falha_build")',
               f'=COUNTIFS({B},A{r},{S},"timeout")', f'=B{r}-C{r}-D{r}-E{r}', f'=IF(B{r}=0,0,C{r}/B{r})',
               f'=SUMIF({B},A{r},{T})'])
rt = 5 + len(projetos)
ws.append(['total'] + [f'=SUM({c}5:{c}{rt - 1})' for c in 'BCDEF'] + [f'=IF(B{rt}=0,0,C{rt}/B{rt})', f'=SUM(H5:H{rt - 1})'])
for row in ws.iter_rows(min_row=5, max_row=rt):
    for c in row: c.font = FONT
    row[6].number_format = '0.0%'
    row[7].number_format = '#,##0'
for c in ws[rt]: c.font = Font(name='Arial', size=10, bold=True)
# causas
r0 = rt + 2
ws.cell(r0, 1, 'falhas por causa (resultado final)').font = Font(name='Arial', size=10, bold=True)
causas = sorted({j['_causa'] for j in bugs if j['_causa']})
ws.cell(r0 + 1, 1, 'causa').font = BOLD; ws.cell(r0 + 1, 1).fill = FILL
ws.cell(r0 + 1, 2, 'bugs').font = BOLD; ws.cell(r0 + 1, 2).fill = FILL
for i, k in enumerate(causas):
    ws.cell(r0 + 2 + i, 1, k).font = FONT
    ws.cell(r0 + 2 + i, 2, f'=COUNTIF(Bugs!$F$2:$F${n},A{r0 + 2 + i})').font = FONT
for col, w in zip('ABCDEFGH', [22, 9, 9, 12, 9, 9, 9, 18]):
    ws.column_dimensions[col].width = w

aba('Execuções', CAB_BUG, [linha_bug(j) for j in sorted(execs, key=lambda j: (j['projeto'], j['bug'], prioridade(j['_lote'])))],
    LARG, status_col=4)

lt = []
for j in bugs:
    ref = set(j.get('ref_testes_falhando') or [])
    for t in j.get('testes_falhando') or []:
        lt.append([j['projeto'], j['bug'], t, 'sim' if t in ref else 'não'])
aba('Testes falhando', ['projeto', 'bug', 'teste', 'falha na referência'], lt, [15, 36, 90, 12])

with open(os.path.join(REPO, 'dados/estado_bugs.csv')) as fh:
    rows = list(csv.reader(fh, delimiter=';'))
aba('Estado', rows[0], rows[1:], [15, 36] + [13] * (len(rows[0]) - 2))

os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
wb.save(SAIDA)
print(f'{SAIDA}: {len(bugs)} bugs, {len(execs)} execuções, {len(lt)} testes falhando')
