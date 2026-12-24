# Ghostty Deep-Field Observatory

![Ghostty Deep-Field Observatory dark mode demo](assets/demo.webp)

*Observatory (dark mode)*

![Ghostty Deep-Field Observatory Daytime Palomar light mode demo](assets/demo-light.webp)

*Daytime Palomar (light mode)*

A Ghostty setup for macOS that pairs ESA's Euclid Perseus Cluster deep-field image with a real-time relativistic three-body GLSL shader, a gravitational cursor lens, and a terminal control menu.

## What it does

- **Dark and light deep-field plates:** Uses a cropped view of ESA's Perseus Cluster image behind `Moonfly` in dark mode, and an inverted negative on warm paper behind `Modus Operandi Tinted` in light mode (**Daytime Palomar**). Both plates are graded to stay below text contrast, with a soft halo around characters so code stays readable.

  <p>
    <img src="assets/feature-plates.webp" width="540" alt="Side-by-side dark Observatory and light Daytime Palomar plates with terminal text"><br>
    <sub>Dark Observatory (<code>Moonfly</code>) and Daytime Palomar (<code>Modus Operandi Tinted</code>) over the same Euclid region.</sub>
  </p>

- **Three-body black hole and pulsar simulation:** Places two black holes and a pulsar in a three-body orbit between the galaxy plate and your text, lensing the background image behind them:
  - A spinning Kerr black hole with an asymmetric D-shaped shadow, brighter approaching disk, faint polar jets, and periodic inner-disk flares.
  - A non-spinning Schwarzschild black hole with a circular shadow and wider inner disk gap.
  - A spinning pulsar with curved beams and its own local lensing.
  - Subtle spiral gravitational waves radiating outward through the background starfield.

  <p>
    <img src="assets/feature-trinary.webp" width="380" alt="Close-up of the Kerr black hole, Schwarzschild black hole, and pulsar lensing background galaxies"><br>
    <sub>Kerr black hole (right), Schwarzschild black hole (left), and pulsar (bottom-left).</sub>
  </p>

- **Relativistic wavelength shift:** Applies gravitational redshift and Doppler color shifts to the accretion disks, lensed pulsar arcs, and lensed background galaxies.

  <p>
    <img src="assets/feature-redshift.webp" width="360" alt="Eclipsed pulsar stretched into a redshifted Einstein arc with secondary counter-images"><br>
    <sub>Eclipsed pulsar redshifted into an Einstein arc with secondary counter-images and mutual black-hole lensing (recorded with wavelength shift temporarily doubled).</sub>
  </p>

- **Cursor and text optics:** Glides a gravitational lens with the cursor, tints its edge from the galaxy underneath, and emits a ripple on cursor jumps without distorting glyphs. Text gently bends nearby stars outward, and typing triggers sparse twinkles across the background field.

  <p>
    <img src="assets/feature-cursor.webp" width="440" alt="Zoomed-in view of cursor gravitational lensing around terminal text"><br>
    <sub>Zoomed view of the gliding cursor lens and jump sweeps.</sub>
  </p>

- **Control menu and battery modes:** Provides a terminal menu (`space`) to switch presets (**Observatory**, **Daytime Palomar**, **Quiet Reading**, **Liquid Glass**), toggle individual layers, adjust shader parameters with live Ghostty reload, and pause or disable the shader on battery.

  <p>
    <img src="assets/feature-tui.webp" width="460" alt="The space terminal control menu showing tabs, presets, layer toggles, and sliders"><br>
    <sub>The <code>space</code> control menu.</sub>
  </p>

## Install

Requires **Ghostty 1.3.1+ on macOS**, **Python 3**, and [**uv**](https://docs.astral.sh/uv/) (used to download and generate the Euclid plates locally).

```sh
git clone https://github.com/andrew-erlanger/ghostty-observatory.git
cd ghostty-observatory
./install.sh
```

- `./install.sh` (default `--symlink`) links the shader and scripts into `~/.config/ghostty` and installs `space` and `space-toggle` into `~/.local/bin`.
- `./install.sh --copy` copies files standalone instead of symlinking.
- If `~/.local/bin` is not in your `PATH`, add `export PATH="$HOME/.local/bin:$PATH"` to your shell profile.
- Existing Ghostty configs are backed up before changes are appended. To rebuild the plates manually, run `uv run scripts/build_plates.py`.

## Usage

Press **Cmd+Shift+,** once after installing, then control Ghostty from any shell:

```sh
space                            # open the interactive control menu
space-toggle                     # cycle animated -> paused -> shader-off
space preset daytime             # observatory | daytime | quiet-reading | liquid-glass
space off                        # pause idle animation (or: on, shader-off, auto)
space get BH1_SPIN               # read a shader parameter
space set TEXT_LENS_PX 3.0       # update a shader parameter live
```

Inside `space`: `Tab` or `1`–`7` switches tabs, `↑`/`↓` or `j`/`k` navigates, `←`/`→` adjusts sliders (`[`/`]` for finer steps), `/` searches settings, `r` resets a knob, and `q` quits.

Notes:
- **Live reload:** `space` reloads Ghostty via Ghostty's built-in macOS AppleScript support (no Accessibility permission required). macOS may ask once for Automation permission; otherwise reload manually with **Cmd+Shift+,**.
- **Liquid Glass:** Changing window opacity on macOS requires quitting and reopening Ghostty (**Cmd+Q**) and is disabled in native fullscreen.
- **Power & appearance:** `auto` disables the shader on battery to avoid GPU drain. Tab 1 in `space` includes optional macOS Dark/Light theme syncing and an optional 30-second `launchd` background watcher (not installed unless enabled there).

## Uninstall

If the optional Background Watcher was enabled, disable it on Tab 1 of `space` first, then run:

```sh
./install.sh --uninstall
```

This backs up your Ghostty `config`, removes the Observatory block and installed links/scripts, and leaves the generated plates in `~/.config/ghostty/plates/`. Press **Cmd+Shift+,** afterward.

## License & Credits

Code is licensed under the [MIT License](LICENSE).

Deep-field imagery from [Euclid's view of the Perseus Cluster of galaxies](https://euclid.caltech.edu/image/euclid20231107e-euclid-s-view-of-the-perseus-cluster-of-galaxies) (`euclid20231107e`) — ESA/Euclid/Euclid Consortium/NASA, image processing by J.-C. Cuillandre (CEA Paris-Saclay) and G. Anselmi. The original image, generated plates, and demo clips showing Euclid imagery remain licensed under [CC BY-SA 3.0 IGO](https://creativecommons.org/licenses/by-sa/3.0/igo/).
