#!/bin/sh
set -eu
if [ -f /data/.seeded ]; then
    exit 0
fi
mkdir -p /data/dynamic /data/logs /data/backups
cp /demo/dynamic.yml /data/dynamic/dynamic.yml
cp /demo/manager.yml /data/manager.yml
cp /demo/traefik-static.yml /data/traefik-static.yml
python3 /demo/seed_data.py
chown -R 1000:1000 /data
touch /data/.seeded
