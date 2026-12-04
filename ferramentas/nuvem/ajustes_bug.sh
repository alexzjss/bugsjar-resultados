# Ajustes por projeto que não mudam o código do bug (só o que o build precisa para achar dependências). Uso: source ajustes_bug.sh
# (depois do clone, dentro de "$WT"); preenche AJ_FLAGS (flags extras do mvn) e registra em "$OUT/alteracoes.txt".
AJ_FLAGS=()
# jackrabbit-oak: o pom do oak-parent define <jackrabbit.version>X-SNAPSHOT</jackrabbit.version>; esse SNAPSHOT não existe mais em nenhum
# repositório ("Could not find artifact org.apache.jackrabbit:jackrabbit-api:jar:2.6-SNAPSHOT"; 48 bugs falhavam no Maven por isso).
# Usa a versão publicada correspondente (2.6-SNAPSHOT -> 2.6.0, 2.13.0-SNAPSHOT -> 2.13.0). Piloto: OAK-135 compila com 2.6.0.
_jr=$(grep -rhoE '<jackrabbit\.version>[0-9.]+-SNAPSHOT</jackrabbit\.version>' --include=pom.xml . 2>/dev/null | head -1 | sed -E 's#<[^>]*>##g; s#-SNAPSHOT##')
if [ -n "$_jr" ]; then
  case "$_jr" in [0-9]*.[0-9]*.[0-9]*) ;; *) _jr="$_jr.0";; esac
  AJ_FLAGS+=("-Djackrabbit.version=$_jr")
  echo "jackrabbit.version: SNAPSHOT inexistente -> $_jr publicada (-Djackrabbit.version=$_jr no mvn; código do bug intacto)" >> "$OUT/alteracoes.txt"
fi
unset _jr
