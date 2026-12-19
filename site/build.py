#!/usr/bin/env python3
"""Build the static Nova website and on-domain user manual into _site/.

Usage:
    python3 site/build.py
    python3 site/build.py --output /tmp/nova-site

Reads static site assets from site/ and Markdown manual pages from docs/manual/
(structured by docs/manual/_Sidebar.md), renders each manual page to clean
lowercase directory routes under /manual/, copies served assets only, and
generates the root sitemap.xml.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import UTC, datetime
import json
from pathlib import Path
import re
import shutil
import struct
import sys
import tempfile
import tomllib
from urllib.parse import unquote
import xml.etree.ElementTree as ET

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown_it import MarkdownIt
from markdown_it.token import Token

ORIGIN = "https://nova.digitalpetri.com"
GITHUB_MANUAL_BLOB_BASE = "https://github.com/digitalpetri/nova-opc-ua-client/blob/main/docs/manual"
HOME_FILENAME = "Home.md"
SIDEBAR_FILENAME = "_Sidebar.md"
HOME_HEADING = "Nova User Manual"
HOME_HTML_TITLE = "Nova User Manual — OPC UA Client Documentation"
HOME_DESCRIPTION = (
    "User manual for Nova, a free desktop OPC UA client built on Eclipse Milo "
    "for Linux (x64), macOS (Apple silicon), and Windows (x64)."
)
SIDEBAR_HOME_LABEL = "Manual overview"
DEFAULT_OG_ALT = (
    "Nova desktop OPC UA client showing the address space tree, "
    "node attributes, and references"
)

SERVED_SITE_FILES = (
    "style.css",
    "manual.css",
    "script.js",
    "robots.txt",
)

RESERVED_SLUGS = frozenset({"images"})
RESERVED_HEADING_IDS = frozenset({"main", "manual-nav-disclosure"})

SIDEBAR_HOME_RE = re.compile(r"^\*\*\[([^\]]+)\]\(([^)]+)\)\*\*$")
SIDEBAR_GROUP_RE = re.compile(r"^\*\*([^*]+)\*\*$")
SIDEBAR_ITEM_RE = re.compile(r"^-\s+\[([^\]]+)\]\(([^)]+)\)$")


class BuildError(RuntimeError):
    """Raised when manual sources, links, or build inputs fail validation."""


@dataclass(frozen=True)
class SidebarItem:
    title: str
    filename: str
    slug: str
    url: str


@dataclass(frozen=True)
class SidebarGroup:
    title: str
    pages: list[SidebarItem]


@dataclass(frozen=True)
class TocEntry:
    id: str
    title: str


@dataclass(frozen=True)
class OgImage:
    url: str
    mime_type: str
    width: int
    height: int
    alt: str


@dataclass
class ManualPage:
    filename: str
    slug: str
    url: str
    canonical_url: str
    github_url: str
    is_home: bool
    section: str | None
    title: str
    heading: str
    html_title: str
    description: str
    tokens: list[Token]
    heading_ids: set[str]
    heading_id_by_token_index: dict[int, tuple[str, str]]
    toc: list[TocEntry]
    og_image: OgImage
    prev_page: SidebarItem | None = None
    next_page: SidebarItem | None = None
    body_html: str = ""
    json_ld: str = ""


def slug_for_filename(filename: str) -> str:
    """Return a clean lowercase URL slug for a manual Markdown filename."""
    if filename == HOME_FILENAME:
        return ""

    stem = Path(filename).stem
    cleaned = stem.replace("'", "").replace("\u2019", "").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", cleaned).strip("-")

    if not slug:
        raise BuildError(f"Could not derive a URL slug from {filename!r}.")
    if slug in RESERVED_SLUGS:
        raise BuildError(f"Manual page {filename!r} collides with reserved slug {slug!r}.")

    return slug


def url_for_slug(slug: str) -> str:
    return "/manual/" if not slug else f"/manual/{slug}/"


def heading_slug(text: str) -> str:
    """Generate a deterministic GitHub-style heading anchor slug."""
    cleaned = text.strip().lower()
    cleaned = re.sub(r"['\u2019`]", "", cleaned)
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    cleaned = re.sub(r"\s+", "-", cleaned)
    cleaned = re.sub(r"-+", "-", cleaned).strip("-")
    return cleaned or "section"


def inline_plain_text(token: Token) -> str:
    """Extract clean plain text from a markdown-it inline token."""
    parts: list[str] = []
    for child in token.children or ():
        if child.type in ("text", "code_inline"):
            parts.append(child.content)
        elif child.type in ("softbreak", "hardbreak"):
            parts.append(" ")
    return re.sub(r"\s+", " ", "".join(parts)).strip()


def truncate_description(text: str, limit: int = 160) -> str:
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return f"{cut}\u2026"


def png_size(path: Path) -> tuple[int, int]:
    """Read the dimensions in the PNG header so the browser can reserve space."""
    with path.open("rb") as stream:
        header = stream.read(24)
    if len(header) != 24 or not header.startswith(b"\x89PNG\r\n\x1a\n") or header[12:16] != b"IHDR":
        raise BuildError(f"Expected a PNG screenshot: {path}")
    return struct.unpack(">II", header[16:24])


def parse_sidebar(manual_dir: Path) -> tuple[SidebarItem, list[SidebarGroup], list[SidebarItem]]:
    """Parse docs/manual/_Sidebar.md and verify full 1:1 coverage of docs/manual/*.md."""
    sidebar_path = manual_dir / SIDEBAR_FILENAME
    if not sidebar_path.is_file():
        raise BuildError(f"Missing sidebar file: {sidebar_path}")

    home_item: SidebarItem | None = None
    groups: list[SidebarGroup] = []
    current_group: SidebarGroup | None = None
    seen_files: set[str] = set()
    seen_slugs: dict[str, str] = {}

    def register_item(title: str, raw_target: str) -> SidebarItem:
        filename = unquote(raw_target.strip())
        if "/" in filename or "\\" in filename or not filename.endswith(".md"):
            raise BuildError(f"Invalid sidebar target {raw_target!r} in {sidebar_path}")
        if filename in seen_files:
            raise BuildError(f"Duplicate sidebar entry for {filename!r} in {sidebar_path}")
        target_path = manual_dir / filename
        if not target_path.is_file():
            raise BuildError(f"Sidebar references missing manual file: {target_path}")

        slug = slug_for_filename(filename)
        if slug in seen_slugs:
            raise BuildError(
                f"Slug collision {slug!r} between {seen_slugs[slug]!r} and {filename!r}"
            )
        seen_files.add(filename)
        seen_slugs[slug] = filename
        return SidebarItem(title=title.strip(), filename=filename, slug=slug, url=url_for_slug(slug))

    for lineno, raw_line in enumerate(sidebar_path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue

        if m := SIDEBAR_HOME_RE.match(line):
            if home_item is not None:
                raise BuildError(f"Multiple top-level links in {sidebar_path}:{lineno}")
            item = register_item(m.group(1), m.group(2))
            if item.filename != HOME_FILENAME:
                raise BuildError(
                    f"Expected top-level sidebar link to point to {HOME_FILENAME}, got {item.filename!r}"
                )
            home_item = item
        elif m := SIDEBAR_GROUP_RE.match(line):
            current_group = SidebarGroup(title=m.group(1).strip(), pages=[])
            groups.append(current_group)
        elif m := SIDEBAR_ITEM_RE.match(line):
            if current_group is None:
                raise BuildError(f"Sidebar link before any section heading at {sidebar_path}:{lineno}")
            current_group.pages.append(register_item(m.group(1), m.group(2)))
        else:
            raise BuildError(f"Unrecognized syntax in {sidebar_path}:{lineno}: {line!r}")

    if home_item is None:
        raise BuildError(f"{sidebar_path} does not link to {HOME_FILENAME}")

    empty_groups = [g.title for g in groups if not g.pages]
    if empty_groups:
        raise BuildError(f"Empty section(s) in {sidebar_path}: {', '.join(empty_groups)}")

    disk_files = {p.name for p in manual_dir.glob("*.md") if p.name != SIDEBAR_FILENAME}
    unlisted = sorted(disk_files - seen_files)
    if unlisted:
        raise BuildError(
            f"Manual page(s) missing from {SIDEBAR_FILENAME}: {', '.join(unlisted)}"
        )

    ordered: list[SidebarItem] = [home_item]
    for group in groups:
        ordered.extend(group.pages)

    return home_item, groups, ordered


def create_markdown_parser() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])
    # Wrap wide tables so they can scroll without widening the page.
    md.renderer.rules["table_open"] = lambda *_: '<div class="table-wrap"><table>\n'
    md.renderer.rules["table_close"] = lambda *_: '</table></div>\n'
    return md


def resolve_manual_image(manual_dir: Path, raw_src: str, source_filename: str) -> tuple[str, Path]:
    """Validate a relative manual image path and return its normalized path under /manual/."""
    rel = unquote(raw_src.strip())
    if rel.startswith("./"):
        rel = rel[2:]

    rel_path = Path(rel)
    if rel_path.is_absolute() or ".." in rel_path.parts or not rel.startswith("images/"):
        raise BuildError(f"{source_filename}: unsupported image path {raw_src!r}")

    disk_path = (manual_dir / rel_path).resolve()
    images_root = (manual_dir / "images").resolve()
    if images_root not in disk_path.parents or not disk_path.is_file():
        raise BuildError(f"{source_filename}: missing image {raw_src!r}")

    return rel_path.as_posix(), disk_path


def parse_manual_pages(
    md: MarkdownIt,
    manual_dir: Path,
    groups: list[SidebarGroup],
    ordered_items: list[SidebarItem],
    fallback_og: OgImage,
) -> list[ManualPage]:
    """Pass 1: parse all Markdown files, extract metadata, TOC entries, and heading IDs."""
    section_by_file: dict[str, str] = {}
    for group in groups:
        for item in group.pages:
            section_by_file[item.filename] = group.title

    pages: list[ManualPage] = []
    seen_html_titles: dict[str, str] = {}
    seen_descriptions: dict[str, str] = {}

    for index, item in enumerate(ordered_items):
        source_path = manual_dir / item.filename
        tokens = md.parse(source_path.read_text(encoding="utf-8"))

        h1_text: str | None = None
        first_para: str | None = None
        heading_ids: set[str] = set()
        heading_id_by_token_index: dict[int, tuple[str, str]] = {}
        heading_counts: dict[str, int] = {}
        toc: list[TocEntry] = []
        first_image: OgImage | None = None

        for i, token in enumerate(tokens):
            if token.type == "heading_open":
                inline = tokens[i + 1]
                plain = inline_plain_text(inline)
                if token.tag == "h1" and h1_text is None:
                    h1_text = plain
                else:
                    base_id = heading_slug(plain)
                    candidate = base_id
                    if candidate in RESERVED_HEADING_IDS or candidate in heading_ids:
                        count = heading_counts.get(base_id, 0) + 1
                        while f"{base_id}-{count}" in heading_ids or f"{base_id}-{count}" in RESERVED_HEADING_IDS:
                            count += 1
                        heading_counts[base_id] = count
                        candidate = f"{base_id}-{count}"
                    else:
                        heading_counts.setdefault(base_id, 0)

                    heading_ids.add(candidate)
                    heading_id_by_token_index[i] = (candidate, plain)
                    if token.tag == "h2":
                        toc.append(TocEntry(id=candidate, title=plain))

            elif token.type == "paragraph_open" and first_para is None and h1_text is not None:
                inline = tokens[i + 1]
                text = inline_plain_text(inline)
                if text:
                    first_para = text

            if token.type == "inline" and first_image is None and token.children:
                for child in token.children:
                    if child.type == "image":
                        raw_src = child.attrGet("src") or ""
                        if not raw_src.startswith(("http://", "https://")):
                            rel_img, disk_path = resolve_manual_image(manual_dir, raw_src, item.filename)
                            width, height = png_size(disk_path)
                            alt = inline_plain_text(child) or child.content or item.title
                            first_image = OgImage(
                                url=f"{ORIGIN}/manual/{rel_img}",
                                mime_type="image/png",
                                width=width,
                                height=height,
                                alt=alt,
                            )
                            break

        if not h1_text:
            raise BuildError(f"{item.filename}: missing top-level '# Title' heading")
        if not first_para:
            raise BuildError(f"{item.filename}: missing opening summary paragraph")

        is_home = item.filename == HOME_FILENAME
        title = HOME_HEADING if is_home else h1_text
        heading = HOME_HEADING if is_home else h1_text
        html_title = HOME_HTML_TITLE if is_home else f"{h1_text} — Nova User Manual"
        description = HOME_DESCRIPTION if is_home else truncate_description(first_para)

        if html_title in seen_html_titles:
            raise BuildError(
                f"Duplicate <title> {html_title!r} in {item.filename} and {seen_html_titles[html_title]}"
            )
        seen_html_titles[html_title] = item.filename

        if description in seen_descriptions:
            raise BuildError(
                f"Duplicate meta description in {item.filename} and {seen_descriptions[description]}"
            )
        seen_descriptions[description] = item.filename

        prev_page = ordered_items[index - 1] if index > 0 else None
        next_page = ordered_items[index + 1] if index + 1 < len(ordered_items) else None

        page = ManualPage(
            filename=item.filename,
            slug=item.slug,
            url=item.url,
            canonical_url=f"{ORIGIN}{item.url}",
            github_url=f"{GITHUB_MANUAL_BLOB_BASE}/{item.filename}",
            is_home=is_home,
            section=section_by_file.get(item.filename),
            title=title,
            heading=heading,
            html_title=html_title,
            description=description,
            tokens=tokens,
            heading_ids=heading_ids,
            heading_id_by_token_index=heading_id_by_token_index,
            toc=toc if (not is_home and len(toc) >= 4) else [],
            og_image=first_image or fallback_og,
            prev_page=prev_page,
            next_page=next_page,
        )
        pages.append(page)

    return pages


def build_json_ld(page: ManualPage) -> str:
    """Build valid BreadcrumbList + WebPage/TechArticle JSON-LD for a manual page."""
    crumbs = [
        {
            "@type": "ListItem",
            "position": 1,
            "name": "Nova",
            "item": f"{ORIGIN}/",
        },
        {
            "@type": "ListItem",
            "position": 2,
            "name": "Manual",
            "item": f"{ORIGIN}/manual/",
        },
    ]
    if not page.is_home:
        crumbs.append(
            {
                "@type": "ListItem",
                "position": 3,
                "name": page.title,
                "item": page.canonical_url,
            }
        )

    article_type = "CollectionPage" if page.is_home else "TechArticle"
    doc_node = {
        "@type": article_type,
        "@id": f"{page.canonical_url}#page",
        "url": page.canonical_url,
        "name": page.html_title,
        "headline": page.heading,
        "description": page.description,
        "inLanguage": "en",
        "image": page.og_image.url,
        "isPartOf": {"@id": f"{ORIGIN}/#website"},
        "publisher": {
            "@type": "Organization",
            "@id": "https://www.digitalpetri.com/#organization",
            "name": "digitalpetri",
            "url": "https://www.digitalpetri.com/",
        },
    }

    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": crumbs,
            },
            doc_node,
        ],
    }
    return json.dumps(graph, indent=2, ensure_ascii=False).replace("</", "<\\/")


def render_manual_bodies(
    md: MarkdownIt,
    manual_dir: Path,
    pages: list[ManualPage],
) -> None:
    """Pass 2: rewrite and validate all links/images/fragments and render HTML bodies."""
    pages_by_filename = {page.filename: page for page in pages}

    for page in pages:
        tokens = page.tokens
        rendered_tokens: list[Token] = []
        skipped_first_h1 = False
        first_image_rendered = False
        i = 0

        while i < len(tokens):
            token = tokens[i]

            # Remove the leading H1 from the body; the template renders it beneath breadcrumbs.
            if not skipped_first_h1 and token.type == "heading_open" and token.tag == "h1":
                skipped_first_h1 = True
                i += 3
                continue

            if token.type == "heading_open" and i in page.heading_id_by_token_index:
                hid, plain = page.heading_id_by_token_index[i]
                token.attrSet("id", hid)

                if token.tag in ("h2", "h3", "h4"):
                    inline = tokens[i + 1]
                    if inline.children is not None:
                        anchor_open = Token("link_open", "a", 1)
                        anchor_open.attrSet("class", "heading-anchor")
                        anchor_open.attrSet("href", f"#{hid}")
                        anchor_open.attrSet("aria-label", f"Link to section: {plain}")
                        anchor_text = Token("text", "", 0)
                        anchor_text.content = "#"
                        anchor_close = Token("link_close", "a", -1)
                        inline.children.extend([anchor_open, anchor_text, anchor_close])

            if token.type == "inline" and token.children:
                for child in token.children:
                    if child.type == "link_open":
                        href = child.attrGet("href") or ""
                        rewritten = rewrite_link(href, page, pages_by_filename)
                        child.attrSet("href", rewritten)

                    elif child.type == "image":
                        raw_src = child.attrGet("src") or ""
                        if not raw_src.startswith(("http://", "https://")):
                            rel_img, disk_path = resolve_manual_image(manual_dir, raw_src, page.filename)
                            width, height = png_size(disk_path)
                            child.attrSet("src", f"/manual/{rel_img}")
                            child.attrSet("width", str(width))
                            child.attrSet("height", str(height))
                            child.attrSet("decoding", "async")
                            if not (page.is_home and not first_image_rendered):
                                child.attrSet("loading", "lazy")
                            first_image_rendered = True

            rendered_tokens.append(token)
            i += 1

        page.body_html = md.renderer.render(rendered_tokens, md.options, {})
        page.json_ld = build_json_ld(page)


def rewrite_link(
    href: str,
    current_page: ManualPage,
    pages_by_filename: dict[str, ManualPage],
) -> str:
    """Rewrite a manual link to an on-domain route and validate relative targets/fragments."""
    href = href.strip()
    if href.startswith(("http://", "https://", "mailto:")):
        return href

    path_part, has_hash, fragment = href.partition("#")

    if not path_part:
        if not has_hash or not fragment:
            raise BuildError(f"{current_page.filename}: empty link href {href!r}")
        if fragment not in current_page.heading_ids:
            raise BuildError(
                f"{current_page.filename}: broken fragment link '#{fragment}' "
                f"(known: {sorted(current_page.heading_ids)})"
            )
        return f"#{fragment}"

    normalized = unquote(path_part)
    if normalized.startswith("./"):
        normalized = normalized[2:]

    target_page = pages_by_filename.get(normalized)
    if target_page is None:
        raise BuildError(f"{current_page.filename}: unresolved relative link {href!r}")

    if has_hash:
        if not fragment or fragment not in target_page.heading_ids:
            raise BuildError(
                f"{current_page.filename}: broken cross-page fragment {href!r} "
                f"(target {target_page.filename} headings: {sorted(target_page.heading_ids)})"
            )
        return f"{target_page.url}#{fragment}"

    return target_page.url


NEWS = "/whats-new/"


@dataclass(frozen=True)
class Article:
    url: str
    title: str
    published: datetime
    summary: str
    body: str
    screenshot: str | None
    alt: str


def read_articles(site: Path, md: MarkdownIt) -> list[Article]:
    articles = []
    for file in sorted((site / "whats-new").glob("*.md")):
        if not re.fullmatch(r"[a-z0-9]+(?:[.-][a-z0-9]+)*", file.stem):
            raise BuildError(f"{file}: use a version or a lowercase slug")
        source = file.read_text(encoding="utf-8")
        metadata, _, body = source.removeprefix("+++\n").partition("\n+++\n")
        try:
            data = tomllib.loads(metadata)
            title, summary, published = data["title"], data["summary"], data["published"]
        except (KeyError, tomllib.TOMLDecodeError) as exc:
            raise BuildError(f"{file}: invalid article metadata: {exc}") from exc
        if not all(isinstance(value, str) and value.strip() for value in (title, summary, body)):
            raise BuildError(f"{file}: expected a title, summary and article body")
        if not isinstance(published, datetime) or not published.tzinfo:
            raise BuildError(f"{file}: published must be a timestamp with a time zone")
        screenshot = data.get("screenshot")
        alt = data.get("alt", "")
        if screenshot is not None and (
            not isinstance(screenshot, str) or not re.fullmatch(r"[a-z0-9-]+", screenshot)
            or not isinstance(alt, str) or not alt.strip()
        ):
            raise BuildError(f"{file}: screenshots need a shot name and alternative text")
        articles.append(Article(
            NEWS + file.stem + "/", title, published.astimezone(UTC),
            summary, md.render(body), screenshot, alt,
        ))
    if not articles:
        raise BuildError("What’s New needs at least one article")
    return sorted(articles, key=lambda item: item.published, reverse=True)


def write_news(output: Path, env: Environment, articles: list[Article], image: OgImage) -> None:
    template = env.get_template("news.html")
    for article in [None, *articles]:
        url = article.url if article else NEWS
        page = dict(
            html_title=f"{article.title} — What’s New in Nova" if article else "What’s New in Nova",
            description=article.summary if article else "Feature announcements and release highlights for Nova, the desktop OPC UA client.",
            canonical_url=ORIGIN + url, og_image=image, json_ld=None, is_home=article is None,
        )
        target = output / url.lstrip("/")
        target.mkdir(parents=True, exist_ok=True)
        html = template.render(section="news", page=page, article=article, articles=articles)
        (target / "index.html").write_text(html, encoding="utf-8")

    feed = ET.Element("feed", xmlns="http://www.w3.org/2005/Atom")
    ET.SubElement(feed, "id").text = ORIGIN + NEWS
    ET.SubElement(feed, "title").text = "What’s New in Nova"
    ET.SubElement(feed, "updated").text = articles[0].published.isoformat()
    ET.SubElement(ET.SubElement(feed, "author"), "name").text = "digitalpetri"
    ET.SubElement(feed, "link", href=ORIGIN + NEWS)
    ET.SubElement(feed, "link", rel="self", href=ORIGIN + NEWS + "atom.xml")
    for article in articles:
        entry = ET.SubElement(feed, "entry")
        ET.SubElement(entry, "id").text = ORIGIN + article.url
        ET.SubElement(entry, "link", href=ORIGIN + article.url)
        ET.SubElement(entry, "title").text = article.title
        ET.SubElement(entry, "updated").text = article.published.isoformat()
        ET.SubElement(entry, "summary").text = article.summary
    ET.indent(feed)
    ET.ElementTree(feed).write(output / "whats-new/atom.xml", encoding="utf-8", xml_declaration=True)


def write_sitemap(output: Path, pages: list[ManualPage], articles: list[Article]) -> None:
    urlset = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in ["/", NEWS, *(entry.url for entry in articles), *(page.url for page in pages)]:
        entry = ET.SubElement(urlset, "url")
        ET.SubElement(entry, "loc").text = ORIGIN + url
    ET.indent(urlset, space="  ")
    ET.ElementTree(urlset).write(output / "sitemap.xml", encoding="utf-8", xml_declaration=True)


def copy_static_assets(site_dir: Path, manual_dir: Path, output_dir: Path) -> None:
    """Copy only the served files from site/ and docs/manual/images/ into output_dir."""
    for name in SERVED_SITE_FILES:
        src = site_dir / name
        if not src.is_file():
            raise BuildError(f"Missing required site file: {src}")
        shutil.copy2(src, output_dir / name)

    shared_src = site_dir / "shared"
    if not shared_src.is_dir():
        raise BuildError(f"Missing required directory: {shared_src}")
    shutil.copytree(
        shared_src,
        output_dir / "shared",
        ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc"),
    )

    images_src = manual_dir / "images"
    if images_src.is_dir():
        shutil.copytree(
            images_src,
            output_dir / "manual" / "images",
            ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", ".*"),
        )


def build_site(repo_root: Path, output_dir: Path) -> list[ManualPage]:
    """Run the full static site and manual build into output_dir."""
    site_dir = repo_root / "site"
    manual_dir = repo_root / "docs" / "manual"
    template_dir = site_dir / "templates"

    if not (template_dir / "manual.html").is_file():
        raise BuildError(f"Missing manual template: {template_dir / 'manual.html'}")

    _, groups, ordered_items = parse_sidebar(manual_dir)
    md = create_markdown_parser()
    fallback_og = OgImage(
        url=f"{ORIGIN}/shared/og/nova-social-1200x630.png",
        mime_type="image/png",
        width=1200,
        height=630,
        alt=DEFAULT_OG_ALT,
    )
    pages = parse_manual_pages(md, manual_dir, groups, ordered_items, fallback_og)
    render_manual_bodies(md, manual_dir, pages)

    jinja_env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=True,
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = jinja_env.get_template("manual.html")

    copy_static_assets(site_dir, manual_dir, output_dir)

    articles = read_articles(site_dir, md)
    write_news(output_dir, jinja_env, articles, fallback_og)
    home = jinja_env.from_string((site_dir / "index.html").read_text(encoding="utf-8"))
    (output_dir / "index.html").write_text(home.render(latest=articles[0]), encoding="utf-8")

    for page in pages:
        rendered = template.render(
            section="manual", page=page, sidebar_home_label=SIDEBAR_HOME_LABEL, sidebar_groups=groups
        )
        target_dir = output_dir / "manual" if page.is_home else output_dir / "manual" / page.slug
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "index.html").write_text(rendered, encoding="utf-8")

    write_sitemap(output_dir, pages, articles)
    return pages


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="Build the Nova website and user manual.")
    parser.add_argument("--output", type=Path, default=root / "_site", help="New or empty directory")
    output = parser.parse_args().output

    # Only replace the dedicated build directory. A custom target may contain unrelated files.
    if output.is_symlink() or (output.exists() and not output.is_dir()):
        sys.exit(f"Expected an output directory: {output}")
    default = output.absolute() == root / "_site"
    if not default and output.exists() and any(output.iterdir()):
        sys.exit(f"Use an empty output directory: {output}")

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as temp:
        staging = Path(temp) / "site"
        staging.mkdir()
        try:
            pages = build_site(root, staging)
        except BuildError as exc:
            sys.exit(str(exc))
        if default and output.exists():
            shutil.rmtree(output)
        staging.replace(output)
    print(f"Built the homepage, What’s New and {len(pages)} manual pages in {output}.")


if __name__ == "__main__":
    main()
