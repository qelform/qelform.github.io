#!/usr/bin/env bash
# Create qelform/qelform.github.io, push the site and turn Pages on.
# Run from anywhere:  bash products/nerqeth-site/_build/deploy.sh
# Needs a GitHub credential that may create repositories (the current Pickle
# GitHub App installation cannot — it returns 403 "Resource not accessible by
# integration"). Once the repo exists, this script finishes the deployment.
set -euo pipefail

cd "$(dirname "$0")/.."
REPO="qelform/qelform.github.io"
SITE="https://qelform.github.io/"

if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "https://github.com/${REPO}.git"
else
  git remote add origin "https://github.com/${REPO}.git"
fi

if ! gh repo view "$REPO" >/dev/null 2>&1; then
  echo "creating ${REPO}"
  gh repo create "$REPO" --public \
    --description "Nerqeth × qelform — digital toolkits for solo creators" \
    --homepage "https://litt.ly/nerqeth"
fi

echo "pushing main"
git push -u origin main

echo "enabling Pages (branch main, root)"
if ! gh api -X POST "repos/${REPO}/pages" \
      -f 'source[branch]=main' -f 'source[path]=/' >/dev/null 2>&1; then
  gh api -X PUT "repos/${REPO}/pages" \
    -f 'source[branch]=main' -f 'source[path]=/'
fi

echo "waiting for the first build"
for i in $(seq 1 30); do
  code=$(curl -s -o /dev/null -w '%{http_code}' "$SITE" || true)
  echo "  attempt ${i}: ${code}"
  if [ "$code" = "200" ]; then
    echo "live: ${SITE}"
    exit 0
  fi
  sleep 20
done

echo "site not live yet — check https://github.com/${REPO}/actions and the Pages settings" >&2
exit 1
