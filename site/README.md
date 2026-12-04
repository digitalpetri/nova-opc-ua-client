# Nova's website

The website for nova.digitalpetri.com: one static page with no build step, made from Nova's own
design tokens, type and panels.

| Path | What it is |
| --- | --- |
| `index.html` | The page. |
| `style.css` | Its styles: Nova's Palette roles, Light and Dark. |
| `script.js` | The Theme switch, which shows the page and its pictures in Light or Dark. |
| `shared/shots/` | The pictures of Nova, made by `pictures/build.py`. |
| `shared/fonts/` | Self-hosted fonts, each with its licence. |
| `shared/icon/` | Nova's icon, from Nova's source. |
| `pictures/` | The script that makes the pictures, and the list of what it makes. Not served. |

## Preview

```sh
python3 -m http.server --directory site 8000
```

Then open http://localhost:8000/.

## Publishing

`.github/workflows/website.yml` publishes the site to GitHub Pages on each push to `main` that changes
`site/`. It serves `index.html`, `style.css`, `script.js` and `shared/`; the README and `pictures/` stay
behind. The repository's Pages settings name the custom domain, `nova.digitalpetri.com`, and DNS points
`nova` at `digitalpetri.github.io` with a CNAME record.

## Theme

The page starts in the reader's last choice of theme, else their light or dark preference, which it
follows until they choose. The choice is kept in `localStorage`. Without JavaScript, the page follows
the preference and the Theme switch stays hidden.

## Pictures

Every picture comes from a pair, Light and Dark, taken the same in all but the theme, at 1x and at
2x. To make the site's pictures from a set of raw pairs:

```sh
python3 site/pictures/build.py <1x folder> --2x <2x folder>
```

Each folder holds `<name>-light.png` and `<name>-dark.png`. `pictures/pictures.json` lists each
picture the page uses and its crop, in 1x pixels, which the script takes from both of a pair and
doubles at 2x. The script empties `shared/shots/`, writes a lossless WebP of each picture at its 1x
and 2x widths, lossy WebPs at smaller widths, and a 1x PNG for browsers without WebP. Then it updates
the page's `srcset`, `width` and `height` to match, so a retake is this one command. Browsers choose
the width for the reader's screen and pixel density.

The script needs Pillow with WebP. Without Pillow installed, run it with
`uv run --with pillow site/pictures/build.py …`.

In the page, a pair is two `<picture>` elements, `.shot-light` and `.shot-dark`, stacked in one
`.shot`. CSS shows the one for the page's theme.

A picture with a `split` in `pictures.json` is one picture, not a pair: its pair's Light and Dark
joined along a diagonal, as in the repository's README. It shows the same in either theme.

Pictures are square, as Nova's windows are. A crop of a whole window or a dialog ends on Nova's own
frame, which is its only edge. A crop from inside the window has no frame, so its `.shot` has the
class `edge`, and the page draws one in the frame's color.

## Fonts

| Font | Source | Licence |
| --- | --- | --- |
| Noto Sans | Nova's source | SIL Open Font License 1.1 |
| JetBrains Mono | FlatLaf's JetBrains Mono package, as Nova uses it | SIL Open Font License 1.1 |

Each is subset to Latin and saved as WOFF2. The page loads nothing from another host.

## Links that will move

The user manual's links point at `blob/main/docs/manual/<Page>.md`. When the manual moves to the
repository's wiki, replace `blob/main/docs/manual/` with `wiki/` and drop `.md`.
