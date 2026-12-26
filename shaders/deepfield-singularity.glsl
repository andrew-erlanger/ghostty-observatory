// Euclid Perseus Cluster • Ghostty 1.3.1
// Feature switches
#define ENABLE_BINARY_BH 1          // Trinary orbit, plasma and lensing
#define ENABLE_NEUTRON_STAR 1
#define ENABLE_BH_JETS 1
#define ENABLE_RELATIVISTIC_SHIFT 1
#define ENABLE_CURSOR_SINGULARITY 1 // Cursor lens, horizon and jump wave
#define ENABLE_TEXT_LENS 1          // Bend the plate away from glyphs
#define ENABLE_TYPING_TWINKLE 1     // Cursor-change sparkle pulses
#define ENABLE_FORE_DUST 1          // Drifting foreground motes
#define ENABLE_FOCUS_WAKE 1         // Focus ripple and inactive slate tint
#define ENABLE_GRAV_WAVES 1         // 3-body spiral & cursor quadrupolar waves
#define ENABLE_HOTSPOT_FLARES 1     // Kerr BH1 inner-ISCO magnetic reconnection flares
#define ENABLE_UNFOCUSED_FASTPATH 1 // Skip heavy cosmic passes on unfocused splits

// Trinary system
#define BINARY_POS vec2(0.76, 0.62) // Screen UV, bottom-left origin
#define BINARY_SCALE 0.21           // Size in window heights
#define BH1_MASS 0.62               // Primary lens scale
#define BH1_RADIUS 0.62             // Primary capture radius
#define BH1_SPIN 0.92               // Prograde Kerr, range -0.98 to 0.98
#define BH1_FLARE_INTENSITY 0.85    // Peak inner-ISCO hot-spot brightness
#define BH1_FLARE_PERIOD 16.0       // Average hot-spot flare cycle period in seconds
#define BH2_MASS 0.38               // Secondary Schwarzschild lens scale
#define BH2_RADIUS 0.38             // Secondary capture radius
#define BH2_SPIN 0.0                // Schwarzschild at zero
#define BINARY_SEPARATION 3.85      // Scale relative to the verified 3.85 reference
#define BINARY_ORBIT_SPEED 0.14     // Angular speed in rad/s
#define BINARY_INCLINATION 0.30     // Camera elevation in radians
#define BINARY_TILT -0.22           // Screen roll in radians
#define BINARY_DISK_SPEED 0.55      // Disk rotation rate
#define BINARY_EXPOSURE 1.0         // Plasma brightness
#define BINARY_BRIDGE_INTENSITY 0.85 // Outer torus and inflow
#define BINARY_LENS_STRENGTH 1.0    // Plate deflection
#define GW_STRENGTH 1.0             // 3-body spiral gravitational wave strain
#define GW_WAVELENGTH 0.22          // Spiral spatial wavelength in window heights

// Pulsar, primary jets and spectral transfer
#define NS_MASS 0.14
#define NS_RADIUS 0.16
#define NS_EXPOSURE 1.15
#define NS_SPIN_SPEED 1.15
#define NS_BEAM_INTENSITY 0.52
#define NS_BEAM_TILT 0.58
#define NS_BEAM_SPIRAL 0.55         // Radians of lag per scene unit
#define NS_SHOCK_INTENSITY 0.45     // Close flyby shimmer
#define JET_INTENSITY 0.38
#define RELATIVISTIC_SHIFT_STRENGTH 1.0

// Cursor
#define CURSOR_FEED_STRENGTH 1.0
#define CURSOR_DISPERSION 0.55
#define CURSOR_LENS_RADIUS_PX 96.0  // Persistent lens extent in pixels
#define CURSOR_LENS_STRENGTH 1.0    // Einstein deflection
#define CURSOR_GLIDE_SPEED 20.0     // Exponential cursor lens glide rate in 1/s
#define CURSOR_SHADOW_STRENGTH 0.42 // Exterior shadow depth
#define CURSOR_PHOTON_RIM 0.36      // Warm edge sheen
#define JUMP_WAVE_DURATION 0.40     // Wave lifetime in seconds
#define JUMP_WAVE_RADIUS_PX 145.0   // Maximum wave radius in pixels
#define JUMP_WAVE_STRENGTH 1.0      // Wave refraction
#define JUMP_DOPPLER_STRENGTH 0.55  // Leading blue and trailing red tint
#define FOCUS_WAKE_STRENGTH 0.75    // Refraction and warm rim on refocus

// Typography
#define TEXT_LENS_PX 2.6             // Maximum outward offset in pixels
#define HALO_RADIUS_PX 6.5           // Outer moat radius in pixels
#define HALO_FLOOR 0.18              // Minimum light transmission beside text
#define TEXT_STARLIGHT_STRENGTH 0.85 // Reflected galaxy and plasma light
#define UNFOCUSED_DIM 0.82           // Inactive background multiplier
#define UNFOCUSED_DESAT 0.45         // Cool slate blend

// Plate and foreground
#define PLATE_EXPOSURE 1.18          // Archival image gain
#define PLATE_DRIFT_PX 0.0           // Try 3–8 px. Above 10, glyph masks may show
#define PLATE_DRIFT_SPEED 0.05       // Drift angular speed in rad/s
#define TYPE_TWINKLE_STRENGTH 0.75   // Sparse starry twinkle gain
#define TYPE_STIR_STRENGTH 0.10      // Gentle warm lift while typing continuously
#define TYPE_PULSE_DUR 0.90          // Pulse duration in seconds
#define TYPE_LOCAL_RADIUS_PX 180.0   // Local typing boost radius in pixels
#define AMBIENT_TWINKLE 0.35         // Continuous scintillation
#define SPIKE_BREATHE_STRENGTH 0.32  // Brightest diffraction highlights
#define FORE_DUST_INTENSITY 0.22     // Foreground mote gain
#define FORE_DUST_SPEED 0.015        // Parallax drift in cells/s

const vec3 vacuum = vec3(0.03137255);
const vec3 ivory = vec3(1.00, 0.89, 0.72);
const vec3 ice = vec3(0.86, 0.93, 1.00);

float peakRGB(vec3 c) { return max(c.r, max(c.g, c.b)); }
float minRGB(vec3 c) { return min(c.r, min(c.g, c.b)); }
float luma(vec3 c) { return dot(c, vec3(0.2126, 0.7152, 0.0722)); }
float square(float x) { return x * x; }
vec2 rotate2(vec2 v, float a) {
    float c = cos(a), s = sin(a);
    return mat2(c, s, -s, c) * v;
}

float hash21(vec2 p) {
    vec3 q = fract(p.xyx * vec3(0.1031, 0.1030, 0.0973));
    q += dot(q, q.yzx + 33.33);
    return fract((q.x + q.y) * q.z);
}

vec3 sampleBgSafe(vec2 uv, vec3 fallbackRgb, bool isLight) {
    vec3 s = textureLod(iChannel0, clamp(uv, vec2(0.001), vec2(0.999)), 0.0).rgb;
    float clean = isLight ? smoothstep(0.56, 0.64, minRGB(s))
                          : 1.0 - smoothstep(0.37, 0.43, peakRGB(s));
    return mix(fallbackRgb, s, clean);
}

struct Halo {
    float textCoverage;
    vec2 textGrad;
    vec3 neighborBgRgb;
    float neighborBgLuma;
    float localVariance;
};

void haloTap(vec2 uv, vec2 dir, vec2 tapScale, vec3 center, inout Halo h, inout float count, bool isLight) {
    vec2 tap = clamp(uv + dir * tapScale, vec2(0), vec2(1));
    vec3 c = textureLod(iChannel0, tap, 0.0).rgb;
    float p = peakRGB(c);
    float m = minRGB(c);
    float mass = isLight ? (1.0 - smoothstep(0.45, 0.62, m)) * 3.2
                         : smoothstep(0.39, 0.50, p) * 3.2;
    h.textCoverage += mass;
    h.textGrad -= dir * mass;
    float clean = isLight ? step(0.64, m) : step(p, 0.37);
    h.neighborBgRgb += clean * c;
    h.localVariance += clean * dot(c - center, c - center);
    count += clean;
}

Halo scanHalo(vec2 uv, vec2 res, vec3 center, bool isLight) {
    const float k = 0.70710678;
    vec2 tapScale = (0.85 * HALO_RADIUS_PX) / res;
    Halo h = Halo(0.0, vec2(0), vec3(0), 0.0, 0.0);
    float count = 0.0;
    haloTap(uv, vec2( k,  k), tapScale, center, h, count, isLight);
    haloTap(uv, vec2(-k,  k), tapScale, center, h, count, isLight);
    haloTap(uv, vec2( k, -k), tapScale, center, h, count, isLight);
    haloTap(uv, vec2(-k, -k), tapScale, center, h, count, isLight);
    float inv = 1.0 / max(count, 1.0);
    h.neighborBgRgb = count > 0.0 ? h.neighborBgRgb * inv : iBackgroundColor;
    h.neighborBgLuma = count > 0.0 ? luma(h.neighborBgRgb) : luma(center);
    h.localVariance *= inv;
    return h;
}

vec3 backgroundFallback(vec3 rgb, float isText, Halo h, bool isLight) {
    if (isLight) return isText > 0.01 || minRGB(rgb) < 0.62 ? h.neighborBgRgb : rgb;
    return isText > 0.01 || peakRGB(rgb) > 0.39 ? h.neighborBgRgb : rgb;
}

float typingEnvelope(float sinceType) {
    if (iFocus > 0 && iTimeCursorChange > 0.0 && sinceType < TYPE_PULSE_DUR)
        return smoothstep(0.0, 0.065, sinceType) * exp(-sinceType * 2.5)
             * (1.0 - smoothstep(TYPE_PULSE_DUR * 0.78, TYPE_PULSE_DUR, sinceType));
    return 0.0;
}

// Move energy one channel at a time, then restore perceived brightness.
float spectralFactor(float g) {
#if ENABLE_RELATIVISTIC_SHIFT
    return clamp(1.0 + (g - 1.0) * RELATIVISTIC_SHIFT_STRENGTH, 0.35, 1.85);
#else
    return 1.0;
#endif
}

vec3 shiftWavelength(vec3 rgb, float g) {
#if ENABLE_RELATIVISTIC_SHIFT
    float delta = spectralFactor(g) - 1.0;
    float t = min(1.0, 1.65 * abs(delta));
    vec3 ordered = delta < 0.0 ? rgb : rgb.bgr;
    vec3 shifted = ordered * vec3(1.0, 1.0 - 0.67*t, 1.0 - 0.88*t)
                 + vec3(ordered.g, ordered.b, 0.0) * (0.62*t)
                 + vec3(ordered.b, 0.0, 0.0) * (0.38*t*t);
    shifted = delta < 0.0 ? shifted : shifted.bgr;
    return shifted * ((luma(rgb) + 1e-6) / (luma(shifted) + 1e-6));
#else
    return rgb;
#endif
}

// On a negative, expose and shift the absorbed light relative to bare paper.
vec3 exposePlate(vec3 rgb, vec3 ground, bool isLight) {
    if (isLight) return max(ground - (ground - rgb) * PLATE_EXPOSURE, vec3(0.0));
    return rgb * PLATE_EXPOSURE;
}

vec3 shiftPlate(vec3 rgb, float g, vec3 ground, bool isLight) {
    if (isLight) return ground - shiftWavelength(max(ground - rgb, vec3(0.0)), g);
    return shiftWavelength(rgb, g);
}

// Return false inside the cursor so the original composite survives intact.
bool cursorOptics(vec2 delta, vec2 curCenter, float age, float pulse,
                  inout vec2 offset, out float gain, out vec3 rim, out float cursorG,
                  out vec2 dispersion, vec3 ground, bool isLight) {
    gain = 1.0;
    rim = vec3(0);
    cursorG = 1.0;
    dispersion = vec2(0);
#if ENABLE_CURSOR_SINGULARITY
    if (iFocus > 0 && iCurrentCursor.z > 0.0 && iCurrentCursor.w > 0.0) {
        vec2 halfSize = 0.5 * iCurrentCursor.zw;
        vec2 q = abs(delta) - halfSize;
        float dBox = length(max(q, vec2(0))) + min(max(q.x, q.y), 0.0);
        if (dBox <= 0.0) return false;

        // Only the lens glides. The horizon and rim stay on the active cell.
        vec2 prevCenter = iPreviousCursor.xy + vec2(0.5, -0.5) * iPreviousCursor.zw;
        vec2 jump = curCenter - prevCenter;
        float travel = length(jump);
        bool validMove = iTimeCursorChange > 0.0 && iPreviousCursor.z > 0.0 && iPreviousCursor.w > 0.0
                      && travel > 0.5 && travel < 0.85 * length(iResolution.xy);
        vec2 lensCenter = curCenter;
        if (validMove) {
            float glide = iTimeDelta > 0.12 ? 1.0 : 1.0 - exp(-age * max(CURSOR_GLIDE_SPEED, 1.0));
            lensCenter = mix(prevCenter, curCenter, glide);
        }
        vec2 lensDelta = (curCenter + delta) - lensCenter;
        float rLens = length(lensDelta);
        vec2 dirLens = lensDelta / max(rLens, 1e-4);
        float radius = max(CURSOR_LENS_RADIUS_PX, 1e-4);
        float taper = (1.0 - smoothstep(0.38 * radius, radius, rLens)) * smoothstep(0.0, 2.0, dBox);
        float bend = CURSOR_LENS_STRENGTH * taper * square(0.34 * radius)
                   / max(dot(lensDelta, lensDelta) + square(0.12 * radius), 1e-4);
        offset -= lensDelta * bend;
        float arc = exp(-square((bend - 1.0) * 3.8));
        cursorG -= taper * CURSOR_LENS_STRENGTH * (0.09 * exp(-0.12*dBox) + 0.07 * arc);
#if ENABLE_RELATIVISTIC_SHIFT
        dispersion = dirLens * arc * CURSOR_DISPERSION * RELATIVISTIC_SHIFT_STRENGTH / iResolution.xy;
#endif
        gain -= (isLight ? 0.14 * CURSOR_SHADOW_STRENGTH : CURSOR_SHADOW_STRENGTH) * exp(-square(dBox * 0.31));
        if (dBox < 5.0) {
            vec2 c = curCenter / iResolution.xy;
            vec2 gap = (halfSize + 2.0) / iResolution.xy;
            vec3 feed = 0.25 * (sampleBgSafe(c + vec2(gap.x,0), ground, isLight)
                             + sampleBgSafe(c - vec2(gap.x,0), ground, isLight)
                             + sampleBgSafe(c + vec2(0,gap.y), ground, isLight)
                             + sampleBgSafe(c - vec2(0,gap.y), ground, isLight));
            if (isLight) {
                vec3 inkFeed = max(ground - feed, vec3(0.0));
                float flux = CURSOR_FEED_STRENGTH * smoothstep(0.03, 0.15, peakRGB(inkFeed));
                vec3 inkDir = inkFeed / max(peakRGB(inkFeed), 1e-4);
                rim = mix(vec3(0.28, 0.20, 0.10), inkDir * 0.36, min(flux * 2.0, 1.0)) * CURSOR_PHOTON_RIM
                    * (0.55 + 0.22 * pulse + flux) * exp(-square((dBox - 0.85) / 1.08));
            } else {
                float flux = CURSOR_FEED_STRENGTH * smoothstep(0.04, 0.14, peakRGB(feed));
                vec3 hue = feed / max(peakRGB(feed), 1e-4);
                rim = mix(ivory, hue, min(flux * 2.0, 1.0)) * CURSOR_PHOTON_RIM
                    * (0.55 + 0.22 * pulse + flux) * exp(-square((dBox - 0.85) / 1.08));
            }
        }

        float r = length(delta);
        vec2 dir = delta / max(r, 1e-4);
        float cellW = max(iCurrentCursor.z, 1.0);
#if ENABLE_GRAV_WAVES
        if (validMove && age > 0.0) {
            bool isJump = travel > 1.5 * cellW;
            float dur = isJump ? JUMP_WAVE_DURATION : 0.24;
            float maxR = isJump ? JUMP_WAVE_RADIUS_PX : 68.0;
            float amp = isJump ? 1.0 : 0.28;
            if (age < dur) {
                float t = age / max(dur, 1e-4);
                float rWave = t * maxR;
                float widthScale = isJump ? 0.085 : 0.11;
                float envW = exp(-square((r - rWave) * widthScale))
                           * smoothstep(0.0, 0.09, t) * (1.0 - smoothstep(0.42, 1.0, t))
                           * smoothstep(0.0, 2.5, dBox);
                vec2 jDir = jump / travel;
                float cosA = dot(dir, jDir);
                float sinA = dir.x * jDir.y - dir.y * jDir.x;
                float cos2 = 2.0 * cosA * cosA - 1.0;
                float sin2 = 2.0 * sinA * cosA;
                vec2 eT = vec2(-dir.y, dir.x);
                float phaseW = (r - rWave) * 0.22;
                float oscPlus = cos(phaseW);
                float oscCross = sin(phaseW);
                offset += (dir * (cos2 * oscPlus * 0.65) + eT * (sin2 * oscCross * 1.15))
                        * (8.0 * amp * envW * JUMP_WAVE_STRENGTH);
                cursorG += 0.52 * cosA * (0.65 + 0.35 * oscPlus) * amp * envW * JUMP_DOPPLER_STRENGTH;
            }
        }
#else
        if (validMove && travel > 1.5 * cellW && age > 0.0 && age < JUMP_WAVE_DURATION) {
            float t = age / max(JUMP_WAVE_DURATION, 1e-4);
            float wave = exp(-square((r - t * JUMP_WAVE_RADIUS_PX) * 0.35))
                       * smoothstep(0.0, 0.09, t) * (1.0 - smoothstep(0.42, 1.0, t));
            offset += 8.0 * dir * wave * JUMP_WAVE_STRENGTH;
            cursorG += 0.52 * dot(dir, jump / travel) * wave * JUMP_DOPPLER_STRENGTH;
        }
#endif
    }
#endif
    return true;
}

#if ENABLE_TYPING_TWINKLE
void sparkleBand(vec2 px, float scale, float weight, float lo, float hi,
                 vec2 seed, float pulse,
                 inout float breath, inout float flash, inout float glint) {
    vec2 cell = floor(px / scale);
    float id = hash21(cell);
    breath += weight * sin(iTime * (0.68 + 1.3 * id) + 6.283185 * id);
    if (pulse > 0.0) {
        float h = hash21(cell + seed);
        float fire = smoothstep(lo, hi, h) * weight;
        if (fire > 0.0) {
            float shimmer = 0.55 + 0.45 * sin(iTime * (4.5 + 5.5 * id) + 6.283185 * id);
            float f = fire * shimmer;
            float rad = length(px - (cell + 0.5) * scale) / scale;
            float core = 1.0 - smoothstep(0.08, 0.55, rad);
            flash = max(flash, f);
            glint = max(glint, f * core);
        }
    }
}

vec3 scintillation(vec2 px, vec3 bgRgb, float neighborBgLuma, float pulse, float distancePx,
                   vec3 paperGround, bool isLight) {
    float peakBg = peakRGB(bgRgb);
    float localPeak = luma(bgRgb) - neighborBgLuma;
    float inkDepth = max(0.0, luma(paperGround) - luma(bgRgb));
    float localInk = max(0.0, neighborBgLuma - luma(bgRgb));
    if (isLight ? (inkDepth < 0.025 || localInk <= 0.008)
                : (peakBg < 0.055 || localPeak <= 0.008)) return vec3(0);
    float starMask = smoothstep(0.008, 0.048, isLight ? localInk : localPeak);
    vec2 seed = iCurrentCursor.xy + floor(iTimeCursorChange * 30.0) * vec2(1.7, 3.1);
    float localBoost = 1.0 - smoothstep(0.0, max(TYPE_LOCAL_RADIUS_PX, 1e-4), distancePx);
    float breath = 0.0, flash = 0.0, glint = 0.0;
    sparkleBand(px, 14.0, 1.00, 0.986, 0.9990, seed, pulse, breath, flash, glint);
    sparkleBand(px, 34.0, 0.65, 0.990, 0.9995, seed, pulse, breath, flash, glint);
    if (isLight) {
        vec3 inkAbs = mix(vec3(0.10, 0.17, 0.24), vec3(0.24, 0.16, 0.06),
                          smoothstep(-0.03, 0.03, bgRgb.b - bgRgb.r));
        float spikes = smoothstep(0.18, 0.27, inkDepth);
        vec3 inkColor = max(paperGround - bgRgb, vec3(0.0));
        vec3 flare = 0.85 * inkColor * flash + 0.11 * inkAbs * glint;
        return -starMask * (flare * pulse * TYPE_TWINKLE_STRENGTH * (1.0 + 0.25 * localBoost)
             + localInk * breath * (0.25 * AMBIENT_TWINKLE + spikes * SPIKE_BREATHE_STRENGTH));
    }
    vec3 tint = mix(ice, ivory, smoothstep(-0.04, 0.04, bgRgb.r - bgRgb.b));
    float spikes = smoothstep(0.29, 0.35, peakBg);
    vec3 flare = 0.95 * bgRgb * flash + 0.09 * tint * glint;
    return starMask * (flare * pulse * TYPE_TWINKLE_STRENGTH * (1.0 + 0.25 * localBoost)
         + localPeak * breath * (0.25 * AMBIENT_TWINKLE + spikes * SPIKE_BREATHE_STRENGTH));
}
#endif

#if ENABLE_BINARY_BH
float valueNoise(vec2 p) {
    vec2 a = floor(p), f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(mix(hash21(a), hash21(a + vec2(1,0)), f.x),
               mix(hash21(a + vec2(0,1)), hash21(a + vec2(1)), f.x), f.y);
}

float filaments(vec2 p) {
    return 0.65 * valueNoise(p) + 0.35 * valueNoise(p * 2.13 + vec2(7.1, -4.3));
}

// Chaotic 3-body N-body Fourier orbit (M1=0.62, M2=0.38, M3=0.14, 12 harmonics)
// Verified invariants: min_d12=3.139, min_d13=2.491, min_d23=2.119, max_r=3.874, RMS=0.1029
// Eclipses: BH1 impact b=0.092 @ phi=1.47, BH2 impact b=0.036 @ phi=0.59; flybys=3, NS speed ratio=1.57x
const float ORBIT_REF_SEP = 3.85000; // Default BINARY_SEPARATION gives 1.0x exact verified orbit (mean d12=3.588)
const float ORBIT_OMEGA_SCALE = 0.598399; // ~75s period at BINARY_ORBIT_SPEED=0.14
const vec3 BH1_F_A0 = vec3(-0.283490, +0.077090, -0.017229);
const vec3 BH1_F_COS[12] = vec3[12](
    vec3(-1.569387, +0.566140, -0.486260),
    vec3(+0.101442, +0.012537, +0.077341),
    vec3(+0.017967, +0.022288, -0.020841),
    vec3(+0.005476, +0.030636, -0.005170),
    vec3(+0.006484, +0.020817, -0.004282),
    vec3(+0.005575, +0.014330, -0.006119),
    vec3(+0.003161, +0.010375, -0.004675),
    vec3(+0.002108, +0.006166, -0.002812),
    vec3(+0.001061, +0.002873, -0.002162),
    vec3(+0.000160, +0.000645, -0.001292),
    vec3(-0.000275, -0.000815, -0.000562),
    vec3(-0.000506, -0.001550, -0.000135)
);
const vec3 BH1_F_SIN[12] = vec3[12](
    vec3(+0.662946, +0.093069, -0.664379),
    vec3(-0.078389, -0.072507, +0.066263),
    vec3(-0.017887, -0.015806, -0.007156),
    vec3(+0.000009, -0.008993, +0.014281),
    vec3(+0.002706, -0.001664, +0.004112),
    vec3(+0.000080, +0.004655, +0.000584),
    vec3(+0.002103, +0.006618, +0.000094),
    vec3(+0.002632, +0.006968, -0.001156),
    vec3(+0.002249, +0.006751, -0.001655),
    vec3(+0.001852, +0.005679, -0.001590),
    vec3(+0.001463, +0.004244, -0.001467),
    vec3(+0.000964, +0.002867, -0.001228)
);
const vec3 BH2_F_A0 = vec3(+0.426702, +0.038187, +0.155471);
const vec3 BH2_F_COS[12] = vec3[12](
    vec3(+1.606739, -0.140854, +0.989667),
    vec3(-0.178399, -0.093062, -0.108239),
    vec3(-0.048758, -0.040184, +0.017093),
    vec3(-0.029018, -0.055641, +0.001482),
    vec3(-0.022746, -0.034538, +0.007867),
    vec3(-0.012913, -0.027352, +0.000337),
    vec3(-0.008290, -0.017085, +0.003939),
    vec3(-0.003467, -0.009798, +0.001389),
    vec3(-0.000503, -0.004100, +0.002275),
    vec3(+0.001548, +0.000083, +0.001158),
    vec3(+0.002567, +0.002265, +0.001221),
    vec3(+0.002790, +0.003481, +0.000628)
);
const vec3 BH2_F_SIN[12] = vec3[12](
    vec3(-0.998898, -0.235137, +2.331408),
    vec3(+0.125001, +0.078485, -0.149599),
    vec3(+0.005684, +0.000631, +0.015752),
    vec3(-0.005238, +0.008945, -0.014283),
    vec3(-0.006547, -0.009885, -0.002947),
    vec3(-0.009385, -0.009264, -0.004999),
    vec3(-0.009514, -0.015175, -0.002021),
    vec3(-0.009524, -0.013187, -0.001355),
    vec3(-0.007547, -0.012994, -0.000485),
    vec3(-0.005998, -0.009863, +0.000203),
    vec3(-0.003863, -0.007511, +0.000353),
    vec3(-0.002266, -0.004639, +0.000669)
);

void orbit(out vec3 p1, out vec3 p2, out vec3 p3, out vec3 v1, out vec3 v2, out vec3 v3) {
    float omega = BINARY_ORBIT_SPEED * ORBIT_OMEGA_SCALE;
    float phi = iTime * omega;
    float scale = BINARY_SEPARATION / ORBIT_REF_SEP;
    p1 = BH1_F_A0;
    p2 = BH2_F_A0;
    v1 = v2 = vec3(0);
    // Complex multiplication advances the harmonic with one sin/cos pair.
    vec2 base = vec2(cos(phi), sin(phi)), phase = base;
    for (int j = 0; j < 12; ++j) {
        float c = phase.x, s = phase.y;
        p1 += BH1_F_COS[j]*c + BH1_F_SIN[j]*s;
        p2 += BH2_F_COS[j]*c + BH2_F_SIN[j]*s;
        v1 += float(j+1) * (BH1_F_SIN[j]*c - BH1_F_COS[j]*s);
        v2 += float(j+1) * (BH2_F_SIN[j]*c - BH2_F_COS[j]*s);
        phase = base*c + vec2(-base.y, base.x)*s;
    }
    p1 *= scale;
    p2 *= scale;
    v1 *= scale * omega;
    v2 *= scale * omega;
    // Fixed fit weights are independent of the optical lens settings.
    p3 = -(0.62*p1 + 0.38*p2) / 0.14;
    v3 = -(0.62*v1 + 0.38*v2) / 0.14;
}

float bendBody(vec3 v, vec3 rd, float mass, inout vec3 acc, out float invR) {
    float r2 = dot(v,v) + 1e-4;
    invR = inversesqrt(r2);
    float invR2 = invR * invR;
    float invR5 = invR2 * invR2 * invR;
    float proj = dot(v,rd);
    float b2 = max(r2 - proj * proj, 0.0);
    vec3 perp = proj * rd - v;
    acc += (1.5 * mass * b2 * invR5) * perp;
    return r2 * invR;
}

// Backward camera rays need positive coupling for the retrograde (+x) offset.
// Stronger weak-field coefficients pinch the prograde limb near capture.
vec3 frameBend(vec3 r, vec3 rd, float invR, float mass, float spinA) {
    vec3 rHat = r * invR;
    vec3 field = (3.0 * rHat.y * rHat - vec3(0.0, 1.0, 0.0))
               * (spinA * mass * mass * invR * invR * invR);
    return 0.62 * cross(rd, field);
}

float doppler(vec3 velocity, vec3 rd) {
    float beta = clamp(-dot(velocity, rd), -0.56, 0.56);
    return inversesqrt((1.0 - beta) / (1.0 + beta));
}

float beaming(float g) {
    g = clamp(g, 0.35, 1.85);
    return g*g*(g*inversesqrt(g));
}

// Artistic visible-band temperature ramp. Hot plasma saturates to blue-white.
vec3 thermal(float temp) {
    vec3 c = mix(vec3(0.46,0.09,0.05), vec3(1.0,0.51,0.21), smoothstep(0.14,0.63,temp));
    c = mix(c, ivory, smoothstep(0.60,0.96,temp));
    return mix(c, vec3(0.80,0.91,1.0), smoothstep(0.95,1.24,temp));
}

void diskCrossing(vec3 ro, vec3 nextPos, vec3 rd, vec3 center, vec3 vel,
                  float scale, float spinA, float stir, bool outerDisk, float flowAngle, vec3 nsPos, float grav,
                  inout vec3 light, inout float trans) {
    float dy = nextPos.y - ro.y;
    if ((ro.y - center.y)*(nextPos.y - center.y) > 0.0 || abs(dy) < 1e-6) return;
    vec3 hit = mix(ro, nextPos, (center.y - ro.y) / dy);
    vec2 plane = (hit.xz - center.xz) / max(scale, 1e-4);
    float r2 = dot(plane,plane) + 1e-6;
    float invR = inversesqrt(r2), u = r2 * invR;
    float density, heat;
    float uIsco = 1.42;
    if (outerDisk) {
        if (u < 0.24 || u > 1.75) return;
        float torus = smoothstep(0.93,1.24,u) * (1.0 - smoothstep(1.30,1.75,u));
        vec2 flow = rotate2(plane, -flowAngle + 1.15*(u - 0.50));
        float stream = exp(-square(flow.y / (0.035 + 0.06*u)))
                     * smoothstep(0.24,0.46,u) * (1.0 - smoothstep(0.98,1.38,u));
        density = BINARY_BRIDGE_INTENSITY * (0.24*torus + 0.64*stream);
        heat = 0.48 - 0.14*u + 0.18*stream;
    } else {
        uIsco = spinA >= 0.0 ? mix(1.42, 0.96, clamp(spinA, 0.0, 0.98))
                             : mix(1.42, 1.85, clamp(-spinA, 0.0, 0.98));
        float plungeFrac = clamp((u - 0.72*uIsco) / (0.45*uIsco), 0.06, 1.0);
        grav *= plungeFrac * inversesqrt(plungeFrac);
        density = smoothstep(0.76*uIsco, 1.12*uIsco, u) * (1.0 - smoothstep(1.55,2.85,u));
        heat = 0.36 + 0.78 * (1.0 - smoothstep(1.15,2.85,u));
    }
    if (density < 0.001) return;
    float logR = log(u);
    float phase = 2.8*logR - iTime*BINARY_DISK_SPEED*0.56/max(scale,0.01);
    float n = filaments(rotate2(plane*invR,phase)*2.6 + logR*vec2(8.5,-5.0));
    vec3 tangent = vec3(plane.y,0,-plane.x)*invR;
    float speed = (outerDisk ? 0.18 : 0.50) * inversesqrt(u) * sign(BINARY_DISK_SPEED);
    float g = grav * doppler(vel + speed*tangent, rd);
    vec3 color = thermal(heat * spectralFactor(g));
#if ENABLE_NEUTRON_STAR
    if (!outerDisk) {
        vec3 toNS = nsPos - hit;
        float facing = smoothstep(0.0,1.0,dot(plane*invR,toNS.xz));
        color += ice * (1.6*facing / (1.0 + dot(toNS,toNS)));
    }
#endif
    float alpha = 1.0 - exp(-density * (0.32 + 1.7*n));
    float glow = 0.10 + 1.65 * square(smoothstep(0.14,0.91,n));
    light += trans * alpha * glow * (1.0 + 0.35 * stir) * heat * color * beaming(g);
#if ENABLE_HOTSPOT_FLARES
    if (!outerDisk && abs(spinA) > 0.05 && BH1_FLARE_INTENSITY > 0.001) {
        float period = max(BH1_FLARE_PERIOD, 4.0);
        float cycleId = floor(iTime / period);
        float cycleT = fract(iTime / period);
        if (cycleT > 0.38 && cycleT < 0.94) {
            float fAge = (cycleT - 0.38) / 0.56;
            float env = smoothstep(0.0, 0.14, fAge) * (1.0 - smoothstep(0.45, 1.0, fAge));
            float rSpot = uIsco * mix(1.08, 1.38, hash21(vec2(cycleId, 3.7)));
            // Negative sign aligns orbital azimuth with tangent = vec3(plane.y, 0, -plane.x)
            float spotAngle = hash21(vec2(cycleId, 9.1)) * 6.2831853
                            - fAge * period * 0.56 * 2.2 * sign(BINARY_DISK_SPEED);
            float sigmaPhi = 0.22 + 0.55 * fAge;
            float sigmaR = 0.16 + 0.10 * fAge;
            vec2 spotDir = vec2(cos(spotAngle), sin(spotAngle));
            float dCos = dot(plane * invR, spotDir);
            float dPhi2 = max(0.0, 2.0 * (1.0 - dCos));
            float dR = (u - rSpot) / sigmaR;
            float spot = env * exp(-0.5 * (dR * dR + dPhi2 / square(sigmaPhi)));
            light += trans * thermal(1.18 * spectralFactor(g)) * beaming(g) * spot * BH1_FLARE_INTENSITY * 1.45;
        }
    }
#endif
    trans *= 1.0 - alpha;
}

// Both poles share the same outward travel coordinate.
float wisps(vec3 q, vec3 axis, float aperture, float extent, float speed) {
    float z = dot(q,axis), h = abs(z);
    vec3 radial = q - z*axis;
    float rho2 = dot(radial,radial) / square(0.055 + h*aperture);
    if (rho2 > 5.0 || h >= extent) return 0.0;
    float flow = filaments(vec2(4.0*rho2 + radial.x*6.0, h*3.2 - iTime*speed));
    return exp(-rho2) * (0.12 + flow*flow) * (1.0 - smoothstep(0.0,extent,h));
}

vec3 trinaryScene(vec2 pBin, vec2 res, vec2 uvBase, vec3 bgLensedBase,
                  vec3 sceneBg, vec3 sparkle, float cursorG, float stir,
                  vec3 paperGround, bool isLight,
                  out vec3 plasmaLight, out float binaryAlpha) {
    binaryAlpha = 0.0;
    plasmaLight = vec3(0);
    float boundR = 1.80 * BINARY_SCALE;
    float dist = length(pBin);
    if (dist >= boundR) return sceneBg;
    float feather = 1.0 - smoothstep(0.68 * boundR, boundR, dist);
    vec3 bh1,bh2,nsPos,v1,v2,v3;
    orbit(bh1,bh2,nsPos,v1,v2,v3);
    float flowAngle = atan(bh1.z - bh2.z, bh1.x - bh2.x + 1e-6);
    const float camDist = 11.2;
    vec3 camPos = vec3(0.0, camDist*sin(BINARY_INCLINATION), camDist*cos(BINARY_INCLINATION));
    vec3 forward = -camPos/camDist, right = vec3(1,0,0), up = cross(right,forward);
    vec2 p = rotate2(pBin, BINARY_TILT) * (4.25 / max(BINARY_SCALE, 1e-4));
    vec3 rd = normalize(forward * camDist + right * p.x + up * p.y);
    vec3 rd0 = rd, ro = camPos + rd * 4.0;
    float rs1 = BH1_RADIUS, rs2 = BH2_RADIUS;
    float maxPot = 0.0, frameDrag = 0.0, grav = 1.0, trans = 1.0;
    vec3 light = vec3(0);
    const vec3 spin = vec3(0,1,0);
#if ENABLE_NEUTRON_STAR
    bool hitNS = false;
    float angle = iTime * NS_SPIN_SPEED;
    vec3 pole = vec3(cos(angle)*sin(NS_BEAM_TILT),cos(NS_BEAM_TILT),sin(angle)*sin(NS_BEAM_TILT));
    float d13 = length(bh1 - nsPos);
    // Reversed smoothstep edges are undefined in GLSL.
    float shockProx = 1.0 - smoothstep(2.35, 3.25, d13);
    vec3 shockAxis = (bh1 - nsPos) / max(d13, 1e-4);
    float flyby = 1.0 + 1.3*(1.0 - smoothstep(2.0,3.4,min(d13,length(nsPos-bh2))));
#endif
    for (int stepIndex = 0; stepIndex < 28; ++stepIndex) {
        vec3 acc = vec3(0);
        float invR1, invR2;
        float d1 = bendBody(ro-bh1,rd,BH1_MASS,acc,invR1);
        float d2 = bendBody(ro-bh2,rd,BH2_MASS,acc,invR2);
        if (d1 < rs1*1.02 || d2 < rs2*1.02) {
            trans = 0.0;
            break;
        }
        if (abs(BH1_SPIN) > 0.001)
            acc += frameBend(ro-bh1, rd, invR1, BH1_MASS, BH1_SPIN);
        if (abs(BH2_SPIN) > 0.001)
            acc += frameBend(ro-bh2, rd, invR2, BH2_MASS, BH2_SPIN);
        float minDist = min(d1,d2);
#if ENABLE_NEUTRON_STAR
        float invNS;
        float dNS = bendBody(ro-nsPos,rd,NS_MASS,acc,invNS);
        minDist = min(minDist,dNS);
#endif
        float ds = clamp(0.32 * minDist, 0.22, 0.95);
        float pot1 = rs1*invR1, pot2 = rs2*invR2;
        maxPot = max(maxPot,max(pot1,pot2));
        grav = inversesqrt(1.0 / max(1.0 - 0.82 * min(maxPot,0.95),0.18));
        frameDrag += ds * (BH1_SPIN * square(pot1)*square(invR1)*dot(cross(spin,ro-bh1),rd)
                         + BH2_SPIN * square(pot2)*square(invR2)*dot(cross(spin,ro-bh2),rd));
        rd += ds * acc;
        rd *= inversesqrt(dot(rd,rd));
        vec3 roNext = ro + ds*rd;
        vec3 mid = 0.5*(ro+roNext);
#if ENABLE_BH_JETS
        float jet = wisps(mid-bh1,spin,0.072,4.6,0.65)*smoothstep(rs1,1.8*rs1,abs(mid.y-bh1.y));
        light += trans*ds*JET_INTENSITY*(0.25 + 0.75 * abs(BH1_SPIN))*jet*vec3(0.33,0.46,0.63);
#endif
#if ENABLE_NEUTRON_STAR
        vec3 q = ro - nsPos;
        float invNSR2 = 1.0 / max(square(NS_RADIUS),1e-6);
        float along = clamp(-dot(q,rd),0.0,ds);
        vec3 closest = q + along*rd;
        float impact2 = dot(closest,closest) * invNSR2;
        vec3 qMid = mid - nsPos;
        float midR2 = dot(qMid,qMid);
        float midImpact2 = midR2 * invNSR2;
        if (midR2 < 16.0) {
            float distNS = midR2 * inversesqrt(midR2 + 1e-6);
            vec3 trailingPole = pole;
            trailingPole.xz = rotate2(pole.xz, -NS_BEAM_SPIRAL * distNS);
            float beam = wisps(qMid,trailingPole,0.13,3.7,1.8);
            light += trans*ds*NS_BEAM_INTENSITY*flyby*beam*(1.0 + 0.45 * stir)*vec3(0.64,0.82,1.0);
            if (shockProx > 0.001 && NS_SHOCK_INTENSITY > 0.001) {
                float axial = dot(qMid, shockAxis);
                vec3 side = qMid - axial * shockAxis;
                float radial2 = dot(side, side);
                float arc = axial - 0.35*d13 + 0.58*radial2;
                if (radial2 < 1.2 && abs(arc) < 0.36) {
                    float wisp = filaments(vec2(side.x - side.z, side.y + arc)*7.0
                                         + iTime*vec2(0.6,-1.4));
                    float shell = exp(-square(arc*8.0)) * (1.0 - smoothstep(0.12,1.2,radial2));
                    light += trans*ds*NS_SHOCK_INTENSITY*shockProx*shell*square(wisp)*ice;
                }
            }
        }
        if (midImpact2 < 36.0 || (!hitNS && impact2 < 1.25)) {
            float gNS = grav*doppler(v3,rd);
            float core = hitNS ? 0.0 : (1.0 - smoothstep(0.85,1.10,impact2));
            float limb = exp(-square((midImpact2-1.0)*1.7));
            float halo = 0.096*exp(-0.19*midImpact2) + 0.26*limb;
            // Map the million-kelvin source to the hot end of the visible ramp.
            vec3 plasma = thermal(1.24*spectralFactor(gNS));
            plasma = mix(plasma,vec3(1),core*(1.0-smoothstep(0.0,0.86,impact2)));
            light += trans*NS_EXPOSURE*shiftWavelength(plasma,gNS)*beaming(gNS)
                   * (core + halo*ds/max(NS_RADIUS,1e-4));
            if (core > 0.01) {
                trans *= 1.0 - core;
                if (core > 0.85) hitNS = true;
            }
            if (trans < 0.005) break;
        }
#endif
        diskCrossing(ro,roNext,rd,bh1,v1,rs1,BH1_SPIN,stir,false,flowAngle,nsPos,grav,light,trans);
        diskCrossing(ro,roNext,rd,bh2,v2,rs2,BH2_SPIN,stir,false,flowAngle,nsPos,grav,light,trans);
        diskCrossing(ro,roNext,rd,vec3(0),vec3(0),BINARY_SEPARATION,0.0,0.0,true,flowAngle,nsPos,grav,light,trans);
        ro = roNext;
    }
    vec3 plate = vec3(0);
    if (trans > 0.005) {
        vec3 deflection = rd - rd0;
        vec2 bend = vec2(dot(deflection,right),dot(deflection,up));
        vec2 bendUv = rotate2(bend,-(BINARY_TILT)) * (res.y/res)
                    * (BINARY_SCALE/4.25) * 2.6 * BINARY_LENS_STRENGTH * feather;
        vec3 lensedPlate = sampleBgSafe(uvBase + bendUv, bgLensedBase, isLight);
        float gRay = grav * (1.0 + clamp(0.65*frameDrag,-0.45,0.82)*sign(BINARY_DISK_SPEED));
        plate = exposePlate(shiftPlate(lensedPlate, gRay * cursorG, paperGround, isLight), paperGround, isLight)
              + sparkle*(1.0-smoothstep(0.0,2.5,length(bendUv*res)));
    }
    if (isLight) {
        // Convert emission to optical depth. Keep foreground streams visible across the horizons.
        vec3 emitted = light * BINARY_EXPOSURE;
        vec3 tau = vec3(
            0.42 * emitted.r + 0.55 * emitted.g + 1.05 * emitted.b,
            0.78 * emitted.r + 0.62 * emitted.g + 0.72 * emitted.b,
            1.12 * emitted.r + 0.58 * emitted.g + 0.36 * emitted.b
        );
        vec3 horizonInk = vec3(0.14, 0.16, 0.21);
        vec3 frontBridge = mix(vec3(0.68, 0.56, 0.46), vec3(0.56, 0.64, 0.78),
                               smoothstep(-0.15, 0.25, emitted.b - emitted.r));
        float bridgeVis = (1.0 - trans) * (1.0 - exp(-luma(emitted) * 0.65));
        vec3 horizonFace = mix(horizonInk, frontBridge, 0.72 * bridgeVis);
        vec3 composed = mix(horizonFace, plate * exp(-tau), trans);
        binaryAlpha = feather * clamp(max(1.0 - trans, peakRGB(tau) * 0.9), 0.0, 1.0);
        plasmaLight = emitted * feather;
        return mix(sceneBg, composed, feather);
    }
    binaryAlpha = feather * clamp(max(1.0 - trans, peakRGB(light * BINARY_EXPOSURE) * 1.4), 0.0, 1.0);
    plasmaLight = light*BINARY_EXPOSURE*feather;
    return mix(sceneBg,max(light*BINARY_EXPOSURE + trans*plate,vec3(0.012,0.012,0.016)),feather);
}
#endif

#if ENABLE_FORE_DUST
vec3 dustLayer(vec2 px, float spacing, vec2 velocity) {
    vec2 p = px / max(spacing, 1e-4) + velocity * (iTime * FORE_DUST_SPEED);
    vec2 cell = floor(p);
    float id = hash21(cell);
    if (id < 0.78) return vec3(0);
    vec2 center = 0.1 + 0.8 * vec2(hash21(cell + 7.0), hash21(cell - 39.0));
    vec2 d = (fract(p) - center) * spacing;
    float shape = mix(0.13 * exp(-0.18 * dot(d,d)), 0.68 * exp(-1.12 * dot(d,d)),
                      smoothstep(0.90, 1.0, id));
    return mix(ivory, ice, hash21(cell + 28.0)) * shape;
}
#endif

vec3 protectText(vec3 scene, float textCoverage, vec3 rim, bool isLight) {
    float haloMask = mix(HALO_FLOOR, 1.0, exp(-0.44 * textCoverage));
    if (isLight) {
        scene = mix(iBackgroundColor, scene, haloMask);
        scene = max(scene - rim, vec3(0.08));
        if (iFocus <= 0) {
            float unfocusRamp = smoothstep(0.0, 0.22, iTime - iTimeFocus);
            scene = mix(scene, iBackgroundColor * vec3(0.96, 0.95, 0.92),
                        (1.0 - UNFOCUSED_DIM) * 0.45 * unfocusRamp);
#if ENABLE_FOCUS_WAKE
            scene = mix(scene, vec3(luma(scene)) * vec3(1.01, 0.99, 0.95), UNFOCUSED_DESAT * unfocusRamp);
#endif
        }
        return scene;
    }
    scene -= (1.0 - haloMask) * max(scene - vacuum, vec3(0));
    scene += rim;
    float y = luma(scene);
    if (y > 0.38) {
        float shoulder = 0.38 + 0.24 * (1.0 - exp(-(y - 0.38) * 4.166667));
        scene *= shoulder / max(y, 1e-4);
    }
    if (iFocus <= 0) {
        float unfocusRamp = smoothstep(0.0, 0.22, iTime - iTimeFocus);
        scene *= mix(1.0, UNFOCUSED_DIM, unfocusRamp);
#if ENABLE_FOCUS_WAKE
        scene = mix(scene, vec3(luma(scene)) * vec3(0.92, 0.96, 1.04), UNFOCUSED_DESAT * unfocusRamp);
#endif
    }
    return scene;
}

vec3 starlight(vec3 glyph, vec3 hBg, vec3 plasmaLight, vec3 paperGround, bool isLight) {
    float peak = peakRGB(glyph);
    float sat = (peak - minRGB(glyph)) / max(peak, 1e-4);
    if (isLight) {
        vec3 inkUnder = max(paperGround - hBg, vec3(0.0)) + plasmaLight * 0.35;
        float inkAmt = peakRGB(inkUnder);
        float strength = TEXT_STARLIGHT_STRENGTH * smoothstep(0.04, 0.26, inkAmt);
        vec3 inkTint = vec3(1.0) - (inkUnder / max(inkAmt, 1e-4));
        vec3 neutral = mix(glyph, clamp(glyph + 0.14 * inkTint * (0.25 + 0.75 * peak), 0.0, 0.35),
                           0.12 * strength);
        return mix(neutral, glyph, smoothstep(0.06, 0.14, sat));
    }
    vec3 under = hBg * PLATE_EXPOSURE + plasmaLight;
    float strength = TEXT_STARLIGHT_STRENGTH * smoothstep(0.048, 0.34, peakRGB(under));
    vec3 hue = under / max(peakRGB(under), 1e-4);
    vec3 neutral = mix(glyph, hue, 0.19 * strength);
    float gain = min(1.0 + 0.05 * strength, 1.0 / max(peak, 1e-4));
    return mix(neutral, glyph * gain, smoothstep(0.04, 0.08, sat));
}

#if ENABLE_BINARY_BH && ENABLE_GRAV_WAVES
// Outgoing two-arm spiral with radial and tangential strain in pixels.
void gravWave(vec2 pBin, out vec2 gwOffset, out float gwG) {
    float rBin = length(pBin);
    float binScale = max(BINARY_SCALE, 1e-4);
    if (rBin <= 0.35 * binScale) {
        gwOffset = vec2(0.0);
        gwG = 1.0;
        return;
    }
    vec2 eR = pBin / rBin;
    vec2 eT = vec2(-eR.y, eR.x);
    float env = smoothstep(0.35 * binScale, 0.95 * binScale, rBin) / (1.0 + 2.4 * rBin);

    float phi = atan(pBin.y, pBin.x);
    float k = 6.2831853 / max(GW_WAVELENGTH, 0.04);
    float orbT = iTime * BINARY_ORBIT_SPEED * ORBIT_OMEGA_SCALE;
    float omegaGW = 2.0 * BINARY_ORBIT_SPEED * ORBIT_OMEGA_SCALE * 2.2;
    float wavePhase = 2.0 * phi - k * rBin + omegaGW * iTime + 0.35 * sin(3.0 * orbT);
    float hPlus = cos(wavePhase);
    float hCross = sin(wavePhase);
    gwOffset = (eR * hPlus * 0.45 + eT * hCross * 0.85) * (GW_STRENGTH * 2.4 * env);
    gwG = 1.0 + 0.015 * hPlus * env * GW_STRENGTH;
}
#endif

void mainImage(out vec4 fragColor, in vec2 fragCoord) {
    vec2 res = max(iResolution.xy, vec2(1.0));
    vec2 uv = fragCoord / res;
    vec4 term = texture(iChannel0, uv);
    float peak = peakRGB(term.rgb);
    bool isLightMode = luma(iBackgroundColor) > 0.5;
    vec3 paperGround = isLightMode ? iBackgroundColor : vacuum;
    float isText = isLightMode ? 1.0 - smoothstep(0.45, 0.62, minRGB(term.rgb))
                               : smoothstep(0.39, 0.50, peak);
    float isBg = 1.0 - isText;

    vec2 curCenter = vec2(iCurrentCursor.x + 0.5 * iCurrentCursor.z, iCurrentCursor.y - 0.5 * iCurrentCursor.w);
    vec2 delta = fragCoord - curCenter;
    float sinceType = max(iTime - iTimeCursorChange, 0.0);
    float typeEnv = typingEnvelope(sinceType);
    vec2 offset = vec2(0);
    float gain, cursorG;
    vec3 rim;
    vec2 dispersion;
    if (!cursorOptics(delta, curCenter, sinceType, typeEnv, offset, gain, rim, cursorG, dispersion,
                      paperGround, isLightMode)) {
        fragColor = term;
        return;
    }

#if ENABLE_FOCUS_WAKE
    float focusAge = iTime - iTimeFocus;
    if (iFocus > 0 && iTimeFocus > 0.0 && focusAge > 0.0 && focusAge < 0.42) {
        vec2 center = min(iCurrentCursor.z, iCurrentCursor.w) > 0.0 ? curCenter : 0.5 * res;
        vec2 radial = fragCoord - center;
        float radius = length(radial);
        float t = focusAge / 0.42;
        float rFocus = t * 185.0;
        float wake = FOCUS_WAKE_STRENGTH * exp(-square((radius - rFocus) / 7.0))
                   * smoothstep(0.0, 0.10, t) * (1.0 - smoothstep(0.38, 1.0, t));
        offset -= 5.0 * wake * radial / max(radius, 1e-4);
        rim += isLightMode ? 0.065 * wake * vec3(0.28, 0.22, 0.12) : 0.045 * wake * ivory;
    }
#endif

    Halo h = scanHalo(uv, res, term.rgb, isLightMode);
    vec3 bgFallback = backgroundFallback(term.rgb, isText, h, isLightMode);
    if (PLATE_DRIFT_PX > 0.001)
        offset += vec2(sin(iTime * PLATE_DRIFT_SPEED), cos(iTime * PLATE_DRIFT_SPEED * 0.77)) * PLATE_DRIFT_PX;
#if ENABLE_TEXT_LENS
    float grad = length(h.textGrad);
    offset += h.textGrad / max(grad, 1e-4) * smoothstep(0.0, 3.0, grad) * TEXT_LENS_PX;
#endif
#if ENABLE_BINARY_BH
    vec2 pBin = (uv - BINARY_POS) * res / max(res.y, 1e-4);
#endif
    bool fastPath = ENABLE_UNFOCUSED_FASTPATH != 0 && iFocus <= 0 && (iTime - iTimeFocus) > 0.24;
#if ENABLE_BINARY_BH && ENABLE_GRAV_WAVES
    if (!fastPath) {
        vec2 gwOffset;
        float gwG;
        gravWave(pBin, gwOffset, gwG);
        offset += gwOffset;
        cursorG *= gwG;
    }
#endif
    // Flat fills distinct from the ground have no plate detail to refract.
    float detail = smoothstep(0.0000001, 0.000006, h.localVariance);
    float bgError = isLightMode ? length(term.rgb - iBackgroundColor * term.a)
                                : min(abs(peak - vacuum.r), abs(peak - peakRGB(iBackgroundColor) * term.a));
    float flatFill = (1.0 - detail) * smoothstep(0.004, 0.018, bgError) * isBg;
    vec2 uvBase = uv + offset * (1.0 - flatFill) / res;
    vec3 bgLensedBase = bgFallback;
    if (dot(offset, offset) >= 0.0025 || isText >= 0.01)
        bgLensedBase = sampleBgSafe(uvBase, bgFallback, isLightMode);
    // Subpixel separation only at the exterior critical curve. Never split glyphs.
    if (isText == 0.0 && flatFill < 1.0 && dot(dispersion,dispersion) > 1e-12) {
        bgLensedBase.r = sampleBgSafe(uvBase + dispersion, bgLensedBase, isLightMode).r;
        bgLensedBase.b = sampleBgSafe(uvBase - dispersion, bgLensedBase, isLightMode).b;
    }
    vec3 sparkle = vec3(0);
#if ENABLE_TYPING_TWINKLE
    if (!fastPath) {
        sparkle = scintillation(uvBase * res, bgLensedBase, h.neighborBgLuma,
                                typeEnv, length(delta), paperGround, isLightMode) * detail * (1.0 - flatFill);
    }
#endif
    vec3 sceneBg = exposePlate(shiftPlate(bgLensedBase, cursorG, paperGround, isLightMode),
                               paperGround, isLightMode) + sparkle;
    vec3 plasmaLight = vec3(0);
    float binaryAlpha = 0.0;
#if ENABLE_BINARY_BH
    if (!fastPath) {
        float stir = (iFocus > 0 && iTimeCursorChange > 0.0)
                   ? exp(-sinceType * 1.15) * TYPE_STIR_STRENGTH : 0.0;
        if (isText < 0.99 && flatFill < 1.0) {
            sceneBg = trinaryScene(pBin, res, uvBase, bgLensedBase, sceneBg, sparkle, cursorG, stir,
                                   paperGround, isLightMode, plasmaLight, binaryAlpha);
        } else if (isText >= 0.99) {
            float dist = length(pBin);
            float boundR = 1.80 * BINARY_SCALE;
            if (dist < boundR) {
                float falloff = 1.0 - smoothstep(0.0, max(boundR, 1e-4), dist);
                plasmaLight = vec3(0.16, 0.09, 0.04) * BINARY_EXPOSURE * falloff;
            }
        }
    }
#endif
    if (isBg > 0.0) {
#if ENABLE_FORE_DUST
        if (!fastPath) {
            vec3 dust = dustLayer(fragCoord, 82.0, vec2(0.42, -0.23));
            if (isLightMode)
                sceneBg -= FORE_DUST_INTENSITY * 0.55 * (1.0 - flatFill) * vec3(luma(dust)) * vec3(1.10, 1.00, 0.88);
            else
                sceneBg += FORE_DUST_INTENSITY * (1.0 - flatFill) * dust;
        }
#endif
        sceneBg = protectText(sceneBg * gain, h.textCoverage, rim, isLightMode);
        sceneBg = mix(sceneBg, term.rgb, flatFill);
    }
    vec3 glyph = term.rgb;
    if (isText > 0.0)
        glyph = starlight(glyph, h.neighborBgRgb, plasmaLight, paperGround, isLightMode);
    float outAlpha = mix(max(term.a, clamp(binaryAlpha * 0.95, 0.0, 1.0)), term.a, isText);
    fragColor = vec4(clamp(mix(sceneBg, glyph, isText), 0.0, 1.0), outAlpha);
}
