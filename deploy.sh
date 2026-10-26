#!/bin/bash
# Publish the site to the NAS web root (served at / next to /carbonian, /micro, /build-deps):
# every page, the stylesheet and the media; the scripts stay here.
set -e
D=$(cd "$(dirname "$0")" && pwd)
$D/stats.sh > /tmp/stats.json
rsync -a --exclude '*.sh' --exclude '*.md' --exclude tools --exclude LICENSE --exclude .git "$D/" /tmp/stats.json carbonian-nas:carbonian/www/
