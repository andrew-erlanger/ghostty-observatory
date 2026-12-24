"""Power policy and file operations shared by the Ghostty controls."""
from __future__ import annotations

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
MODES = ("auto", "on", "off", "shader-off")
DEFAULTS = dict(PRESET="observatory", MODE="auto", PAUSE_ON_BATTERY="true",
                DISABLE_SHADER_ON_BATTERY="true", MIN_BATTERY_PCT="30", FOLLOW_SYSTEM_THEME="false")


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
                or (key == "MODE" and value in MODES)
                or (key in ("PAUSE_ON_BATTERY", "DISABLE_SHADER_ON_BATTERY", "FOLLOW_SYSTEM_THEME")
                    and value in ("true", "false"))
                or (key == "MIN_BATTERY_PCT" and re.fullmatch(r"[0-9]{1,3}", value)
                    and int(value) <= 100)):
            result[key] = value
    return result


def update_policy(updates: dict, policy: dict | None = None) -> dict:
    if policy is None:
        policy = settings()
    source = read(POLICY)
    for key, value in updates.items():
        pattern = rf"^([ \t]*{re.escape(key)}[ \t]*=[ \t]*)[^#\n]*?(?=[ \t]*(?:#|$))"
        source, count = re.subn(pattern, lambda m: m[1] + value, source, flags=re.M)
        if not count:
            if source and not source.endswith("\n"):
                source += "\n"
            source += f"{key}={value}\n"
    save(POLICY, source)
    return {**policy, **updates}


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


def desired_mode(policy, state) -> str:
    mode = policy["MODE"]
    if mode in ("shader-off", "off"):
        return mode
    quiet = policy["PRESET"] == "quiet-reading"
    if mode == "on":
        return "off" if quiet else "on"
    source, pct, _ = state
    on_battery = source == "Battery Power"
    low_battery = pct is not None and pct < int(policy["MIN_BATTERY_PCT"])
    if on_battery and policy["DISABLE_SHADER_ON_BATTERY"] == "true":
        return "shader-off"
    if quiet or (on_battery and policy["PAUSE_ON_BATTERY"] == "true") or low_battery:
        return "off"
    return "on"


def desired(policy, state) -> bool:
    return desired_mode(policy, state) == "on"


def override_content(mode: str) -> str:
    paused = "custom-shader-animation = false\ncursor-style-blink = false\n"
    return {
        "on": "custom-shader-animation = true\n",
        "off": paused,
        "shader-off": "custom-shader =\n" + paused,
    }[mode]


def active_override_mode() -> str:
    source = read(OVERRIDE)
    if re.search(r"^custom-shader[ \t]*=[ \t]*$", source, re.M):
        return "shader-off"
    for value, mode in (("false", "off"), ("true", "on")):
        if re.search(rf"^custom-shader-animation[ \t]*=[ \t]*{value}\b", source, re.M):
            return mode
    return "unset"


def apply_policy(policy, state, force=False, missing_only=False) -> bool:
    """Atomically replace each changed include before requesting a reload."""
    outputs = ((PRESET_FILE, preset_content(policy)),
               (OVERRIDE, override_content(desired_mode(policy, state))))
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
    appearance = "Dark / Moonfly" if resolved_appearance(policy) == "dark" else "Light / Modus Operandi Tinted"
    return (f"Preset = {policy['PRESET']}   {appearance}   MODE = {policy['MODE']}\n"
            f"FOLLOW_SYSTEM_THEME = {policy['FOLLOW_SYSTEM_THEME']}   {source}  {percentage}  {charging}\n"
            f"DISABLE_SHADER_ON_BATTERY = {policy['DISABLE_SHADER_ON_BATTERY']}\n"
            f"power-mode.conf = {active_override_mode()}   desired = {desired_mode(policy, state)}")


def ghostty_running() -> bool:
    try:
        return subprocess.run(["pgrep", "-ix", "ghostty"], timeout=2,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def automation_permitted() -> bool:
    """Check Apple Events access without asking the user from launchd."""
    import ctypes as c
    try:
        api = c.CDLL("/System/Library/Frameworks/ApplicationServices.framework/ApplicationServices")
        target = (c.c_void_p * 2)()  # AEDesc, including pointer alignment
        bundle = b"com.mitchellh.ghostty"
        if api.AECreateDesc(int.from_bytes(b"bund", "big"), bundle, len(bundle), c.byref(target)):
            return False
        try:
            wildcard = int.from_bytes(b"****", "big")
            return api.AEDeterminePermissionToAutomateTarget(
                c.byref(target), wildcard, wildcard, False) == 0
        finally:
            api.AEDisposeDesc(c.byref(target))
    except (OSError, AttributeError):
        return False


def reload_ghostty(interactive: bool = True) -> bool:
    if not ghostty_running() or (not interactive and not automation_permitted()):
        return False
    script = """
    with timeout of 2 seconds
        tell application "Ghostty"
            if (count of terminals) > 0 then
                return (perform action "reload_config" on terminal 1) as text
            end if
        end tell
    end timeout
    return "no-terminals"
    """
    try:
        result = subprocess.run(["osascript", "-e", script], capture_output=True,
                                text=True, timeout=2.5)
        return result.returncode == 0 and result.stdout.strip().lower() == "true"
    except (OSError, subprocess.SubprocessError):
        return False


def reload_message(reloaded, restart):
    if restart:
        return ("Saved — quit & reopen Ghostty (Cmd+Q) for macOS opacity/Liquid Glass changes "
                "(disabled in native fullscreen).")
    if reloaded:
        return "Saved and reloaded Ghostty live."
    return "Saved — press Cmd+Shift+, in Ghostty to apply now."
