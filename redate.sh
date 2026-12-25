#!/usr/bin/env bash
set -euo pipefail

N=8

mapfile -t SHAS < <(git rev-list --reverse HEAD | tail -n "$N")

TS=$(date -d "$(date +%F) 18:00:00" +%s)
TZ_OFFSET=$(date +%z)

git branch "backup-before-redate-$(date +%Y%m%d-%H%M%S)"

MAPFILE=$(mktemp)
trap 'rm -f "$MAPFILE"' EXIT

for sha in "${SHAS[@]}"; do
    echo "$sha $TS" >> "$MAPFILE"
    STEP=$((300 + RANDOM % 301))
    TS=$((TS + STEP))
done

export MAPFILE TZ_OFFSET

FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch -f --env-filter '
NEW_TS=$(awk -v c="$GIT_COMMIT" "\$1 == c {print \$2}" "$MAPFILE")

if [ -n "$NEW_TS" ]; then
    export GIT_AUTHOR_DATE="$NEW_TS $TZ_OFFSET"
    export GIT_COMMITTER_DATE="$NEW_TS $TZ_OFFSET"
fi
' -- HEAD

echo "Готово. Новые даты коммитов:"
git log --reverse --format="%h  %ai  %s"
