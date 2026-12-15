#!/usr/bin/env bash
# Crea etiquetas, milestones e Issues del proyecto a partir de .github/configuracion/*.json
# Requiere: gh (GitHub CLI) autenticado con permiso sobre el repositorio, y jq.
# Uso: REPO=organizacion/repositorio bash scripts/configurar_github.sh
# Es idempotente para etiquetas y milestones; los Issues se crean solo si no existe uno con el mismo título.
set -euo pipefail
REPO="${REPO:-$(gh repo view --json nameWithOwner -q .nameWithOwner)}"
CFG="$(dirname "$0")/../.github/configuracion"
echo "Configurando $REPO"

jq -c '.[]' "$CFG/labels.json" | while read -r l; do
  gh label create "$(jq -r .name <<<"$l")" --repo "$REPO" --color "$(jq -r .color <<<"$l")" \
    --description "$(jq -r .description <<<"$l")" --force
done

existentes="$(gh api "repos/$REPO/milestones?state=all&per_page=100" -q '.[].title')"
jq -c '.[]' "$CFG/milestones.json" | while read -r m; do
  t="$(jq -r .title <<<"$m")"
  if ! grep -Fxq "$t" <<<"$existentes"; then
    gh api "repos/$REPO/milestones" -f title="$t" -f description="$(jq -r .description <<<"$m")" \
      -f state="$(jq -r .state <<<"$m")" >/dev/null
    echo "milestone: $t"
  fi
done

titulos="$(gh issue list --repo "$REPO" --state all --limit 500 --json title -q '.[].title')"
jq -c '.[]' "$CFG/issues.json" | while read -r i; do
  t="$(jq -r .title <<<"$i")"
  if grep -Fxq "$t" <<<"$titulos"; then continue; fi
  args=(--repo "$REPO" --title "$t" --body "$(jq -r .body <<<"$i")")
  while read -r lab; do args+=(--label "$lab"); done < <(jq -r '.labels[]' <<<"$i")
  ms="$(jq -r '.milestone // empty' <<<"$i")"
  # gh issue create no acepta milestones cerrados; todos los Issues usan milestones abiertos
  [ -n "$ms" ] && args+=(--milestone "$ms")
  gh issue create "${args[@]}" >/dev/null
  echo "issue: $t"
  sleep 1
done
echo "Listo."
