#!/bin/bash
# usage: deploy.sh <slug> <siteId> <proxyPath>
cd "$(dirname "$0")/dist/$1" && timeout 300 npx -y @netlify/mcp@latest --site-id "$2" --proxy-path "$3" 2>&1 | grep -E "Deploy is ready|rror|fail" | tail -3
