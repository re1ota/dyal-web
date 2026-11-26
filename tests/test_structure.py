import re
from urllib.parse import urlparse

import pytest

from conftest import SITE, existing_pages, load

PAGES = existing_pages()


def test_site_has_pages():
    assert PAGES, "site/ contains no pages yet"


@pytest.mark.parametrize("name", PAGES)
def test_lang_de(name):
    assert load(name).find("html").attrs.get("lang") == "de"


@pytest.mark.parametrize("name", PAGES)
def test_title_suffix(name):
    title = load(name).find("title")
    assert title is not None and title.text.endswith(" - Dyal")


def test_titles_unique():
    titles = [load(p).find("title").text for p in PAGES]
    assert len(titles) == len(set(titles))


@pytest.mark.parametrize("name", PAGES)
def test_single_h1(name):
    assert len(load(name).find_all("h1")) == 1


@pytest.mark.parametrize("name", PAGES)
def test_noindex(name):
    metas = load(name).find_all("meta", name="robots")
    assert any("noindex" in m.attrs.get("content", "") for m in metas)


@pytest.mark.parametrize("name", PAGES)
def test_skip_link(name):
    page = load(name)
    first_link = page.find("body").find("a")
    assert first_link.attrs.get("href") == "#main"
    main = page.find("main")
    assert main is not None and main.attrs.get("id") == "main"


def _is_external(url):
    return url.startswith("//") or bool(urlparse(url).scheme)


@pytest.mark.parametrize("name", PAGES)
def test_no_external_resources(name):
    page = load(name)
    urls = []
    for tag in ("script", "img", "audio", "source", "video", "iframe"):
        urls += [n.attrs["src"] for n in page.find_all(tag) if "src" in n.attrs]
    for link in page.find_all("link"):
        if link.attrs.get("rel") in ("stylesheet", "icon", "preload") and "href" in link.attrs:
            urls.append(link.attrs["href"])
    assert not [u for u in urls if _is_external(u)]


@pytest.mark.parametrize("name", PAGES)
def test_internal_links_resolve(name):
    page = load(name)
    broken = []
    for a in page.find_all("a"):
        href = a.attrs.get("href", "")
        if not href or _is_external(href) or href.startswith("mailto:") or href.startswith("tel:"):
            continue
        path, _, frag = href.partition("#")
        path = path.split("?")[0]
        target = name if not path else path
        if not (SITE / target).exists():
            broken.append(href)
        elif frag and frag not in load(target).ids:
            broken.append(href)
    assert not broken


CSS = SITE / "css" / "style.css"


def _footer_hrefs(name):
    footer = load(name).find("footer")
    return [a.attrs.get("href") for a in footer.find_all("a")] if footer else None


def test_footer_identical():
    first = _footer_hrefs(PAGES[0])
    assert first
    for p in PAGES[1:]:
        assert _footer_hrefs(p) == first, p


def test_index_legal_links():
    hrefs = _footer_hrefs("index.html") or []
    for target in ("impressum.html", "datenschutz.html", "barrierefreiheit.html"):
        assert target in hrefs


@pytest.mark.parametrize("name", PAGES)
def test_demo_notice(name):
    assert load(name).find(class_="demo-notice") is not None


@pytest.mark.parametrize("name", PAGES)
def test_img_alt(name):
    assert all(img.attrs.get("alt", "").strip() for img in load(name).find_all("img"))


def test_css_respects_reduced_motion():
    assert "@media (prefers-reduced-motion: reduce)" in CSS.read_text(encoding="utf-8")


def test_css_focus_visible():
    css = CSS.read_text(encoding="utf-8")
    assert re.search(r":focus-visible\s*{[^}]*outline", css)


@pytest.mark.parametrize("name", PAGES)
def test_banner_on_every_page(name):
    banner = load(name).by_id("consent-banner")
    assert banner is not None and "hidden" in banner.attrs


@pytest.mark.parametrize("name", PAGES)
def test_banner_is_first_focusable_region(name):
    body = load(name).find("body")
    tags = [(c.tag, c.attrs.get("id"), c.classes()) for c in body.children]
    skip = next(i for i, t in enumerate(tags) if "skip-link" in t[2])
    banner = next(i for i, t in enumerate(tags) if t[1] == "consent-banner")
    header = next(i for i, t in enumerate(tags) if t[0] == "header")
    assert skip < banner < header


@pytest.mark.parametrize("name", PAGES)
def test_consent_buttons_equal(name):
    banner = load(name).by_id("consent-banner")
    all_btn = banner.find("button", data_consent="all")
    nec_btn = banner.find("button", data_consent="necessary")
    assert all_btn and nec_btn and all_btn.attrs.get("class") == nec_btn.attrs.get("class")


@pytest.mark.parametrize("name", PAGES)
def test_consent_script_loaded(name):
    scripts = [s.attrs.get("src") for s in load(name).find_all("script")]
    assert "js/consent.js" in scripts


def test_cookie_table_matches_js():
    js = (SITE / "js" / "consent.js").read_text(encoding="utf-8")
    assert "dyal_consent" in js and "max-age=31536000" in js
    row = [tr for tr in load("datenschutz.html").by_id("cookies").find_all("tr") if "dyal_consent" in tr.text][0]
    assert "12 Monate" in row.text
