# Ghostty Deep-Field Observatory

A Ghostty 1.3.1 (macOS Metal) terminal environment pairing a real 4K archival **Euclid Perseus Cluster** deep-field plate (`euclid20231107e`, 100,000+ galaxies) with a real-time relativistic 3-body GPU shader, gravitational cursor singularity, and interactive control menu — engineered to stay crisp and legible for daily coding.

## Features

- **Real Archival Euclid Perseus Deep Field (Dark & Light):** Pre-graded `3840×2400` native crop of ESA/Euclid's Perseus Cluster (`plates/deepfield.png`, `maxRGB <= 0.36`) paired with `Moonfly` (`>= 0.58`), plus a mathematically dual **Daytime Palomar Observatory Negative** (`plates/deepfield-light.png`, `minRGB >= 0.68`) paired with `Modus Operandi Tinted` (`<= 0.35`) — giving airtight text-vs-galaxy separation in a single shader pass without touching TUI panels.
- **Chaotic 3-Body Relativistic System (Kerr + Schwarzschild + Pulsar):** An offline 3D N-body RK4 simulation (12-harmonic seamless ~75 s periodic Fourier orbit) rendered via a 28-step algebraic geodesic raymarch (`inversesqrt` only, zero `pow`/`sqrt` in-loop) layered strictly between the deep field and your text:
  - **Primary fast-spinning Kerr black hole (`BH1_SPIN = 0.92`):** Lense-Thirring frame dragging producing an asymmetric D-shaped shadow, shrunk prograde ISCO with horizon plunge redshift, azimuthal lensing twist on real Euclid galaxies, and spin-coupled Blandford-Znajek polar synchrotron jets.
  - **Secondary non-rotating Schwarzschild black hole (`BH2_SPIN = 0.0`):** Classic circular shadow with a wider inner disk gap for direct visual contrast, plus mutual eyebrow lensing at conjunctions.
  - **Optical neutron star / pulsar (3rd body):** $10^6\text{ K}$ incandescent blue-white core that bends light itself and wraps into curved Einstein arcs when eclipsed behind either black hole, sweeping finite-$c$ Archimedean light-cylinder spiral beams, dynamic cool illumination onto nearby black-hole disks, and a wispy magnetospheric bow-shock shimmer during close flybys past `BH1`.
- **Relativistic Wavelength-Shifting Lensing:** Gravitational redshift ($\sqrt{1 - r_s/r}$) and orbital/frame-dragging Doppler shift applied continuously across the accretion disks, lensed pulsar Einstein arcs, lensed real Euclid Perseus galaxies, and cursor lensing waves.
- **Cursor Singularity & Text Optics:**
  - Persistent Einstein micro-lens around `iCurrentCursor` with gravitational redshift, exterior subpixel dispersion, anti-ghosting guard (glyphs never smear or duplicate), **accretion feeding** (the cursor's tight exterior photon rim flares in the color of whatever real Euclid galaxy sits underneath), and a Doppler-tinted (blue-leading / red-trailing) expanding gravitational shockwave on cursor jumps.
  - Subtle outward gravitational lensing around all text (`TEXT_LENS_PX`), a protective background moat around every character, harmonic starlight tinting on overlapping neutral text, sparse typing-triggered twinkling across real Euclid stars/galaxies, drifting foreground cosmic dust, and a focus-regain lensing wake with calm slate/parchment desaturation on unfocused splits.
- **Four Presets, 63 Live `#define` Knobs & Power Controls:** Interactive TUI (`space-menu`) switching between **Observatory**, **Daytime Palomar**, **Quiet Reading** (~0% idle GPU), and **Liquid Glass** (macOS 27 `macos-glass-regular`), live toggling of all 9 `ENABLE_*` shader layers, optional macOS Dark/Light appearance sync, and an opt-in `launchd` battery auto-pause watcher.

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

The installer creates a new `config` from `config.snippet` or backs up an
existing config before appending a marked block. If the shader and both
includes are already referenced, it leaves the config alone. Your plates
and existing policy files stay in place. For a custom location, export
`GHOSTTY_CONFIG_DIR` as an absolute path in your shell before installing
and keep it set when running the controls or uninstalling.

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

Once the plates are built, press **Cmd+Shift+,** in Ghostty to load the configuration. At an idle shell prompt,
press **Cmd+Ctrl+S** or run `~/.config/ghostty/bin/space-menu`. The shortcut types
and submits a shell command, so use it at a prompt.

## Controls

| Key | Action |
| --- | --- |
| o | Observatory (dark Moonfly, Euclid Perseus, Kerr trinary and pulsar) |
| y | Daytime Palomar (light Modus Operandi Tinted, indigo and sepia negative on cream paper) |
| d | Quiet Reading (Euclid Perseus + paused idle animation, ~0% GPU) |
| l | Liquid Glass (Moonfly and floating trinary, requires Cmd+Q and reopen) |
| t | Toggle Follow macOS Dark/Light |
| a | Cycle animation through auto, on and off |
| b | Toggle pause on battery |
| p | Enter a minimum charge from 0 to 100 |
| 1–4 | Toggle the trinary scene, pulsar, primary jets and wavelength shifts |
| 5–9 | Toggle cursor optics, text lens, typing sparkles, foreground dust and focus wake |
| w | Install or remove the 30-second watcher. If a legacy watcher appears, press once to remove it and again to install the current one |
| r | Force application of saved changes and try a live reload |
| q | Quit |

Preset, policy and shader changes save and apply immediately. The menu tries
a live reload and reports the result. Ghostty must be frontmost and macOS must
allow Accessibility and Automation. If the menu prompts you, press **Cmd+Shift+,**
in Ghostty. Use **[r]** to reapply the saved settings and retry the reload.

**Liquid Glass** changes window opacity. When entering or leaving it, quit
Ghostty completely with **Cmd+Q** and reopen it. Native fullscreen disables
opacity. A live reload alone cannot apply that change.

**Daytime Palomar** uses the same Euclid field as Observatory. Press **[y]**
for the photographic negative or **[o]** for the dark plate. With
`FOLLOW_SYSTEM_THEME=true` (**[t]**), macOS appearance overrides that choice
for Observatory, Daytime and Quiet Reading. The theme and plate switch together.
Liquid Glass always uses Moonfly without a plate. Tracking defaults to off.

**Quiet Reading** always pauses idle animation. For all other presets,
`MODE=on` forces animation and `off` pauses it. In the default `auto` mode,
animation pauses on battery if enabled or below the charge threshold even on AC.

The optional watcher checks power and appearance every 30 seconds. Without it,
run `~/.config/ghostty/bin/space-power-watch` after a power or appearance change.
If the files updated while Ghostty was in the background, press **Cmd+Shift+,**
when you return. Both commands accept `--status` for a read-only report.
The watcher also accepts `--force` and `--no-reload`.

## Files

Installed paths are relative to `~/.config/ghostty` or `GHOSTTY_CONFIG_DIR`.
The checkout also contains `install.sh` and `config.snippet`.


| Path | Purpose |
| --- | --- |
| `config` | Appearance, plate, shader, menu binding and optional preset/power overrides |
| `plates/deepfield.png` | Pre-graded Euclid Perseus background |
| `plates/deepfield-light.png` | Daytime Palomar negative on `#fbf7f0` paper |
| `shaders/deepfield-singularity.glsl` | Active Ghostty 1.3.1 fragment shader with Kerr/Schwarzschild trinary & embedded orbit |
| `scripts/solve_trinary.py`, `scripts/trinary_orbit.json`, `scripts/trinary_orbit.glsl.inc` | Offline orbit solver, fit data and coefficients |
| `space-power.conf` | Preset, animation mode, battery settings and optional macOS appearance sync |
| `preset-mode.conf` | Generated preset override (theme/plate/opacity/blur) |
| `power-mode.conf` | Generated animation override |
| `bin/space-menu`, `bin/space-power-watch` | Interactive controls and one-shot policy application |
| `bin/space_power.py` | Shared preset, power detection, file handling and reload helper |
| `scripts/build_plates.py` | Download, crop, grade and write both plates |
| `launchd/com.ghostty-observatory.power.plist.in` | LaunchAgent template rendered by the menu |
| `README.md` | This guide |

**[w]** manages `~/Library/LaunchAgents/com.ghostty-observatory.power.plist`.
The agent runs at load and every 30 seconds. Logs go to
`/tmp/com.ghostty-observatory.power.out.log` and
`/tmp/com.ghostty-observatory.power.err.log`.

## Shader tuning

Edit the top `#define` block in `shaders/deepfield-singularity.glsl` and reload.
In symlink mode, edits and menu layer toggles update the shader in the checkout.
In copy mode they affect the installed copy, which a reinstall replaces.
The nine `ENABLE_*` switches use 0 or 1.
The pulsar and jets depend on `ENABLE_BINARY_BH`. The fitted orbit stays fixed
when the optical mass settings change.

- `BINARY_*` and `BH1_*` / `BH2_*` control placement, camera, orbit, disks, lens masses, capture radii and Kerr spin (`BH1_SPIN = 0.92` prograde Kerr with shrunk ISCO, horizon plunge redshift and spin-coupled jets; `BH2_SPIN = 0.0` circular Schwarzschild).
- `NS_*`, `JET_INTENSITY` and `RELATIVISTIC_SHIFT_STRENGTH` tune the pulsar, curved light-cylinder spiral beams (`NS_BEAM_SPIRAL`), close-flyby bow-shock shimmer (`NS_SHOCK_INTENSITY`), polar jets and spectral response.
- `CURSOR_*`, `JUMP_*` and `FOCUS_WAKE_STRENGTH` set lens size, feeding, dispersion, rim, jump wave and focus-regain lensing wake.
- `TEXT_*`, `HALO_*`, `UNFOCUSED_DIM` and `UNFOCUSED_DESAT` tune glyph protection, dimming and unfocused slate or parchment desaturation.
- `PLATE_*`, `TYPE_*` (including `TYPE_STIR_STRENGTH` for typing-flow plasma/pulsar stir), `AMBIENT_TWINKLE`, `SPIKE_BREATHE_STRENGTH` and `FORE_DUST_*` set exposure, drift, sparkle timing and dust.

## Disable or uninstall

Press **[d]** for Quiet Reading or cycle **[a]** to `off` to pause idle
animation in the current preset. To disable the shader while keeping the
plate, comment out `custom-shader = shaders/deepfield-singularity.glsl`
in your Ghostty config and press **Cmd+Shift+,**.

Before uninstalling, open `~/.config/ghostty/bin/space-menu`. If the
`com.ghostty-observatory.power` watcher or a legacy watcher is present,
press **[w]** to remove it, then **[q]**. From the checkout, run

```sh
./install.sh --uninstall
```

Uninstall stops if a watcher is still installed or loaded. It backs up
`config` as `config.observatory-backup.<timestamp>`, strips the Observatory
block or matching settings, and removes managed files and local policy
overrides. It keeps the PNGs in `plates/` for reuse or manual deletion.
Press **Cmd+Shift+,** to reload Ghostty.

## Credits

[Euclid’s view of the Perseus Cluster of galaxies](https://euclid.caltech.edu/image/euclid20231107e-euclid-s-view-of-the-perseus-cluster-of-galaxies)
(`euclid20231107e`) — ESA/Euclid/Euclid Consortium/NASA, image processing by
J.-C. Cuillandre (CEA Paris-Saclay), G. Anselmi.
The original image and the cropped, resampled and color-graded plates are
licensed under [CC BY-SA 3.0 IGO](https://creativecommons.org/licenses/by-sa/3.0/igo/).
