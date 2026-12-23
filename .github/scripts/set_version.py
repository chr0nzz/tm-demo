import pathlib
import re
import sys

version = sys.argv[1]
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    sys.exit(f"unexpected version: {version}")
path = pathlib.Path("compose.yaml")
text = path.read_text()
new, count = re.subn(r"(ghcr\.io/chr0nzz/traefik-manager:)\d+\.\d+\.\d+", rf"\g<1>{version}", text)
if count != 2:
    sys.exit(f"compose.yaml: expected 2 images, found {count}")
path.write_text(new)
print("changed" if new != text else "current")
