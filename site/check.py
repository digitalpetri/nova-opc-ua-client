"""Check the published site's metadata, links and assets before deploying it."""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

ORIGIN = "https://nova.digitalpetri.com"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.canonicals = []
        self.descriptions = []
        self.headings = 0
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "h1":
            self.headings += 1
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
            return
        if tag == "meta":
            if attrs.get("name") == "description":
                self.descriptions.append(attrs.get("content"))
            if attrs.get("property") == "og:image":
                self.links.append(attrs["content"])

        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])
        if "srcset" in attrs:
            for candidate in attrs["srcset"].split(","):
                self.links.append(candidate.split()[0])


def check(root):
    pages = {}
    for file in root.rglob("index.html"):
        url = "/" + file.relative_to(root).as_posix().removesuffix("index.html")
        pages[url] = Page(file)

    sitemap = ElementTree.parse(root / "sitemap.xml")
    locations = [loc.text for loc in sitemap.findall(".//{*}loc")]
    if "/" not in pages or sorted(locations) != sorted(ORIGIN + url for url in pages):
        yield "The sitemap must list each published page exactly once."

    feed = ElementTree.parse(root / "whats-new/atom.xml")
    entries = feed.findall("{http://www.w3.org/2005/Atom}entry")
    articles = [ORIGIN + url for url in pages if url.startswith("/whats-new/") and url != "/whats-new/"]
    targets = []
    for entry in entries:
        link = entry.find("{*}link")
        target = link.get("href") if link is not None else ""
        if not target or entry.findtext("{*}id") != target:
            yield "Each Atom entry needs its article URL as both its ID and link."
        targets.append(target)
    if not articles or sorted(articles) != sorted(targets):
        yield "The Atom feed must list each What’s New article exactly once."

    for url, page in pages.items():
        if page.canonicals != [ORIGIN + url]:
            yield f"{url} needs one canonical URL pointing to itself."
        if page.headings != 1 or len(page.descriptions) != 1 or not page.descriptions[0]:
            yield f"{url} needs one h1 and one description."

        for link in page.links:
            target = urlsplit(urljoin(ORIGIN + url, link))
            if target.hostname != urlsplit(ORIGIN).hostname:
                continue
            path = unquote(target.path or "/")
            if path in pages:
                if target.fragment and unquote(target.fragment) not in pages[path].ids:
                    yield f"{url} links to a missing section: {link}"
            elif not (root / path.lstrip("/")).is_file():
                yield f"{url} links to a missing page or asset: {link}"


if __name__ == "__main__":
    errors = list(check(Path(sys.argv[1] if len(sys.argv) > 1 else "_site")))
    if errors:
        sys.exit("\n".join(errors))
