#!/usr/bin/env python3
"""Make the site's pictures from raw Light and Dark pairs of Nova, at 1x and 2x.

    python3 site/pictures/build.py <1x folder> [--2x <2x folder>]
    python3 site/pictures/build.py --sync-page [--page <html file>]

Each folder holds pairs named <name>-light.png and <name>-dark.png. The 2x folder holds the same
pairs at twice the size; without it, the script makes 1x pictures alone. pictures.json, beside this
script, says what to make: each picture takes the same rectangle from both of its pair, doubled at
2x. A picture with a split is one picture, not a pair: Light and Dark of its pair joined along a
diagonal. A retake is one run.

Writes into site/shared/shots/ (or --out), which it empties first:

    <picture>-<theme>.png             the 1x crop, for browsers without WebP
    <picture>-<theme>-<width>.webp    the 1x and 2x crops at their own widths, lossless, plus any
                                      smaller width from pictures.json that saves at least 20% in
                                      bytes over the next larger kept width (smaller of lossless or
                                      quality-90 WebP)
    <picture>.png, <picture>-<width>.webp
                                      the same for a split picture, which has no theme
    shots.json                        every picture's 1x size and the widths made of it

Then, unless --no-update-page is given, it brings site/index.html (or --page) into step: every
srcset of a picture lists the widths just made, and every <img> of one has its 1x width and height.

Needs Pillow with WebP. Without it installed: uv run --with pillow site/pictures/build.py <folder>
"""

import argparse
import io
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

# A scaled WebP is only emitted when it is at least 20% smaller than the next larger kept width
# (for every theme of a pair), preventing blurry scaled files from outweighing crisp lossless ones.
MAX_SCALED_RATIO = 0.80


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("raw", nargs="?", type=Path, help="the folder of 1x pairs")
    parser.add_argument("--2x", dest="raw2x", type=Path, help="the folder of 2x pairs")
    parser.add_argument("--out", type=Path, default=OUT, help="output folder for shots and shots.json")
    parser.add_argument("--page", type=Path, default=PAGE, help="HTML page to update with widths and sizes")
    parser.add_argument("--no-update-page", action="store_true", help="skip updating the HTML page")
    parser.add_argument(
        "--sync-page",
        action="store_true",
        help="update --page from existing shots.json without regenerating images",
    )
    args = parser.parse_args()

    out = args.out.resolve()
    page = args.page.resolve()

    if args.sync_page:
        if args.raw or args.raw2x:
            sys.exit("--sync-page does not take raw image folders.")
        if args.no_update_page:
            sys.exit("--sync-page cannot be combined with --no-update-page.")
        shots_path = out / "shots.json"
        if not shots_path.exists():
            sys.exit(f"Missing {shots_path}.")
        update_page(page, json.loads(shots_path.read_text()))
        return 0

    if not args.raw:
        parser.error("the following arguments are required: raw (or use --sync-page)")

    if not features.check("webp"):
        sys.exit("Pillow was built without WebP.")

    raw2x = args.raw2x
    print(f"1x: {args.raw}")
    print(f"2x: {raw2x or 'none'}")

    config = json.loads((HERE / "pictures.json").read_text())

    if out in (args.raw.resolve(), raw2x.resolve() if raw2x else None):
        sys.exit("The output folder cannot be a raw screenshot folder.")
    if out != OUT and out.exists() and any(out.iterdir()):
        sys.exit("Use an empty folder for --out.")
    out.mkdir(parents=True, exist_ok=True)
    for old in [*out.glob("*.webp"), *out.glob("*.png"), *out.glob("shots.json")]:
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
            variants = [(name, image, image2x)]
        else:
            variants = [
                (
                    f"{name}-{theme}",
                    cropped(pair[theme], crop, 1),
                    cropped(pair2x[theme], crop, 2) if pair2x else None,
                )
                for theme in THEMES
            ]

        widths = save_group(variants, config["widths"], out)
        width, height = variants[0][1].size
        shots[name] = {"width": width, "height": height, "widths": widths}
        print(f"{name}: {width}×{height}, at {', '.join(map(str, widths))}")

    (out / "shots.json").write_text(json.dumps(shots, indent=2) + "\n")

    if not args.no_update_page:
        update_page(page, shots)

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


def encode_webp(image: Image.Image, *, lossless: bool) -> bytes:
    buf = io.BytesIO()
    if lossless:
        image.save(buf, format="WEBP", lossless=True, method=6)
    else:
        image.save(buf, format="WEBP", quality=90, method=6)
    return buf.getvalue()


def encode_scaled(image: Image.Image) -> bytes:
    """Encodes a scaled image as lossless or quality-90 WebP, returning whichever is smaller."""
    lossless_bytes = encode_webp(image, lossless=True)
    lossy_bytes = encode_webp(image, lossless=False)
    return lossless_bytes if len(lossless_bytes) <= len(lossy_bytes) else lossy_bytes


def save_group(variants: list[tuple[str, Image.Image, Image.Image | None]], sizes: list[int], out: Path) -> list[int]:
    """Saves a split picture or a Light/Dark pair at its native lossless widths and worthwhile scaled widths."""
    native = variants[0][1].width
    has_2x = variants[0][2] is not None
    exact_widths = [native, 2 * native] if has_2x else [native]

    # Exact native captures stay pixel-accurate and compact as lossless WebP.
    kept_bytes: dict[str, dict[int, int]] = {}
    for stem, image, image2x in variants:
        image.save(out / f"{stem}.png", optimize=True)
        exact = {native: image}
        if image2x is not None:
            exact[2 * native] = image2x

        kept_bytes[stem] = {}
        for width, exact_image in exact.items():
            data = encode_webp(exact_image, lossless=True)
            (out / f"{stem}-{width}.webp").write_bytes(data)
            kept_bytes[stem][width] = len(data)

    # Evaluate scaled candidates largest-first against the next larger kept width.
    largest = max(exact_widths)
    candidates = sorted(
        (w for w in sizes if w < 0.9 * largest and all(abs(w - e) > 0.1 * e for e in exact_widths)),
        reverse=True,
    )
    kept_widths = set(exact_widths)

    for width in candidates:
        next_larger = min(w for w in kept_widths if w > width)
        encoded: dict[str, bytes] = {}
        worthwhile = True

        for stem, image, image2x in variants:
            source = image2x or image
            height = round(source.height * width / source.width)
            resized = source.resize((width, height), Image.LANCZOS)
            data = encode_scaled(resized)
            if len(data) > MAX_SCALED_RATIO * kept_bytes[stem][next_larger]:
                worthwhile = False
                break
            encoded[stem] = data

        if worthwhile:
            for stem, data in encoded.items():
                (out / f"{stem}-{width}.webp").write_bytes(data)
                kept_bytes[stem][width] = len(data)
            kept_widths.add(width)

    return sorted(kept_widths)


# A picture's files: <name>-<theme>-<width>.webp and <name>-<theme>.png, or, for a split picture,
# <name>-<width>.webp and <name>.png.
SRCSET = re.compile(
    r'srcset="(?P<prefix>[^"\s]*?shots/)(?P<name>[a-z0-9-]+?)(?:-(?P<theme>light|dark))?-\d+\.webp[^"]*"'
)
PNG_SRCSET = re.compile(
    r'srcset="(?P<prefix>[^"\s]*?shots/)(?P<name>[a-z0-9-]+?)(?:-(?P<theme>light|dark))?\.png"'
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

    for match in PNG_SRCSET.finditer(text):
        stem(match)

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
        try:
            label = page.relative_to(SITE)
        except ValueError:
            label = page
        print(f"updated {label}")


if __name__ == "__main__":
    sys.exit(main())
