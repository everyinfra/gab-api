#!/usr/bin/env bash
# Gab API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Gab API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh profile a
#   bash examples/curl.sh user_posts a
#   bash examples/curl.sh post "<post url>"    # https://gab.com/<用户名>/posts/<ID> / a post url
#   bash examples/curl.sh replies "<post url>" # https://gab.com/<用户名>/posts/<ID> / a post url
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <profile|user_posts|post|replies> <value>"}
value=${2:?"value: a username or a post url"}

case "$action" in
  profile | user_posts) params="{\"username\":\"$value\"}" ;;
  post | replies)       params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use profile, user_posts, post or replies)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"gab\",\"action\":\"$action\",\"params\":$params}"
echo
