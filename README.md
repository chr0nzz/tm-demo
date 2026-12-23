# Traefik Manager demo

Try [Traefik Manager](https://github.com/chr0nzz/traefik-manager) on a real Traefik with sample data. Nothing to install on your own machine.

| Run it | How | Limits |
|---|---|---|
| **Killercoda** | [Launch the sandbox](https://killercoda.com/xyzlab-dev/scenario/traefik-manager) | Free Killercoda login, 1 hour per session |
| **GitHub Codespaces** | [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/chr0nzz/tm-demo) | Uses your GitHub account's free Codespaces hours |
| **Your machine** | `docker compose up -d` | Docker with Compose |

Open Traefik Manager on port **5000** and sign in with the password **`traefik-demo`**. The Traefik dashboard is on port **8080**.

## What is inside

| Service | What it does |
|---|---|
| `traefik` | Traefik v3.8, reading the same dynamic config Traefik Manager writes, so every change is live |
| `traefik-manager` | Traefik Manager, signed in with a fixed demo password |
| `whoami` | The backend behind every sample route |
| `crowdsec` | A stub of the CrowdSec API with sample decisions and alerts |
| `traffic` | Writes a live access log for the Logs tab |
| `seed` | Copies the sample config, certificates and log into the `data` volume on first start |

One service is broken on purpose, so the dashboard has something to show.

## Start over

```bash
docker compose down -v && docker compose up -d
```

## Notes

| | |
|---|---|
| Version | Follows the latest Traefik Manager release. A workflow starts the demo with the new version and only updates it when the check passes |
| Demo only | The password is public and the data is fake. Do not expose this stack to the internet |
| Certificates | Sample certificates are self-signed and only shown in the Certs tab. No ACME requests are made |
| Network | Every backend is a container in the stack. Nothing probes other hosts |

## Licence

GPL-3.0, like Traefik Manager.
