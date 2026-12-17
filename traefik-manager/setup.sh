#!/bin/bash
set -euo pipefail
exec >>/var/log/tm-demo-setup.log 2>&1
if ! docker compose version >/dev/null 2>&1; then
    apt-get update -qq
    apt-get install -y -qq docker-compose-plugin || apt-get install -y -qq docker-compose-v2
fi
rm -rf /root/tm-demo
git clone --depth 1 https://github.com/chr0nzz/tm-demo.git /root/tm-demo
cd /root/tm-demo
docker compose up -d
for _ in $(seq 1 120); do
    if curl -fsS -o /dev/null http://127.0.0.1:5000/login; then
        touch /tmp/tm-ready
        exit 0
    fi
    sleep 2
done
touch /tmp/tm-failed
