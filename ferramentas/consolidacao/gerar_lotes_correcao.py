#!/usr/bin/env python3
"""Gera os lotes da rodada de CORREÇÃO (o que falhou/ficou inválido, depois dos ajustes nos scripts) a partir de dados/validacao_formatos.csv
(rode antes: validar_formatos.py e reparar_saidas.py). Balanceia por custo estimado; cada frente = 1 sessão de nuvem (3 workers).
  lotes/lote1_cNN.txt   Maven puro (rodar_lote.sh)          bugs com Maven falho (87)
  lotes/jaguar_cNN.txt  Jaguar 2 + Jaguar 1 (rodar_lote_jaguar.sh)
  lotes/j2fork_cNN.txt  fork do Jaguar 2 / matriz (rodar_lote_j2fork.sh)
  lotes/investigar_*.txt  bugs cuja causa ainda não tem correção conhecida (agentes de investigação)
  dados/plano_correcao.csv  uma linha por (bug, ferramenta) com o lote e a causa
Uso (raiz): python3 ferramentas/consolidacao/gerar_lotes_correcao.py [horas_por_frente=3]"""
import csv, glob, math, os, re, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dados_ferramentas import carregar_jaguar, carregar_fork, ler

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
J = lambda *p: os.path.join(RAIZ, *p)
HORAS = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
WORKERS = 3

est = {r['bug']: r for r in csv.DictReader(open(J('dados/estado_bugs.csv'), encoding='utf-8'), delimiter=';')}
val = {r['bug']: r for r in csv.DictReader(open(J('dados/validacao_formatos.csv'), encoding='utf-8'), delimiter=';')}
derivados = {os.path.basename(os.path.dirname(p))  # .../<bug>/LEIA-ME.md
             for p in glob.glob(J('resultados/derivados/*/*/*/LEIA-ME.md'))}
JG, _ = carregar_jaguar(); FK = carregar_fork()
oom = lambda r: bool(r) and 'java.lang.OutOfMemoryError' in ler(r['_d'], 'maven.log')
# matriz derivada de uma execução que estourou o heap é parcial (a JVM de teste morreu no meio): reroda com -Xmx maior em vez de aproveitar
derivados = {b for b in derivados if not (oom(FK.get(b)) or oom(JG.get(b)))}
EXCLUIDOS = {'bugs-dot-jar_CAMEL-9700_4d03e9de'}          # decisão do dono (EXCLUIDO.md): fora de qualquer rodada

CUSTO = {  # segundos por bug (medianas medidas; log4j2 inclui o limite de 2 h serial só quando trava)
    'maven': {'jackrabbit-oak': 400, 'camel': 1300, '*': 150},
    'fork': {'accumulo': 500, 'flink': 400, 'wicket': 350, 'jackrabbit-oak': 600, 'logging-log4j2': 900, 'camel': 2600, 'commons-math': 800, '*': 300},
    'jaguar': {'accumulo': 500, 'flink': 300, 'wicket': 400, 'jackrabbit-oak': 700, 'logging-log4j2': 600, 'camel': 3300, '*': 400},
}


def custo(kind, b):
    p = est[b]['projeto']
    c = CUSTO[kind].get(p, CUSTO[kind]['*'])
    if kind == 'jaguar' and p == 'accumulo' and val[b]['jaguar1_valido'] != 'sim':
        c = 8000          # Jaguar 1 do accumulo passou de 1 h em 6 bugs e foi morto em 8 (J1_TIMEOUT_S agora 3 h)
    return c


def mods(b):
    return est[b]['modulos'] or '.'


def balancear(bugs, kind, prefixo):
    """LPT: maiores primeiro, sempre na frente menos carregada. Nº de frentes pelo custo total (HORAS por frente com WORKERS workers)."""
    if not bugs:
        return []
    tot = sum(custo(kind, b) for b in bugs)
    n = max(1, math.ceil(tot / WORKERS / (HORAS * 3600)))
    fr = [[0, []] for _ in range(n)]
    for b in sorted(bugs, key=lambda b: -custo(kind, b)):
        f = min(fr, key=lambda x: x[0]); f[0] += custo(kind, b); f[1].append(b)
    nomes = []
    for i, (c, bs) in enumerate(fr, 1):
        nome = f'{prefixo}{i:02d}'
        cont = collections.Counter(est[b]['projeto'] for b in bs)
        with open(J('lotes', nome + '.txt'), 'w') as f:
            f.write(f'# {nome}: rodada de correção, {len(bs)} bugs ({", ".join(f"{k} {v}" for k, v in sorted(cont.items()))}). Custo estimado {c / 3600:.1f} h de worker '
                    f'(~{c / WORKERS / 3600:.1f} h de relógio com {WORKERS} workers). Formato: projeto bug modulos\n')
            for b in sorted(bs, key=lambda b: (est[b]['projeto'], b)):
                f.write(f'{est[b]["projeto"]} {b} {mods(b)}\n')
        nomes.append((nome, len(bs), c))
    return nomes


plano, inv = [], collections.defaultdict(list)
maven_falho = [b for b, e in est.items() if e['maven_melhor'] != 'ok' and b not in EXCLUIDOS]
oak_novo = [b for b in maven_falho if est[b]['projeto'] == 'jackrabbit-oak']
maven_ok = [b for b, e in est.items() if e['maven_melhor'] == 'ok' and b not in EXCLUIDOS]

# ---- Maven puro: os 87 (oak com jackrabbit.version publicada; os demais re-tentam com javac 7 corrigido; camel tem causa nova a investigar)
camel_mvn = [b for b in maven_falho if est[b]['projeto'] == 'camel']
mvn = [b for b in maven_falho if b not in camel_mvn]
inv['camel_maven'] = camel_mvn
for b in maven_falho:
    plano.append((b, 'maven', 'lote1_c', 'Maven falhou (' + est[b]['projeto'] + ')'))

# ---- Jaguar 2 + Jaguar 1
jag = list(oak_novo)
j2_npe = []
for b in maven_ok:
    v = val[b]
    j2_ruim = v['jaguar2_valido'] != 'sim' and b not in derivados
    j1_ruim = v['jaguar1_valido'] != 'sim'
    if not (j2_ruim or j1_ruim):
        continue
    jag.append(b)
    plano.append((b, 'jaguar', 'jaguar_c', f"J2 {v['jaguar2_valido']}:{v['jaguar2_problema']} | J1 {v['jaguar1_valido']}:{v['jaguar1_problema']}"))
for b in oak_novo:
    plano.append((b, 'jaguar', 'jaguar_c', 'oak sem Maven (SNAPSHOT do jackrabbit)'))

# ---- fork (matriz)
fk = list(oak_novo)
fk_npe = []
for b in maven_ok:
    v = val[b]
    if (v['fork_valido'] == 'sim' and v.get('fork_parcial') != 'sim') or b in derivados:
        continue
    fk.append(b)
    plano.append((b, 'fork', 'j2fork_c', f"fork {v['fork_valido']}:{v['fork_problema'] or ('matriz parcial (timeout)' if v.get('fork_parcial') == 'sim' else '')}"))
for b in oak_novo:
    plano.append((b, 'fork', 'j2fork_c', 'oak sem Maven (SNAPSHOT do jackrabbit)'))

# bugs que estouraram o heap (oak): lotes próprios, 1 worker (passo 6 dos scripts: -Xmx6g na JVM de teste)
jag_oom = sorted(b for b in set(jag) if oom(JG.get(b)))
fk_oom = sorted(b for b in set(fk) if oom(FK.get(b)))
jag = [b for b in jag if b not in jag_oom]; fk = [b for b in fk if b not in fk_oom]
out = []
out += [('lote1_c',) + x for x in balancear(mvn + oak_novo if False else [b for b in maven_falho if b not in camel_mvn], 'maven', 'lote1_c')]
out += [('jaguar_c',) + x for x in balancear(sorted(set(jag)), 'jaguar', 'jaguar_c')]
out += [('j2fork_c',) + x for x in balancear(sorted(set(fk)), 'fork', 'j2fork_c')]
for k, bs in inv.items():
    with open(J('lotes', f'investigar_{k}.txt'), 'w') as f:
        f.write(f'# investigar_{k}: {len(bs)} bugs sem correção conhecida. Formato: projeto bug modulos\n')
        for b in sorted(bs):
            f.write(f'{est[b]["projeto"]} {b} {mods(b)}\n')
with open(J('dados/plano_correcao.csv'), 'w', newline='') as f:
    w = csv.writer(f, delimiter=';'); w.writerow(['bug', 'projeto', 'ferramenta', 'prefixo_lote', 'motivo'])
    for b, k, pre, mot in sorted(plano, key=lambda x: (x[1], est[x[0]]['projeto'], x[0])):
        w.writerow([b, est[b]['projeto'], k, pre, mot])
for pre, nome, n, c in out:
    print(f'{nome}: {n} bugs, {c / 3600:.1f} h de worker')
out += [('jaguar_cm',) + x for x in balancear(jag_oom, 'jaguar', 'jaguar_cm')]
out += [('j2fork_cm',) + x for x in balancear(fk_oom, 'fork', 'j2fork_cm')]
print('investigar:', {k: len(v) for k, v in inv.items()})
print('jaguar bugs', len(set(jag)), '| fork bugs', len(set(fk)), '| maven', len(maven_falho))
