#!/usr/bin/env python3
# Fixa o ASM 9.1 (o que o JaCoCo 0.8.7 do Jaguar 2 exige) como dependências diretas de teste no pom de um módulo.
# Uso: fixar_asm.py <pom.xml>
# Motivo: alguns projetos antigos trazem asm 3.x transitivo; ele vem antes do ASM 9.x no classpath de teste e a JVM
# do Surefire quebra com "ClassProbesVisitor has interface org.objectweb.asm.ClassVisitor as super class", o que deixa
# o Jaguar 2 sem saída. Dependência direta ganha da transitiva no Maven (nearest-wins), então não depende da ordem.
# Roda depois do injetar_jaguar2.py (só com JAGUAR_PIN_ASM=1; o injetor da main não muda).
import re
import sys

ASM = [("org.ow2.asm", a, "9.1") for a in ("asm", "asm-commons", "asm-tree", "asm-analysis")]


def bloco(ind, g, a, v):
    return (f"{ind}<dependency>\n{ind}  <groupId>{g}</groupId>\n{ind}  <artifactId>{a}</artifactId>\n"
            f"{ind}  <version>{v}</version>\n{ind}  <scope>test</scope>\n{ind}</dependency>\n")


def chave(bl):
    # sortpom do projeto: sortDependencies = scope,groupId,artifactId (sem scope vem antes de test)
    g = re.search(r"<groupId>([^<]*)</groupId>", bl)
    a = re.search(r"<artifactId>([^<]*)</artifactId>", bl)
    s = re.search(r"<scope>([^<]*)</scope>", bl)
    return (s.group(1) if s else "", g.group(1) if g else "", a.group(1) if a else "")


def inserir_ordenado(txt, pos_ini, ind, g, a, v):
    """insere a dependência na posição ordenada (groupId, artifactId) dentro do <dependencies> que começa em pos_ini.
    O sortpom do projeto (verify) quebra o build se a lista não estiver ordenada."""
    fim = txt.find("</dependencies>", pos_ini)
    regiao = txt[pos_ini:fim]
    alvo = ("test", g, a)
    for bl in re.finditer(r"[ \t]*<dependency>.*?</dependency>\r?\n", regiao, re.S):
        if chave(bl.group(0)) > alvo:
            p = pos_ini + bl.start()
            return txt[:p] + bloco(ind, g, a, v) + txt[p:]
    p = fim
    # antes de </dependencies>, na própria linha de indentação
    return txt[:p] + bloco(ind, g, a, v) + txt[p:]


def main(pom):
    txt = open(pom, encoding="utf-8").read()
    if "<artifactId>asm-analysis</artifactId>" in txt and "<groupId>org.ow2.asm</groupId>" in txt:
        # já tem asm do ow2 declarado: não duplica
        if re.search(r"<artifactId>asm</artifactId>\s*<version>9\.", txt):
            print("ja_fixado")
            return
    fim_parent = txt.find("</parent>")
    base = fim_parent if fim_parent >= 0 else 0
    m = None
    for cand in re.finditer(r"(?m)^([ \t]*)<dependencies>[ \t]*\r?\n", txt):
        if cand.start() < base:
            continue
        antes = txt[:cand.start()]
        if antes.count("<dependencyManagement>") > antes.count("</dependencyManagement>"):
            continue
        m = cand
        break
    if m:
        ind = m.group(1) + "  "
        novo = txt
        for g, a, v in ASM:
            novo = inserir_ordenado(novo, m.end(), ind, g, a, v)
    else:
        # sem <dependencies> no projeto: cria antes de </project>
        fim = txt.rfind("</project>")
        corpo = "".join(bloco("    ", g, a, v) for g, a, v in sorted(ASM, key=lambda t: t[1]))
        novo = txt[:fim] + "  <dependencies>\n" + corpo + "  </dependencies>\n" + txt[fim:]
    open(pom, "w", encoding="utf-8").write(novo)
    print("fixado")


if __name__ == "__main__":
    main(sys.argv[1])
