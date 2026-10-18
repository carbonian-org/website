#!/bin/bash
# Write stats.json for the site from the live repository (run by publish.sh and deploy.sh).
R=/srv/build/carbonian/repo
L=$(reprepro -b $R list carbonian)
src=$(awk '$1 ~ /source:$/' <<< "$L" | wc -l)
bin=$(awk '$1 ~ /armhf:$/' <<< "$L" | wc -l)
reb=$(awk '$1 ~ /armhf:$/ && $3 ~ /\+(carbonian|obsian)/' <<< "$L" | wc -l)
size=$(du -sm $R/pool | cut -f1)
printf '{"sources":%d,"binaries":%d,"rebuilt":%d,"imported":%d,"pool_mb":%d,"updated":"%s"}\n' "$src" "$bin" "$reb" "$((bin-reb))" "$size" "$(date -Is)"
