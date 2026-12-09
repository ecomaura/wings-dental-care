#!/usr/bin/env bash
# Usage: GH_USER=ecomaura GH_TOKEN=<new token> ./push.sh
set -e
R=wings-dental-care
curl -s -X POST -H "Authorization: Bearer $GH_TOKEN" https://api.github.com/user/repos -d "{\"name\":\"$R\",\"private\":false}" >/dev/null
git init -q -b main; git add .; git commit -qm "Wing's Dental Care website v1.0.0"
git remote add origin "https://$GH_USER:$GH_TOKEN@github.com/$GH_USER/$R.git"; git push -u origin main
curl -s -X POST -H "Authorization: Bearer $GH_TOKEN" https://api.github.com/repos/$GH_USER/$R/pages -d '{"source":{"branch":"main","path":"/"}}'
echo "Live soon at https://$GH_USER.github.io/$R/"
