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


def bloco(ind):
    out = []
    for g, a, v in ASM:
        out.append(f"{ind}<dependency>\n{ind}  <groupId>{g}</groupId>\n{ind}  <artifactId>{a}</artifactId>\n"
                   f"{ind}  <version>{v}</version>\n{ind}  <scope>test</scope>\n{ind}</dependency>\n")
    return "".join(out)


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
        pos = m.end()
        novo = txt[:pos] + bloco(ind) + txt[pos:]
    else:
        # sem <dependencies> no projeto: cria antes de </project>
        fim = txt.rfind("</project>")
        novo = txt[:fim] + "  <dependencies>\n" + bloco("    ") + "  </dependencies>\n" + txt[fim:]
    open(pom, "w", encoding="utf-8").write(novo)
    print("fixado")


if __name__ == "__main__":
    main(sys.argv[1])
