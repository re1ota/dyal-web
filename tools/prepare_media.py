import pathlib
import shutil

from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "assets"
OUT = ROOT / "site" / "assets"
MAX_WIDTH = 1200

CROPS = {
    1: None,
    2: (0, 300, 2160, 2880),   # removes the STAEDTLER marker (third-party logo)
    3: (0, 340, 1242, 2208),   # removes another person's hand
    4: (0, 492, 1179, 2064),   # removes screenshot bars
    5: (0, 492, 1179, 2064),
    6: (0, 492, 1179, 2064),
}


def prepare_food(index, box):
    with Image.open(SRC / "food" / f"{index}.jpg") as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        if box:
            im = im.crop(box)
        if im.width > MAX_WIDTH:
            im = im.resize((MAX_WIDTH, round(im.height * MAX_WIDTH / im.width)), Image.LANCZOS)
        im.save(OUT / "img" / f"food-{index}.webp", "WEBP", quality=80, method=6)


def main():
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    (OUT / "audio").mkdir(parents=True, exist_ok=True)
    for index, box in CROPS.items():
        prepare_food(index, box)
    with Image.open(SRC / "logo.png") as logo:
        logo.convert("RGB").resize((640, 640), Image.LANCZOS).save(OUT / "img" / "logo.png", optimize=True)
    shutil.copyfile(SRC / "sound" / "Video Project 9.m4a", OUT / "audio" / "dyal-jingle.m4a")


if __name__ == "__main__":
    main()
