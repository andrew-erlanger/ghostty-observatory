"""Read and patch numeric shader definitions without reformatting the source."""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import re

import space_power as power

SHADER = power.ROOT / "shaders/deepfield-singularity.glsl"
NUMBER = r"(?<![a-zA-Z_])[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?"
VECTOR = rf"vec2[ \t]*\([ \t]*{NUMBER}[ \t]*,[ \t]*{NUMBER}[ \t]*\)"
DEFINE = re.compile(
    rf"^[ \t]*#define[ \t]+(\w+)[ \t]+({VECTOR}|{NUMBER})[ \t]*(?://([^\n]*))?\r?$", re.M)


@dataclass(frozen=True)
class Spec:
    default: str
    low: float
    high: float
    step: float
    description: str


# Factory literals remain independent of the editable shader.
SPECS = {
    "ENABLE_BINARY_BH": Spec("1", 0.0, 1.0, 1.0, "Trinary orbit, plasma and lensing"),
    "ENABLE_NEUTRON_STAR": Spec("1", 0.0, 1.0, 1.0, "Optical pulsar and beams"),
    "ENABLE_BH_JETS": Spec("1", 0.0, 1.0, 1.0, "Primary polar plasma jets"),
    "ENABLE_RELATIVISTIC_SHIFT": Spec("1", 0.0, 1.0, 1.0, "Doppler and gravitational color shifts"),
    "ENABLE_CURSOR_SINGULARITY": Spec("1", 0.0, 1.0, 1.0, "Cursor lens, horizon and jump wave"),
    "ENABLE_TEXT_LENS": Spec("1", 0.0, 1.0, 1.0, "Bend the plate away from glyphs"),
    "ENABLE_TYPING_TWINKLE": Spec("1", 0.0, 1.0, 1.0, "Cursor-change sparkle pulses"),
    "ENABLE_FORE_DUST": Spec("1", 0.0, 1.0, 1.0, "Drifting foreground motes"),
    "ENABLE_FOCUS_WAKE": Spec("1", 0.0, 1.0, 1.0, "Focus ripple and inactive slate tint"),
    "ENABLE_GRAV_WAVES": Spec("1", 0.0, 1.0, 1.0, "3-body spiral & cursor quadrupolar waves"),
    "ENABLE_HOTSPOT_FLARES": Spec("1", 0.0, 1.0, 1.0, "Kerr BH1 inner-ISCO magnetic reconnection flares"),
    "ENABLE_UNFOCUSED_FASTPATH": Spec("1", 0.0, 1.0, 1.0, "Skip heavy cosmic passes on unfocused splits"),
    "BINARY_POS": Spec("vec2(0.76, 0.62)", 0.0, 1.0, 0.01, "Screen UV, bottom-left origin"),
    "BINARY_SCALE": Spec("0.21", 0.01, 1.0, 0.01, "Size in window heights"),
    "BH1_MASS": Spec("0.62", 0.01, 2.0, 0.01, "Primary lens scale"),
    "BH1_RADIUS": Spec("0.62", 0.01, 2.0, 0.01, "Primary capture radius"),
    "BH1_SPIN": Spec("0.92", -0.98, 0.98, 0.01, "Prograde Kerr, range -0.98 to 0.98"),
    "BH1_FLARE_INTENSITY": Spec("0.85", 0.0, 3.0, 0.05, "Peak inner-ISCO hot-spot brightness"),
    "BH1_FLARE_PERIOD": Spec("16.0", 4.0, 120.0, 1.0, "Average hot-spot flare cycle period in seconds"),
    "BH2_MASS": Spec("0.38", 0.01, 2.0, 0.01, "Secondary Schwarzschild lens scale"),
    "BH2_RADIUS": Spec("0.38", 0.01, 2.0, 0.01, "Secondary capture radius"),
    "BH2_SPIN": Spec("0.0", -0.98, 0.98, 0.01, "Schwarzschild at zero"),
    "BINARY_SEPARATION": Spec("3.85", 1.0, 10.0, 0.05, "Scale relative to the verified 3.85 reference"),
    "BINARY_ORBIT_SPEED": Spec("0.14", -2.0, 2.0, 0.01, "Angular speed in rad/s"),
    "BINARY_INCLINATION": Spec("0.30", -1.55, 1.55, 0.02, "Camera elevation in radians"),
    "BINARY_TILT": Spec("-0.22", -3.14, 3.14, 0.02, "Screen roll in radians"),
    "BINARY_DISK_SPEED": Spec("0.55", -4.0, 4.0, 0.05, "Disk rotation rate"),
    "BINARY_EXPOSURE": Spec("1.0", 0.0, 4.0, 0.05, "Plasma brightness"),
    "BINARY_BRIDGE_INTENSITY": Spec("0.85", 0.0, 3.0, 0.05, "Outer torus and inflow"),
    "BINARY_LENS_STRENGTH": Spec("1.0", 0.0, 3.0, 0.05, "Plate deflection"),
    "GW_STRENGTH": Spec("1.0", 0.0, 3.0, 0.05, "3-body spiral gravitational wave strain"),
    "GW_WAVELENGTH": Spec("0.22", 0.04, 2.0, 0.01, "Spiral spatial wavelength in window heights"),
    "NS_MASS": Spec("0.14", 0.01, 1.0, 0.01, "Pulsar lens mass"),
    "NS_RADIUS": Spec("0.16", 0.01, 1.0, 0.01, "Pulsar radius"),
    "NS_EXPOSURE": Spec("1.15", 0.0, 4.0, 0.05, "Pulsar brightness"),
    "NS_SPIN_SPEED": Spec("1.15", -10.0, 10.0, 0.05, "Pulsar angular speed"),
    "NS_BEAM_INTENSITY": Spec("0.52", 0.0, 3.0, 0.05, "Beam brightness"),
    "NS_BEAM_TILT": Spec("0.58", -3.14, 3.14, 0.02, "Beam tilt in radians"),
    "NS_BEAM_SPIRAL": Spec("0.55", -3.0, 3.0, 0.05, "Radians of lag per scene unit"),
    "NS_SHOCK_INTENSITY": Spec("0.45", 0.0, 3.0, 0.05, "Close flyby shimmer"),
    "JET_INTENSITY": Spec("0.38", 0.0, 3.0, 0.05, "Polar jet brightness"),
    "RELATIVISTIC_SHIFT_STRENGTH": Spec("1.0", 0.0, 2.0, 0.05, "Spectral shift gain"),
    "CURSOR_FEED_STRENGTH": Spec("1.0", 0.0, 3.0, 0.05, "Cursor feeding glow"),
    "CURSOR_DISPERSION": Spec("0.55", 0.0, 2.0, 0.05, "Cursor color separation"),
    "CURSOR_LENS_RADIUS_PX": Spec("96.0", 1.0, 500.0, 4.0, "Persistent lens extent in pixels"),
    "CURSOR_LENS_STRENGTH": Spec("1.0", 0.0, 3.0, 0.05, "Einstein deflection"),
    "CURSOR_GLIDE_SPEED": Spec("20.0", 1.0, 100.0, 1.0, "Exponential cursor lens glide rate in 1/s"),
    "CURSOR_SHADOW_STRENGTH": Spec("0.42", 0.0, 1.0, 0.02, "Exterior shadow depth"),
    "CURSOR_PHOTON_RIM": Spec("0.36", 0.0, 2.0, 0.02, "Warm edge sheen"),
    "JUMP_WAVE_DURATION": Spec("0.40", 0.05, 5.0, 0.05, "Wave lifetime in seconds"),
    "JUMP_WAVE_RADIUS_PX": Spec("145.0", 1.0, 600.0, 5.0, "Maximum wave radius in pixels"),
    "JUMP_WAVE_STRENGTH": Spec("1.0", 0.0, 3.0, 0.05, "Wave refraction"),
    "JUMP_DOPPLER_STRENGTH": Spec("0.55", 0.0, 2.0, 0.05, "Leading blue and trailing red tint"),
    "FOCUS_WAKE_STRENGTH": Spec("0.75", 0.0, 3.0, 0.05, "Refraction and warm rim on refocus"),
    "TEXT_LENS_PX": Spec("2.6", 0.0, 12.0, 0.1, "Maximum outward offset in pixels"),
    "HALO_RADIUS_PX": Spec("6.5", 0.5, 32.0, 0.5, "Outer moat radius in pixels"),
    "HALO_FLOOR": Spec("0.18", 0.0, 1.0, 0.01, "Minimum light transmission beside text"),
    "TEXT_STARLIGHT_STRENGTH": Spec("0.85", 0.0, 2.0, 0.05, "Reflected galaxy and plasma light"),
    "UNFOCUSED_DIM": Spec("0.82", 0.0, 1.0, 0.01, "Inactive background multiplier"),
    "UNFOCUSED_DESAT": Spec("0.45", 0.0, 1.0, 0.01, "Cool slate blend"),
    "PLATE_EXPOSURE": Spec("1.18", 0.0, 4.0, 0.02, "Archival image gain"),
    "PLATE_DRIFT_PX": Spec("0.0", 0.0, 10.0, 0.5, "Try 3–8 px. Above 10, glyph masks may show"),
    "PLATE_DRIFT_SPEED": Spec("0.05", 0.0, 1.0, 0.01, "Drift angular speed in rad/s"),
    "TYPE_TWINKLE_STRENGTH": Spec("0.75", 0.0, 3.0, 0.05, "Sparse starry twinkle gain"),
    "TYPE_STIR_STRENGTH": Spec("0.10", 0.0, 1.0, 0.01, "Gentle warm lift while typing continuously"),
    "TYPE_PULSE_DUR": Spec("0.90", 0.05, 5.0, 0.05, "Pulse duration in seconds"),
    "TYPE_LOCAL_RADIUS_PX": Spec("180.0", 1.0, 800.0, 5.0, "Local typing boost radius in pixels"),
    "AMBIENT_TWINKLE": Spec("0.35", 0.0, 2.0, 0.05, "Continuous scintillation"),
    "SPIKE_BREATHE_STRENGTH": Spec("0.32", 0.0, 2.0, 0.05, "Brightest diffraction highlights"),
    "FORE_DUST_INTENSITY": Spec("0.22", 0.0, 2.0, 0.02, "Foreground mote gain"),
    "FORE_DUST_SPEED": Spec("0.015", 0.0, 0.5, 0.001, "Parallax drift in cells/s"),
}


def scalar(raw):
    raw = raw.strip()
    if len(raw) > 64 or not re.fullmatch(NUMBER, raw):
        raise ValueError("Expected a finite number")
    try:
        value = Decimal(raw)
    except InvalidOperation as error:
        raise ValueError("Invalid number") from error
    if value and not -37 <= value.adjusted() <= 37:
        raise ValueError("Outside GLSL float range")
    return value if value else Decimal(0)


def literal(value):
    s = format(value, "f")
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s if "." in s else s + ".0"


@dataclass
class Knob:
    name: str
    kind: str
    raw: str
    spec: Spec
    description: str

    @property
    def values(self):
        return [scalar(n) for n in re.findall(NUMBER, self.raw)]

    def validate(self, raw):
        raw = raw.strip()
        if self.kind == "switch":
            if raw not in ("0", "1"):
                raise ValueError("Expected 0 or 1")
            return raw
        if self.kind == "vec2":
            if re.fullmatch(VECTOR, raw):
                raw = raw[raw.index("(")+1:-1]
            parts = raw.split(",")
            if len(parts) != 2:
                raise ValueError("Expected x, y or vec2(x, y)")
        else:
            parts = [raw]
        values = [scalar(part) for part in parts]
        lo, hi = self.spec.low, self.spec.high
        if any(not Decimal(str(lo)) <= v <= Decimal(str(hi)) for v in values):
            raise ValueError(f"{self.name} must be in [{lo}, {hi}]")
        if raw == self.spec.default and re.fullmatch(r"-?[0-9]+[.][0-9]+", raw):
            return raw
        if self.kind == "float":
            return literal(values[0])
        # Keep even unusual spacing inside the constructor.
        numbers = iter(map(literal, values))
        return re.sub(NUMBER, lambda _: next(numbers), self.raw)


def parse(source, inferred):
    knobs = {}
    for match in DEFINE.finditer(source):
        name, raw, comment = match.groups()
        switch = name.startswith("ENABLE_") and raw in ("0", "1")
        kind = "switch" if switch else "vec2" if raw.startswith("vec2") else "float"
        if name not in SPECS and name not in inferred:
            size = max(abs(scalar(n)) for n in re.findall(NUMBER, raw))
            scale = float(size or 1)
            bounds = (0, 1, 1) if switch else (-2*scale, 2*scale, scale/20)
            inferred[name] = Spec(raw, *bounds, name.replace("_", " ").capitalize())
        spec = SPECS[name] if name in SPECS else inferred[name]
        knobs[name] = Knob(name, kind, raw, spec, (comment or "").strip() or spec.description)
    return knobs


class Shader:
    def __init__(self):
        self.inferred = {}

    def read(self):
        self.source = SHADER.read_bytes().decode()
        self.knobs = parse(self.source, self.inferred)
        return self.knobs

    def save(self, updates):
        # Re-read so edits to other definitions and comments survive.
        knobs = self.read()
        replacements = {}
        for name, raw in updates.items():
            if name not in knobs:
                raise ValueError(f"Unknown shader knob: {name}")
            replacements[name] = knobs[name].validate(raw)

        def replace(match):
            if match[1] not in replacements:
                return match[0]
            start, end = match.span(2)
            return self.source[match.start():start] + replacements[match[1]] + self.source[end:match.end()]

        source = DEFINE.sub(replace, self.source)
        if source != self.source:
            power.save(SHADER, source)
        return replacements
