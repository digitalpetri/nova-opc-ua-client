# Nova's website

[Nova's website](https://nova.digitalpetri.com/) serves a static homepage and the user manual.
Edit the homepage here and the manual in [docs/manual](../docs/manual/).

| Path | What it is |
| --- | --- |
| `index.html` | Homepage, including search metadata and structured data. |
| `build.py` | Assemble the site, render the manual, and write the sitemap. |
| `check.py` | Check the assembled site before publication. |
| `shared/og/` | The 1200 × 630 PNG shown when someone shares the homepage. |
| `style.css` | Its styles: Nova's Palette roles, Light and Dark. |
| `script.js` | The Theme switch, which shows the page and its pictures in Light or Dark. |
| `shared/shots/` | The pictures of Nova, made by `pictures/build.py`. |
| `shared/fonts/` | Self-hosted fonts, each with its licence. |
| `shared/icon/` | Nova's icon, from Nova's source. |
| `pictures/` | The script that makes the pictures, and the list of what it makes. Not served. |

## Build and preview

From the repository root, use a Python 3.14 virtual environment to run the same checks as
the Pages workflow.

```sh
python3 -m pip install -r site/requirements.txt
python3 site/build.py
python3 site/check.py
python3 -m http.server --directory _site 8000
```

Open http://localhost:8000/ and http://localhost:8000/manual/. Serve the assembled directory at
the root so the manual's links and assets resolve. The generated files in `_site/` stay out of Git.

## Publishing

[The Pages workflow](../.github/workflows/website.yml) builds and checks pull requests that
change `site/`, `docs/manual/`, or the workflow itself. It publishes the site when those changes
land on `main` or when run manually. The repository's Pages settings name
the custom domain, `nova.digitalpetri.com`. DNS points `nova` at `digitalpetri.github.io` with a CNAME.

When adding a manual page, link it from the [sidebar](../docs/manual/_Sidebar.md) and
[manual home](../docs/manual/Home.md). Keep Markdown links relative to the source document.
The build turns them into links under `/manual/` and includes the published pages in `/sitemap.xml`.
Keep filenames stable because they determine the published URLs.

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
and 2x widths, and a 1x PNG for browsers without WebP. For intermediate widths the script tries
lossless and quality-90 WebP. It keeps the smaller encoding only when it saves at least 20% over
the next larger width in both themes. Then it updates the page's `srcset`, `width` and `height` to match, so a retake is this one command. Browsers choose
the width for the reader's screen and pixel density.

The script needs Pillow with WebP. Without Pillow installed, run it with
`uv run --with pillow site/pictures/build.py …`.

Each pair shares a single `<picture>`. The browser picks a source using the system theme.
The theme switch overrides the dark sources' media queries when the reader makes a choice.
The hero starts its high-priority request as soon as the saved theme has been applied.
The other screenshots load lazily.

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

## What’s New

Add one Markdown file under `site/whats-new/` for each feature announcement. Use the
version as its filename, such as `1.0.0.md`. The filename determines the permanent
URL and Atom ID. Copy the TOML header between the `+++` lines in
[the 1.0.0 entry](whats-new/1.0.0.md). Set the title, publication timestamp with
time zone and a one-sentence summary. The template supplies the H1 and first
paragraph. Start the body with the next paragraph and use H2 for sections.

For a screenshot, supply a name and alt text. The template pairs the corresponding
`site/shared/shots/<name>-light.png` and `-dark.png`. Omit both fields for a text-only
article. Use site paths such as `/manual/your-first-connection/` for links.
Include a link to the full GitHub release notes for that version.

Every file in that directory ending in `.md` goes live on deployment, even if its date
is in the future. Keep drafts local. The build sorts by publication time, links the
latest article from the homepage, and generates the archive, Atom feed and sitemap.
Check both themes, the homepage link and the feed before publishing.
