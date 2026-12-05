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
ap.add_argument('--jaguar2-versao', default='0.0.2')   # fork c3nt4ur1: 0.0.3-c3nt4ur1
ap.add_argument('--argline-extra')  # args extras da JVM de teste (ex.: -Xmx6g quando o agente de cobertura estoura o heap)
ap.add_argument('--asm-bootcp')    # jars do ASM 9 (separados por :) que vão no -Xbootclasspath/a da JVM de teste (vencem o ASM 3.x do classpath)
ap.add_argument('--agent-opts')   # opções extras do agente JaCoCo (ex.: inclnolocationclasses=true para PowerMock)
ap.add_argument('--exclui', default=__import__('os').environ.get('JAGUAR_EXCLUI',''))   # padrões (vírgula) de testes excluídos do Surefire, ex.: **/SocketReconnectTest.java

ap.add_argument('--exec-so')   # ids (separados por vírgula) das execuções do Surefire que rodam; as demais ficam com skip=true (o csv da última execução sobrescreveria o das outras)

ap.add_argument('--listener-cp', default=__import__('os').environ.get('JAGUAR_LISTENER_CP',''))   # jar extra no classpath de teste (listener alternativo; env JAGUAR_LISTENER = classe)
ap.add_argument('--helper', action='store_true')       # fork: + jaguar2-bugsjar-helper e o MatrizListener (nomes e colunas da matriz)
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
ef_plugin = None; ef_props = None; ef_junit = None; ef_junit_scope = None
if a.efetivo:
    try:
        er = ET.parse(a.efetivo).getroot()
        ens = er.tag[1:].split('}')[0] if er.tag.startswith('{') else ''
        eq = (lambda t: f'{{{ens}}}{t}') if ens else (lambda t: t)
        projetos = [er] if er.tag.endswith('project') else list(er.findall(eq('project')))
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
                    ef_junit_scope = (dp.findtext(eq('scope')) or '').strip()   # '' = compile (padrão do Maven)
            if ef_plugin is not None and ens != ns:   # normaliza o namespace do trecho copiado
                for x in ef_plugin.iter():
                    if isinstance(x.tag, str):
                        x.tag = q(x.tag.split('}')[-1])
        else:
            info['efetivo_erro'] = f'projeto {art} não encontrado no pom efetivo'
    except Exception as e:
        info['efetivo_erro'] = str(e)[:200]
info['pom_efetivo'] = ef_plugin is not None

# corr5_a (ACCUMULO-366/412): <environmentVariables> do Surefire declaradas em <pluginManagement> do pai (ACCUMULO_HOME=../..).
# O combine.self="override" de ajusta() as perdia: o AccumuloClassLoader passava a monitorar /lib/ext, o monitor morria com NPE e o
# teste esperava para sempre (Jaguar 2 travava até o timeout). Leitura independente de namespace, porque o efetivo de vários módulos
# (<projects>) tem raiz sem namespace e o bloco acima não encontra o projeto. As variáveis são recolocadas em ajusta().
ef_env = {}
if a.efetivo:
    try:
        _loc = lambda t: t.rsplit('}', 1)[-1] if isinstance(t, str) else ''
        _art = (root.findtext(q('artifactId')) or '').strip()
        for _p in ET.parse(a.efetivo).getroot().iter():
            if _loc(_p.tag) != 'project':
                continue
            if next((((c.text or '').strip()) for c in _p if _loc(c.tag) == 'artifactId'), None) != _art:
                continue
            for _pl in _p.iter():
                if _loc(_pl.tag) != 'plugin' or next((c.text for c in _pl if _loc(c.tag) == 'artifactId'), '').strip() != 'maven-surefire-plugin':
                    continue
                for _ev in _pl.iter():
                    if _loc(_ev.tag) == 'environmentVariables':
                        for _v in _ev:
                            if isinstance(_v.tag, str) and _v.text is not None:
                                ef_env[_loc(_v.tag)] = _v.text
            break
    except Exception as e:
        info['efetivo_env_erro'] = str(e)[:200]


def limpa_argline(s):
    # tira referências não resolvidas (ex.: ${argLine} de um jacoco do próprio projeto, que pulamos)
    s = re.sub(r'[@$]\{[^}]*\}', '', s or '')
    # corr5_d: o último -Xmx vence na JVM; se --argline-extra define -Xmx, tira o do argLine do projeto (ex.: -Xmx512m do oak-jcr)
    if a.argline_extra and re.search(r'-Xmx\S+', a.argline_extra):
        s = re.sub(r'-Xmx\S+', '', s)
    return ' '.join(s.split())


dest = a.destfile or a.classes.rsplit('/classes', 1)[0] + '/jacoco.exec'
agente = f'-javaagent:{a.agente}=' + (a.agent_opts + ',' if a.agent_opts else '') + f'destfile={dest} -Djaguar2.classesDirs={a.classes} -Djaguar2.noDump=true'
if a.asm_bootcp:
    agente += f' -Xbootclasspath/a:{a.asm_bootcp}'
if a.argline_extra:
    agente += ' ' + a.argline_extra
LISTENER = 'br.usp.each.saeg.jaguar2.junit.JaguarJUnitRunListener'
# corr6_a: listener que estende o original e conta falha de @BeforeClass como teste que falhou (ajustes_bug.sh, ACCUMULO-1544)
CLASSFAIL_JAR = '' if a.helper else __import__('os').environ.get('JAGUAR2_CLASSFAIL_JAR', '')
if CLASSFAIL_JAR:
    LISTENER = 'br.usp.each.saeg.jaguar2.bugsjar.ClassFailJaguarListener'

LISTENER = __import__('os').environ.get('JAGUAR_LISTENER') or 'br.usp.each.saeg.jaguar2.junit.JaguarJUnitRunListener'
if a.helper:
    LISTENER += ',br.usp.each.saeg.jaguar2.bugsjar.MatrizListener'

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
ARTS = ['jaguar2-core', 'jaguar2-junit4', 'jaguar2-jacoco-provider', 'jaguar2-csv-exporter', 'jaguar2-xml-exporter']
if a.helper:
    ARTS.append('jaguar2-bugsjar-helper')
for art in ARTS:
    d = ET.Element(q('dependency'))
    for t, v in (('groupId', 'br.usp.each.saeg'), ('artifactId', art), ('version', a.jaguar2_versao), ('scope', 'test')):
        ET.SubElement(d, q(t)).text = v
    insere_dep_ordenado(deps, d)
info['junit_efetivo'] = ef_junit
if ef_junit and vtuple(ef_junit) < (4,):
    jd = next((dp for dp in deps.findall(q('dependency')) if ga(dp, 'junit', 'junit')), None)
    if jd is None:
        jd = ET.Element(q('dependency'))
        ET.SubElement(jd, q('groupId')).text = 'junit'; ET.SubElement(jd, q('artifactId')).text = 'junit'
        # o junit vem herdado do pom pai. Redeclarar com scope test REBAIXA o escopo herdado: se o código principal usa
        # junit.framework (wicket-util, wicket-core), o main deixa de compilar ("package junit.framework does not exist").
        # Por isso mantém o escopo efetivo (vazio = compile).
        if ef_junit_scope is None or ef_junit_scope:
            ET.SubElement(jd, q('scope')).text = ef_junit_scope or 'test'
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
    if ef_env and cfg.find(q('environmentVariables')) is None:
        ev = ET.SubElement(cfg, q('environmentVariables'))
        for k, v in ef_env.items():
            ET.SubElement(ev, q(k)).text = v
        alteracoes[f'{onde}.environmentVariables_do_pluginManagement'] = dict(ef_env)
    al = cfg.find(q('argLine'))
    orig = al.text if al is not None else arg_padrao
    alteracoes[f'{onde}.argLine_original'] = orig
    filho(cfg, 'argLine').text = (agente + ' ' + limpa_argline(orig)).strip()
    if CLASSFAIL_JAR:
        ac = filho(cfg, 'additionalClasspathElements')
        for x in list(ac):
            ac.remove(x)
        ET.SubElement(ac, q('additionalClasspathElement')).text = CLASSFAIL_JAR
        alteracoes[f'{onde}.additionalClasspathElements'] = CLASSFAIL_JAR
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
    if a.listener_cp:
        ac = filho(cfg, 'additionalClasspathElements')
        for x in list(ac):
            ac.remove(x)
        ET.SubElement(ac, q('additionalClasspathElement')).text = a.listener_cp
        alteracoes[f'{onde}.additionalClasspathElement'] = a.listener_cp
    if a.exclui:
        exs = filho(cfg, 'excludes')
        for pad in a.exclui.split(','):
            if pad.strip():
                ET.SubElement(exs, q('exclude')).text = pad.strip()
        alteracoes[f'{onde}.excludes_adicionados'] = a.exclui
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
    if a.exec_so is not None and (ex.findtext(q('id')) or '').strip() not in a.exec_so.split(','):
        if c is None:
            c = ET.SubElement(ex, q('configuration'))
        filho(c, 'skip').text = 'true'; filho(c, 'skipTests').text = 'true'
    ordena_filhos(ex, ORDEM_EXECUTION)
info['alterado_no_surefire'] = {k: v for k, v in alteracoes.items() if v is not None}

ET.indent(tree, space='  ')
tree.write(a.pom, encoding='UTF-8', xml_declaration=True)
info['argline_jaguar'] = agente
info['jaguar2_versao'] = a.jaguar2_versao; info['helper'] = a.helper
print(json.dumps(info, ensure_ascii=False))
