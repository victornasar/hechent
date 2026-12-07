# Grok Build adapter

Packages Hechent as a Grok Build plugin. Observed need: personal `~/.cursor/skills/` links alone did not show Hechent in `/`; the plugin also has to be installed where Grok Build looks and enabled.

Grok Build still uses the `.cursor` path prefix for the Agents Window. The Terminal UI loads `~/.grok/plugins/` and needs `hechent` in `[plugins].enabled`. Symlinks that point outside `plugins/local` are skipped, so install **copies**.

The repo root also has `.cursor-plugin/plugin.json` and `plugin.json` so this checkout itself is a valid plugin source.

## Install

From the Hechent repo root:

```bash
./adapters/grok-build/install.sh
```

That script:

1. Links project skills into `.cursor/skills/` (this workspace)
2. Copies the plugin to `~/.cursor/plugins/local/hechent` (Agents Window)
3. Copies the plugin to `~/.grok/plugins/hechent` and enables it in `~/.grok/config.toml` (Terminal UI)
4. Registers the `hechent` plugin id for this workspace in Grok Build's state DB

Then **fully quit and reopen** Grok Build (a soft reload may not pick up a first-time local plugin). In a new chat, type `/run-ticket`.

Re-run the script after skill edits.
