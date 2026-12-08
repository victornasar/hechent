#!/usr/bin/env bash
# Install Hechent for Grok Build (Agents Window + Terminal UI).
# Grok Build skips symlinks that point outside plugins/local, so this copies.
set -euo pipefail

root="$(cd "$(dirname "$0")/../.." && pwd)"
cursor_dest="${HECHENT_GROK_PLUGIN_DIR:-$HOME/.cursor/plugins/local/hechent}"
grok_dest="${HECHENT_GROK_USER_PLUGIN_DIR:-$HOME/.grok/plugins/hechent}"
config_toml="${HECHENT_GROK_CONFIG:-$HOME/.grok/config.toml}"

install_plugin_tree() {
  local dest="$1"
  rm -rf "$dest"
  mkdir -p "$dest/.cursor-plugin" "$dest/skills"
  cp "$root/.cursor-plugin/plugin.json" "$dest/.cursor-plugin/plugin.json"
  if [ -f "$root/.cursor-plugin/marketplace.json" ]; then
    cp "$root/.cursor-plugin/marketplace.json" "$dest/.cursor-plugin/marketplace.json"
  fi
  cp "$root/plugin.json" "$dest/plugin.json"
  cp "$root/adapters/grok-build/README.md" "$dest/README.md"
  if [ -d "$root/assets" ]; then
    mkdir -p "$dest/assets"
    cp -R "$root/assets"/. "$dest/assets/"
  fi
  for skill_dir in "$root/skills"/*/; do
    name="$(basename "$skill_dir")"
    mkdir -p "$dest/skills/$name"
    cp -R "$skill_dir"/. "$dest/skills/$name/"
  done
}

# Project skills in this repo (slash menu for this workspace).
mkdir -p "$root/.cursor/skills"
for skill_dir in "$root/skills"/*/; do
  name="$(basename "$skill_dir")"
  link="$root/.cursor/skills/$name"
  target="../../skills/$name"
  if [ -L "$link" ] || [ -e "$link" ]; then
    rm -rf "$link"
  fi
  ln -s "$target" "$link"
done

# Agents Window / editor local plugin.
install_plugin_tree "$cursor_dest"

# Terminal UI user plugins (auto-trusted).
install_plugin_tree "$grok_dest"

# Enable for Terminal UI skill discovery.
mkdir -p "$(dirname "$config_toml")"
if [ -f "$config_toml" ]; then
  if grep -q '^\s*enabled\s*=' "$config_toml" 2>/dev/null; then
    if ! grep -q 'hechent' "$config_toml"; then
      # Best-effort: append hechent into an existing enabled list line.
      python3 - "$config_toml" <<'PY'
import re, sys
path = sys.argv[1]
text = open(path).read()
def add(m):
    inner = m.group(1).strip()
    items = [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()]
    if "hechent" not in items:
        items.append("hechent")
    return "enabled = [" + ", ".join(f'"{i}"' for i in items) + "]"
new, n = re.subn(r"(?m)^enabled\s*=\s*\[([^\]]*)\]", add, text, count=1)
if n:
    open(path, "w").write(new)
else:
    open(path, "a").write('\n[plugins]\nenabled = ["hechent"]\n')
PY
    fi
  elif grep -q '^\[plugins\]' "$config_toml"; then
    printf '\nenabled = ["hechent"]\n' >> "$config_toml"
  else
    printf '\n[plugins]\nenabled = ["hechent"]\n' >> "$config_toml"
  fi
else
  printf '[plugins]\nenabled = ["hechent"]\n' > "$config_toml"
fi

# Register plugin id for this workspace and user scope (Agents Window).
db="$HOME/Library/Application Support/Cursor/User/globalStorage/state.vscdb"
if [ -f "$db" ]; then
  python3 - "$db" "$root" <<'PY'
import sqlite3, sys, json
db, root = sys.argv[1], sys.argv[2]
from urllib.parse import quote
uri = "file://" + quote(root, safe="/:")
keys = [
    f"cursor.plugins.installedIds.no-team|{uri}",
    "cursor.plugins.installedIds.no-team|no-workspace",
]
con = sqlite3.connect(db)
cur = con.cursor()
for key in keys:
    row = cur.execute("SELECT value FROM ItemTable WHERE key = ?", (key,)).fetchone()
    ids = []
    if row and row[0]:
        try:
            ids = json.loads(row[0])
        except Exception:
            ids = []
    if not isinstance(ids, list):
        ids = []
    if "hechent" not in ids:
        ids.append("hechent")
    cur.execute(
        "INSERT INTO ItemTable(key, value) VALUES(?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (key, json.dumps(ids)),
    )
con.commit()
con.close()
print("Registered plugin id 'hechent' in Grok Build state DB")
PY
fi

echo "Installed:"
echo "  project skills: $root/.cursor/skills/"
echo "  Agents Window:  $cursor_dest"
echo "  Terminal UI:    $grok_dest (enabled in $config_toml)"
echo "Fully quit and reopen Grok Build (Reload is not enough if it already failed), then type /run-ticket in a new chat."
