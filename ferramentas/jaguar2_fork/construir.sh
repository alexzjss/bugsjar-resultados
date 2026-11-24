#!/usr/bin/env bash
# Compila o fork do Jaguar 2 (https://github.com/c3nt4ur1/jaguar2) com JDK 8 e bytecode Java 6 e grava o resultado
# num repositório Maven local em ferramentas/jaguar2_fork/m2 (já versionado; só rode isto para reconstruir).
# Por que: o pom do fork mira Java 11 (source/bytecode=11), mas os projetos do Bugs.jar só rodam em JDK 8 (o listener
# roda dentro da JVM dos testes). O código do fork compila sem alteração em Java 6; trocamos só -Dsource/-Dbytecode.
# A versão vira 0.0.3-c3nt4ur1 (não SNAPSHOT: o Maven não procura atualização em repositório remoto).
# Uso: bash ferramentas/jaguar2_fork/construir.sh [commit=6e1d2f75db93ded9a1456d9c2c5044604a8c8cf6]
set -eu
AQUI="$(cd "$(dirname "$0")" && pwd)"
COMMIT="${1:-6e1d2f75db93ded9a1456d9c2c5044604a8c8cf6}"
VERSAO=0.0.3-c3nt4ur1
export JAVA_HOME=/usr/lib/jvm/java-8-openjdk-amd64; export PATH="$JAVA_HOME/bin:$PATH"
T="$(mktemp -d)"
git clone -q https://github.com/c3nt4ur1/jaguar2 "$T/src"
git -C "$T/src" checkout -q "$COMMIT"
cd "$T/src"
MVN=(mvn -B -q -Dmaven.repo.local="$T/m2" -Dlicense.skip=true -Denforcer.skip=true -Dpmd.skip=true -Dcheckstyle.skip=true
     -Dmaven.javadoc.skip=true -Dmaven.source.skip=true)
VER_ORIG=$(sed -n 's#.*<version>\(0\.0\.3-SNAPSHOT\)</version>.*#\1#p' jaguar2-build/pom.xml | head -1)
[ -n "$VER_ORIG" ] || { echo "versão 0.0.3-SNAPSHOT não encontrada no commit $COMMIT"; exit 1; }
find . -name pom.xml -exec sed -i "s#$VER_ORIG#$VERSAO#g" {} +
"${MVN[@]}" -DskipTests -Dmaven.test.skip=true -Dsource=1.6 -Dbytecode=1.6 \
  -pl jaguar2-core,jaguar2-api,jaguar2-commons,jaguar2-junit4,jaguar2-providers/jaguar2-jacoco-provider,jaguar2-exporters/jaguar2-csv-exporter,jaguar2-exporters/jaguar2-xml-exporter -am install
rm -rf "$AQUI/m2"; mkdir -p "$AQUI/m2/br/usp/each"
cp -r "$T/m2/br/usp/each/saeg" "$AQUI/m2/br/usp/each/saeg"
find "$AQUI/m2" \( -name '_remote.repositories' -o -name 'maven-metadata-local.xml' -o -name '*.lastUpdated' \) -delete
# helper (não faz parte do Jaguar 2): MatrizListener grava os nomes dos testes e as colunas da matriz do fork
H=br.usp.each:jaguar2-bugsjar-helper:$VERSAO
CP=$(find "$T/m2" \( -path '*org/jacoco/org.jacoco.core/0.8.7/*.jar' -o -path '*org/ow2/asm/*/9.*/*.jar' -o -path '*junit/junit/4.*/*.jar' \) | paste -sd:)
mkdir -p "$T/h" && javac -encoding UTF-8 -source 1.6 -target 1.6 -nowarn -cp "$CP" -d "$T/h" $(find "$AQUI/helper/src" -name '*.java')
HD="$AQUI/m2/br/usp/each/saeg/jaguar2-bugsjar-helper/$VERSAO"; mkdir -p "$HD"
( cd "$T/h" && jar cf "$HD/jaguar2-bugsjar-helper-$VERSAO.jar" . )
cat > "$HD/jaguar2-bugsjar-helper-$VERSAO.pom" <<P
<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion>
<groupId>br.usp.each.saeg</groupId><artifactId>jaguar2-bugsjar-helper</artifactId><version>$VERSAO</version></project>
P
echo "$COMMIT" > "$AQUI/COMMIT.txt"
find "$AQUI/m2" -name '*.jar' | sort
rm -rf "$T"
