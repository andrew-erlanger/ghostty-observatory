# Ghostty Deep-Field Observatory

![Ghostty Deep-Field Observatory live terminal demo showing the Euclid Perseus Cluster plate, orbiting Kerr and Schwarzschild black holes, lensed pulsar, and gravitational cursor ripples](assets/demo.webp)

*Observatory (Dark) — Euclid Perseus deep-field plate (`Moonfly`), chaotic Kerr + Schwarzschild + pulsar 3-body lensing, and gliding gravitational cursor waves.*

![Ghostty Daytime Palomar Negative live terminal demo showing the inverted Euclid Perseus Cluster archival negative on warm cream paper with dark-ink text and relativistic 3-body lensing](assets/demo-light.webp)

*Daytime Palomar (Light) — Inverted Euclid Perseus archival negative on warm `#fbf7f0` paper (`Modus Operandi Tinted`) with subtractive silver-halide lensing and ink optics.*

A Ghostty 1.3.1 (macOS Metal) terminal environment pairing a real 4K archival **Euclid Perseus Cluster** deep-field plate (`euclid20231107e`, 100,000+ galaxies) with a real-time relativistic 3-body GPU shader, gravitational cursor singularity, and interactive control menu — engineered to stay crisp and legible for daily coding.

## Features

- **Real Archival Euclid Perseus Deep Field (Dark & Light):** Pre-graded `3840×2400` native crop of ESA/Euclid's Perseus Cluster (`plates/deepfield.png`, `maxRGB <= 0.36`) paired with `Moonfly` (`>= 0.58`), plus a mathematically dual **Daytime Palomar Observatory Negative** (`plates/deepfield-light.png`, `minRGB >= 0.68`) paired with `Modus Operandi Tinted` (`<= 0.35`) — giving airtight text-vs-galaxy separation in a single shader pass without touching TUI panels.

  <p>
    <img src="assets/feature-plates.webp" width="540" alt="Side-by-side detail of Dark Observatory (Moonfly) and Daytime Palomar Negative (Modus Operandi Tinted) over the same Euclid Perseus stars and colored git log output"><br>
    <sub><em>Side-by-side detail: Dark <code>Moonfly</code> plate (&le; 0.36) vs. Daytime Palomar Negative (<code>Modus Operandi Tinted</code>, &ge; 0.68) over the same Euclid Perseus region, showing colored output and subtle protective text moats.</em></sub>
  </p>

- **Chaotic 3-Body Relativistic System (Kerr + Schwarzschild + Pulsar):** An offline 3D N-body RK4 simulation (12-harmonic seamless ~75 s periodic Fourier orbit) rendered via a 28-step algebraic geodesic raymarch (`inversesqrt` only, zero `pow`/`sqrt` in-loop) layered strictly between the deep field and your text:
  - **Primary fast-spinning Kerr black hole (`BH1_SPIN = 0.92`):** Lense-Thirring frame dragging producing an asymmetric D-shaped shadow, shrunk prograde ISCO with horizon plunge redshift, azimuthal lensing twist on real Euclid galaxies, and spin-coupled Blandford-Znajek polar synchrotron jets.
  - **Secondary non-rotating Schwarzschild black hole (`BH2_SPIN = 0.0`):** Classic circular shadow with a wider inner disk gap for direct visual contrast, plus mutual eyebrow lensing at conjunctions.
  - **Optical neutron star / pulsar (3rd body):** $10^6\text{ K}$ incandescent blue-white core that bends light itself and wraps into curved Einstein arcs when eclipsed behind either black hole, sweeping finite-$c$ Archimedean light-cylinder spiral beams, dynamic cool illumination onto nearby black-hole disks, and a wispy magnetospheric bow-shock shimmer during close flybys past `BH1`.

  <p>
    <img src="assets/feature-trinary.webp" width="380" alt="High-resolution close-up of the Kerr black hole D-shaped shadow, circular Schwarzschild shadow, and blue-white pulsar with curved spiral beams over lensed Euclid galaxies"><br>
    <sub><em>High-resolution 3-body close-up: fast-spinning Kerr D-shaped shadow and Doppler-beamed approaching disk (right), circular Schwarzschild shadow with wider inner gap (left), and incandescent pulsar with local lensing and curved spiral beams (bottom-left).</em></sub>
  </p>

- **Quadrupolar gravitational waves** from the three-body orbit travel outward in a two-arm spiral. The plus and cross polarizations ($h_+$ and $h_\times$) gently stretch and shear the Euclid field, with a subtle wavelength shift that fades with distance in both dark Observatory and Daytime Palomar Negative.

- **Relativistic Wavelength-Shifting Lensing:** Gravitational redshift ($\sqrt{1 - r_s/r}$) and orbital/frame-dragging Doppler shift applied continuously across the accretion disks, lensed pulsar Einstein arcs, lensed real Euclid Perseus galaxies, and cursor lensing waves.

  <p>
    <img src="assets/feature-redshift.webp" width="360" alt="Close-up of relativistic wavelength-shifting lensing showing an eclipsed pulsar stretched into an orange-red Einstein arc with ice-blue tips and redshifted secondary counter-images"><br>
    <sub><em>Relativistic wavelength-shifting lensing (captured at temporary <code>RELATIVISTIC_SHIFT_STRENGTH = 2.0</code>; default <code>1.0</code>): eclipsed pulsar stretched into a redshifted orange-red Einstein arc with ice-blue tips, redshifted secondary counter-images, disk Doppler asymmetry, and mutual black-hole eyebrow lensing.</em></sub>
  </p>

- **Cursor Singularity & Text Optics:**
  - The Einstein micro-lens glides smoothly between cursor positions with gravitational redshift and subpixel dispersion. The shadow and galaxy-colored photon rim stay on the active cell, keeping its glyph sharp.
  - Each move launches a traveling quadrupolar wave aligned with the direction of motion. Typing produces small ripples. Longer jumps send a stronger, wider wave with a blue leading edge and a red trailing edge.
  - Subtle outward gravitational lensing around all text (`TEXT_LENS_PX`), a protective background moat around every character, harmonic starlight tinting on overlapping neutral text, sparse typing-triggered twinkling across real Euclid stars/galaxies, drifting foreground cosmic dust, and a focus-regain lensing wake with calm slate/parchment desaturation on unfocused splits.

  <p>
    <img src="assets/feature-cursor.webp" width="440" alt="Zoomed-in close-up of the gliding Einstein micro-lens, dark cursor shadow, bright photon rim, and long-jump lensing sweeps around terminal text"><br>
    <sub><em>Zoomed cursor optics close-up: gliding Einstein micro-lens, dark cursor shadow, photon rim with subtle chromatic dispersion/accretion arcs, and long-jump lensing sweeps while glyphs stay sharp.</em></sub>
  </p>

- **Four Presets, 70 Live `#define` Knobs & Power Controls:** Interactive TUI (`space`) switching between **Observatory**, **Daytime Palomar**, **Quiet Reading** (~0% idle GPU), and **Liquid Glass** (macOS 27 `macos-glass-regular`), live toggling of all 11 `ENABLE_*` shader layers, optional macOS Dark/Light appearance sync, and an opt-in `launchd` battery protection watcher.

  <p>
    <img src="assets/feature-tui.webp" width="460" alt="Interactive space control TUI browsing all 7 tabs with live reload indicator, presets, 11 layer toggles, and shader sliders"><br>
    <sub><em>Interactive <code>space</code> control TUI browsing all 7 tabs (presets, power policy, 11 layer toggles, and 70 live shader sliders) with native <code>[LIVE RELOAD OK]</code>.</em></sub>
  </p>

## Installation

Use **Ghostty 1.3.1+ on macOS** and Python 3 for the controls. Install
[uv](https://docs.astral.sh/uv/) to build the Euclid plates. Run the installer
from the repository root.

```sh
./install.sh
```

The default, **`./install.sh --symlink`**, links the shader, scripts and guide
into `~/.config/ghostty`. Keep this checkout in place. This mode is recommended
for development and updates. For a standalone installation, run
**`./install.sh --copy`**. Rerun that command to refresh copied files.

Both modes link `space` and `space-toggle` into `~/.local/bin`. If needed, add
`export PATH="$HOME/.local/bin:$PATH"` to your shell profile. Set `LOCAL_BIN_DIR`
to choose another command directory. Set `GHOSTTY_CONFIG_DIR` to use a different
Ghostty directory. Use absolute paths and keep the variables exported when
running the commands, upgrading or uninstalling.

The installer creates a new `config` from `config.snippet` or appends a marked
block if the shader and both includes are not already configured. Upgrades
remove Observatory’s old Cmd+Ctrl+S and Cmd+Ctrl+A `text:` shortcuts, which
could type shell commands into the active program. Existing configs are
backed up only when changed. Plates and policy files stay in place.

### Building the plates

The installer automatically builds missing plates when uv is available.
To build them separately, run

```sh
uv run scripts/build_plates.py
```

The first build caches the 8800×8800 Euclid JPEG, crops a 7440×4650 field
and downsamples in linear light. Both outputs are 3840×2400. The dark plate
ranges from 8 to 92 per channel and the negative stays at or above 174.
Use `--source /path/to/original.jpg` for a local image or `--force` to replace
both PNGs. The installer accepts `--no-plates` to defer generation and
`--build-plates` to force a rebuild.

## Quick Start

Once the plates are built, press **Cmd+Shift+,** if Ghostty needs an initial
reload. Run `space` in a terminal to open the editor. Run `space-toggle` to
cycle through animated, paused and shader-off.

| Tab | Controls |
| --- | --- |
| 1 · Presets & Power | Observatory, Daytime Palomar, Quiet Reading, Liquid Glass, mode, battery thresholds, theme sync and Background Watcher |
| 2 · Layers | All 11 shader switches |
| 3 · Trinary | Position, scale, orbit, black holes, disks and flares |
| 4 · Pulsar & Waves | Neutron star, jets, gravitational waves and spectral shifts |
| 5 · Cursor | Lens, jump waves and focus wake |
| 6 · Typography | Glyph lens, halo and inactive appearance |
| 7 · Plate & Dust | Exposure, drift, typing effects, twinkle and dust |

Use **Tab**, **Shift+Tab** or **1–7** to change tabs. Move with **↑/↓** or
**j/k**. Adjust sliders with **←/→** or **−/+**, **[ ]** for quarter steps
and **{ }** for quadruple steps. **Enter** or **Space** selects a preset,
toggles a switch or watcher, cycles the mode or opens exact numeric entry.
For `BINARY_POS`, edit either X or Y or type both as `0.76, 0.62`.

Press **/** to filter all 70 shader definitions and power and preset controls.
Press **Enter** to navigate the results. **r** restores the highlighted shader
knob and **R** asks before restoring all shader defaults. **Esc** cancels an
edit or clears the filter. **q** or **Esc** exits from the main view.

### Shell commands

```sh
space --status                   # also the default when input or output is redirected
space on                         # or off, shader-off, auto
space preset daytime             # or observatory, quiet-reading, liquid-glass
space get BH1_SPIN
space set BH1_SPIN 0.92
space set ENABLE_GRAV_WAVES 1
space set BINARY_POS 'vec2(0.76, 0.62)'   # or '0.76, 0.62'
space-toggle off --no-reload
space-toggle --status
```

Append `--no-reload` to a mode, preset, set or toggle command to save without
reloading. Both `space on` and `space-toggle on` leave Quiet Reading for
Observatory when necessary.

### Live reload

Every edit saves immediately and requests `reload_config` through Ghostty
1.3.1’s native AppleScript dictionary (`Ghostty.sdef`). This works even when
Ghostty is unfocused and requires no Accessibility permission. macOS may ask
for Automation access on first use. If AppleScript is disabled, permission is
denied, or no terminal is available, the editor shows **MANUAL RELOAD**.
Press **Cmd+Shift+,** in Ghostty to apply saved changes.

**Liquid Glass** changes window opacity. When entering or leaving it, quit
Ghostty completely with **Cmd+Q** and reopen it. Native fullscreen disables
opacity. A live reload alone cannot apply that change.

**Daytime Palomar** uses a photographic negative of Observatory’s Euclid field.
With `FOLLOW_SYSTEM_THEME=true`, macOS appearance overrides that choice
for Observatory, Daytime and Quiet Reading. The theme and plate switch together.
Liquid Glass always uses Moonfly without a plate. Tracking defaults to off.

**Power modes** are saved in `space-power.conf`. In `MODE=auto` (default),
`DISABLE_SHADER_ON_BATTERY=true` disables the shader whenever the Mac draws
battery power, including in Quiet Reading. Turn it off to
use `PAUSE_ON_BATTERY` (default true) instead. Auto also pauses
below `MIN_BATTERY_PCT` (default 30), even on AC.

`MODE=on` forces animation except in Quiet Reading. `MODE=off` pauses idle
animation while keeping the shader available for redraws. `MODE=shader-off`
clears the shader with an empty `custom-shader =` in `power-mode.conf`
(0% shader GPU). Both paused and shader-off modes set
`cursor-style-blink = false`. Choosing Observatory, Daytime Palomar or Liquid Glass from
explicit shader-off restores auto mode.

The optional watcher checks power and appearance every 30 seconds. Without it,
run `~/.config/ghostty/bin/space-power-watch` after a power or appearance change.
The watcher checks Automation permission silently. If it cannot reload,
use **Cmd+Shift+,**. All three commands accept `--status` for a read-only report.
The watcher also accepts `--force` and `--no-reload`.

## Files

Installed paths are relative to `~/.config/ghostty` or `GHOSTTY_CONFIG_DIR`.
The checkout also contains `install.sh` and `config.snippet`.


| Path | Purpose |
| --- | --- |
| `config` | Appearance, plate, shader and optional preset/power overrides |
| `plates/deepfield.png` | Pre-graded Euclid Perseus background |
| `plates/deepfield-light.png` | Daytime Palomar negative on `#fbf7f0` paper |
| `shaders/deepfield-singularity.glsl` | Active Ghostty 1.3.1 fragment shader with Kerr/Schwarzschild trinary & embedded orbit |
| `scripts/solve_trinary.py`, `scripts/trinary_orbit.json`, `scripts/trinary_orbit.glsl.inc` | Offline orbit solver, fit data and coefficients |
| `space-power.conf` | Preset, animation mode, battery settings and optional macOS appearance sync |
| `preset-mode.conf` | Generated preset override (theme/plate/opacity/blur) |
| `power-mode.conf` | Generated shader, animation and cursor blink override |
| `bin/space-menu`, `bin/space-toggle`, `bin/space-power-watch` | Menu, quick mode switching and one-shot policy application |
| `bin/space_shader.py` | Shader parser, ranges, factory defaults and validation |
| `bin/space_power.py` | Shared preset, power detection, file handling and reload helper |
| `scripts/build_plates.py` | Download, crop, grade and write both plates |
| `launchd/com.ghostty-observatory.power.plist.in` | LaunchAgent template rendered by the menu |
| `README.md` | This guide |

**Background Watcher** on tab 1 manages `~/Library/LaunchAgents/com.ghostty-observatory.power.plist`.
The agent runs at load and every 30 seconds. Logs go to
`/tmp/com.ghostty-observatory.power.out.log` and
`/tmp/com.ghostty-observatory.power.err.log`.

## Shader tuning

Edit the top `#define` block in `shaders/deepfield-singularity.glsl` and reload.
In symlink mode, edits from the TUI and CLI update the shader in the checkout.
In copy mode they affect the installed copy, which a reinstall replaces.
The 70 live `#define` knobs include 11 `ENABLE_*` layer switches (0 or 1).
Use the Layers tab to toggle `ENABLE_GRAV_WAVES`. The spiral requires
`ENABLE_BINARY_BH` and the cursor wave requires `ENABLE_CURSOR_SINGULARITY`.
The lens still glides when quadrupolar waves are off.
The pulsar and jets depend on `ENABLE_BINARY_BH`. The fitted orbit stays fixed
when the optical mass settings change.

- `BINARY_*` and `BH1_*` / `BH2_*` control placement, camera, orbit, disks, lens masses, capture radii and Kerr spin (`BH1_SPIN = 0.92` prograde Kerr with shrunk ISCO, horizon plunge redshift and spin-coupled jets; `BH2_SPIN = 0.0` circular Schwarzschild).
- `ENABLE_HOTSPOT_FLARES` (default 1) simulates magnetic reconnection near the innermost stable circular orbit (ISCO) of the Kerr primary BH1. A hot spot orbits, spreads and fades, producing quasi-periodic oscillations (QPOs) as Doppler beaming changes its brightness. Each cycle varies the starting angle and radius. `BH1_FLARE_INTENSITY` sets peak brightness (default 0.85) and `BH1_FLARE_PERIOD` sets the cycle in seconds (default 16, minimum 4). Flares require `ENABLE_BINARY_BH` and a disk with absolute spin above 0.05.
- `GW_STRENGTH` scales the spiral strain and frequency ripple. `GW_WAVELENGTH` sets the spacing in window heights (default 0.22, minimum 0.04).
- `NS_*`, `JET_INTENSITY` and `RELATIVISTIC_SHIFT_STRENGTH` tune the pulsar, curved light-cylinder spiral beams (`NS_BEAM_SPIRAL`), close-flyby bow-shock shimmer (`NS_SHOCK_INTENSITY`), polar jets and spectral response.
- `CURSOR_GLIDE_SPEED` sets the exponential lens glide rate in inverse seconds (default 20). Higher values bring the lens to the cursor faster.
- `CURSOR_*`, `JUMP_*` and `FOCUS_WAKE_STRENGTH` set lens size, feeding, dispersion, rim, jump wave and focus-regain lensing wake.
- `TEXT_*`, `HALO_*`, `UNFOCUSED_DIM` and `UNFOCUSED_DESAT` tune glyph protection, dimming and unfocused slate or parchment desaturation.
- `PLATE_*`, `TYPE_*` (including `TYPE_STIR_STRENGTH` for typing-flow plasma/pulsar stir), `AMBIENT_TWINKLE`, `SPIKE_BREATHE_STRENGTH` and `FORE_DUST_*` set exposure, drift, sparkle timing and dust.

## Disable or uninstall

Use `space off` to pause idle animation or `space shader-off` to disable the
shader while keeping the preset and its plate. Use `space auto` to resume
automatic control.

Before uninstalling, open `space`. If a current or legacy watcher is present,
select **Background Watcher** on tab 1 and press **Enter** to remove it.
Quit with **q**. From the checkout, run

```sh
./install.sh --uninstall
```

Uninstall stops if a watcher is still installed or loaded. It backs up
`config` as `config.observatory-backup.<timestamp>`, strips the Observatory
block or matching settings, and removes managed command links, files and local policy
overrides. It keeps the PNGs in `plates/` for reuse or manual deletion.
Press **Cmd+Shift+,** to reload Ghostty.

## Credits

[Euclid’s view of the Perseus Cluster of galaxies](https://euclid.caltech.edu/image/euclid20231107e-euclid-s-view-of-the-perseus-cluster-of-galaxies)
(`euclid20231107e`) — ESA/Euclid/Euclid Consortium/NASA, image processing by
J.-C. Cuillandre (CEA Paris-Saclay), G. Anselmi.
The original image and the cropped, resampled and color-graded plates are
licensed under [CC BY-SA 3.0 IGO](https://creativecommons.org/licenses/by-sa/3.0/igo/).
