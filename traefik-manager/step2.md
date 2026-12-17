# Things to try

| Try | Where |
|---|---|
| Turn a route off and on, then watch it leave and come back in the [Traefik dashboard]({{TRAFFIC_HOST1_8080}}) | Routes |
| Add a route with a domain, a backend and a middleware | **Add Route** |
| Find the broken backend and see why it is degraded | Dashboard |
| Watch requests arrive live | Logs |
| Look at decisions and alerts, unban an IP | CrowdSec |
| Follow a request from entrypoint to service | Route Map |
| Check which certificates expire soon | Certs |

Start over with a fresh copy of the sample data:

```
cd /root/tm-demo && docker compose down -v && docker compose up -d
```{{exec}}
