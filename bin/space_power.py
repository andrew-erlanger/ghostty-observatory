"""Power policy and file operations shared by the Ghostty controls."""
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(os.environ.get("GHOSTTY_CONFIG_DIR", "~/.config/ghostty")).expanduser()
POLICY = ROOT / "space-power.conf"
PRESET_FILE = ROOT / "preset-mode.conf"
OVERRIDE = ROOT / "power-mode.conf"
DARK_PLATE = """theme = Moonfly
background-image = plates/deepfield.png
background-opacity = 1
background-blur = false
"""
LIGHT_PLATE = """theme = Modus Operandi Tinted
background-image = plates/deepfield-light.png
background-opacity = 1
background-blur = false
"""
LIQUID_GLASS = """theme = Moonfly
background-image =
background-opacity = 0.84
background-blur = macos-glass-regular
"""
PRESETS = ("observatory", "daytime", "quiet-reading", "liquid-glass")
DEFAULTS = dict(PRESET="observatory", MODE="auto", PAUSE_ON_BATTERY="true",
                MIN_BATTERY_PCT="30", FOLLOW_SYSTEM_THEME="false")


def read(path):
    try:
        return path.read_text()
    except FileNotFoundError:
        return ""


def save(path, content):
    # Keep readers from seeing a partial shader or configuration.
    path = path.resolve()
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(content)
            stream.flush()
            temp.chmod(path.stat().st_mode & 0o777 if path.exists() else 0o644)
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def settings():
    result = DEFAULTS.copy()
    for line in read(POLICY).splitlines():
        key, _, value = line.partition("#")[0].partition("=")
        key, value = key.strip(), value.strip().lower()
        if ((key == "PRESET" and value in PRESETS)
                or (key == "MODE" and value in ("auto", "on", "off"))
                or (key in ("PAUSE_ON_BATTERY", "FOLLOW_SYSTEM_THEME")
                    and value in ("true", "false"))
                or (key == "MIN_BATTERY_PCT" and re.fullmatch(r"[0-9]{1,3}", value)
                    and int(value) <= 100)):
            result[key] = value
    return result


def macos_is_dark() -> bool:
    try:
        result = subprocess.run(["defaults", "read", "-g", "AppleInterfaceStyle"],
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                text=True, timeout=1)
    except (OSError, subprocess.SubprocessError):
        return False
    return result.returncode == 0 and result.stdout.strip().lower() == "dark"


def resolved_appearance(policy) -> str:
    if policy["PRESET"] == "liquid-glass":
        return "dark"
    if policy["FOLLOW_SYSTEM_THEME"] == "true":
        return "dark" if macos_is_dark() else "light"
    return "light" if policy["PRESET"] == "daytime" else "dark"


def preset_content(policy) -> str:
    if policy["PRESET"] == "liquid-glass":
        return LIQUID_GLASS
    return DARK_PLATE if resolved_appearance(policy) == "dark" else LIGHT_PLATE


def battery():
    try:
        raw = subprocess.check_output(["pmset", "-g", "batt"], text=True,
                                      stderr=subprocess.DEVNULL, timeout=2)
    except (OSError, subprocess.SubprocessError):
        raw = ""
    source = re.search(r"Now drawing from\s+['\"]?(AC Power|Battery Power)", raw)
    charge = re.search(r"\b(\d{1,3})%[ \t]*;[ \t]*([^;\n]*)", raw)
    return (source[1] if source else "Unknown power",
            int(charge[1]) if charge else None,
            charge[2].strip() if charge else "charge unavailable")


def desired(policy, state):
    if policy["PRESET"] == "quiet-reading":
        return False
    source, pct, _ = state
    if policy["MODE"] != "auto":
        return policy["MODE"] == "on"
    return not ((policy["PAUSE_ON_BATTERY"] == "true" and source == "Battery Power")
                or (pct is not None and pct < int(policy["MIN_BATTERY_PCT"])))


def apply_policy(policy, state, force=False, missing_only=False) -> bool:
    """Atomically replace each changed include before requesting a reload."""
    animation = str(desired(policy, state)).lower()
    outputs = ((PRESET_FILE, preset_content(policy)),
               (OVERRIDE, f"custom-shader-animation = {animation}\n"))
    changed = False
    for path, content in outputs:
        if missing_only and path.exists():
            continue
        if force or read(path) != content:
            save(path, content)
            changed = True
    return changed


def summary(policy, state):
    source, pct, charging = state
    percentage = f"{pct}%" if pct is not None else "N/A"
    current = re.search(r"^custom-shader-animation\s*=\s*(true|false)", read(OVERRIDE), re.M)
    active = current[1] if current else "unset"
    appearance = "Dark / Moonfly" if resolved_appearance(policy) == "dark" else "Light / Modus Operandi Tinted"
    return (f"Preset = {policy['PRESET']}   {appearance}\n"
            f"FOLLOW_SYSTEM_THEME = {policy['FOLLOW_SYSTEM_THEME']}   {source}  {percentage}  {charging}\n"
            f"power-mode.conf = {active}   desired = {str(desired(policy, state)).lower()}")


def permitted():
    # Preflight both TCC checks without requesting permission or opening Settings.
    import ctypes as c
    api = c.CDLL("/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices")
    if not api.AXIsProcessTrusted():
        return False
    target = (c.c_void_p * 2)()
    bundle = b"com.apple.systemevents"
    if api.AECreateDesc(int.from_bytes(b"bund", "big"), bundle, len(bundle), c.byref(target)):
        return False
    try:
        wildcard = int.from_bytes(b"****", "big")
        return api.AEDeterminePermissionToAutomateTarget(c.byref(target), wildcard, wildcard, False) == 0
    finally:
        api.AEDisposeDesc(c.byref(target))


def reload_ghostty() -> bool:
    script = """
    with timeout of 1 second
        tell application "System Events"
            tell process "ghostty"
                if frontmost then
                    click menu item "Reload Configuration" of menu "Ghostty" of menu bar item "Ghostty" of menu bar 1
                    return "reloaded"
                end if
            end tell
        end tell
    end timeout
    return "not-frontmost"
    """
    quiet = dict(stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=2)
    try:
        if subprocess.run(["pgrep", "-x", "ghostty"], **quiet).returncode == 0 and permitted():
            result = subprocess.run(["osascript", "-e", script], capture_output=True,
                                    text=True, timeout=2)
            return result.returncode == 0 and result.stdout.strip() == "reloaded"
    except (OSError, AttributeError, subprocess.SubprocessError):
        pass
    return False


def reload_message(reloaded, restart):
    if restart:
        return ("Saved — quit & reopen Ghostty (Cmd+Q) for macOS opacity/Liquid Glass changes "
                "(disabled in native fullscreen).")
    if reloaded:
        return "Saved and reloaded Ghostty live."
    return "Saved — press Cmd+Shift+, in Ghostty to apply now."
