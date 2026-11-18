#!/bin/bash
# Publish the site: every page, the stylesheet and the media (the scripts stay here), with stats.json from the archive.
#   1. Cloudflare (carbonian.org): a Worker with static assets, wrangler.jsonc. Token in ~/.config/carbonian-cloudflare.env
#      (CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID). wrangler 3: Debian's Node 20 is too old for wrangler 4.
#   2. The NAS web root (the LAN copy, next to /carbonian, /micro, /build-deps; served on the NAS's address).
set -e
D=$(cd "$(dirname "$0")" && pwd)
O=$D/.deploy
rm -rf "${O:?}"; mkdir -p "$O"
rsync -a --exclude '*.sh' --exclude '*.md' --exclude '*.jsonc' --exclude tools --exclude LICENSE --exclude .git \
	--exclude .deploy --exclude node_modules "$D/" "$O/"
$D/stats.sh > "$O/stats.json"
( set -a; . "$HOME/.config/carbonian-cloudflare.env"; set +a; cd "$D" && WRANGLER_SEND_METRICS=false npx --yes wrangler@3 deploy )
rsync -a "$O/" carbonian-nas:carbonian/www/
