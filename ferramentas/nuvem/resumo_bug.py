"""Gera result.json de um bug e acrescenta uma linha ao resultados.csv do lote (com trava de arquivo).
Compara as falhas com a referência do dataset (.bugs-dot-jar/test-results.txt)."""
import sys, os, json, re, gzip, fcntl

out, proj, bug, mods, st, rc, seg, mvn_s, csv_path = sys.argv[1:10]

def ler(p):
    if os.path.exists(p):
        return open(p, encoding='utf-8', errors='replace').read()
    if os.path.exists(p + '.gz'):
        return gzip.open(p + '.gz', 'rt', encoding='utf-8', errors='replace').read()
    return ''

log = ler(os.path.join(out, 'maven.log'))
ref = ler(os.path.join(out, 'ref_test-results.txt'))

def ultima_tests_run(txt):
    m = re.findall(r'Tests run: (\d+), Failures: (\d+), Errors: (\d+), Skipped: (\d+)\s*$', txt, re.M)
    return [int(x) for x in m[-1]] if m else None

def falhando_ref(txt):
    # nomes "metodo(Classe)" nos blocos "Failed tests:" / "Tests in error:" do Surefire antigo,
    # e "Classe.metodo" do formato novo ("[ERROR]   Classe.metodo:linha")
    nomes = set()
    for m in re.finditer(r'^\s+(\w+)\(([\w.$]+)\)', txt, re.M):
        nomes.add(f'{m.group(2)}.{m.group(1)}')
    for m in re.finditer(r'^\[ERROR\]\s+([\w.$]+)\.(\w+):\d+', txt, re.M):
        nomes.add(f'{m.group(1)}.{m.group(2)}')
    return nomes

testes = []
tsv = os.path.join(out, 'tests.tsv')
if os.path.exists(tsv):
    for linha in open(tsv, encoding='utf-8', errors='replace'):
        c = linha.rstrip('\n').split('\t')
        if len(c) >= 4:
            testes.append(c)
falhando = sorted({f'{c[1]}.{c[2]}' for c in testes if c[3] in ('F', 'E')})
contagem = {k: sum(1 for c in testes if c[3] == k) for k in 'PFES'}
ref_tr = ultima_tests_run(ref)
ref_fal = falhando_ref(ref)
ausentes = sorted(ref_fal - set(falhando)) if ref_fal else []
extras = sorted(set(falhando) - ref_fal) if ref_fal else []
primeiro_erro = next((l.strip() for l in log.splitlines() if l.startswith('[ERROR]')), '')[:300]

r = {
    'projeto': proj, 'bug': bug, 'modulos': mods, 'status': st, 'rc': rc,
    'segundos_total': int(seg), 'segundos_maven': int(mvn_s) if mvn_s else None,
    'testes': len(testes), 'passaram': contagem['P'], 'falhas': contagem['F'], 'erros': contagem['E'], 'pulados': contagem['S'],
    'tests_run_final': ultima_tests_run(log), 'ref_tests_run_final': ref_tr,
    'testes_falhando': falhando, 'ref_testes_falhando': sorted(ref_fal),
    'ref_reproduzida': (not ausentes) if ref_fal else None, 'ref_ausentes': ausentes, 'falhas_extras': extras,
    'primeiro_erro': primeiro_erro,
    'java': next((l for l in log.splitlines() if l.startswith('Java version')), ''),
    'maven': next((l for l in log.splitlines() if l.startswith('Apache Maven')), ''),
}
json.dump(r, open(os.path.join(out, 'result.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

cab = 'projeto;bug;modulos;status;segundos_total;segundos_maven;testes;falhas;erros;pulados;ref_reproduzida;n_ref_falhando;n_ausentes;n_extras;primeiro_erro\n'
linha = ';'.join(str(x) for x in [proj, bug, mods, st, seg, mvn_s, len(testes), contagem['F'], contagem['E'], contagem['S'],
                                   r['ref_reproduzida'], len(ref_fal), len(ausentes), len(extras),
                                   primeiro_erro.replace(';', ',')]) + '\n'
os.makedirs(os.path.dirname(csv_path), exist_ok=True)
with open(csv_path, 'a', encoding='utf-8') as f:
    fcntl.flock(f, fcntl.LOCK_EX)
    if f.tell() == 0:
        f.write(cab)
    f.write(linha)
    fcntl.flock(f, fcntl.LOCK_UN)
