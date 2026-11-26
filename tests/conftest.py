import pathlib
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PAGES = [
    "index.html", "shop.html", "checkout.html", "about.html", "lizenz.html",
    "datenschutz.html", "impressum.html", "kontakt.html", "barrierefreiheit.html",
    "credits.html", "404.html",
]

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "source", "track", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = dict(attrs)
        self.parent = parent
        self.children = []
        self.text_parts = []

    @property
    def text(self):
        parts = list(self.text_parts)
        for c in self.children:
            parts.append(c.text)
        return " ".join(p.strip() for p in parts if p.strip())

    def iter(self):
        for c in self.children:
            yield c
            yield from c.iter()

    def find_all(self, tag=None, **attrs):
        out = []
        for n in self.iter():
            if tag and n.tag != tag:
                continue
            if all(_match(n, k, v) for k, v in attrs.items()):
                out.append(n)
        return out

    def find(self, tag=None, **attrs):
        found = self.find_all(tag, **attrs)
        return found[0] if found else None

    def classes(self):
        return (self.attrs.get("class") or "").split()


def _match(node, key, value):
    key = key.rstrip("_").replace("_", "-")
    if key == "class":
        return value in node.classes()
    if value is True:
        return key in node.attrs
    return node.attrs.get(key) == value


class _Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [], None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.cur)
        self.cur.children.append(node)
        if tag not in VOID:
            self.cur = node

    def handle_startendtag(self, tag, attrs):
        self.cur.children.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not self.root and n.tag != tag:
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.text_parts.append(data)


class Page:
    def __init__(self, name):
        self.name = name
        self.html = (SITE / name).read_text(encoding="utf-8")
        b = _Builder()
        b.feed(self.html)
        self.root = b.root
        self.ids = {n.attrs["id"] for n in self.root.iter() if n.attrs.get("id")}

    def find_all(self, tag=None, **attrs):
        return self.root.find_all(tag, **attrs)

    def find(self, tag=None, **attrs):
        return self.root.find(tag, **attrs)

    def by_id(self, id_):
        return self.root.find(id=id_)


def load(name):
    return Page(name)


def existing_pages():
    return [p for p in PAGES if (SITE / p).exists()]
