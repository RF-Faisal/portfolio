"""Check generated page links, fragment IDs, images and basic metadata."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parents[1]
PAGES = ["", "about/", "projects/", "publications/", "resume/", "achievements/", "leadership/", "contact/"]
BASE = "https://example.invalid/portfolio/"

class Page(HTMLParser):
    def __init__(self, content):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.refs = []
        self.panels = []
        self.h1 = 0
        self.main = 0
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        ident = attrs.get("id")
        classes = attrs.get("class", "").split()
        if "panel" in classes:
            self.panels.append(ident)
        if ident:
            assert ident not in self.ids, f"Duplicate ID: {ident}"
            self.ids.add(ident)
        if tag == "h1" and "print-name" not in attrs.get("class", ""):
            self.h1 += 1
        if tag == "main":
            self.main += 1
        for attribute in ("href", "src"):
            if attribute in attrs:
                self.refs.append(attrs[attribute])
        if tag == "img":
            assert attrs.get("alt"), "Missing image alt text"

parsed = {}
for path in PAGES:
    file = ROOT / path / "index.html"
    content = file.read_text()
    assert '<html lang="en">' in content and 'name="viewport"' in content
    assert 'rel="canonical"' in content
    page = Page(content)
    assert page.main == 1 and page.h1 >= 1, f"Missing main heading in {path}"
    assert page.panels, f"Missing section panels in {path}"
    assert "health ai" not in content.lower()
    if path in ("", "about/"):
        assert "Away from the lab" not in content and 'data-caption=""' in content
        assert "wearable health sensing" in content and content.lower().count("wearable") == 1
        assert "Top 0.3%" in content and {"patent", "poc"} <= page.ids
    if path in ("", "about/"):
        assert 'I grew up in Jashore' not in content
        assert 'PhD aspirant' in content
        assert 'I’m interested in building robots that can navigate reliably in the real world.' in content
    if path == "achievements/":
        assert [key for key in page.panels if key][:4] == ["urc", "ukras", "arc", "icpc"]
        assert "Top 0.3%" in content
        assert "180+ top students from around 30 universities" in content
    if path == "projects/":
        assert [key for key in page.panels if key][:4] == ["rover", "uvc", "assistive", "thesis"]
        assert {"uvc-safety", "thesis-architecture"} <= page.ids
        assert 'youtube-nocookie.com/embed/BgpGymms6A8' in content
        assert 'youtube.com/watch?v=BgpGymms6A8' in content
        assert 'class="evidence-link"' in content
        assert 'I started with a circuit board' not in content
        assert "modified Elo rating system" in content
        assert "What I learned" not in content
        for heading in ("Field tests and limitations", "Ultrasonic obstacle and stair-edge detection", "User study", "Model evaluation"):
            assert f"<h3>{heading}</h3>" in content, heading
    if path == "resume/":
        assert "Senior Software Engineer" in content and "Galaxy Ring plugin" in content
        assert "<strong>top 0.3%</strong>" not in content
        assert "qualifying rounds" not in content
    parsed[path] = page

checks = 0
for path, page in parsed.items():
    for href in page.refs:
        assert href not in ("", "#"), f"Placeholder link: {path}: {href}"
        parsed_url = urlparse(urljoin(BASE + path, href))
        if parsed_url.netloc != "example.invalid":
            continue
        relative = parsed_url.path.removeprefix("/portfolio/")
        assert parsed_url.path.startswith("/portfolio/"), f"Link escapes site: {href}"
        target = ROOT / relative
        if target.is_dir():
            target = target / "index.html"
        assert target.is_file(), f"Missing local target: {target}"
        if parsed_url.fragment:
            key = relative.removesuffix("index.html")
            assert key in parsed and parsed_url.fragment in parsed[key].ids, f"Missing fragment: {href}"
        checks += 1

print(f"Checked {len(parsed)} pages and {checks} local links, images and fragment targets.")
