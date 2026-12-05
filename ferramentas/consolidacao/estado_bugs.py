"""Gera dados/estado_bugs.csv: uma linha por bug com o melhor resultado conhecido de cada ferramenta,
juntando maven_lotes (resultados.csv), o catálogo (JFLP + pipeline PowerShell) e os lotes da nuvem.
Uso (na raiz do repositório): python3 ferramentas/consolidacao/estado_bugs.py"""
import csv, json, gzip, glob, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda *p: os.path.join(RAIZ, *p)

def abrir(p):
    return gzip.open(p + '.gz', 'rt', encoding='utf-8-sig') if not os.path.exists(p) and os.path.exists(p + '.gz') else open(p, encoding='utf-8-sig')

cat = {}
for l in abrir(J('resultados', 'matrizes_consolidadas', 'catalogo_bugs.jsonl')):
    r = json.loads(l); cat[r['bug']] = r
lot = {r['bug']: r for r in csv.DictReader(abrir(J('resultados', 'maven_lotes', 'resultados.csv')), delimiter=';')}
nuvem = {}; jag = {}
for p in glob.glob(J('resultados', 'nuvem', '*', '*', '*', 'result.json')):
    r = json.load(open(p, encoding='utf-8'))
    r['lote'] = p.split(os.sep)[-4]
    if r['lote'].startswith('teste') or r['lote'].startswith('j2fork_') or re.match(r'corr[56]_._fork$', r['lote']):   # j2fork_: Maven com o fork do Jaguar 2, não é Maven puro
        continue
    if r['lote'].startswith('jaguar_') or (re.match(r'corr[56]_.$', r['lote']) and ('jaguar2' in r or 'jaguar1' in r)):   # corr5_X/corr6_X sem campos de Jaguar é Maven puro
        # rodada Jaguar (rodar_bug_jaguar.sh): o Maven dela tem o agente do JaCoCo, não entra como Maven puro.
        # Vale a execução com mais ferramentas ok; empate: a mais recente (nome de lote maior).
        nota = lambda x: ((x.get('jaguar2') == 'ok') + (x.get('jaguar1') == 'ok'), x['lote'])
        if r['bug'] not in jag or nota(r) > nota(jag[r['bug']]):
            jag[r['bug']] = r
        continue
    # lote1_cNN = correções (rodada corr: build com ajustes_bug.sh); vale a execução mais recente: repetição (lote1_rNN) > frente (lote1_fNN) > sessão principal > demais
    pr = lambda l: 6 if (l.startswith('lote1_corr') or re.match(r'corr[56]_.(_maven)?$', l)) else 5 if l.startswith('lote1_c') else 4 if l.startswith('lote1_s') else 3 if l.startswith('lote1_r') else 2 if l.startswith('lote1_f') else 1 if l == 'lote1' else 0
    # rodada final (corr5/corr6): uma execução nova que falhou não substitui uma que já deu ok
    if pr(r['lote']) == 6 and r['bug'] in nuvem and r.get('status') != 'ok' and nuvem[r['bug']].get('status') == 'ok':
        continue
    if r['bug'] not in nuvem or pr(r['lote']) > pr(nuvem[r['bug']]['lote']):
        nuvem[r['bug']] = r

def tool(r, k):
    t = (r or {}).get(k) or {}
    return 'ok' if t.get('sucesso') else (t.get('status') or '')

bugs = sorted(set(cat) | set(lot))
campos = ['projeto', 'bug', 'maven_lotes', 'maven_lotes_causa', 'maven_catalogo', 'jaguar1', 'jaguar2', 'jaguar2_tem_matriz',
          'nuvem_status', 'nuvem_lote', 'maven_melhor', 'precisa_maven', 'precisa_jaguar1', 'precisa_jaguar2', 'modulos', 'ref_segundos',
          'jaguar2_nuvem', 'jaguar1_nuvem', 'jaguar_lote']
with open(J('dados', 'estado_bugs.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(campos)
    for b in bugs:
        c, l, n, jg = cat.get(b), lot.get(b, {}), nuvem.get(b, {}), jag.get(b, {})
        proj = (c or {}).get('projeto') or l.get('projeto')
        m_cat = tool(c, 'maven')
        st = [l.get('status', ''), m_cat, n.get('status', '')]
        melhor = 'ok' if 'ok' in st or l.get('status') == 'testado_antes' else next((s for s in st if s and s != 'pendente'), 'nunca')
        w.writerow([proj, b, l.get('status', ''), l.get('causa', ''), m_cat, tool(c, 'jaguar1'), tool(c, 'jaguar2'),
                    (c or {}).get('jaguar2_tem_matriz', ''), n.get('status', ''), n.get('lote', ''), melhor,
                    melhor != 'ok', tool(c, 'jaguar1') != 'ok', tool(c, 'jaguar2') != 'ok', l.get('modulos', ''), l.get('ref_segundos', ''),
                    jg.get('jaguar2', ''), jg.get('jaguar1', ''), jg.get('lote', '')])
print('ok', len(bugs), 'bugs')
