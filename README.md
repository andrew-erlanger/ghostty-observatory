# Ghostty Deep-Field Observatory

![Ghostty Deep-Field Observatory live terminal demo showing the Euclid Perseus Cluster plate, orbiting Kerr and Schwarzschild black holes, lensed pulsar, and gravitational cursor ripples](assets/demo.webp)

*Observatory (Dark) — Euclid's Perseus Cluster deep field, a live three-body black hole & pulsar system, and a gravitational cursor lens.*

![Ghostty Daytime Palomar Negative live terminal demo showing the inverted Euclid Perseus Cluster archival negative on warm cream paper with dark-ink text and relativistic 3-body lensing](assets/demo-light.webp)

*Daytime Palomar (Light) — The same Euclid field inverted onto warm archival paper, like a classic observatory photographic plate.*

Most terminal themes swap a few hex codes and call it a day. **Ghostty Deep-Field Observatory** turns Ghostty into a living space telescope built for daily coding: a real archival deep field from ESA's Euclid mission behind your text, a relativistic three-body system orbiting in real time between the galaxies and your code, a cursor that bends spacetime as it moves, and a lightweight built-in control panel that reloads everything live.

---

## What's Inside

### A real deep field you can actually read code on
Procedural starfields tend to look flat and fake. This uses ESA's actual deep-field view of the **Perseus Cluster** — hundreds of thousands of real galaxies — graded so the sky stays rich and detailed while your text always wins on contrast. For bright rooms, **Daytime Palomar** flips the entire scene into an inverted glass-plate negative on warm cream paper (`Modus Operandi Tinted`) so dark-ink code stays just as sharp.

<p>
  <img src="assets/feature-plates.webp" width="540" alt="Side-by-side comparison of Dark Observatory and Daytime Palomar Negative over the same Euclid Perseus stars and colored git output"><br>
  <sub><em>Dark Observatory (<code>Moonfly</code>) vs. Daytime Palomar (<code>Modus Operandi Tinted</code>) over the exact same patch of sky, with subtle protective halos keeping syntax colors readable.</em></sub>
</p>

### Two black holes and a pulsar in a chaotic three-body dance
Floating between the galaxy plate and your terminal text is a real three-body gravitational choreography with three distinct objects:

- **A fast-spinning Kerr black hole** whose spin visibly flattens its shadow into an asymmetric D-shape, pulls glowing plasma tight against its approaching edge, twists the galaxies behind it, launches faint polar jets, and occasionally sparks brief inner-disk flares.
- **A classic non-spinning Schwarzschild black hole** right beside it, with a clean circular shadow and wider inner gap for direct visual contrast.
- **A spinning blue-white pulsar** with sweeping curved beams and its own subtle gravitational lens.

<p>
  <img src="assets/feature-trinary.webp" width="380" alt="High-resolution close-up of the Kerr black hole, Schwarzschild black hole, and blue-white pulsar with curved sweeping beams over lensed Euclid galaxies"><br>
  <sub><em>3-body close-up: spinning Kerr black hole (right), non-rotating Schwarzschild black hole (left), and sweeping pulsar (bottom-left) warping the real Euclid galaxies behind them.</em></sub>
</p>

The orbiting trio also radiates faint spiral gravitational waves outward through the background starfield.

### Relativistic lensing that shifts wavelength
Light grazing the black holes doesn't just bend — it shifts in color from gravitational redshift and relativistic Doppler beaming. When the pulsar passes behind a black hole, its blue-white light wraps around the shadow into a glowing redshifted Einstein arc with ice-blue tips and mirrored counter-images.

<p>
  <img src="assets/feature-redshift.webp" width="360" alt="Close-up of relativistic wavelength-shifting lensing showing an eclipsed pulsar stretched into a fiery orange-red Einstein arc with ice-blue tips"><br>
  <sub><em>Eclipsed pulsar stretched into a redshifted Einstein arc with secondary counter-images and mutual black-hole eyebrow lensing. (Recorded with wavelength shift temporarily doubled so the color gradient stands out clearly.)</em></sub>
</p>

### Your cursor is a singularity
As you type or jump across a line, a smooth gravitational lens glides with your cursor — stretching nearby galaxies into tiny arcs, glowing subtly in the color of whatever galaxy sits underneath, and sending out a brief ripple when you leap across text. The text itself stays completely sharp, with words gently parting the stars around them and keystrokes sparking sparse little twinkles across the sky.

<p>
  <img src="assets/feature-cursor.webp" width="440" alt="Zoomed-in close-up of the gliding Einstein micro-lens, dark cursor shadow, bright photon rim, and jump sweeps around terminal text"><br>
  <sub><em>Zoomed cursor optics: gliding Einstein micro-lens, photon rim, subtle chromatic dispersion, and jump sweeps while glyphs stay razor-sharp.</em></sub>
</p>

### Built-in live control panel & battery sanity
Run `space` from any shell to switch presets, toggle individual visual layers, or dial any of the 70 shader knobs with instant live reload — no manually editing config files or smashing reload shortcuts. Four presets are built in: **Observatory** (dark), **Daytime Palomar** (light), **Quiet Reading** (freezes idle animation), and **Liquid Glass** (macOS frosted glass with floating black holes).

<p>
  <img src="assets/feature-tui.webp" width="460" alt="Interactive space control TUI browsing all 7 tabs with live reload indicator, presets, layer toggles, and sliders"><br>
  <sub><em>The <code>space</code> TUI: 7 tabs covering presets, battery policy, layer toggles, and live sliders with automatic Ghostty reload.</em></sub>
</p>

Running a real-time relativistic shader at 120 Hz on battery will warm up a laptop fast, so power modes are first-class: `auto` disables the shader when unplugged (leaving the crisp Euclid plate at zero shader GPU load), `off` freezes the cosmos until you type, and `shader-off` strips the GPU shader immediately whenever you want maximum battery life.

---

## Install

Requires **Ghostty 1.3.1+ on macOS**, **Python 3**, and [**uv**](https://docs.astral.sh/uv/) (used once to download and prepare the Euclid Perseus plates locally so the repo stays small).

```sh
git clone https://github.com/andrew-erlanger/ghostty-observatory.git
cd ghostty-observatory
./install.sh
```

- **`./install.sh`** (default `--symlink`) links the shader and tools into `~/.config/ghostty` and puts `space` and `space-toggle` in `~/.local/bin`. Keep the repo in place — edits reload live.
- **`./install.sh --copy`** makes a standalone install if you don't want to keep the checkout around.
- If `~/.local/bin` isn't on your `PATH`, add `export PATH="$HOME/.local/bin:$PATH"` to your shell profile.
- The installer backs up your existing Ghostty `config` before appending its block and leaves existing plates and settings intact. To rebuild the plates manually later, run `uv run scripts/build_plates.py`.

---

## Everyday Usage

Press **Cmd+Shift+,** once after installing to load everything, then control it from any shell:

```sh
space                            # open the interactive live-tuning TUI
space-toggle                     # cycle animated -> paused -> shader-off (0% GPU)
space preset daytime             # switch presets: observatory | daytime | quiet-reading | liquid-glass
space off                        # pause idle animation (or: on, shader-off, auto)
space get BH1_SPIN               # read or tweak any shader knob directly
space set TEXT_LENS_PX 3.0
```

**Inside `space`:** switch tabs with `Tab` or `1`–`7`, move with arrows or `j`/`k`, nudge sliders live with `←`/`→` (`[`/`]` for fine steps), press `/` to search across all settings, `r` to reset a knob, and `q` to quit.

### A few macOS notes
- **Instant live reload:** `space` uses Ghostty's native macOS AppleScript support to reload automatically on every tweak — no Accessibility permissions required. macOS may prompt once for Automation permission; if you decline, press **Cmd+Shift+,** manually.
- **Liquid Glass:** Changing window opacity on macOS requires quitting and reopening Ghostty (**Cmd+Q**) and only shows outside native fullscreen.
- **Automatic battery & dark/light sync:** On Tab 1 of `space`, you can opt into **Follow macOS Dark/Light** (swaps theme and plate together) and an optional **Background Watcher** (`launchd`, checks power and system appearance every 30 seconds). Nothing is installed into `~/Library/LaunchAgents` unless you turn it on there.

---

## Uninstall

If you enabled the optional Background Watcher, open `space` and turn it off on Tab 1 first. Then run:

```sh
./install.sh --uninstall
```

Your Ghostty `config` is backed up before the Observatory block is removed, all symlinks and scripts are cleaned up, and your prepared Euclid plates stay in `~/.config/ghostty/plates/` in case you want to reinstall later. Press **Cmd+Shift+,** afterward.

---

## Credits

Deep-field imagery from [Euclid's view of the Perseus Cluster of galaxies](https://euclid.caltech.edu/image/euclid20231107e-euclid-s-view-of-the-perseus-cluster-of-galaxies) (`euclid20231107e`) — ESA/Euclid/Euclid Consortium/NASA, image processing by J.-C. Cuillandre (CEA Paris-Saclay) and G. Anselmi, licensed under [CC BY-SA 3.0 IGO](https://creativecommons.org/licenses/by-sa/3.0/igo/).
