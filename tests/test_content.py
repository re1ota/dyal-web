import pytest

from conftest import PAGES, SITE, load

REQUIRED_IDS = {
    "shop.html": ["tarife"],
    "about.html": ["story", "marken", "wortmarke", "bildmarke", "farbmarke", "nizza", "recherche", "jingle"],
    "lizenz.html": ["nutzungsrechte", "vorbehaltene-rechte", "haftung", "laufzeit-kuendigung", "ruecktritt",
                    "kein-medizinprodukt"],
    "datenschutz.html": ["verantwortlicher", "dsb", "datenkategorien", "verarbeitungen", "cookies",
                         "betroffenenrechte", "beschwerde"],
    "impressum.html": ["impressum-daten"],
    "kontakt.html": ["kontaktdaten", "contact-form"],
    "barrierefreiheit.html": ["erklaerung", "stand", "erstellung", "feedback", "durchsetzung"],
    "credits.html": ["medien"],
    "checkout.html": ["checkout-form"],
}


def test_all_pages_exist():
    assert [p for p in PAGES if not (SITE / p).exists()] == []


@pytest.mark.parametrize("name,ids", REQUIRED_IDS.items())
def test_required_ids(name, ids):
    assert set(ids) <= load(name).ids


def test_datenkategorien_min_5():
    section = load("datenschutz.html").by_id("datenkategorien")
    assert len(section.find_all("li")) >= 5


def _rows(table):
    headers = [th.text for th in table.find("thead").find_all("th")]
    rows = []
    for tr in table.find("tbody").find_all("tr"):
        cells = [c.text for c in tr.children if c.tag in ("th", "td")]
        rows.append(dict(zip(headers, cells)))
    return rows


def test_cookie_table_complete():
    table = load("datenschutz.html").by_id("cookies").find("table")
    rows = _rows(table)
    assert rows
    for row in rows:
        assert row.get("Zweck") and row.get("Speicherdauer"), row


def test_dsb_contact():
    dsb = load("datenschutz.html").by_id("dsb")
    assert any(a.attrs.get("href", "").startswith("mailto:") for a in dsb.find_all("a"))


def test_impressum_fields():
    terms = " ".join(dt.text for dt in load("impressum.html").by_id("impressum-daten").find_all("dt"))
    for needed in ("Medieninhaber", "Anschrift", "E-Mail", "Mitgliedschaft"):
        assert needed in terms


def test_nizza_headings():
    rows = _rows(load("about.html").by_id("nizza").find("table"))
    by_class = {r["Klasse"]: r for r in rows}
    for cls in ("Klasse 9", "Klasse 42"):
        assert by_class.get(cls, {}).get("Klassenüberschrift (Nizza-Klassifikation)"), cls


@pytest.mark.parametrize("section", ["wortmarke", "bildmarke", "farbmarke"])
def test_three_brand_forms(section):
    node = load("about.html").by_id(section)
    assert node is not None and (node.text or node.find("img"))


def test_credits_cover_all_media():
    html = load("credits.html").html
    files = [p for d in ("img", "audio", "fonts") for p in (SITE / "assets" / d).glob("*") if p.name != "OFL.txt"]
    assert files
    assert [p.name for p in files if p.name not in html] == []


@pytest.mark.parametrize("name", PAGES)
def test_form_labels(name):
    page = load(name)
    label_for = {l.attrs.get("for") for l in page.find_all("label")}
    for field in page.find_all("input") + page.find_all("select") + page.find_all("textarea"):
        if field.attrs.get("type") in ("hidden", "submit", "button"):
            continue
        if field.attrs.get("type") in ("radio", "checkbox"):
            assert field.attrs.get("id") in label_for, field.attrs
            continue
        assert field.attrs.get("id") in label_for, field.attrs


@pytest.mark.parametrize("name", PAGES)
def test_tables_have_headers(name):
    for table in load(name).find_all("table"):
        assert table.find("caption") is not None
        assert all(th.attrs.get("scope") for th in table.find_all("th"))


FORMS = {"kontakt.html": "contact-form", "checkout.html": "checkout-form"}


@pytest.mark.parametrize("name,form_id", FORMS.items())
def test_forms_have_status_region(name, form_id):
    form = load(name).by_id(form_id)
    status = form.find(class_="form-status")
    assert status is not None
    assert status.attrs.get("role") == "status" and status.attrs.get("aria-live") == "polite"


@pytest.mark.parametrize("name,form_id", FORMS.items())
def test_error_elements_linked(name, form_id):
    page = load(name)
    form = page.by_id(form_id)
    required = [f for f in form.find_all("input") + form.find_all("textarea") if "required" in f.attrs]
    assert required
    for f in required:
        err = page.by_id(f.attrs.get("aria-describedby", ""))
        assert err is not None and "error" in err.classes(), f.attrs


@pytest.mark.parametrize("name,form_id", FORMS.items())
def test_forms_noscript_notice(name, form_id):
    assert load(name).by_id(form_id).find("noscript") is not None


@pytest.mark.parametrize("name", FORMS)
def test_forms_script_loaded(name):
    assert "js/forms.js" in [s.attrs.get("src") for s in load(name).find_all("script")]


@pytest.mark.parametrize("box", ["agb", "art9", "fagg"])
def test_checkout_required_checkboxes(box):
    field = load("checkout.html").by_id(box)
    assert field is not None and field.attrs.get("type") == "checkbox" and "required" in field.attrs


@pytest.mark.parametrize("name", PAGES)
def test_no_autoplay(name):
    page = load(name)
    assert not [n for n in page.find_all("audio") + page.find_all("video") if "autoplay" in n.attrs]


def test_jingle_has_description():
    section = load("about.html").by_id("jingle")
    assert [p for p in section.find_all("p") if p.text]


def test_jingle_button_enhancement():
    page = load("about.html")
    btn = page.by_id("jingle-play")
    assert btn is not None and btn.tag == "button" and "hidden" in btn.attrs
    assert "controls" in page.by_id("jingle-audio").attrs
    assert "js/jingle.js" in [s.attrs.get("src") for s in page.find_all("script")]


@pytest.mark.final
@pytest.mark.parametrize("name", PAGES)
def test_no_placeholders_left(name):
    page = load(name)
    open_slots = [n.text for n in page.find_all(class_="placeholder")]
    assert not open_slots, open_slots
    assert "[PLATZHALTER" not in page.html and "[NAME]" not in page.html and "[DATUM]" not in page.html
