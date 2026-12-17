#!/bin/bash
echo "Starting Traefik, Traefik Manager and sample data. This takes about a minute..."
while [ ! -f /tmp/tm-ready ] && [ ! -f /tmp/tm-failed ]; do
    sleep 2
done
if [ -f /tmp/tm-failed ]; then
    echo "Setup did not finish. See /var/log/tm-demo-setup.log"
    exit 1
fi
cd /root/tm-demo
echo
echo "Traefik Manager is ready: $(sed 's/PORT/5000/g' /etc/killercoda/host)"
echo "Password: traefik-demo"
echo
