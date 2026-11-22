#!/usr/bin/env python3
# Ajuste do pipeline Jaguar (não é o injetor): o injetor troca o junit do módulo por 4.12 com escopo `test`.
# Quando o pom efetivo declara o junit como `provided` (herdado do pai, ex.: WICKET 1.4/2.0, cujo src/main usa
# junit.framework), o `test` faz o código principal deixar de compilar. Aqui o junit injetado recebe o mesmo
# escopo `provided` (vale também para os testes, então o listener do Jaguar 2 continua no classpath).
# Uso: ajuste_junit_provided.py <pom_injetado> <pom_efetivo>
import re, sys
injetado, efetivo = sys.argv[1], sys.argv[2]
try:
    ef = open(efetivo, encoding="utf-8", errors="replace").read()
except OSError:
    sys.exit(0)  # sem pom efetivo: nada a ajustar
m = re.search(r"<dependency>\s*<groupId>junit</groupId>\s*<artifactId>junit</artifactId>(?:(?!</dependency>).)*?<scope>provided</scope>", ef, re.S)
if not m:
    sys.exit(0)
txt = open(injetado, encoding="utf-8").read()
novo, n = re.subn(r"(<dependency>\s*<groupId>junit</groupId>\s*<artifactId>junit</artifactId>\s*<version>[^<]*</version>\s*<scope>)test(</scope>)",
                   r"\1provided\2", txt)
if n:
    open(injetado, "w", encoding="utf-8").write(novo)
    print("junit injetado: escopo test -> provided (%d)" % n)
