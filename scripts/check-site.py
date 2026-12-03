"""Read-only checks for the seven static demo pages; no third-party packages."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://dev-chris06.github.io/site-entreprise/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.references = []
        self.controls = []
        self.canonical = []
        self.path = path

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, (self.path, "duplicate id", attrs["id"])
            self.ids.add(attrs["id"])
        if attrs.get("aria-controls"):
            self.controls.extend(attrs["aria-controls"].split())
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs.get("href"))
        for key in ("src", "href"):
            if key in attrs:
                self.references.append(attrs[key])
        if tag == "img":
            assert "alt" in attrs, (self.path, "image missing alt")


pages = {}
for path in ROOT.glob("*.html"):
    page = Page(path.name)
    text = path.read_text()
    page.feed(text)
    expected = BASE + ("" if path.name == "index.html" else path.name)
    assert page.canonical == [expected], (path, "canonical")
    assert 'class="demo-notice"' in text, (path, "missing demo notice")
    assert all(item in page.ids for item in page.controls), (path, "aria-controls")
    pages[path] = page

for path, page in pages.items():
    for reference in page.references:
        url = urlsplit(reference)
        if url.scheme or url.netloc:
            continue
        target = path.parent / unquote(url.path) if url.path else path
        assert target.exists(), (path, "missing local file", reference)
        if url.fragment and target.suffix == ".html":
            assert target in pages and unquote(url.fragment) in pages[target].ids, (
                path, "missing anchor", reference
            )

ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = {element.text for element in ET.parse(ROOT / "sitemap.xml").findall("s:url/s:loc", ns)}
assert urls == {value for page in pages.values() for value in page.canonical}, "sitemap mismatch"
assert f"Sitemap: {BASE}sitemap.xml" in (ROOT / "robots.txt").read_text()
print(f"OK: {len(pages)} pages, local links, controls, demo notices and sitemap.")
