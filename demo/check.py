import http.cookiejar
import json
import re
import sys
import time
import urllib.parse
import urllib.request

BASE = "http://traefik-manager:5000"
PASSWORD = "traefik-demo"
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def get(path, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    with opener.open(BASE + path, body, timeout=20) as r:
        return r.geturl(), r.read().decode("utf-8", "replace")


def wait(what, probe, seconds=120):
    end, last = time.time() + seconds, ""
    while time.time() < end:
        try:
            value = probe()
            if value:
                print(f"ok: {what}")
                return value
            last = "empty answer"
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
        time.sleep(2)
    sys.exit(f"failed: {what} ({last})")


def page():
    return re.search(r'action="[^"]*/login".*?name="csrf_token" value="([^"]+)"', get("/login")[1], re.S)


def rows(path, *keys):
    data = json.loads(get(path)[1])
    for key in keys:
        if isinstance(data, dict) and data.get(key):
            return data[key]
    return data if isinstance(data, list) else None


token = wait("sign-in page", page).group(1)
url, _ = get("/login", {"csrf_token": token, "password": PASSWORD, "next": "/"})
if any(p in url for p in ("/login", "/setup", "/force-change-password")):
    sys.exit(f"failed: signing in ended on {url}")
print("ok: signed in")
version = json.loads(get("/api/manager/version")[1])["version"]
if len(sys.argv) > 1 and version != sys.argv[1]:
    sys.exit(f"failed: version is {version}, expected {sys.argv[1]}")
print(f"ok: Traefik Manager {version}")
wait("Traefik answers", lambda: "http" in json.loads(get("/api/traefik/overview")[1]))
wait("routes", lambda: rows("/api/routes", "apps", "routes"))
wait("access log", lambda: rows("/api/traefik/logs", "lines", "logs"))
wait("CrowdSec decisions", lambda: rows("/api/crowdsec/decisions", "decisions"))
