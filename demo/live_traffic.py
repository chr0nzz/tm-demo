import datetime
import json
import os
import random
import time

LOG = os.environ.get("ACCESS_LOG", "/data/logs/access.log")
MAX_BYTES = 4 * 1024 * 1024
KEEP_LINES = 3000

SERVICES = [
    ("jellyfin", "jellyfin.example.com", ["/web/index.html", "/Items/latest", "/Sessions", "/socket"], 900),
    ("immich", "photos.example.com", ["/api/assets", "/api/timeline", "/photos"], 700),
    ("grafana", "grafana.example.com", ["/api/dashboards/home", "/d/homelab/overview", "/api/datasources"], 420),
    ("nextcloud", "cloud.example.com", ["/remote.php/dav", "/index.php/apps/files", "/status.php"], 380),
    ("vaultwarden", "vault.example.com", ["/api/sync", "/identity/connect/token", "/notifications/hub"], 260),
    ("homeassistant", "home.example.com", ["/api/websocket", "/lovelace/0", "/api/states"], 350),
    ("sonarr", "sonarr.example.com", ["/api/v3/queue", "/api/v3/series", "/"], 210),
    ("uptime-kuma", "status.example.com", ["/dashboard", "/api/status-page/heartbeat"], 190),
    ("pihole", "pihole.example.com", ["/admin/api.php", "/admin/"], 150),
    ("code-server", "code.example.com", ["/", "/static/out/vs/workbench"], 120),
    ("authelia", "auth.example.com", ["/api/verify", "/api/firstfactor", "/"], 500),
    ("overseerr", "requests.example.com", ["/api/v1/request", "/discover"], 160),
    ("nextcloud-office", "office.example.com", ["/hosting/discovery", "/browser/"], 70),
    ("paperless", "docs.example.com", ["/api/documents/", "/dashboard/"], 90),
]
VISITORS = ["99.228.93.14", "142.114.51.9", "24.212.181.77", "76.68.144.201", "184.147.62.35",
            "66.249.66.1", "51.222.87.113", "104.28.42.9", "203.0.113.7", "185.199.108.153"]
ATTACKERS = ["45.148.10.125", "185.220.101.42", "141.98.11.60", "92.63.197.14", "167.94.138.34"]
PROBES = ["/.env", "/wp-login.php", "/.git/config", "/xmlrpc.php", "/admin/config.php"]
METHODS = ["GET"] * 14 + ["POST"] * 4 + ["PUT", "DELETE"]


def status_for(name):
    if name == "immich" and random.random() < 0.25:
        return 502
    r = random.random()
    if r < 0.88:
        return 200
    if r < 0.93:
        return 304
    if r < 0.96:
        return 404
    if r < 0.98:
        return 401
    return 500


def duration():
    r = random.random()
    if r < 0.4:
        return random.randint(180, 950) * 1000
    if r < 0.9:
        return random.randint(1, 60) * 1000000
    return random.randint(60, 900) * 1000000


PROTECTED = {"jellyfin", "immich", "vaultwarden", "nextcloud"}
AUTH = {"grafana", "code-server", "overseerr", "nextcloud-office"}


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def base(name, host):
    return {
        "ClientAddr": "",
        "RequestHost": host,
        "RequestProtocol": "HTTP/2.0",
        "RouterName": name + "@file",
        "ServiceName": name + "-service@file",
        "StartUTC": now_utc(),
        "entryPointName": "websecure",
        "level": "info",
        "msg": "",
    }


def entry():
    r = random.random()
    if r < 0.08:
        name, host, _, _ = random.choice([s for s in SERVICES if s[0] in PROTECTED])
        e = base(name, host)
        e.update({"ClientHost": random.choice(ATTACKERS), "RequestMethod": "GET", "RequestPath": random.choice(PROBES),
                  "DownstreamStatus": 403, "OriginStatus": 0, "DownstreamContentSize": 0, "ServiceURL": "",
                  "Duration": random.randint(80, 400) * 1000})
        return e
    if r < 0.12:
        name, host, paths, _ = random.choice([s for s in SERVICES if s[0] in AUTH])
        e = base(name, host)
        e.update({"ClientHost": random.choice(VISITORS), "RequestMethod": "GET", "RequestPath": random.choice(paths),
                  "DownstreamStatus": 401, "OriginStatus": 0, "DownstreamContentSize": 0, "ServiceURL": "",
                  "Duration": random.randint(300, 2000) * 1000})
        return e
    name, host, paths, _ = random.choices(SERVICES, weights=[s[3] for s in SERVICES])[0]
    status = status_for(name)
    e = base(name, host)
    e.update({"ClientHost": random.choice(VISITORS), "RequestMethod": random.choice(METHODS),
              "RequestPath": random.choice(paths), "DownstreamStatus": status, "OriginStatus": status,
              "DownstreamContentSize": random.randint(180, 512000), "ServiceURL": "http://whoami:80",
              "Duration": duration()})
    return e


def trim():
    try:
        if os.path.getsize(LOG) < MAX_BYTES:
            return
        with open(LOG, encoding="utf-8") as f:
            lines = f.readlines()[-KEEP_LINES:]
        tmp = LOG + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.writelines(lines)
        os.replace(tmp, LOG)
    except OSError:
        pass


def main():
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    while True:
        with open(LOG, "a", encoding="utf-8") as f:
            for _ in range(random.randint(1, 4)):
                f.write(json.dumps(entry()) + "\n")
        trim()
        time.sleep(random.uniform(0.6, 2.5))


if __name__ == "__main__":
    main()
