#!/bin/sh
# Builds endos-openai.zip, the package uploaded at platform.openai.com/plugins.
# It checks the plugin first, and builds nothing if a check fails.
# Run from anywhere: sh openai/build-zip.sh
set -eu

here=$(cd "$(dirname "$0")" && pwd)
repo=$(dirname "$here")
out="$repo/endos-openai.zip"

python3 - "$here/endos" <<'PY'
import json, os, re, struct, sys

root = sys.argv[1]
errors = []

def load(path):
    try:
        with open(os.path.join(root, path)) as f:
            return json.load(f)
    except Exception as e:
        errors.append(f"{path}: not valid JSON ({e})")
        return {}

m = load(".codex-plugin/plugin.json")
servers = load(".mcp.json").get("mcpServers", {})
ui = m.get("interface", {})

def limit(label, value, n, one_line=False):
    if not isinstance(value, str) or not value:
        errors.append(f"{label}: missing")
    elif len(value) > n:
        errors.append(f"{label}: {len(value)} characters, limit {n}")
    elif one_line and "\n" in value:
        errors.append(f"{label}: must be one line")

if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", m.get("name", "")):
    errors.append("name: 1 to 64 of A-Z a-z 0-9 _ -")
limit("description", m.get("description"), 1024)
limit("author.name", m.get("author", {}).get("name"), 120)
limit("interface.displayName", ui.get("displayName"), 30, True)
limit("interface.shortDescription", ui.get("shortDescription"), 30, True)
limit("interface.longDescription", ui.get("longDescription"), 4000)
limit("interface.developerName", ui.get("developerName"), 80)

caps = ui.get("capabilities", [])
if len(caps) > 20:
    errors.append("interface.capabilities: more than 20")
for c in caps:
    limit("interface.capabilities item", c, 120)
prompts = ui.get("defaultPrompt", [])
if len(prompts) > 3:
    errors.append("interface.defaultPrompt: more than 3")
for p in prompts:
    limit("interface.defaultPrompt item", p, 128)

for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
    url = ui.get(key, "")
    if not url.startswith("https://") or len(url) > 1024:
        errors.append(f"interface.{key}: must be https, 1,024 characters at most")

for key in ("brandColor", "brandColorDark"):
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", ui.get(key, "")):
        errors.append(f"interface.{key}: must be a six-digit hex colour")

for key in ("logo", "logoDark", "composerIcon", "composerIconDark"):
    path = os.path.normpath(os.path.join(root, ui.get(key, "")))
    try:
        with open(path, "rb") as f:
            head = f.read(24)
        w, h = struct.unpack(">II", head[16:24])
        if head[:8] != b"\x89PNG\r\n\x1a\n" or w != h or w < 48:
            errors.append(f"interface.{key}: must be a square PNG, 48 px or more")
        if os.path.getsize(path) > 5 * 1024 * 1024:
            errors.append(f"interface.{key}: over 5 MiB")
    except Exception:
        errors.append(f"interface.{key}: file not found")

if list(servers) != ["endos"] or servers.get("endos", {}).get("url") != "https://app.endos.io/mcp":
    errors.append(".mcp.json: must hold exactly the endos server at https://app.endos.io/mcp")
if set(servers.get("endos", {})) - {"type", "url"}:
    errors.append(".mcp.json: only type and url are allowed (no auth, headers or secrets)")

texts = [m.get("name", ""), m.get("description", ""), ui.get("displayName", ""),
         ui.get("shortDescription", ""), ui.get("longDescription", ""), *prompts, *caps]
banned = re.compile(r"\b(mcp|plugin|x402|usdc|crypto\w*|payments?|wallets?|commerce)\b", re.I)
for t in texts:
    for hit in sorted({h.lower() for h in banned.findall(t)}):
        errors.append(f"banned word in the listing text: {hit}")

secret = re.compile(r"(sk|pk|rk)_(live|test)_|ghp_|github_pat_|xox[bp]-|AKIA[0-9A-Z]{16}|-----BEGIN|@endos\.io")
for dirpath, _, files in os.walk(root):
    for name in files:
        if name == ".DS_Store":
            continue
        with open(os.path.join(dirpath, name), "rb") as f:
            if secret.search(f.read().decode("utf-8", "ignore")):
                errors.append(f"{name}: looks like it holds a key or an email address")

if errors:
    print("Not built. Fix these first:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("Checks passed.")
PY

rm -f "$out"
cd "$here"
zip -q -r -X "$out" endos -x '*.DS_Store'
unzip -l "$out"
echo "Built $out"
