#!/usr/bin/env bash
# Prepara o container para a rodada Jaguar (idempotente; roda como root). Uso: bash ferramentas/nuvem/preparar_jaguar.sh
# - usuário comum `builder` (Maven e Jaguar 1 rodam com ele: como root, testes que esperam falha de permissão travam);
# - JDK 8 completo (o build e os testes rodam nele; log4j2 precisa do jconsole.jar);
# - javac do JDK 7 (fallback de compilação do código antigo, como no Maven puro) e Maven 3.8.8 (fallback de plexus-utils).
# Não mexe no JAVA_TOOL_OPTIONS do ambiente (tem o proxy e o truststore).
set -u
[ "$(id -u)" = 0 ] || { echo "rode como root"; exit 1; }
faltam=""; for c in git python3 curl gzip tar runuser; do command -v $c >/dev/null || faltam="$faltam $c"; done
command -v mvn >/dev/null || faltam="$faltam maven"
if [ -n "$faltam" ]; then
  apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq git python3 curl gzip tar util-linux maven >/dev/null
fi
id builder >/dev/null 2>&1 || useradd -m -s /bin/bash builder
if [ ! -x /usr/lib/jvm/java-8-openjdk-amd64/bin/javac ] || [ ! -f /usr/lib/jvm/java-8-openjdk-amd64/lib/jconsole.jar ]; then
  apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq openjdk-8-jdk-headless openjdk-8-jdk >/dev/null
fi
J7D=/opt/jdk7/usr/lib/jvm/java-7-openjdk-amd64
J7=$J7D/bin/javac
if [ ! -x "$J7" ]; then
  mkdir -p /opt/jdk7 && ( cd /tmp && for p in openjdk-7-jdk openjdk-7-jre-headless openjdk-7-jre; do
    curl -fsSO "http://archive.ubuntu.com/ubuntu/pool/main/o/openjdk-7/${p}_7u211-2.6.17-0ubuntu0.1_amd64.deb" &&
    dpkg-deb -x "${p}_7u211-2.6.17-0ubuntu0.1_amd64.deb" /opt/jdk7; done )
fi
# o jvm.cfg do JDK 7 extraído do .deb vira um arquivo de texto com o caminho "/etc/java-7-openjdk/jvm-amd64.cfg" (era link): sem
# conteúdo válido o javac 7 diz "no known VMs" e o fallback de compilação (tentativa 3) quebra com "Could not retrieve version from .../javac"
if [ -f "$J7D/jre/lib/amd64/jvm.cfg-default" ] && ! grep -q KNOWN "$J7D/jre/lib/amd64/jvm.cfg" 2>/dev/null; then
  cp "$J7D/jre/lib/amd64/jvm.cfg-default" "$J7D/jre/lib/amd64/jvm.cfg"
fi
if [ ! -x /opt/mvn38/apache-maven-3.8.8/bin/mvn ]; then
  mkdir -p /opt/mvn38 && curl -fsSL https://archive.apache.org/dist/maven/maven-3/3.8.8/binaries/apache-maven-3.8.8-bin.tar.gz | tar -xz -C /opt/mvn38
fi
echo "builder: $(id builder)"
echo "jdk8: $(/usr/lib/jvm/java-8-openjdk-amd64/bin/javac -version 2>&1 | tail -1)  jconsole: $(ls /usr/lib/jvm/java-8-openjdk-amd64/lib/jconsole.jar 2>/dev/null || echo FALTA)"
echo "javac7: $([ -x "$J7" ] && echo ok || echo FALTA)  mvn3.8: $([ -x /opt/mvn38/apache-maven-3.8.8/bin/mvn ] && echo ok || echo FALTA)  mvn: $(mvn -v 2>/dev/null | head -1)"
echo "cpus: $(nproc)  ram: $(free -g | awk '/Mem:/{print $2}') GB"
