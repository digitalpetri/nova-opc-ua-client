#!/usr/bin/env python3
"""Make the site's pictures from raw Light and Dark pairs of Nova, at 1x and 2x.

    python3 site/pictures/build.py <1x folder> [--2x <2x folder>]

Each folder holds pairs named <name>-light.png and <name>-dark.png. The 2x folder holds the same
pairs at twice the size; without it, the script makes 1x pictures alone. pictures.json, beside this
script, says what to make: each picture takes the same rectangle from both of its pair, doubled at
2x. A picture with a split is one picture, not a pair: Light and Dark of its pair joined along a
diagonal. A retake is one run.

Writes into site/shared/shots/, which it empties first:

    <picture>-<theme>.png             the 1x crop, for browsers without WebP
    <picture>-<theme>-<width>.webp    the 1x and 2x crops at their own widths, lossless, and the
                                      widths from pictures.json between and below them, lossy
    <picture>.png, <picture>-<width>.webp
                                      the same for a split picture, which has no theme
    shots.json                        every picture's 1x size and the widths made of it

Then it brings site/index.html into step: every srcset of a picture lists the widths just made, and
every <img> of one has its 1x width and height.

Needs Pillow with WebP. Without it installed: uv run --with pillow site/pictures/build.py <folder>
"""

import argparse
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, features

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
PAGE = SITE / "index.html"
OUT = SITE / "shared" / "shots"
THEMES = ("light", "dark")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("raw", type=Path, help="the folder of 1x pairs")
    parser.add_argument("--2x", dest="raw2x", type=Path, help="the folder of 2x pairs")
    args = parser.parse_args()

    if not features.check("webp"):
        sys.exit("Pillow was built without WebP.")

    raw2x = args.raw2x
    print(f"1x: {args.raw}")
    print(f"2x: {raw2x or 'none'}")

    config = json.loads((HERE / "pictures.json").read_text())

    OUT.mkdir(parents=True, exist_ok=True)
    for old in [*OUT.glob("*.webp"), *OUT.glob("*.png"), *OUT.glob("shots.json")]:
        old.unlink()

    shots = {}
    for picture in config["pictures"]:
        name = picture["name"]
        crop = picture.get("crop")
        split = picture.get("split")

        pair = load_pair(args.raw, picture["from"])
        pair2x = load_pair(raw2x, picture["from"]) if raw2x else None
        if pair2x and pair2x["light"].size != tuple(2 * n for n in pair["light"].size):
            sys.exit(f"{picture['from']}: 2x is {pair2x['light'].size}, not twice {pair['light'].size}.")

        if split:
            image = joined(pair, crop, split, 1)
            image2x = joined(pair2x, crop, split, 2) if pair2x else None
            widths = save(image, image2x, name, config["widths"])
        else:
            for theme in THEMES:
                image = cropped(pair[theme], crop, 1)
                image2x = cropped(pair2x[theme], crop, 2) if pair2x else None
                widths = save(image, image2x, f"{name}-{theme}", config["widths"])

        width, height = image.size
        shots[name] = {"width": width, "height": height, "widths": widths}
        print(f"{name}: {width}×{height}, at {', '.join(map(str, widths))}")

    (OUT / "shots.json").write_text(json.dumps(shots, indent=2) + "\n")

    update_page(PAGE, shots)

    return 0


def load_pair(raw: Path, name: str) -> dict:
    pair = {}
    for theme in THEMES:
        path = raw / f"{name}-{theme}.png"
        if not path.exists():
            sys.exit(f"Missing {path}.")
        pair[theme] = Image.open(path).convert("RGB")

    if pair["light"].size != pair["dark"].size:
        sys.exit(f"{raw / name}: Light is {pair['light'].size}, Dark {pair['dark'].size}; a pair must match.")

    return pair


def cropped(image: Image.Image, crop: list | None, scale: int) -> Image.Image:
    if not crop:
        return image

    x, y, w, h = (n * scale for n in crop)
    if x + w > image.width or y + h > image.height:
        sys.exit(f"The crop {crop} at {scale}x falls outside {image.size}.")

    return image.crop((x, y, x + w, y + h))


def joined(pair: dict, crop: list | None, split: dict, scale: int) -> Image.Image:
    """Light above and left of a diagonal seam, Dark below and right, with a drawn line along it.

    The seam runs from (top, 0) to (bottom, height), in 1x pixels of the cropped picture. This is
    the README's diagonal, from plans/user-docs/diagonal_split.py, at any scale.
    """
    light = cropped(pair["light"], crop, scale).convert("RGBA")
    dark = cropped(pair["dark"], crop, scale).convert("RGBA")
    w, h = light.size
    top, bottom = split["top"] * scale, split["bottom"] * scale
    line, shadow = 3 * scale, 9 * scale

    # Drawn at four times the size, then reduced, for smooth edges.
    s = 4
    mask = Image.new("L", (w * s, h * s), 0)
    ImageDraw.Draw(mask).polygon([(0, 0), (top * s, 0), (bottom * s, h * s), (0, h * s)], fill=255)
    out = Image.composite(light, dark, mask.resize((w, h), Image.LANCZOS))

    shade = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(shade).line([(top, 0), (bottom, h)], fill=(0, 0, 0, 110), width=shadow)
    out = Image.alpha_composite(out, shade.filter(ImageFilter.GaussianBlur(shadow / 2)))

    seam = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
    ImageDraw.Draw(seam).line([(top * s, -s), (bottom * s, (h + 1) * s)], fill=(255, 255, 255, 235), width=line * s)
    out = Image.alpha_composite(out, seam.resize((w, h), Image.LANCZOS))

    return out.convert("RGB")


def save(image: Image.Image, image2x: Image.Image | None, stem: str, sizes: list) -> list:
    """Saves one picture, or one theme of one, at every width; returns the widths, smallest first."""
    image.save(OUT / f"{stem}.png", optimize=True)

    # A screenshot at its own size is smallest, and exact, saved lossless. Scaled, its smoothed
    # edges compress far better lossy. Scaled pictures come from the 2x capture where there is one.
    native = image.width
    exact = {native: image}
    if image2x:
        exact[2 * native] = image2x

    source = image2x or image
    largest = max(exact)
    scaled = [w for w in sizes if w < 0.9 * largest and all(abs(w - e) > 0.1 * e for e in exact)]

    for width, exact_image in exact.items():
        exact_image.save(OUT / f"{stem}-{width}.webp", lossless=True, method=6)

    for width in scaled:
        height = round(source.height * width / source.width)
        resized = source.resize((width, height), Image.LANCZOS)
        resized.save(OUT / f"{stem}-{width}.webp", quality=90, method=6)

    return sorted([*exact, *scaled])


# A picture's files: <name>-<theme>-<width>.webp and <name>-<theme>.png, or, for a split picture,
# <name>-<width>.webp and <name>.png.
SRCSET = re.compile(
    r'srcset="(?P<prefix>[^"\s]*?shots/)(?P<name>[a-z0-9-]+?)(?:-(?P<theme>light|dark))?-\d+\.webp[^"]*"'
)
IMG = re.compile(
    r'<img src="(?P<prefix>[^"\s]*?shots/)(?P<name>[a-z0-9-]+?)(?:-(?P<theme>light|dark))?\.png"'
    r' width="\d+" height="\d+"'
)


def update_page(page: Path, shots: dict) -> None:
    text = page.read_text()

    def stem(match: re.Match) -> str:
        if match["name"] not in shots:
            sys.exit(f"{page}: no picture named {match['name']}.")
        theme = f"-{match['theme']}" if match["theme"] else ""
        return f"{match['prefix']}{match['name']}{theme}"

    def srcset(match: re.Match) -> str:
        base = stem(match)
        widths = shots[match["name"]]["widths"]
        return 'srcset="' + ", ".join(f"{base}-{w}.webp {w}w" for w in widths) + '"'

    def img(match: re.Match) -> str:
        base = stem(match)
        shot = shots[match["name"]]
        return f'<img src="{base}.png" width="{shot["width"]}" height="{shot["height"]}"'

    updated = IMG.sub(img, SRCSET.sub(srcset, text))
    if updated != text:
        page.write_text(updated)
        print(f"updated {page.relative_to(SITE)}")


if __name__ == "__main__":
    sys.exit(main())
