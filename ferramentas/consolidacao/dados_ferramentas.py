#!/usr/bin/env python3
"""Carrega e junta os resultados de Maven, Jaguar 1, Jaguar 2 e Jaguar 2 fork (matriz) por bug e classifica a causa das falhas.
Usado por planilha_ferramentas.py. Fontes (todas dentro do repositório):
  Maven        resultados/nuvem/lote1*/<proj>/<bug>/result.json (nuvem) + dados/estado_bugs.csv (rodadas do PC)
  Jaguar 1 e 2 resultados/nuvem/jaguar_*/<proj>/<bug>/result.json (rodada Jaguar na nuvem; vale a execução com mais ferramentas ok)
  Jaguar 2 fork resultados/nuvem/j2fork_*/resultados.csv e result.json
"""
import csv, glob, gzip, json, os, re

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NUV = os.path.join(REPO, 'resultados/nuvem')


def ler(d, nome):
    for suf in ('', '.gz'):
        p = os.path.join(d, nome + suf)
        if os.path.exists(p):
            try:
                return (gzip.open(p, 'rt', errors='replace') if suf else open(p, errors='replace')).read()
            except OSError:
                return ''
    return ''


def ultimo_teste(log):
    m = re.findall(r'Running (\S+)', log)
    return m[-1] if m else ''


def linha(log, pad, n=170):
    m = re.search(pad, log, flags=re.M)
    if not m:
        return ''
    s = m.group(0).strip()
    return re.sub(r'/tmp/\S*/(?=src|target)', '', s)[:n]


def classifica(log, status, projeto='', log2=''):
    """Devolve (causa, evidência) de uma falha a partir dos logs do Maven (e do Jaguar 1, log2). status: valor do campo."""
    alvo = log + '\n' + log2
    ev = ''
    if status in ('ok',):
        return '', ''
    if 'COMPILATION ERROR' in log and re.search(r'package junit\.framework does not exist', log) and projeto == 'wicket':
        return 'Erro de compilação: pacote junit.framework ausente no código principal (wicket)', linha(log, r'.*package junit\.framework does not exist.*')
    if 'COMPILATION ERROR' in log:
        ev = linha(log, r'^\[ERROR\] .*\.java:\[\d+,\d+\].*') or 'COMPILATION ERROR'
        return 'Erro de compilação (código do bug no JDK 8/Maven)', ev
    if re.search(r'Could not find the selected project in the reactor', log):
        return 'Módulo não encontrado no reactor', linha(log, r'.*Could not find the selected project.*')
    if re.search(r'Some problems were encountered while processing the POMs', log):
        return 'POM inválido / pai não resolvível', linha(log, r'^\[ERROR\] .*(Non-resolvable|Unresolveable|could not be resolved|Failed to read).*')
    if re.search(r'Could not resolve dependencies|Non-resolvable|Could not transfer artifact|Failed to read artifact descriptor|No versions are present', log):
        return 'Dependência não resolvida (artefato/SNAPSHOT inexistente)', linha(log, r'^\[ERROR\] .*(Could not resolve dependencies|Could not transfer|Failed to read artifact|Non-resolvable)[^\n]*')
    if re.search(r'maven-compiler-plugin:2\.0\.2|Unsupported major.minor|invalid target release|No compiler is provided|invalid source release', log):
        return 'Plugin/JDK incompatível (compilador do projeto)', linha(log, r'^\[ERROR\] .*(compiler-plugin|release|major).*')
    if 'jconsole' in log and status in ('falha_build', 'sem_saida'):
        return 'jconsole.jar ausente (JDK 8 sem lib)', linha(log, r'.*jconsole.*')
    if re.search(r'IncompatibleClassChangeError|has interface org\.objectweb\.asm\.ClassVisitor as super class', alvo):
        return 'Conflito de versão do ASM com o JaCoCo (ASM antigo no classpath)', linha(alvo, r'.*IncompatibleClassChangeError.*')
    if re.search(r'Error while analyzing', log):
        m = re.search(r'Error while analyzing[^\n]*\n(?:\tat[^\n]*\n)*?Caused by: ([^\n]*)\n\tat ([^\n]*)', log)
        if m and 'IllegalArgumentException' in m.group(1) and 'ClassVisitor' in m.group(2):
            return 'Conflito de versão do ASM com o JaCoCo (ASM antigo no classpath)', 'IllegalArgumentException em ' + m.group(2)[:100]
        if re.search(r'Error while analyzing.{0,3000}?(IllegalArgumentException|ClassVisitor)', log, flags=re.S):
            return 'Conflito de versão do ASM com o JaCoCo (ASM antigo no classpath)', linha(log, r'.*Error while analyzing.*')
        return 'JaCoCo não consegue analisar classe do projeto', (m.group(1)[:140] if m else linha(log, r'.*Error while analyzing.*'))
    if re.search(r'OutOfMemoryError', alvo):
        return 'Falta de memória (OutOfMemoryError)', ultimo_teste(log) and 'último teste: ' + ultimo_teste(log)
    if status == 'timeout' or status.startswith('timeout'):
        t = ultimo_teste(log)
        return 'Timeout do script' + (' (log4j2: teste com porta fixa/SMTP)' if projeto == 'logging-log4j2' else ''), ('último teste em execução: ' + t) if t else ''
    if re.search(r'java\.lang\.NoClassDefFoundError:', alvo):
        return 'Jaguar 1: NoClassDefFoundError (classpath de testes incompleto)', linha(alvo, r'.*java\.lang\.NoClassDefFoundError.*')
    if re.search(r'SSLHandshakeException|PKIX path', log):
        return 'Teste de TLS/certificado falha (não impede o Jaguar)', linha(log, r'.*PKIX.*')
    if re.search(r'BindException|Address already in use', log):
        return 'Porta já em uso nos testes', linha(log, r'.*(BindException|Address already in use).*')
    if re.search(r'\$jacocoData', log):
        return 'Teste reflexivo quebra com o agente JaCoCo ($jacocoData)', linha(log, r'.*\$jacocoData.*')
    if re.search(r'There was an error in the forked process|The forked VM terminated', log):
        return 'JVM de teste (fork) abortou', linha(log, r'.*(error in the forked process|forked VM terminated).*')
    if re.search(r'BUILD FAILURE', log):
        return 'Falha de build (outra)', linha(log, r'^\[ERROR\] .*')
    if status.startswith('sem_saida'):
        t = ultimo_teste(log)
        return 'Sem saída do Jaguar (sem erro identificado nos logs)', ('último teste: ' + t) if t else ''
    return 'Outra', linha(log, r'^\[ERROR\] .*')


def carregar_estado():
    with open(os.path.join(REPO, 'dados/estado_bugs.csv'), encoding='utf-8-sig') as f:
        return {r['bug']: r for r in csv.DictReader(f, delimiter=';')}


def prio_maven(lote):
    return 5 if lote.startswith('lote1_c') else 4 if lote.startswith('lote1_s') else 3 if lote.startswith('lote1_r') else 2 if lote.startswith('lote1_f') else 1 if lote == 'lote1' else 0


def carregar_maven():
    final = {}
    for p in glob.glob(os.path.join(NUV, 'lote1*/*/*/result.json')) + glob.glob(os.path.join(NUV, 'piloto/*/*/result.json')):
        lote = p.split(os.sep)[-4]
        r = json.load(open(p))
        r['lote'], r['_d'] = lote, os.path.dirname(p)
        if r['bug'] not in final or prio_maven(lote) > prio_maven(final[r['bug']]['lote']):
            final[r['bug']] = r
    return final


def carregar_jaguar():
    final, todos = {}, []
    for p in glob.glob(os.path.join(NUV, 'jaguar_*/*/*/result.json')):
        lote = p.split(os.sep)[-4]
        if lote.startswith('teste'):
            continue
        r = json.load(open(p))
        r['lote'], r['_d'] = lote, os.path.dirname(p)
        todos.append(r)
        nota = lambda x: ((x.get('jaguar2') == 'ok') + (x.get('jaguar1') == 'ok'), x['lote'])
        if r['bug'] not in final or nota(r) > nota(final[r['bug']]):
            final[r['bug']] = r
    return final, todos


def carregar_fork():
    out = {}
    for f in sorted(glob.glob(os.path.join(NUV, 'j2fork_*/resultados.csv'))):
        lote = f.split(os.sep)[-2]
        with open(f, encoding='utf-8-sig') as fh:
            for r in csv.DictReader(fh, delimiter=';'):
                r['lote'] = lote
                r['_d'] = os.path.join(NUV, lote, r['projeto'], r['bug'])
                # vale o melhor: matriz ok (e com colunas) vence; empate: o lote mais recente (ordem do nome: f < g < r < c < z)
                q = lambda x: (x.get('matriz') == 'ok' and x.get('matriz_consistente') != 'False', x.get('jaguar2') == 'ok')
                if r['bug'] not in out or q(r) >= q(out[r['bug']]):
                    out[r['bug']] = r
    return out
