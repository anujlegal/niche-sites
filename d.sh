#!/bin/bash
# usage: d.sh <slug>  (needs entry in proxies.txt)
cd "$(dirname "$0")"; node build.js "$1" >/dev/null
ID=$(python3 -c "import json;print(json.load(open('sites.json'))['$1'])"); PX=$(grep "^$1 " proxies.txt | tail -1 | cut -d' ' -f2)
./deploy.sh "$1" "$ID" "$PX"
