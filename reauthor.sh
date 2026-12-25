#!/usr/bin/env bash
set -euo pipefail

N=8

export NEW_NAME="$(git config user.name)"
export NEW_EMAIL="$(git config user.email)"

git branch "backup-before-reauthor-$(date +%Y%m%d-%H%M%S)"

FILTER_BRANCH_SQUELCH_WARNING=1 git filter-branch -f --env-filter '
export GIT_AUTHOR_NAME="$NEW_NAME"
export GIT_AUTHOR_EMAIL="$NEW_EMAIL"
export GIT_COMMITTER_NAME="$NEW_NAME"
export GIT_COMMITTER_EMAIL="$NEW_EMAIL"
' -- HEAD

echo "Готово. Проверяем автора и даты:"
git log --format="%h  %an <%ae>  %ai  %s" -"$N"
