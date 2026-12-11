#!/bin/sh
# Met la version `$SF_SHA` du clone courant en ligne sur le port 8099 : remplace le service précédent, copie le code
# hors du clone (qui disparaît à la fin du cycle) et attend que le port réponde. La santé, elle, se lit à part.
set -eu

dest="${TMPDIR:-/tmp}/sf-bac-service"
mkdir -p "$dest"
if [ -f "$dest/pid" ]; then
  kill "$(cat "$dest/pid")" 2>/dev/null || true
  rm -f "$dest/pid"
  sleep 0.3
fi
rm -rf "$dest/app"
mkdir "$dest/app"
cp serve.py sante.py "$dest/app/"

VERSION="$SF_SHA" python3 "$dest/app/serve.py" --detache "$dest/pid" "$dest/serve.log"
for _ in $(seq 1 50); do
  if curl -s -o /dev/null --max-time 1 http://localhost:8099/sante; then
    echo "version $SF_SHA en ligne"
    exit 0
  fi
  sleep 0.1
done
echo "le service ne répond pas, voir $dest/serve.log" >&2
exit 1
