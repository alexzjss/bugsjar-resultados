#!/usr/bin/env python3
"""Gera resultados/resultados_ferramentas.xlsx: planilha geral com Maven, Jaguar 1, Jaguar 2 e Jaguar 2 fork (matriz).

Abas: Resumo (fórmulas sobre a aba Bugs), Bugs (comparativo, 1 linha por bug), Maven, Jaguar 1, Jaguar 2, Jaguar 2 fork
(detalhe de cada ferramenta, com causa das falhas), Causas (causa x ferramenta x quantidade) e Achados (texto).
Uso: python3 ferramentas/consolidacao/planilha_ferramentas.py [saida.xlsx]
"""
import collections, csv, os, statistics, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from dados_ferramentas import *

SAIDA = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'resultados/resultados_ferramentas.xlsx')

est = carregar_estado()
mv = carregar_maven()
jg, jtodos = carregar_jaguar()
fk = carregar_fork()
with open(os.path.join(REPO, 'resultados/maven_lotes/resultados.csv'), encoding='utf-8-sig') as f:
    pc = {r['bug']: r for r in csv.DictReader(f, delimiter=';')}
bugs = sorted(est, key=lambda b: (est[b]['projeto'], b))


def num(x):
    try:
        return float(x) if '.' in str(x) else int(x)
    except (TypeError, ValueError):
        return None


def tent(d):
    t = ler(d, 'tentativas.txt')
    return ' | '.join(l.strip() for l in t.splitlines() if l.strip())


# ---------- Maven ----------
def linha_maven(b):
    e = est[b]
    r = mv.get(b)
    p = pc.get(b, {})
    ok = e['maven_melhor'] == 'ok'
    status = 'ok' if ok else (r['status'] if r else e['maven_melhor'])
    if r:
        origem = 'nuvem ' + r['lote']
        log = ler(r['_d'], 'maven.log')
        causa, ev = classifica(log, r['status'], e['projeto']) if r['status'] != 'ok' else ('', '')
        if ok and r['status'] != 'ok':
            causa, ev = 'falhou na nuvem, ok nas rodadas do PC', ''
        d = dict(testes=r.get('testes'), passaram=r.get('passaram'), falhas=r.get('falhas'), erros=r.get('erros'), pulados=r.get('pulados'),
                 ref_testes=(r.get('ref_tests_run_final') or [None] * 4)[0], ref_falhas=(r.get('ref_tests_run_final') or [None] * 4)[1],
                 ref_erros=(r.get('ref_tests_run_final') or [None] * 4)[2], ref_reproduzida={True: 'sim', False: 'não'}.get(r.get('ref_reproduzida'), ''),
                 seg=r.get('segundos_total'), java=(r.get('java') or '').replace('Java version: ', '').split(',')[0],
                 maven=(r.get('maven') or '').split(' (')[0], tent=tent(r['_d']))
    else:
        origem = 'PC (' + (p.get('origem') or e['maven_lotes']) + ')'
        causa = '' if ok else (e['maven_lotes_causa'] or '')
        ev = ''
        d = dict(testes=num(p.get('testes')), passaram=None, falhas=num(p.get('falhas')), erros=num(p.get('erros')), pulados=num(p.get('pulados')),
                 ref_testes=num(p.get('ref_testes')), ref_falhas=num(p.get('ref_falhas')), ref_erros=None, ref_reproduzida=p.get('ref_reproduzida', ''),
                 seg=num(p.get('segundos')), java=p.get('jdk', ''), maven='', tent='')
    d.update(status=status, origem=origem, causa=causa, ev=ev, mod=e['modulos'], pc_status=e['maven_lotes'], pc_causa=e['maven_lotes_causa'])
    return d


# ---------- Jaguar 1 / 2 (rodada na nuvem) ----------
def log_j1(r):
    j1 = os.path.join(r['_d'], 'jaguar1')
    if os.path.isdir(j1):
        ls = sorted(x for x in os.listdir(j1) if x.startswith('jaguar1_') and x.endswith('.log.gz'))
        if ls:
            return ler(j1, ls[-1][:-3])
    return ''


PC_CAUSA = {'projeto_invalido': 'Projeto inválido no catálogo do PC', 'compilacao_falhou': 'Compilação falhou (rodada do PC)', 'interrompido': 'Interrompido (rodada do PC)',
            'plugin_incompativel': 'Plugin incompatível (rodada do PC)', 'jaguar_sem_saida': 'Jaguar sem saída (rodada do PC)', 'testes_nao_encontrados': 'Testes não encontrados (rodada do PC)',
            'desconhecido': 'Desconhecido (rodada do PC)', 'jaguar_crash': 'Jaguar 1 travou (rodada do PC)', 'timeout': 'Timeout (rodada do PC)'}


def linha_j2(b):
    e = est[b]
    r = jg.get(b)
    if not r:
        pcs = e['jaguar2']
        return dict(status=pcs or 'não rodou', origem='PC/catálogo' if pcs else 'sem execução',
                    causa='Maven falhou: Jaguar 2 não chegou a rodar' if not pcs else ('' if pcs == 'ok' else PC_CAUSA.get(pcs, pcs)), ev='', lote='')
    s = r.get('jaguar2') or ''
    causa, ev = classifica(ler(r['_d'], 'maven.log'), s, r['projeto']) if s != 'ok' else ('', '')
    return dict(status=s, origem='nuvem', causa=causa, ev=ev, lote=r['lote'], linhas=r.get('jaguar2_linhas_csv'), seg=r.get('segundos_maven_jaguar2'),
                testes=r.get('testes'), falhas=r.get('falhas'), erros=r.get('erros'), ref_reproduzida={True: 'sim', False: 'não'}.get(r.get('ref_reproduzida'), ''),
                ref_falhando=len(r.get('ref_testes_falhando') or []), ausentes=len(r.get('ref_ausentes') or []), extras=len(r.get('falhas_extras') or []),
                tent=tent(r['_d']), maven=(r.get('maven') or '').split(' (')[0])


def linha_j1(b):
    e = est[b]
    r = jg.get(b)
    if not r:
        pcs = e['jaguar1']
        return dict(status=pcs or 'não rodou', origem='PC/catálogo' if pcs else 'sem execução',
                    causa='Maven falhou: Jaguar 1 não chegou a rodar' if not pcs else ('' if pcs == 'ok' else PC_CAUSA.get(pcs, pcs)), ev='', lote='')
    s = r.get('jaguar1') or ''
    causa = ev = ''
    if s != 'ok':
        if s.startswith('sem_saida_rc143'):
            causa, ev = 'Jaguar 1 encerrado por SIGTERM (rc 143)', 'processo morto no meio da execução (limite de tempo do script)'
        elif s == 'sem_classes':
            c, ev = classifica(ler(r['_d'], 'maven.log'), 'falha_build', r['projeto'])
            causa = 'Sem classes compiladas — ' + c
        elif s == 'timeout':
            causa, ev = 'Timeout do Jaguar 1 (3600 s)', 'ver tentativas'
        else:
            causa, ev = classifica(ler(r['_d'], 'maven.log') if r.get('status') != 'ok' else '', 'sem_saida', r['projeto'], log_j1(r))
    return dict(status=s, origem='nuvem', causa=causa, ev=ev, lote=r['lote'], req=r.get('jaguar1_requirements'), seg=r.get('segundos_jaguar1'),
                tent=tent(r['_d']), testes=r.get('testes'))


def linha_fk(b):
    r = fk.get(b)
    if not r:
        return dict(status='sem resultado', jaguar2='sem resultado', matriz='sem resultado', causa='Bug fora da rodada (decisão do dono / sem saída)',
                    ev='ver resultados/nuvem/j2fork_r19/EXCLUIDO.md' if 'ACCUMULO-412' in b else 'excluído por decisão do dono', lote='')
    st = r['jaguar2'] if r['jaguar2'] != 'ok' else (r['matriz'] if r['matriz'] != 'ok' else 'ok')
    causa, ev = ('', '')
    if st != 'ok':
        causa, ev = classifica(ler(r['_d'], 'maven.log'), st if st != 'sem_matriz' else 'sem_saida', r['projeto'])
        if st == 'sem_matriz' and causa.startswith('Sem saída'):
            causa = 'Matriz não gerada (sem erro identificado nos logs)'
    elif r['jaguar2'] == 'ok' and r['matriz'] == 'ok':
        pass
    if r['jaguar2'] == 'sem_saida' and r['matriz'] == 'ok' and causa.startswith('Sem saída'):
        causa = 'Ranking do Jaguar 2 vazio; matriz gerada (causa não identificada nos logs)'
    return dict(status_maven=r['status_maven'], jaguar2=r['jaguar2'], matriz=r['matriz'], status=st, causa=causa, ev=ev, lote=r['lote'], seg=num(r['segundos_total']),
                seg_j2=num(r['segundos_maven_jaguar2']), testes=num(r['testes']), falhas=num(r['falhas']), erros=num(r['erros']),
                linhas_j2=num(r['jaguar2_linhas']), mlin=num(r['matriz_linhas']), mcol=num(r['matriz_colunas']),
                consist={'True': 'sim', 'False': 'não'}.get(r['matriz_consistente'], ''), ref={'True': 'sim', 'False': 'não'}.get(r['ref_reproduzida'], ''),
                n_ref=num(r['n_ref_falhando']), aus=num(r['n_ausentes']), ext=num(r['n_extras']), tent=tent(r['_d']))


M = {b: linha_maven(b) for b in bugs}
J1 = {b: linha_j1(b) for b in bugs}
J2 = {b: linha_j2(b) for b in bugs}
FK = {b: linha_fk(b) for b in bugs}

# ---------- planilha ----------
FONT, BOLD = Font(name='Arial', size=10), Font(name='Arial', size=10, bold=True, color='FFFFFF')
FILL = PatternFill('solid', fgColor='305496')
COR = {'ok': 'E2EFDA', 'falha_build': 'FCE4D6', 'timeout': 'FFF2CC', 'sem_saida': 'F8CBAD', 'sem_matriz': 'F8CBAD',
       'não rodou': 'D9D9D9', 'sem resultado': 'D9D9D9'}
wb = Workbook()


def aba(titulo, cab, linhas, larguras, status_cols=(), congela='C2'):
    ws = wb.create_sheet(titulo)
    ws.append(cab)
    for c in ws[1]:
        c.font, c.fill, c.alignment = BOLD, FILL, Alignment(vertical='center', wrap_text=True)
    for l in linhas:
        ws.append(l)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font = FONT
        for k in status_cols:
            v = str(row[k].value or '')
            cor = COR.get(v) or (COR['sem_saida'] if v.startswith('sem_saida') else COR['timeout'] if v.startswith('timeout') else None)
            if cor:
                row[k].fill = PatternFill('solid', fgColor=cor)
    for i, w in enumerate(larguras, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = congela
    ws.auto_filter.ref = ws.dimensions
    return ws


# Bugs (comparativo)
cab_b = ['projeto', 'bug', 'módulos',
         'Maven', 'Maven: origem', 'Maven: causa da falha',
         'Jaguar 1', 'Jaguar 1: causa da falha',
         'Jaguar 2', 'Jaguar 2: causa da falha',
         'Fork: Jaguar 2', 'Fork: matriz', 'Fork: causa da falha',
         'testes (Maven)', 'falhas (Maven)', 'seg. Maven', 'seg. Maven+Jaguar 2', 'seg. fork (Maven+Jaguar 2)', 'matriz: linhas (testes)', 'matriz: colunas (linhas de código)',
         'ferramentas ok (de 4)']
lb = []
for b in bugs:
    e = est[b]
    m, j1, j2, f = M[b], J1[b], J2[b], FK[b]
    n_ok = (m['status'] == 'ok') + (j1['status'] == 'ok') + (j2['status'] == 'ok') + (f['status'] == 'ok')
    lb.append([e['projeto'], b, e['modulos'], m['status'], m['origem'], m['causa'], j1['status'], j1['causa'], j2['status'], j2['causa'],
               f['jaguar2'], f['matriz'], f['causa'], m['testes'], m['falhas'], m['seg'], j2.get('seg'), f.get('seg_j2'), f.get('mlin'), f.get('mcol'), n_ok])
LARG_B = [15, 36, 22, 12, 22, 38, 13, 40, 12, 40, 13, 13, 40, 9, 9, 9, 9, 9, 11, 13, 10]
ws_b = aba('Bugs', cab_b, lb, LARG_B, status_cols=(3, 6, 8, 10, 11))
nb = len(lb) + 1

# Maven
cab_m = ['projeto', 'bug', 'módulos', 'status', 'origem', 'causa da falha', 'evidência', 'testes', 'passaram', 'falhas', 'erros', 'pulados',
         'ref testes', 'ref falhas', 'ref erros', 'falha = referência', 'segundos', 'java', 'maven', 'status no PC (maven_lotes)', 'causa no PC', 'tentativas']
lm = [[est[b]['projeto'], b, M[b]['mod'], M[b]['status'], M[b]['origem'], M[b]['causa'], M[b]['ev'], M[b]['testes'], M[b]['passaram'], M[b]['falhas'],
       M[b]['erros'], M[b]['pulados'], M[b]['ref_testes'], M[b]['ref_falhas'], M[b]['ref_erros'], M[b]['ref_reproduzida'], M[b]['seg'], M[b]['java'],
       M[b]['maven'], M[b]['pc_status'], M[b]['pc_causa'], M[b]['tent']] for b in bugs]
aba('Maven', cab_m, lm, [15, 36, 20, 12, 24, 40, 60, 8, 8, 8, 8, 8, 9, 9, 9, 11, 9, 12, 14, 14, 16, 50], status_cols=(3,))

# Jaguar 1
cab_1 = ['projeto', 'bug', 'módulos', 'status', 'origem', 'lote', 'causa da falha', 'evidência', 'requisitos (Jaguar 1)', 'segundos Jaguar 1', 'tentativas']
l1 = [[est[b]['projeto'], b, est[b]['modulos'], J1[b]['status'], J1[b]['origem'], J1[b].get('lote'), J1[b]['causa'], J1[b]['ev'], J1[b].get('req'),
       J1[b].get('seg'), J1[b].get('tent', '')] for b in bugs]
aba('Jaguar 1', cab_1, l1, [15, 36, 20, 16, 14, 11, 46, 50, 11, 11, 60], status_cols=(3,))

# Jaguar 2
cab_2 = ['projeto', 'bug', 'módulos', 'status', 'origem', 'lote', 'causa da falha', 'evidência', 'linhas do ranking (CSV)', 'segundos Maven+Jaguar 2',
         'testes', 'falhas', 'erros', 'reproduz a referência', 'testes falhando na ref.', 'ausentes da ref.', 'falhas extras', 'maven', 'tentativas']
l2 = [[est[b]['projeto'], b, est[b]['modulos'], J2[b]['status'], J2[b]['origem'], J2[b].get('lote'), J2[b]['causa'], J2[b]['ev'], J2[b].get('linhas'),
       J2[b].get('seg'), J2[b].get('testes'), J2[b].get('falhas'), J2[b].get('erros'), J2[b].get('ref_reproduzida'), J2[b].get('ref_falhando'),
       J2[b].get('ausentes'), J2[b].get('extras'), J2[b].get('maven'), J2[b].get('tent', '')] for b in bugs]
aba('Jaguar 2', cab_2, l2, [15, 36, 20, 16, 14, 11, 46, 50, 11, 11, 8, 8, 8, 12, 11, 10, 9, 14, 60], status_cols=(3,))

# fork
cab_f = ['projeto', 'bug', 'módulos', 'lote', 'status geral', 'Maven', 'Jaguar 2 (ranking)', 'matriz', 'causa da falha', 'evidência', 'testes', 'falhas', 'erros',
         'linhas do ranking', 'matriz: linhas', 'matriz: colunas', 'matriz consistente', 'reproduz referência', 'falhando na ref.', 'ausentes', 'extras',
         'segundos total', 'segundos Maven+Jaguar 2', 'tentativas']
lf = [[est[b]['projeto'], b, est[b]['modulos'], FK[b]['lote'], FK[b]['status'], FK[b].get('status_maven'), FK[b]['jaguar2'], FK[b]['matriz'], FK[b]['causa'],
       FK[b]['ev'], FK[b].get('testes'), FK[b].get('falhas'), FK[b].get('erros'), FK[b].get('linhas_j2'), FK[b].get('mlin'), FK[b].get('mcol'),
       FK[b].get('consist'), FK[b].get('ref'), FK[b].get('n_ref'), FK[b].get('aus'), FK[b].get('ext'), FK[b].get('seg'), FK[b].get('seg_j2'),
       FK[b].get('tent', '')] for b in bugs]
aba('Jaguar 2 fork', cab_f, lf, [15, 36, 20, 12, 13, 12, 14, 12, 46, 50, 8, 8, 8, 10, 10, 10, 10, 11, 10, 9, 8, 10, 12, 60], status_cols=(4, 5, 6, 7))

# ---------- Causas ----------
EXPLICA = {
    'Dependência não resolvida (artefato/SNAPSHOT inexistente)': 'Artefato (em geral SNAPSHOT interno do projeto ou dependência antiga) não existe mais nos repositórios; o build não passa de resolução.',
    'Erro de compilação (código do bug no JDK 8/Maven)': 'O código do bug não compila com JDK 8/Maven 3.x (APIs removidas, source/target antigos).',
    'POM inválido / pai não resolvível': 'POM pai (SNAPSHOT/incubating) inexistente: o Maven não monta o projeto.',
    'Plugin/JDK incompatível (compilador do projeto)': 'maven-compiler-plugin 2.0.2/versão de JDK incompatível com o projeto.',
    'Módulo não encontrado no reactor': 'O módulo indicado não existe naquela revisão do projeto.',
    'Conflito de versão do ASM com o JaCoCo (ASM antigo no classpath)': 'Dependências antigas (ASM 3.x/5.x) no classpath de testes conflitam com o ASM 9 do JaCoCo 0.8.7; a JVM de teste aborta ou a análise falha e o CSV do Jaguar 2 sai vazio.',
    'JaCoCo não consegue analisar classe do projeto': 'O JaCoCo lança exceção ao analisar uma classe (bytecode que o analisador não suporta).',
    'Timeout do script (log4j2: teste com porta fixa/SMTP)': 'SMTPAppenderTest do Log4j2 usa porta fixa (dumbster); BindException/ conexão presa e o teste nunca termina até o limite do script.',
    'Timeout do script': 'Execução ultrapassou o limite de tempo do script.',
    'Falta de memória (OutOfMemoryError)': 'A JVM de testes ficou sem memória com o agente de cobertura.',
    'JVM de teste (fork) abortou': 'O processo de teste do Surefire terminou com erro (em geral por conflito de classes do agente).',
    'Jaguar 1: NoClassDefFoundError (classpath de testes incompleto)': 'O JaguarRunner (Jaguar 1) não achou dependência de teste (ex.: EasyMock) no classpath montado.',
    'Jaguar 1 encerrado por SIGTERM (rc 143)': 'O processo do Jaguar 1 foi morto por SIGTERM no meio da execução (limite de tempo).',
    'Timeout do Jaguar 1 (3600 s)': 'O Jaguar 1 passou de 1 h (muitas classes/testes instrumentados).',
    'Teste reflexivo quebra com o agente JaCoCo ($jacocoData)': 'Teste do Camel enumera propriedades por reflexão e vê o campo sintético $jacocoData do JaCoCo.',
    'Ranking do Jaguar 2 vazio; matriz gerada (causa não identificada nos logs)': 'Os testes rodaram e a matriz foi gerada, mas o CSV de ranking do exportador do Jaguar 2 saiu vazio. Não há erro no log.',
    'Matriz não gerada (sem erro identificado nos logs)': 'Os testes rodaram, mas o fork não escreveu a matriz de cobertura. Sem erro identificado nos logs.',
    'Sem saída do Jaguar (sem erro identificado nos logs)': 'Os testes rodaram, mas o Jaguar 2 não produziu o ranking; sem erro identificado nos logs.',
    'Porta já em uso nos testes': 'Testes com porta fixa falham com BindException.',
    'Teste de TLS/certificado falha (não impede o Jaguar)': 'Teste do Log4j2 com TLS falha por certificado; não é a causa direta da falta de saída.',
}
tools = [('Maven', 'Maven', 'Bugs', 'F', None), ('Jaguar 1', 'Jaguar 1', 'Bugs', 'H', None), ('Jaguar 2', 'Jaguar 2', 'Bugs', 'J', None),
         ('Jaguar 2 fork', 'Jaguar 2 fork', 'Bugs', 'M', None)]
causas = collections.OrderedDict()
for b in bugs:
    for nome, d in (('Maven', M[b]), ('Jaguar 1', J1[b]), ('Jaguar 2', J2[b]), ('Jaguar 2 fork', FK[b])):
        if d.get('causa') and not d['causa'].startswith(('falhou na nuvem', 'Maven falhou')):
            k = (nome, d['causa'])
            causas.setdefault(k, dict(n=0, proj=collections.Counter(), ex=b, ev=d.get('ev', '')))
            causas[k]['n'] += 1
            causas[k]['proj'][est[b]['projeto']] += 1
ws = wb.create_sheet('Causas')
ws.append(['Causa das falhas por ferramenta (um bug por causa; "Bugs" conta bugs com essa causa)'])
ws['A1'].font = Font(name='Arial', size=12, bold=True)
ws.append(['ferramenta', 'causa', 'bugs', 'projetos afetados', 'o que significa', 'exemplo (bug)', 'evidência do exemplo'])
for c in ws[2]:
    c.font, c.fill, c.alignment = BOLD, FILL, Alignment(wrap_text=True, vertical='center')
col_causa = {'Maven': 'F', 'Jaguar 1': 'H', 'Jaguar 2': 'J', 'Jaguar 2 fork': 'M'}
for (nome, causa), v in sorted(causas.items(), key=lambda kv: (['Maven', 'Jaguar 1', 'Jaguar 2', 'Jaguar 2 fork'].index(kv[0][0]), -kv[1]['n'])):
    r = ws.max_row + 1
    ws.append([nome, causa, f'=COUNTIF(Bugs!${col_causa[nome]}$2:${col_causa[nome]}${nb},B{r})' if nome != 'Jaguar 1' else v['n'],
               ', '.join(f'{p} ({n})' for p, n in v['proj'].most_common()), EXPLICA.get(causa, ''), v['ex'], v['ev']])
for row in ws.iter_rows(min_row=3):
    for c in row:
        c.font, c.alignment = FONT, Alignment(wrap_text=True, vertical='top')
for i, w in enumerate([14, 50, 8, 36, 70, 38, 70], 1):
    ws.column_dimensions[get_column_letter(i)].width = w
ws.freeze_panes = 'A3'

# ---------- Resumo ----------
ws = wb.active
ws.title = 'Resumo'
ws['A1'] = 'Bugs.jar: Maven, Jaguar 1, Jaguar 2 e Jaguar 2 fork (c3nt4ur1) em 1158 bugs'
ws['A1'].font = Font(name='Arial', size=13, bold=True)
ws['A2'] = ('Cada número vem de fórmulas sobre a aba Bugs (1 linha por bug). Maven e Jaguar 1/2 = melhor resultado conhecido (nuvem e PC); '
            'fork = rodada j2fork de nov/2026 (agente JaCoCo + matriz de cobertura). Causas: aba Causas; achados: aba Achados.')
ws['A2'].font = Font(name='Arial', size=9, italic=True)
ws['A2'].alignment = Alignment(wrap_text=True)
ws.row_dimensions[2].height = 38
ws.merge_cells('A2:J2')

def tabela(ws, r0, titulo, cab, linhas, fmt=None):
    ws.cell(r0, 1, titulo).font = Font(name='Arial', size=11, bold=True)
    for i, h in enumerate(cab, 1):
        c = ws.cell(r0 + 1, i, h)
        c.font, c.fill, c.alignment = BOLD, FILL, Alignment(wrap_text=True, vertical='center')
    for j, l in enumerate(linhas):
        for i, v in enumerate(l, 1):
            c = ws.cell(r0 + 2 + j, i, v)
            c.font = FONT
            if fmt and i in fmt:
                c.number_format = fmt[i]
    return r0 + 2 + len(linhas)

# 1. status por ferramenta
B = lambda col: f'Bugs!${col}$2:${col}${nb}'
stat_rows = []
r0 = 4
ferr = [('Maven', 'D'), ('Jaguar 1', 'G'), ('Jaguar 2', 'I'), ('Fork: ranking Jaguar 2', 'K'), ('Fork: matriz', 'L')]
status_vals = ['ok', 'falha_build', 'timeout', 'sem_saida', 'sem_saida_rc1', 'sem_saida_rc143', 'sem_classes', 'sem_matriz', 'não rodou', 'sem resultado']
cab = ['ferramenta', 'bugs', 'ok', '% ok', 'falha_build', 'timeout', 'sem_saida*', 'sem_classes', 'sem_matriz', 'não rodou / sem resultado', 'outros']
linhas = []
for i, (nome, col) in enumerate(ferr):
    r = r0 + 2 + i
    linhas.append([nome, f'=COUNTA({B(col)})', f'=COUNTIF({B(col)},"ok")', f'=C{r}/B{r}', f'=COUNTIF({B(col)},"falha_build")', f'=COUNTIF({B(col)},"timeout")',
                   f'=COUNTIF({B(col)},"sem_saida*")', f'=COUNTIF({B(col)},"sem_classes")', f'=COUNTIF({B(col)},"sem_matriz")',
                   f'=COUNTIF({B(col)},"não rodou")+COUNTIF({B(col)},"sem resultado")+COUNTIF({B(col)},"sem execução")',
                   f'=B{r}-C{r}-E{r}-F{r}-G{r}-H{r}-I{r}-J{r}'])
r1 = tabela(ws, r0, 'Resultado por ferramenta (todos os 1158 bugs)', cab, linhas, fmt={4: '0.0%'})
ws.cell(r1, 1, '* sem_saida inclui sem_saida_rc1 e sem_saida_rc143 (Jaguar 1). "não rodou" = Maven falhou antes (Jaguar 1/2) ou bug fora da rodada.').font = Font(name='Arial', size=9, italic=True)

# 2. por projeto x ferramenta (ok)
projetos = sorted({est[b]['projeto'] for b in bugs})
r2 = r1 + 2
cab = ['projeto', 'bugs', 'Maven ok', 'Jaguar 1 ok', 'Jaguar 2 ok', 'Fork ranking ok', 'Fork matriz ok', 'ok nas 4 (Maven, J1, J2, fork ranking e matriz)', '% ok nas 4']
linhas = []
for i, p in enumerate(projetos):
    r = r2 + 2 + i
    A = B('A')
    linhas.append([p, f'=COUNTIF({A},A{r})'] + [f'=COUNTIFS({A},A{r},{B(c)},"ok")' for c in ('D', 'G', 'I', 'K', 'L')] +
                  [f'=COUNTIFS({A},A{r},{B("D")},"ok",{B("G")},"ok",{B("I")},"ok",{B("K")},"ok",{B("L")},"ok")', f'=H{r}/B{r}'])
rt = r2 + 2 + len(projetos)
linhas.append(['total'] + [f'=SUM({get_column_letter(c)}{r2 + 2}:{get_column_letter(c)}{rt - 1})' for c in range(2, 9)] + [f'=H{rt}/B{rt}'])
r3 = tabela(ws, r2, 'Bugs com resultado ok, por projeto e ferramenta', cab, linhas, fmt={9: '0.0%'})
for c in ws[rt]:
    c.font = Font(name='Arial', size=10, bold=True)

# 3. tempo médio (segundos) por projeto
r4 = r3 + 1
cab = ['projeto', 'seg. Maven (média)', 'seg. Maven+Jaguar 2 (média)', 'seg. fork Maven+Jaguar 2 (média)', 'fork / Jaguar 2 (vezes)']
linhas = []
for i, p in enumerate(projetos):
    r = r4 + 2 + i
    A = B('A')
    linhas.append([p, f'=IFERROR(AVERAGEIFS({B("P")},{A},A{r}),"")', f'=IFERROR(AVERAGEIFS({B("Q")},{A},A{r}),"")',
                   f'=IFERROR(AVERAGEIFS({B("R")},{A},A{r}),"")', f'=IFERROR(D{r}/C{r},"")'])
tabela(ws, r4, 'Tempo médio de execução (segundos; só bugs com tempo registrado)', cab, linhas, fmt={2: '#,##0', 3: '#,##0', 4: '#,##0', 5: '0.0'})
for col, w in zip('ABCDEFGHIJK', [24, 12, 14, 12, 14, 12, 13, 14, 13, 18, 10]):
    ws.column_dimensions[col].width = w

# ---------- Achados (texto) ----------
def cont(f, it):
    return sum(1 for x in it if f(x))

fkv = [FK[b] for b in bugs if FK[b]['lote']]
j2v = [J2[b] for b in bugs if J2[b]['origem'] == 'nuvem']
f_ok = [FK[b] for b in bugs if FK[b]['status'] == 'ok']
razoes = []
for b in bugs:
    f, j = FK[b], J2[b]
    if f.get('seg_j2') and j.get('seg') and FK[b]['status'] == 'ok' and j['status'] == 'ok' and j['seg'] > 0:
        razoes.append((f['seg_j2'] / j['seg'], b))
rz = statistics.median(r for r, _ in razoes) if razoes else 0
rz_mm = statistics.median(r for r, b in razoes if est[b]['projeto'] == 'commons-math') if any(est[b]['projeto'] == 'commons-math' for _, b in razoes) else 0
mcols = [(FK[b].get('mcol') or 0, b) for b in bugs if FK[b].get('mcol')]
mlins = [(FK[b].get('mlin') or 0, b) for b in bugs if FK[b].get('mlin')]
n_incons = cont(lambda x: x.get('consist') == 'não', fkv)
n_refok = cont(lambda x: x.get('ref') == 'sim', fkv)
n_refno = cont(lambda x: x.get('ref') == 'não', fkv)
ach = []
def A(t): ach.append(t)

todas_ok = cont(lambda b: M[b]['status'] == 'ok' and J1[b]['status'] == 'ok' and J2[b]['status'] == 'ok' and FK[b]['status'] == 'ok', bugs)
D = {'Maven': M, 'Jaguar 1': J1, 'Jaguar 2': J2, 'Fork': FK}


def nc(tool, sub, proj=None):
    return sum(1 for b in bugs if sub in (D[tool][b].get('causa') or '') and (proj is None or est[b]['projeto'] == proj))


def pj(tool, sub):
    c = collections.Counter(est[b]['projeto'] for b in bugs if sub in (D[tool][b].get('causa') or ''))
    return ', '.join(f'{p} {n}' for p, n in c.most_common())


falhas_mv = cont(lambda b: M[b]['status'] != 'ok', bugs)
fk_extra = [b for b in bugs if M[b]['status'] == 'ok' and FK[b].get('status_maven') == 'falha_build']
fk_wicket = sum(1 for b in fk_extra if est[b]['projeto'] == 'wicket')
j2_ok_fk_nao = [b for b in bugs if J2[b]['status'] == 'ok' and FK[b]['status'] not in ('ok', 'sem resultado')]
fk_timeout = [b for b in bugs if FK[b].get('jaguar2') == 'timeout']
fk_timeout_mat = sum(1 for b in fk_timeout if FK[b].get('matriz') == 'ok')
fk_horas = sum(FK[b].get('seg') or 0 for b in bugs) / 3600
n_fk = len(fkv)
ACHADOS = [
    ('Panorama', [
        f'Maven passa em {len(bugs) - falhas_mv} de {len(bugs)} bugs; os {falhas_mv} restantes não buildam no JDK 8/Maven 3.x (dependências, compilação, POM). Esse é o teto de todas as outras ferramentas.',
        f'Jaguar 1: {cont(lambda b: J1[b]["status"] == "ok", bugs)} ok. Jaguar 2: {cont(lambda b: J2[b]["status"] == "ok", bugs)} ok. Jaguar 2 fork (ranking e matriz ok): {len(f_ok)} de {n_fk} bugs rodados.',
        f'Bugs com Maven, Jaguar 1, Jaguar 2 e fork todos ok: {todas_ok}.',
        f'O fork rodou em {n_fk} dos {len(bugs)} bugs: ACCUMULO-412 ficou sem saída (r19 arquivada, ver resultados/nuvem/j2fork_r19/EXCLUIDO.md) e CAMEL-9700 foi excluído por decisão do dono.',
        f'Custo da rodada do fork: cerca de {fk_horas:.0f} horas de execução somadas (soma do tempo de cada bug, com 3 bugs em paralelo por máquina), em 50 sessões de nuvem (20 frentes iniciais e depois os lotes g e r).',
    ]),
    ('Principais problemas (causa observada nos logs)', [
        f'Maven ({falhas_mv} falhas): dependência não resolvida {nc("Maven", "Dependência não resolvida")} ({pj("Maven", "Dependência não resolvida")}; SNAPSHOTs que sumiram dos repositórios), erro de compilação {nc("Maven", "Erro de compilação")} ({pj("Maven", "Erro de compilação")}), POM pai inexistente {nc("Maven", "POM inválido")} ({pj("Maven", "POM inválido")}), módulo inexistente {nc("Maven", "Módulo não encontrado")}, plugin do compilador incompatível {nc("Maven", "Plugin/JDK")}.',
        f'Conflito ASM x JaCoCo: ASM antigo no classpath de teste faz o JaCoCo 0.8.7 lançar IncompatibleClassChangeError/IllegalArgumentException; a JVM de teste aborta ou a análise falha e o ranking sai vazio. No fork: {nc("Fork", "Conflito de versão do ASM")} bugs ({pj("Fork", "Conflito de versão do ASM")}). No Jaguar 2 original: {nc("Jaguar 2", "Conflito de versão do ASM")} bugs ({pj("Jaguar 2", "Conflito de versão do ASM")}), além de {nc("Jaguar 2", "JaCoCo não consegue")} bugs ({pj("Jaguar 2", "JaCoCo não consegue")}) em que o JaCoCo falha ao analisar classes ("Error while analyzing"; causa não detalhada nos logs). O Maven puro passa em todos esses bugs.',
        f'Log4j2: SMTPAppenderTest usa porta fixa (dumbster) e trava até o timeout. Jaguar 2 original: {nc("Jaguar 2", "Timeout do script")} bugs em timeout; fork: {len(fk_timeout)} timeouts ({sum(1 for b in fk_timeout if est[b]["projeto"] == "logging-log4j2")} do log4j2). Na rodada do fork a execução do log4j2 foi isolada (uma por vez por máquina, timeout de 2 h).',
        f'Jaguar 1 (falhas fora o Maven): log4j2 {nc("Jaguar 1", "NoClassDefFoundError")} bugs com NoClassDefFoundError (EasyMock fora do classpath montado), accumulo {nc("Jaguar 1", "SIGTERM")} mortos por SIGTERM (rc 143) e {nc("Jaguar 1", "Timeout do Jaguar 1")} em timeout de 1 h.',
        f'Falta de memória (OutOfMemoryError) com o agente de cobertura no jackrabbit-oak: {nc("Jaguar 2", "Falta de memória")} bugs no Jaguar 2 e {nc("Fork", "Falta de memória")} no fork.',
        f'Camel: no fork, {nc("Fork", "$jacocoData")} bugs têm o ranking do Jaguar 2 vazio porque um teste lê as propriedades por reflexão e vê o campo sintético $jacocoData do JaCoCo (a matriz é gerada).',
    ]),
    ('Jaguar 2 fork x Jaguar 2 original', [
        f'{len(fk_extra)} bugs passam no Maven mas falham no build do fork ({fk_wicket} deles no wicket): {nc("Fork", "junit.framework")} com erro de compilação por pacote junit.framework ausente no código principal (mesmo após a tentativa com javac 7), os demais por módulo inexistente no reactor, plugin do compilador ou conflito de ASM. No Jaguar 2 original esses bugs funcionam. Causa raiz da diferença não confirmada; hipótese: o que a injeção do Jaguar 2 0.0.2 trazia no classpath e a do fork 0.0.3 não.',
        f'{len(j2_ok_fk_nao)} bugs têm Jaguar 2 original ok e o fork sem ranking ou build: accumulo e flink pelo conflito de ASM, camel pelo $jacocoData e compilação, oak por OutOfMemory, wicket por compilação.',
        f'Só 2 bugs passam no fork e não no Jaguar 2 original (log4j2): o timeout de 2 h do fork os concluiu.',
        f'No fork, {fk_timeout_mat} dos {len(fk_timeout)} bugs com timeout ainda têm matriz de cobertura (parcial), porque a matriz é gravada durante os testes.',
        f'Tempo: o fork gasta mediana de {rz:.1f}x o tempo de Maven+Jaguar 2 do original nos bugs em que os dois funcionam; o pior caso é o commons-math ({rz_mm:.1f}x), porque o fork reanalisa todas as classes a cada teste (piloto MATH-723: 412 s contra 48 s).',
    ]),
    ('Matriz de cobertura (só o fork)', [
        f'Matriz maior em linhas (testes): {max(mlins)[0]:.0f} em {max(mlins)[1]}. Matriz maior em colunas (linhas de código): {max(mcols)[0]:.0f} em {max(mcols)[1]}.',
        f'Consistência da matriz com os nomes dos testes e as colunas (listener auxiliar): sim em {cont(lambda x: x.get("consist") == "sim", fkv)} bugs, não em {n_incons}; nos demais a verificação não se aplica (sem matriz).',
        f'Reprodução da falha de referência (testes que falham no Maven puro): sim em {n_refok} bugs, não em {n_refno}. O agente JaCoCo e a execução em uma única JVM alteram o resultado de alguns testes.',
    ]),
    ('Como ler', [
        'Aba Bugs: comparativo por bug, com status e causa da falha em cada ferramenta. Abas Maven, Jaguar 1, Jaguar 2 e Jaguar 2 fork: detalhes e evidência (primeira linha de erro relevante do log).',
        'Aba Causas: todas as falhas agrupadas por causa, com explicação e um bug de exemplo. Resultados de Jaguar 1/2 do PC (catálogo) aparecem como "rodada do PC".',
        'Dados completos (logs, relatórios, matrizes): resultados/nuvem/<lote>/<projeto>/<bug>/; a coluna lote dá a origem.',
    ]),
]
ws = wb.create_sheet('Achados')
ws['A1'] = 'Principais problemas e achados'
ws['A1'].font = Font(name='Arial', size=13, bold=True)
r = 3
for tit, itens in ACHADOS:
    ws.cell(r, 1, tit).font = Font(name='Arial', size=11, bold=True, color='305496')
    r += 1
    for t in itens:
        c = ws.cell(r, 1, '• ' + t)
        c.font, c.alignment = FONT, Alignment(wrap_text=True, vertical='top')
        ws.row_dimensions[r].height = 15 * (1 + len(t) // 140)
        r += 1
    r += 1
ws.column_dimensions['A'].width = 150

# ordem das abas
ordem = ['Resumo', 'Achados', 'Causas', 'Bugs', 'Maven', 'Jaguar 1', 'Jaguar 2', 'Jaguar 2 fork']
wb._sheets = [wb[n] for n in ordem]
os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
wb.save(SAIDA)
print('salvo', SAIDA, len(bugs), 'bugs; causas:', len(causas))
