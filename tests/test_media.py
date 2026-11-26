import xml.etree.ElementTree as ET

import pytest
from PIL import Image

from conftest import ROOT, SITE

IMG = SITE / "assets" / "img"
FOOD = [IMG / f"food-{i}.webp" for i in range(1, 7)]
ORIGINAL_JINGLE = ROOT / "assets" / "sound" / "Video Project 9.m4a"
JINGLE = SITE / "assets" / "audio" / "dyal-jingle.m4a"


def test_food_images_exist():
    assert all(p.exists() for p in FOOD)


@pytest.mark.parametrize("path", FOOD, ids=lambda p: p.name)
def test_food_max_width(path):
    with Image.open(path) as im:
        assert im.width <= 1200


@pytest.mark.parametrize("path", FOOD, ids=lambda p: p.name)
def test_no_exif(path):
    with Image.open(path) as im:
        assert len(im.getexif()) == 0
        assert "exif" not in im.info


@pytest.mark.parametrize("path", FOOD[3:], ids=lambda p: p.name)
def test_no_black_bars(path):
    with Image.open(path) as im:
        g = im.convert("L")
        w, h = g.size
        top = sum(g.crop((0, 0, w, 4)).getdata()) / (w * 4)
        bottom = sum(g.crop((0, h - 4, w, h)).getdata()) / (w * 4)
        assert top > 12 and bottom > 12


def test_logo_and_jingle_present():
    assert (IMG / "logo.png").exists()
    assert JINGLE.exists()


def test_logo_is_web_sized():
    with Image.open(IMG / "logo.png") as im:
        assert im.width <= 640


@pytest.mark.skipif(not ORIGINAL_JINGLE.exists(), reason="originals are not in the repo (CI)")
def test_jingle_is_unmodified_copy():
    assert JINGLE.read_bytes() == ORIGINAL_JINGLE.read_bytes()


def test_bildmarke_svg():
    path = IMG / "bildmarke.svg"
    root = ET.parse(path).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    assert root.get("viewBox")
    assert root.get("role") == "img"
    assert root.find(f"{ns}title") is not None
    assert root.find(f".//{ns}text") is None
    assert "#00A8FE" in path.read_text(encoding="utf-8").upper()


FONTS_PENDING = not list((SITE / "assets" / "fonts").glob("*.woff2"))


@pytest.mark.xfail(FONTS_PENDING, reason="Exo 2 woff2 + OFL.txt not downloaded yet (student, see ledger)")
def test_font_license():
    fonts = SITE / "assets" / "fonts"
    assert (fonts / "OFL.txt").exists()
    assert list(fonts.glob("*.woff2"))
