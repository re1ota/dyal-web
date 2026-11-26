import re

import pytest

from conftest import PAGES, SITE, load

CSS = (SITE / "css" / "style.css").read_text(encoding="utf-8")
FORMS_JS = (SITE / "js" / "forms.js").read_text(encoding="utf-8")
CONSENT_JS = (SITE / "js" / "consent.js").read_text(encoding="utf-8")


def _lum(hex_):
    rgb = [int(hex_[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def _contrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _var(name):
    return re.search(rf"--{name}:\s*(#[0-9a-fA-F]{{6}})", CSS).group(1)


def test_headings_hyphenate():  # I1
    assert re.search(r"h1, h2, h3\s*{[^}]*hyphens:\s*auto", CSS)


def test_data_list_single_column_on_small_screens():  # I2
    assert re.search(r"dl\.data\s*{[^}]*grid-template-columns:\s*1fr;", CSS)
    assert re.search(r"@media \(min-width: 40rem\)\s*{\s*dl\.data", CSS)


def test_hidden_attribute_wins():  # I3
    assert re.search(r"\[hidden\]\s*{\s*display:\s*none\s*!important", CSS)


def test_field_border_contrast():  # I4
    assert _contrast(_var("field-border"), _var("bg")) >= 3
    assert _contrast(_var("field-border"), _var("surface")) >= 3


@pytest.mark.parametrize("name", PAGES)
def test_no_redundant_home_link(name):  # I5
    header = load(name).find("header")
    assert len([a for a in header.find_all("a") if a.attrs.get("href") == "index.html"]) == 1


def test_checkout_contract_info_before_submit():  # I6
    form = load("checkout.html").by_id("checkout-form")
    ids = [n.attrs.get("id") for n in form.iter()]
    submit = next(i for i, n in enumerate(form.iter()) if n.attrs.get("type") == "submit")
    assert "vertragsinfo" in ids and ids.index("vertragsinfo") < submit


def test_free_plan_skips_paid_only_parts():  # I7
    page = load("checkout.html")
    paid = page.find_all(data_paid_only=True)
    assert {"pay-card", "fagg"} <= {i.attrs.get("id") for p in paid for i in p.find_all("input")}
    assert "data-paid-only" in FORMS_JS and 'plan === "free"' in FORMS_JS


def test_nizza_edition_not_hardcoded():  # I8
    assert "12. Ausgabe" not in load("about.html").html


def test_consent_cookie_scoped_to_site_path():  # M2
    assert "path=/;" not in CONSENT_JS and "path=${" in CONSENT_JS


def test_checkbox_does_not_shrink():  # M8
    assert re.search(r"\.check input\s*{[^}]*flex:\s*none", CSS)


def test_forms_use_du():  # M12
    assert not re.search(r"\b(Sie|Ihre?n?)\b", FORMS_JS)


def test_credits_photo_rights_holder():  # M13
    html = load("credits.html").html
    assert "§§ 73 f. UrhG" in html and "§ 1 i. V. m. § 10 UrhG" in html
