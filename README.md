# graphics

Collection of graphics and media from Fine Grain Solutions.

- [Logos](#logos)
- [Stream screens](#stream-screens)
- [Flags](#flags)
- [License](#license)

## Logos

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="logos/svg/fgs-lockup-horizontal-light.svg">
  <img src="logos/svg/fgs-lockup-horizontal-dark.svg" alt="Fine Grain Solutions lockup" width="600">
</picture>

A magnifying glass over a single grain of rice, the "grain" in Fine Grain Solutions. The name is set in Paper Mono.

| Folder | What's inside |
|---|---|
| `logos/svg/` | Vector logos: `mark` (the magnifier and grain alone), `wordmark` (the name alone), and `lockup` (both) in horizontal, stacked and compact layouts. `light` versions are for dark backgrounds, `dark` versions for light ones. |
| `logos/png/` | The same logos at 1200 px wide, each on a `dark`, `light` or `transparent` background, as named after the `--`. |
| `logos/favicon/` | Site icons: `favicon.ico`, PNGs from 16 to 512 px, and a simplified mark (`fgs-favicon-16`) that stays readable at tiny sizes. |
| `logos/banners/` | GitHub profile banners (2560×640, dark and light) and the X header (1500×500). |
| `logos/pfps/` | Profile pictures: X (1000×1000, dark or transparent) and Tindie (250×250). |
| `logos/animated/` | A 3.5 second looping logo animation as MP4, in 1080×1080 (square) and 1200×630 (link preview), each with a still poster frame. |

| Banner, dark | Banner, light |
|---|---|
| ![GitHub banner, dark](logos/banners/fgs-github-banner-dark-2560x640.png) | ![GitHub banner, light](logos/banners/fgs-github-banner-light-2560x640.png) |

<img src="logos/pfps/fgs-x-profile-dark-1000.png" alt="Profile picture" width="160"> <img src="logos/animated/fgs-logo-anim-1200x630-poster.png" alt="Logo animation poster frame" width="305">

**Rebuilding the animation:** the animation is an HTML page (`logos/animated/source/fgs-logo-anim.html`) recorded frame by frame with headless Chrome. It needs Node.js, Google Chrome and ffmpeg:

```sh
cd logos/animated/source
npm install
node render.js 1080 1080 fgs-logo-anim-1080x1080.mp4
node render.js 1200 630 fgs-logo-anim-1200x630.mp4
```

Each run writes the MP4 and a matching `-poster.png`. `render.js` expects Chrome at `/usr/bin/google-chrome`.

## Stream screens

Full HD (1920×1080) screens for livestreams.

| Starting soon | Be right back | Stream ending |
|---|---|---|
| ![Starting soon](stream/starting-soon-1920x1080.png) | ![Be right back](stream/be-right-back-1920x1080.png) | ![Stream ending](stream/stream-ending-1920x1080.png) |

**Rebuilding or making a new screen:** install [Typst](https://typst.app) and the [Paper Mono](https://github.com/paper-design/paper-mono) font (SIL Open Font License), then run:

```sh
sh stream/source/build.sh /path/to/paper-mono/fonts/ttf
```

Leave out the font path if Paper Mono is installed on your system. To add a screen, add a line to `build.sh` with a file name, the small orange label, and the big headline.

## Flags

### Come and Take It (neural network)

A neural network under a lone star, above "COME AND TAKE IT". Two inputs, five hidden nodes, one output. Drawn as a clean 3:2 vector so it scales to any size, from a sticker to a full flag.

| | | |
|---|---|---|
| ![Classic](flags/come-and-take-it/svg/classic.svg) **classic** | ![Inverted](flags/come-and-take-it/svg/inverted.svg) **inverted** | ![FGS dark](flags/come-and-take-it/svg/fgs-dark.svg) **fgs-dark** |
| ![Lone star](flags/come-and-take-it/svg/lone-star.svg) **lone-star** | ![Navy](flags/come-and-take-it/svg/navy.svg) **navy** | ![Parchment](flags/come-and-take-it/svg/parchment.svg) **parchment** |
| ![Gadsden yellow](flags/come-and-take-it/svg/gadsden-yellow.svg) **gadsden-yellow** | ![Terminal](flags/come-and-take-it/svg/terminal.svg) **terminal** | |

Two more have no background, for shirts, stickers and overlays: `transparent-black` and `transparent-white`.

| Scheme | Background | Network and text | Star |
|---|---|---|---|
| classic | `#FFFFFF` | `#111111` | `#111111` |
| inverted | `#0B0B0C` | `#F2F2F0` | `#F2F2F0` |
| fgs-dark | `#0B0B0C` | `#E8E8E6` (lines `#8C8C92`) | `#EC5C39` |
| lone-star | `#FFFFFF` | `#002868` | `#BF0A30` |
| navy | `#002868` | `#FFFFFF` | `#BF0A30` |
| parchment | `#EDE3CC` | `#1E1A14` | `#1E1A14` |
| gadsden-yellow | `#F5C518` | `#111111` | `#111111` |
| terminal | `#000000` | `#33FF66` (lines `#1F9E40`) | `#33FF66` |
| transparent-black | none | `#111111` | `#111111` |
| transparent-white | none | `#FFFFFF` | `#FFFFFF` |

**Files**

- `flags/come-and-take-it/svg/` holds one SVG per scheme. The text is converted to outlines, so it looks the same without any fonts installed.
- `flags/come-and-take-it/source/` holds the source (`flag.typ`) and `build.sh`.

**Building PDF and PNG**

Install [Typst](https://typst.app), then run:

```sh
sh flags/come-and-take-it/source/build.sh
```

This writes every scheme as SVG, PDF (for print) and a 3000×2000 PNG into `svg/`, `pdf/` and `png/`.

**Adding a color scheme**

Add one line to `build.sh` with a name and four colors (background, network and text, star, lines), then run it. Use `none` as the background for a transparent version.

### Dont Tread On Me (USB)

The snake is a single cable coiled in a spiral, rising into the end of a USB symbol, above "DONT TREAD ON ME". Drawn as a 3:2 vector like the flag above.

| | | |
|---|---|---|
| ![Gadsden yellow](flags/dont-tread-on-me/svg/gadsden-yellow.svg) **gadsden-yellow** | ![Classic](flags/dont-tread-on-me/svg/classic.svg) **classic** | ![Inverted](flags/dont-tread-on-me/svg/inverted.svg) **inverted** |
| ![FGS dark](flags/dont-tread-on-me/svg/fgs-dark.svg) **fgs-dark** | ![Lone star](flags/dont-tread-on-me/svg/lone-star.svg) **lone-star** | ![Navy](flags/dont-tread-on-me/svg/navy.svg) **navy** |
| ![Parchment](flags/dont-tread-on-me/svg/parchment.svg) **parchment** | ![Terminal](flags/dont-tread-on-me/svg/terminal.svg) **terminal** | |

Two more have no background: `transparent-black` and `transparent-white`.

| Scheme | Background | Snake and text | Dot, square and arrow |
|---|---|---|---|
| gadsden-yellow | `#F5C518` | `#111111` | `#111111` |
| classic | `#FFFFFF` | `#111111` | `#111111` |
| inverted | `#0B0B0C` | `#F2F2F0` | `#F2F2F0` |
| fgs-dark | `#0B0B0C` | `#E8E8E6` | `#EC5C39` |
| lone-star | `#FFFFFF` | `#002868` | `#BF0A30` |
| navy | `#002868` | `#FFFFFF` | `#FFFFFF` |
| parchment | `#EDE3CC` | `#1E1A14` | `#1E1A14` |
| terminal | `#000000` | `#33FF66` | `#33FF66` |
| transparent-black | none | `#111111` | `#111111` |
| transparent-white | none | `#FFFFFF` | `#FFFFFF` |

**Files:** `flags/dont-tread-on-me/` has the same layout as the flag above: `svg/` (text converted to outlines), `pdf/` for print, `png/` at 3000×2000, and `source/` with `flag.typ` and `build.sh`.

**Rebuilding:** run `sh flags/dont-tread-on-me/source/build.sh` with [Typst](https://typst.app) installed. To add a scheme, add a line to `build.sh` with a name and three colors (background, snake and text, accent for the dot, square and arrow).

### Come and Take It (GPU, 2-fan and 3-fan)

A PCIe GPU silhouette under a lone star, above "COME AND TAKE IT", in both **2-fan** and **3-fan** versions. Drawn as clean 3:2 vectors with true `evenodd` cutouts for the fan blades, hubs, and PCIe edge connector pins so the transparent variants drop cleanly onto any background.

**2-fan**

| | | |
|---|---|---|
| ![2-fan Classic](flags/come-and-take-it-gpu/2-fan/svg/classic.svg) **classic** | ![2-fan Inverted](flags/come-and-take-it-gpu/2-fan/svg/inverted.svg) **inverted** | ![2-fan FGS dark](flags/come-and-take-it-gpu/2-fan/svg/fgs-dark.svg) **fgs-dark** |
| ![2-fan Lone star](flags/come-and-take-it-gpu/2-fan/svg/lone-star.svg) **lone-star** | ![2-fan Navy](flags/come-and-take-it-gpu/2-fan/svg/navy.svg) **navy** | ![2-fan Parchment](flags/come-and-take-it-gpu/2-fan/svg/parchment.svg) **parchment** |
| ![2-fan Gadsden yellow](flags/come-and-take-it-gpu/2-fan/svg/gadsden-yellow.svg) **gadsden-yellow** | ![2-fan Terminal](flags/come-and-take-it-gpu/2-fan/svg/terminal.svg) **terminal** | |

**3-fan**

| | | |
|---|---|---|
| ![3-fan Classic](flags/come-and-take-it-gpu/3-fan/svg/classic.svg) **classic** | ![3-fan Inverted](flags/come-and-take-it-gpu/3-fan/svg/inverted.svg) **inverted** | ![3-fan FGS dark](flags/come-and-take-it-gpu/3-fan/svg/fgs-dark.svg) **fgs-dark** |
| ![3-fan Lone star](flags/come-and-take-it-gpu/3-fan/svg/lone-star.svg) **lone-star** | ![3-fan Navy](flags/come-and-take-it-gpu/3-fan/svg/navy.svg) **navy** | ![3-fan Parchment](flags/come-and-take-it-gpu/3-fan/svg/parchment.svg) **parchment** |
| ![3-fan Gadsden yellow](flags/come-and-take-it-gpu/3-fan/svg/gadsden-yellow.svg) **gadsden-yellow** | ![3-fan Terminal](flags/come-and-take-it-gpu/3-fan/svg/terminal.svg) **terminal** | |

Both versions also include `transparent-black` and `transparent-white` with no background.

| Scheme | Background | GPU and text | Star |
|---|---|---|---|
| classic | `#FFFFFF` | `#111111` | `#111111` |
| inverted | `#0B0B0C` | `#F2F2F0` | `#F2F2F0` |
| fgs-dark | `#0B0B0C` | `#E8E8E6` | `#EC5C39` |
| lone-star | `#FFFFFF` | `#002868` | `#BF0A30` |
| navy | `#002868` | `#FFFFFF` | `#BF0A30` |
| parchment | `#EDE3CC` | `#1E1A14` | `#1E1A14` |
| gadsden-yellow | `#F5C518` | `#111111` | `#111111` |
| terminal | `#000000` | `#33FF66` | `#33FF66` |
| transparent-black | none | `#111111` | `#111111` |
| transparent-white | none | `#FFFFFF` | `#FFFFFF` |

**Files:** `flags/come-and-take-it-gpu/2-fan/` and `flags/come-and-take-it-gpu/3-fan/` each hold `svg/` (text baked to vector outlines), `pdf/` for print, and `png/` at 3000×2000; `flags/come-and-take-it-gpu/source/` holds `build.py` and `build.sh`.

**Rebuilding:** run `sh flags/come-and-take-it-gpu/source/build.sh` with Python 3 and [Typst](https://typst.app) installed. To add a scheme, add a tuple to `SCHEMES` in `build.py` and re-run.

## License

Licensed under [CC BY-NC 4.0](LICENSE.md): free to share and adapt with credit, no commercial use without written permission. See [LICENSE.md](LICENSE.md) for how to give credit.
