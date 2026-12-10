# graphics

Collection of graphics and media from Fine Grain Solutions.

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
