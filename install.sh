#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")" && pwd -P)"
CONFIG_DIR="${GHOSTTY_CONFIG_DIR:-$HOME/.config/ghostty}"
LOCAL_BIN_DIR="${LOCAL_BIN_DIR:-$HOME/.local/bin}"
mode=symlink
plates=auto
for arg in "$@"; do
    case "$arg" in
        --symlink|--copy|--uninstall) mode="${arg#--}" ;;
        --build-plates) plates=force ;;
        --no-plates) plates=skip ;;
        -h|--help)
            cat <<'HELP'
Usage: ./install.sh [--symlink | --copy | --uninstall] [--build-plates | --no-plates]
  --symlink       Link files to this checkout (default)
  --copy          Install standalone copies
  --uninstall     Remove Observatory files and settings, keeping plates
  --build-plates  Rebuild both plates even if present
  --no-plates     Skip plate generation (default builds missing plates)
Set GHOSTTY_CONFIG_DIR to override ~/.config/ghostty.
Set LOCAL_BIN_DIR to override ~/.local/bin for space and space-toggle.
HELP
            exit 0 ;;
        *) echo "Unknown option: $arg (see --help)" >&2; exit 2 ;;
    esac
done

files=(
    shaders/deepfield-singularity.glsl
    bin/space-menu bin/space-toggle bin/space-power-watch bin/space_power.py bin/space_shader.py
    scripts/solve_trinary.py scripts/trinary_orbit.json scripts/trinary_orbit.glsl.inc
    scripts/build_plates.py launchd/com.ghostty-observatory.power.plist.in README.md
)
dirs=(shaders bin scripts launchd plates)
if [[ "$CONFIG_DIR" -ef "$REPO_DIR" || "$CONFIG_DIR" -ef / ]]; then
    echo "Choose a separate Ghostty configuration directory." >&2
    exit 1
fi
for dir in "${dirs[@]}"; do
    if [[ "$CONFIG_DIR/$dir" -ef "$REPO_DIR/$dir" ]]; then
        echo "The installed $dir directory points into this checkout. Use a separate directory." >&2
        exit 1
    fi
done
edit_config() {
    python3 -B - "$mode" "$CONFIG_DIR" "$REPO_DIR/config.snippet" <<'PY'
from datetime import datetime
from pathlib import Path
import re
import shutil
import sys

mode, root, template = sys.argv[1:]
config = Path(root) / "config"
snippet = Path(template).read_text()
begin = "# >>> ghostty-observatory >>>"
end = "# <<< ghostty-observatory <<<"
if not config.exists():
    if mode != "uninstall":
        config.write_text(snippet)
    sys.exit()

original = config.read_bytes().decode()
legacy = re.compile(
    r"^[ \t]*keybind[ \t]*=[ \t]*(?:cmd\+ctrl|ctrl\+cmd)\+"
    r"(?:s[ \t]*=[ \t]*text:[ \t]*(?:[^\r\n]*?/)?space-menu|a[ \t]*=[ \t]*text:[ \t]*(?:[^\r\n]*?/)?space-toggle)"
    r"(?=[\\ \t\r\n]|$)[^\n]*(?:\n|$)", re.I | re.M)
clean = legacy.sub("", original)
if mode != "uninstall":
    refs = ("shaders/deepfield-singularity.glsl", "preset-mode.conf", "power-mode.conf")
    updated = clean
    if not all(ref in clean for ref in refs):
        updated += f"\n{begin}\n{snippet}{end}\n"
else:
    block = rf"(?ms)(?:\n)?^{re.escape(begin)}\r?\n.*?^{re.escape(end)}(?:\r?\n|$)"
    updated, count = re.subn(block, "", clean)
    if not count and snippet in clean:
        updated = clean.replace(snippet, "", 1)
    elif not count:
        # A fresh install has no markers. Match complete settings, keeping
        # user changes to the same keys and all unrelated shader entries.
        managed = set(snippet.splitlines()) - {""}
        lines = clean.splitlines(keepends=True)
        if any("shaders/deepfield-singularity.glsl" in line or
               line.strip() in ("config-file = ?preset-mode.conf", "config-file = ?power-mode.conf")
               for line in lines):
            updated = "".join(line for line in lines if line.strip() not in managed
                              and line.strip() != "# custom-shader = shaders/deepfield-singularity.glsl")
            if not updated.strip():
                updated = ""

if updated == original:
    sys.exit()
backup = config.with_name("config.observatory-backup." + datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
shutil.copy2(config, backup)
print(f"Backed up config to {backup}")
config.write_bytes(updated.encode())
PY
}

wire_commands() {
    python3 -B - "$mode" "$LOCAL_BIN_DIR" "$CONFIG_DIR" "$REPO_DIR" <<'PYLINK'
from pathlib import Path
import sys

mode, local, config, repo = sys.argv[1:]
roots = [Path(root).resolve() for root in (config, repo)]
links = []
for name, script in (("space", "space-menu"), ("space-toggle", "space-toggle")):
    link = Path(local) / name
    target = Path(config).absolute() / "bin" / script
    if link.parent.resolve() / name == roots[0] / "bin" / script:
        continue
    if link.is_symlink() and any(root in link.resolve().parents for root in roots):
        links.append((link, target))
    elif mode != "uninstall":
        if link.exists() or link.is_symlink():
            sys.exit(f"Refusing to replace unrelated {link}. Choose another LOCAL_BIN_DIR.")
        links.append((link, target))

for link, target in links:
    if link.is_symlink():
        link.unlink()
    if mode != "uninstall":
        link.symlink_to(target)
PYLINK
}

if [[ "$mode" == uninstall ]]; then
    # Use the same discovery as the menu, including jobs with missing plists.
    python3 -B - "$REPO_DIR/bin" <<'PY'
import runpy
import sys
sys.path.insert(0, sys.argv[1])
menu = runpy.run_path(sys.argv[1] + "/space-menu")
if any(menu["watchers"]()):
    sys.exit("Run space and select Background Watcher on tab 1 to remove the watcher first, then retry uninstall.")
PY
    edit_config
    wire_commands
    for file in "${files[@]}" preset-mode.conf power-mode.conf space-power.conf; do
        rm -f "$CONFIG_DIR/$file"
    done
    rm -rf "$CONFIG_DIR/bin/__pycache__"
    for dir in "${dirs[@]}"; do
        rmdir "$CONFIG_DIR/$dir" 2>/dev/null || true
    done
    echo "Uninstalled. Preserved plates/*.png. Remove them manually if desired."
    exit 0
fi

for dir in "${dirs[@]}"; do
    mkdir -p "$CONFIG_DIR/$dir"
done
mkdir -p "$LOCAL_BIN_DIR"
wire_commands
for file in "${files[@]}"; do
    dest="$CONFIG_DIR/$file"
    if [[ "$mode" == copy ]]; then
        [[ -L "$dest" ]] && rm -f "$dest"
        cp -p "$REPO_DIR/$file" "$dest"
    else
        ln -sfn "$REPO_DIR/$file" "$dest"
    fi
done
edit_config

if [[ ! -f "$CONFIG_DIR/preset-mode.conf" || ! -f "$CONFIG_DIR/power-mode.conf" ]]; then
    OBSERVATORY_INIT_MISSING=1 GHOSTTY_CONFIG_DIR="$CONFIG_DIR" \
        "$CONFIG_DIR/bin/space-power-watch" --force --no-reload
fi

if [[ "$plates" == force || ( "$plates" != skip &&
      ( ! -f "$CONFIG_DIR/plates/deepfield.png" || ! -f "$CONFIG_DIR/plates/deepfield-light.png" ) ) ]]; then
    build=(uv run "$REPO_DIR/scripts/build_plates.py" --out-dir "$CONFIG_DIR/plates")
    [[ "$plates" == force ]] && build+=(--force)
    if command -v uv >/dev/null 2>&1; then
        "${build[@]}"
    else
        echo "After installing uv, run:"
        printf '%q ' "${build[@]}"
        printf '\n'
    fi
fi
echo "Installed in $CONFIG_DIR. Run space or space-toggle. For an initial reload, press Cmd+Shift+, in Ghostty."
case ":${PATH:-}:" in
    *":$LOCAL_BIN_DIR:"*) ;;
    *) echo "Add $LOCAL_BIN_DIR to PATH to run these commands." ;;
esac
