"""Gera result.json de um bug da rodada j2fork (fork do Jaguar 2 com matriz) e acrescenta uma linha ao resultados.csv do lote (com trava).
Uso: resumo_bug_j2fork.py <out> <proj> <bug> <mods> <status_maven> <rc> <seg> <mvn_s> <j2> <matriz> <csv>"""
import sys, os, json, re, gzip, glob, fcntl

out, proj, bug, mods, st, rc, seg, mvn_s, j2, mz, csv_path = sys.argv[1:12]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def ler(p):
    if os.path.exists(p):
        return open(p, encoding='utf-8', errors='replace').read()
    if os.path.exists(p + '.gz'):
        return gzip.open(p + '.gz', 'rt', encoding='utf-8', errors='replace').read()
    return ''


def ultima_tests_run(txt):
    m = re.findall(r'Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)\s*$', txt, re.M)
    return [int(x) for x in m[-1]] if m else None


def falhando_ref(txt):
    nomes = set()
    for m in re.finditer(r'^\s+(\w+)\(([\w.$]+)\)', txt, re.M):
        nomes.add(f'{m.group(2)}.{m.group(1)}')
    for m in re.finditer(r'^\[ERROR\]\s+([\w.$]+)\.(\w+):\d+', txt, re.M):
        nomes.add(f'{m.group(1)}.{m.group(2)}')
    return nomes


log = ler(os.path.join(out, 'maven.log'))
ref = ler(os.path.join(out, 'ref_test-results.txt'))
testes = []
tsv = os.path.join(out, 'tests.tsv')
if os.path.exists(tsv):
    for linha in open(tsv, encoding='utf-8', errors='replace'):
        c = linha.rstrip('\n').split('\t')
        if len(c) >= 4:
            testes.append(c)
falhando = sorted({f'{c[1]}.{c[2]}' for c in testes if c[3] in ('F', 'E')})
contagem = {k: sum(1 for c in testes if c[3] == k) for k in 'PFES'}
ref_fal = falhando_ref(ref)
ausentes = sorted(ref_fal - set(falhando)) if ref_fal else []
extras = sorted(set(falhando) - ref_fal) if ref_fal else []
primeiro_erro = next((l.strip() for l in log.splitlines() if l.startswith('[ERROR]')), '')[:300]

# Jaguar 2: linhas do CSV (sem cabeçalho; 1 linha por linha de código com espectro)
j2_linhas = 0
for p in glob.glob(os.path.join(out, 'jaguar2', 'jaguar2*.csv*')):
    op = gzip.open if p.endswith('.gz') else open
    with op(p, 'rt', encoding='utf-8', errors='replace') as f:
        j2_linhas += sum(1 for l in f if l.strip())
injecao = []
ip = os.path.join(out, 'jaguar2', 'injecao.jsonl')
if os.path.exists(ip):
    for l in open(ip, encoding='utf-8'):
        try:
            injecao.append(json.loads(l))
        except Exception:
            pass


def abre(p):
    return gzip.open(p, 'rt', encoding='utf-8', errors='replace') if p.endswith('.gz') else open(p, encoding='utf-8', errors='replace')


# matriz do fork: linhas = testes; colunas = linhas de código; último token de cada linha = '+' (passou) / '-' (falhou)
mz_linhas = mz_colunas = mz_mais = mz_menos = 0
mz_consistente = None
mz_p = glob.glob(os.path.join(out, 'jaguar2', 'coverageMatrix.txt*'))
mz_t = glob.glob(os.path.join(out, 'jaguar2', 'coverageMatrix.testes.txt*'))
mz_c = glob.glob(os.path.join(out, 'jaguar2', 'coverageMatrix.colunas.txt*'))
if mz_p:
    with abre(mz_p[0]) as f:
        for l in f:
            t = l.split()
            if not t:
                continue
            mz_linhas += 1
            mz_colunas = max(mz_colunas, len(t) - 1)
            mz_mais += t[-1] == '+'
            mz_menos += t[-1] == '-'
    n_t = sum(1 for _ in abre(mz_t[0])) if mz_t else None
    n_c = sum(1 for _ in abre(mz_c[0])) if mz_c else None
    mz_consistente = (n_t == mz_linhas) and (n_c == mz_colunas)
tentativas = ler(os.path.join(out, 'tentativas.txt')).strip().splitlines()

r = {
    'projeto': proj, 'bug': bug, 'modulos': mods,
    'status': st, 'jaguar2': j2, 'matriz': mz, 'rc': rc,
    'segundos_total': int(seg), 'segundos_maven_jaguar2': int(mvn_s) if mvn_s else None,
        'testes': len(testes), 'passaram': contagem['P'], 'falhas': contagem['F'], 'erros': contagem['E'], 'pulados': contagem['S'],
    'tests_run_final': ultima_tests_run(log), 'ref_tests_run_final': ultima_tests_run(ref),
    'testes_falhando': falhando, 'ref_testes_falhando': sorted(ref_fal),
    'ref_reproduzida': (not ausentes) if ref_fal else None, 'ref_ausentes': ausentes, 'falhas_extras': extras,
    'jaguar2_linhas_csv': j2_linhas, 'jaguar2_injecao': injecao,
    'matriz_linhas_testes': mz_linhas, 'matriz_colunas': mz_colunas, 'matriz_testes_passaram': mz_mais,
    'matriz_testes_falharam': mz_menos, 'matriz_consistente_com_nomes_e_colunas': mz_consistente,
    'tentativas': tentativas, 'primeiro_erro': primeiro_erro,
    'java': next((l for l in log.splitlines() if l.startswith('Java version')), ''),
    'maven': next((l for l in log.splitlines() if l.startswith('Apache Maven')), ''),
}
json.dump(r, open(os.path.join(out, 'result.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

cab = ('projeto;bug;modulos;status_maven;jaguar2;matriz;segundos_total;segundos_maven_jaguar2;'
       'testes;falhas;erros;pulados;jaguar2_linhas;matriz_linhas;matriz_colunas;matriz_consistente;ref_reproduzida;n_ref_falhando;n_ausentes;'
       'n_extras;primeiro_erro\n')
linha = ';'.join(str(x) for x in [proj, bug, mods, st, j2, mz, seg, mvn_s, len(testes), contagem['F'],
                                   contagem['E'], contagem['S'], j2_linhas, mz_linhas, mz_colunas, mz_consistente, r['ref_reproduzida'], len(ref_fal),
                                   len(ausentes), len(extras), primeiro_erro.replace(';', ',')]) + '\n'
os.makedirs(os.path.dirname(csv_path), exist_ok=True)
with open(csv_path, 'a', encoding='utf-8') as f:
    fcntl.flock(f, fcntl.LOCK_EX)
    if f.tell() == 0:
        f.write(cab)
    f.write(linha)
    fcntl.flock(f, fcntl.LOCK_UN)
