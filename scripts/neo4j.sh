#!/bin/sh
# A local Neo4j for this research only. Listens on this computer alone, on its own ports,
# with its data on the microSD. It has nothing to do with islam.museum's databases.
#   scripts/neo4j.sh setup | start | stop | status
set -e
HOME_DIR=${THEORY_NEO4J:-/Volumes/exmicroSD/islam-museum-theory-neo4j}
[ -d "$HOME_DIR" ] || { echo "missing $HOME_DIR (is the card in?)"; exit 1; }
BASE=$(brew --prefix neo4j)/libexec
export JAVA_HOME="$(brew --prefix openjdk@21)/libexec/openjdk.jdk/Contents/Home"
export NEO4J_CONF="$HOME_DIR/conf"
ENV_FILE="$(dirname "$0")/../.env"

case "$1" in
setup)
  cp "$BASE"/conf/*.xml "$HOME_DIR/conf/"
  cat > "$HOME_DIR/conf/neo4j.conf" <<CONF
server.directories.data=$HOME_DIR/data
server.directories.logs=$HOME_DIR/logs
server.directories.import=$HOME_DIR/import
server.directories.run=$HOME_DIR/run
server.directories.plugins=$BASE/plugins
server.directories.lib=$BASE/lib
server.default_listen_address=127.0.0.1
server.bolt.listen_address=127.0.0.1:7688
server.http.listen_address=127.0.0.1:7475
server.https.enabled=false
server.memory.heap.initial_size=512m
server.memory.heap.max_size=1g
server.memory.pagecache.size=256m
dbms.usage_report.enabled=false
CONF
  if [ ! -f "$ENV_FILE" ]; then
    (umask 077; echo "NEO4J_PASSWORD=$(openssl rand -hex 16)" > "$ENV_FILE")
    . "$ENV_FILE"
    "$BASE/bin/neo4j-admin" dbms set-initial-password "$NEO4J_PASSWORD"
  fi ;;
start|stop|status) "$BASE/bin/neo4j" "$1" ;;
*) echo "usage: $0 setup|start|stop|status"; exit 2 ;;
esac
