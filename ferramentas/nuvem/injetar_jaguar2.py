"""Injeta o Jaguar 2 (JaCoCo) no pom.xml de UM módulo, no lugar (o original fica em pom.xml.orig).

Uso: injetar_jaguar2.py <pom.xml> <agente_jacoco_runtime.jar> <classes_dir> [--efetivo eff.xml] [--destfile f]
                        [--skiptests-false] [--surefire-versao X] [--antigo-abaixo 2.9]

Receita do artigo de Bonin & Chaim (dependências jaguar2-* 0.0.2 + agente JaCoCo 0.8.7 + listener do Surefire),
adaptada para os projetos do Bugs.jar:
- dependências de teste br.usp.each.saeg:jaguar2-{core,junit4,jacoco-provider,csv-exporter,xml-exporter}:0.0.2;
- JUnit efetivo < 4: troca por junit 4.12 (o provider junit3 do Surefire ignora listeners; o JUnit 4 roda os
  TestCase do JUnit 3; o JFLP Studio também punha junit 4.12);
- Surefire: a configuração EFETIVA (help:effective-pom, já com o que vem do pom pai e das executions) é copiada para
  o pom do módulo com combine.self="override" e ajustada:
    argLine = "-javaagent:<agente>=destfile=... -Djaguar2.classesDirs=<classes> -Djaguar2.noDump=true" + argLine original
              (sem o jacoco-maven-plugin: funciona em qualquer versão do Surefire, sem depender de @{argLine});
    listener = br.usp.each.saeg.jaguar2.junit.JaguarJUnitRunListener;
    UMA JVM, testes em sequência: forkCount=1 + reuseForks=true (forkMode=once no Surefire < 2.14), sem parallel.
      O listener grava target/jaguar2.csv no fim da JVM: com vários forks cada um sobrescreve o arquivo do outro, e
      testes em paralelo misturam a cobertura (o agente é zerado no início de cada teste);
    testFailureIgnore=true; com --skiptests-false, skipTests=false e skip=false explícitos, para rodar
      `mvn -DskipTests -pl mod -am test` e só o módulo-alvo executar testes.
- Surefire efetivo < --antigo-abaixo (2.9): troca pelo 2.22.2 (o 2.7.2 do commons-math aplica o argLine mas ignora
  o listener; o 2.9 do accumulo e do oak funciona); --surefire-versao força uma versão (2ª tentativa do rodar_bug_jaguar.sh).
Imprime um JSON com o que foi feito e o que foi alterado em relação ao projeto.
"""
import sys, re, json, copy, argparse
import xml.etree.ElementTree as ET

ap = argparse.ArgumentParser()
ap.add_argument('pom'); ap.add_argument('agente'); ap.add_argument('classes')
ap.add_argument('--efetivo'); ap.add_argument('--destfile')
ap.add_argument('--skiptests-false', action='store_true')
ap.add_argument('--surefire-versao')
ap.add_argument('--antigo-abaixo', default='2.9')
a = ap.parse_args()

NS = 'http://maven.apache.org/POM/4.0.0'
ET.register_namespace('', NS)
info = {}


def vtuple(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or '')[:3]) or (0,)


tree = ET.parse(a.pom, parser=ET.XMLParser(target=ET.TreeBuilder(insert_comments=True)))
root = tree.getroot()
ns = root.tag[1:].split('}')[0] if root.tag.startswith('{') else ''
q = (lambda t: f'{{{ns}}}{t}') if ns else (lambda t: t)


# ---------- ordem dos elementos (sortpom: recommended_2008_06) ----------
# no sortpom deste projeto, <configuration> vem antes de <executions> (testado no accumulo)
ORDEM_PLUGIN = ['groupId', 'artifactId', 'version', 'extensions', 'configuration', 'executions', 'dependencies',
                'goals', 'inherited']
ORDEM_EXECUTION = ['id', 'name', 'goals', 'phase', 'inherited', 'configuration']
ORDEM_DEPENDENCY = ['groupId', 'artifactId', 'version', 'type', 'classifier', 'scope', 'systemPath',
                    'exclusions', 'optional']


def ordena_filhos(el, ordem):
    """Reordena os filhos de um elemento que o script copiou/criou, na ordem que o sortpom aceita."""
    def chave(c):
        if not isinstance(c.tag, str):
            return -1
        nome = c.tag.split('}')[-1]
        return ordem.index(nome) if nome in ordem else len(ordem)
    filhos = list(el)
    for c in filhos:
        el.remove(c)
    for c in sorted(filhos, key=chave):
        el.append(c)


def insere_antes_de(raiz, novo, irmaos):
    """Insere `novo` antes do primeiro irmão existente em `irmaos` (ordem do pom); senão, no fim."""
    for i, c in enumerate(list(raiz)):
        if isinstance(c.tag, str) and c.tag.split('}')[-1] in irmaos:
            raiz.insert(i, novo)
            return novo
    raiz.append(novo)
    return novo


def filho_raiz(tag, irmaos_depois):
    c = root.find(q(tag))
    if c is None:
        c = insere_antes_de(root, ET.Element(q(tag)), irmaos_depois)
    return c


def filho(el, tag):
    c = el.find(q(tag))
    if c is None:
        c = ET.SubElement(el, q(tag))
    return c


def ga(el, g, art, qq=q):
    return (el.findtext(qq('groupId')) or 'org.apache.maven.plugins').strip() == g and \
           (el.findtext(qq('artifactId')) or '').strip() == art


# ---------- pom efetivo ----------
ef_plugin = None; ef_props = None; ef_junit = None
if a.efetivo:
    try:
        er = ET.parse(a.efetivo).getroot()
        # o efetivo de um -pl com vários módulos vem em <projects> (um <project> por módulo, com namespace):
        # tira os namespaces e escolhe o <project> pelo nome local
        for x in er.iter():
            if isinstance(x.tag, str):
                x.tag = x.tag.split('}')[-1]
        ens = ''
        eq = lambda t: t
        projetos = [c for c in er if isinstance(c.tag, str) and c.tag == 'project'] if er.tag == 'projects' else [er]
        art = (root.findtext(q('artifactId')) or '').strip()
        proj = next((p for p in projetos if (p.findtext(eq('artifactId')) or '').strip() == art),
                    projetos[0] if len(projetos) == 1 else None)
        if proj is not None:
            for p in proj.findall(f"{eq('build')}/{eq('plugins')}/{eq('plugin')}"):
                if ga(p, 'org.apache.maven.plugins', 'maven-surefire-plugin', eq):
                    ef_plugin = p
            pr = proj.find(eq('properties'))
            ef_props = {(x.tag.split('}')[-1]): (x.text or '') for x in pr} if pr is not None else {}
            for dp in proj.findall(f"{eq('dependencies')}/{eq('dependency')}"):
                if ga(dp, 'junit', 'junit', eq):
                    ef_junit = (dp.findtext(eq('version')) or '').strip()
            if ef_plugin is not None and ens != ns:   # normaliza o namespace do trecho copiado
                for x in ef_plugin.iter():
                    if isinstance(x.tag, str):
                        x.tag = q(x.tag.split('}')[-1])
        else:
            info['efetivo_erro'] = f'projeto {art} não encontrado no pom efetivo'
    except Exception as e:
        info['efetivo_erro'] = str(e)[:200]
info['pom_efetivo'] = ef_plugin is not None


def limpa_argline(s):
    # tira referências não resolvidas (ex.: ${argLine} de um jacoco do próprio projeto, que pulamos)
    return ' '.join(re.sub(r'[@$]\{[^}]*\}', '', s or '').split())


dest = a.destfile or a.classes.rsplit('/classes', 1)[0] + '/jacoco.exec'
agente = f'-javaagent:{a.agente}=destfile={dest} -Djaguar2.classesDirs={a.classes} -Djaguar2.noDump=true'
LISTENER = 'br.usp.each.saeg.jaguar2.junit.JaguarJUnitRunListener'

# ---------- dependências ----------
# O plugin sortpom do projeto (verify no validate, comum nos projetos do Bugs.jar) exige as dependências ordenadas
# por escopo, groupId, artifactId (ex.: <sortDependencies>scope,groupId,artifactId</sortDependencies>). Um elemento
# acrescentado no fim quebra o build ("should be placed before ..."). Por isso cada dependência entra na posição
# que mantém essa ordem.
ESCOPO_ORDEM = {'': 0, 'compile': 0, 'provided': 1, 'runtime': 2, 'test': 3, 'system': 4, 'import': 5}


def chave_dep(e):
    g = (e.findtext(q('groupId')) or '').strip()
    a_ = (e.findtext(q('artifactId')) or '').strip()
    s = (e.findtext(q('scope')) or '').strip()
    return (ESCOPO_ORDEM.get(s, 6), g, a_)


def insere_dep_ordenado(pai, el):
    nova = chave_dep(el)
    for i, c in enumerate(list(pai)):
        if c.tag == q('dependency') and chave_dep(c) > nova:
            pai.insert(i, el)
            return
    pai.append(el)


deps = filho_raiz('dependencies', ['build', 'profiles', 'reporting'])
for art in ('jaguar2-core', 'jaguar2-junit4', 'jaguar2-jacoco-provider', 'jaguar2-csv-exporter', 'jaguar2-xml-exporter'):
    d = ET.Element(q('dependency'))
    for t, v in (('groupId', 'br.usp.each.saeg'), ('artifactId', art), ('version', '0.0.2'), ('scope', 'test')):
        ET.SubElement(d, q(t)).text = v
    insere_dep_ordenado(deps, d)
# ASM: o JaCoCo 0.8.7 (agente e jaguar2-core) precisa do ASM 9.1. Projetos antigos trazem ASM 3..6 no classpath de
# teste; aí o analisador do Jaguar 2 quebra com IncompatibleClassChangeError (ClassProbesVisitor has interface
# org.objectweb.asm.ClassVisitor as super class) e nenhum jaguar2.csv é gravado. Fixa o ASM 9.1 em escopo de teste:
# se o projeto já declara um asm direto, troca a versão; senão, acrescenta os três artefatos que o JaCoCo usa (asm, asm-commons, asm-tree).
ASM_VERSAO = '9.1'
# asm:asm (groupId antigo, até a 3.x) traz as mesmas classes org.objectweb.asm e costuma vir antes no classpath:
# se estiver declarado direto no módulo, vira org.ow2.asm:asm 9.1 (mesmo escopo)
for dp in list(deps.findall(q('dependency'))):
    if ga(dp, 'asm', 'asm'):
        deps.remove(dp)                       # reinsere na posição que o sortpom aceita (grupo mudou)
        filho(dp, 'groupId').text = 'org.ow2.asm'
        filho(dp, 'version').text = ASM_VERSAO
        ordena_filhos(dp, ORDEM_DEPENDENCY)
        insere_dep_ordenado(deps, dp)
        info.setdefault('asm_renomeado', []).append('asm:asm -> org.ow2.asm:asm')
for art_asm in ('asm', 'asm-commons', 'asm-tree'):
    existente = next((dp for dp in deps.findall(q('dependency'))
                      if ga(dp, 'org.ow2.asm', art_asm)), None)
    if existente is not None:
        alteracoes_asm = info.setdefault('asm_trocado', {})
        alteracoes_asm[art_asm] = (existente.findtext(q('version')) or '').strip() or None
        filho(existente, 'version').text = ASM_VERSAO
        filho(existente, 'scope').text = 'test'
        ordena_filhos(existente, ORDEM_DEPENDENCY)
    else:
        d = ET.Element(q('dependency'))
        for t, v in (('groupId', 'org.ow2.asm'), ('artifactId', art_asm), ('version', ASM_VERSAO), ('scope', 'test')):
            ET.SubElement(d, q(t)).text = v
        insere_dep_ordenado(deps, d)
        info.setdefault('asm_adicionado', []).append(art_asm)
# asm:asm 3.x também entra por dependência transitiva, e o Maven põe essa cópia antes do ASM 9.1 no classpath.
# Exclui asm:asm de todas as dependências diretas do módulo: sobra só o ASM 9.1 (org.ow2.asm).
excl_n = 0
for dp in deps.findall(q('dependency')):
    if ga(dp, 'org.ow2.asm', 'asm') or ga(dp, 'org.ow2.asm', 'asm-commons') or ga(dp, 'org.ow2.asm', 'asm-tree'):
        continue
    ex = dp.find(q('exclusions'))
    if ex is None:
        ex = ET.SubElement(dp, q('exclusions'))
    if not any(ga(e, 'asm', 'asm') for e in ex.findall(q('exclusion'))):
        e = ET.SubElement(ex, q('exclusion'))
        ET.SubElement(e, q('groupId')).text = 'asm'
        ET.SubElement(e, q('artifactId')).text = 'asm'
        excl_n += 1
    ordena_filhos(dp, ORDEM_DEPENDENCY)
info['asm_excluido_de_dependencias_diretas'] = excl_n
info['junit_efetivo'] = ef_junit
if ef_junit and vtuple(ef_junit) < (4,):
    jd = next((dp for dp in deps.findall(q('dependency')) if ga(dp, 'junit', 'junit')), None)
    if jd is None:
        jd = ET.Element(q('dependency'))
        ET.SubElement(jd, q('groupId')).text = 'junit'; ET.SubElement(jd, q('artifactId')).text = 'junit'
        ET.SubElement(jd, q('scope')).text = 'test'
        insere_dep_ordenado(deps, jd)
    filho(jd, 'version').text = '4.12'
    ordena_filhos(jd, ORDEM_DEPENDENCY)
    info['junit_trocado'] = '4.12'

# ---------- Surefire ----------
plugins = filho(filho_raiz('build', ['profiles', 'reporting']), 'plugins')
for p in plugins.findall(q('plugin')):
    if ga(p, 'org.apache.maven.plugins', 'maven-surefire-plugin'):
        plugins.remove(p)                                      # substituído pela configuração efetiva ajustada
if ef_plugin is not None:
    sp = copy.deepcopy(ef_plugin)
else:                                                          # sem pom efetivo: só o que dá para saber daqui
    sp = ET.Element(q('plugin'))
    ET.SubElement(sp, q('groupId')).text = 'org.apache.maven.plugins'
    ET.SubElement(sp, q('artifactId')).text = 'maven-surefire-plugin'
plugins.append(sp)
for x in sp.findall(q('inherited')):
    sp.remove(x)
versao = (sp.findtext(q('version')) or '').strip()
info['surefire_versao_efetiva'] = versao or None
forcar = a.surefire_versao or ('2.22.2' if versao and vtuple(versao) < vtuple(a.antigo_abaixo) else None)
if forcar:
    v = sp.find(q('version'))
    if v is None:
        v = ET.Element(q('version')); sp.insert(2, v)
    v.text = forcar; versao = forcar
    info['surefire_versao_forcada'] = forcar
moderno = not versao or vtuple(versao) >= (2, 14)
arg_padrao = (ef_props or {}).get('argLine')   # sem argLine na configuração, o Surefire usa ${argLine}
alteracoes = {}


def ajusta(cfg, onde):
    cfg.set('combine.self', 'override')
    al = cfg.find(q('argLine'))
    orig = al.text if al is not None else arg_padrao
    alteracoes[f'{onde}.argLine_original'] = orig
    filho(cfg, 'argLine').text = (agente + ' ' + limpa_argline(orig)).strip()
    props = filho(cfg, 'properties')
    lp = None
    for pr in props.findall(q('property')):
        if (pr.findtext(q('name')) or '').strip() == 'listener':
            lp = pr
    if lp is None:
        lp = ET.SubElement(props, q('property')); ET.SubElement(lp, q('name')).text = 'listener'
        ET.SubElement(lp, q('value')).text = LISTENER
    else:
        alteracoes[f'{onde}.listener_original'] = lp.findtext(q('value'))
        filho(lp, 'value').text = ((lp.findtext(q('value')) or '').strip() + ',' + LISTENER).strip(',')
    for k in ('forkMode', 'forkCount', 'reuseForks', 'parallel', 'threadCount', 'perCoreThreadCount',
              'useUnlimitedThreads', 'threadCountSuites', 'threadCountClasses', 'threadCountMethods',
              'parallelOptimized', 'testFailureIgnore'):
        e = cfg.find(q(k))
        if e is not None:
            alteracoes[f'{onde}.{k}'] = e.text
            cfg.remove(e)
    if moderno:
        filho(cfg, 'forkCount').text = '1'; filho(cfg, 'reuseForks').text = 'true'
    else:
        filho(cfg, 'forkMode').text = 'once'
    filho(cfg, 'testFailureIgnore').text = 'true'
    if a.skiptests_false:
        filho(cfg, 'skipTests').text = 'false'; filho(cfg, 'skip').text = 'false'


ajusta(filho(sp, 'configuration'), 'plugin')
ordena_filhos(sp, ORDEM_PLUGIN)
for ex in sp.findall(f"{q('executions')}/{q('execution')}"):
    for x in ex.findall(q('inherited')):
        ex.remove(x)
    c = ex.find(q('configuration'))
    if c is not None:
        ajusta(c, 'execution:' + (ex.findtext(q('id')) or '').strip())
    ordena_filhos(ex, ORDEM_EXECUTION)
info['alterado_no_surefire'] = {k: v for k, v in alteracoes.items() if v is not None}

ET.indent(tree, space='  ')
tree.write(a.pom, encoding='UTF-8', xml_declaration=True)
info['argline_jaguar'] = agente
print(json.dumps(info, ensure_ascii=False))
