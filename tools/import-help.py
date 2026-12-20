#!/usr/bin/env python3
"""Make documentation pages from the apps' help books (Help.app's XLP format).

usage: tools/import-help.py DIR

DIR holds checkouts of the nextbsd/apps-* repositories, each in a folder of
its own name. Run it for each release, so these pages say what the apps' own
Help says. Each help book becomes one page in source/apps/, with the book's
pictures; don't edit those pages by hand. Text only the documentation has
goes in tools/help-extra/<page>.md, which is added to the end of the page.
"""
import os, re, shutil, sys
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "source", "apps")
IMG = os.path.join(ROOT, "source", "images", "help")
EXTRA = os.path.join(ROOT, "tools", "help-extra")

S = "apps-settings/%s/Resources/%s.help"
# page, title, help book, topics to leave out (covered by other pages)
BOOKS = [
    ("desktop-basics", "Finding your way around", "apps-help/Resources/NextBSD.help",
     {"styles", "desktop", "updates"}),
    ("workspace", "Workspace and files", "apps-workspace/Resources/Workspace.help", set()),
    ("terminal", "Terminal", "apps-terminal/Resources/Terminal.help", set()),
    ("textedit", "TextEdit", "apps-textedit/Resources/TextEdit.help", set()),
    ("preview", "Preview", "apps-preview/Resources/Preview.help", set()),
    ("video", "Video", "apps-video/Resources/Video.help", set()),
    ("webcam", "Webcam", S % ("Webcam", "Webcam"), set()),
    ("screenshot", "Screenshot", S % ("Screenshot", "Screenshot"), set()),
    ("scanner", "Scanner", "apps-scanner/Resources/Scanner.help", set()),
    ("software", "Software", "apps-software/Software/Resources/Software.help", set()),
    ("update", "Update", "apps-update/Resources/Update.help", set()),
    ("installer", "Installer", "apps-installer/Resources/Installer.help", set()),
    ("server", "Server", "apps-server/Resources/Server.help", set()),
    ("xlibre", "XLibre", "apps-xlibre/XLibre/Resources/XLibre.help", set()),
    ("bluetooth", "Bluetooth settings", S % ("Bluetooth", "Bluetooth"), set()),
    ("date-and-time", "Date & Time", S % ("DateTime", "DateTime"), set()),
    ("displays", "Displays", S % ("Displays", "Displays"), set()),
    ("energy", "Energy", S % ("Energy", "Energy"), set()),
    ("keyboard", "Keyboard", S % ("Keyboard", "Keyboard"), set()),
    ("language-and-region", "Language & Region", S % ("LanguageRegion", "LanguageRegion"), set()),
    ("mouse", "Mouse", S % ("Mouse", "Mouse"), set()),
    ("network", "Network settings", S % ("Network", "Network"), set()),
    ("printers", "Printers", S % ("Printers", "Printers"), set()),
    ("sound", "Sound", S % ("Sound", "Sound"), set()),
    ("trackpad", "Trackpad", S % ("Trackpad", "Trackpad"), set()),
    ("users-and-login", "Users & Login", S % ("UsersLogin", "UsersLogin"), set()),
]
VOID = {"br", "img", "hr", "ref", "icon"}
TOPIC = {"part", "chapter", "section", "plain"}


class Node:
    def __init__(self, tag, attrs=()):
        self.tag, self.a, self.kids = tag, dict(attrs), []


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs)
        self.stack[-1].kids.append(n)
        if tag not in {"br", "img", "hr", "icon"}:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].kids.append(Node(tag, attrs))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        self.stack[-1].kids.append(data)


def parse(path):
    t = Tree()
    t.feed(open(path, encoding="utf-8").read())
    return t.root


def slug(s):
    s = re.sub(r"[^\w\- ]", "", s.lower())
    return s.strip().replace(" ", "-")


class Book:
    def __init__(self, base, page, title, path, skip):
        self.dir, self.page, self.title, self.skip = os.path.join(base, path), page, title, skip
        self.names, self.out, self.missing = {}, [], []

    def topics(self, node):
        for k in node.kids:
            if isinstance(k, Node) and k.tag in TOPIC:
                if k.a.get("src"):
                    k.kids = parse(os.path.join(self.dir, k.a["src"])).kids + k.kids
                yield k

    def load(self):
        doc = parse(os.path.join(self.dir, "main.xlp"))
        doc = next(k for k in doc.kids if isinstance(k, Node) and k.tag == "document")
        self.tree = []

        def walk(n, level):
            for t in self.topics(n):
                name = t.a.get("name", "")
                tid = t.a.get("id", name)
                if tid in self.skip:
                    continue
                self.names[tid] = name
                self.tree.append((level, name, t))
                walk(t, min(level + 1, 3))
        walk(doc, 2)

    # ---- inline text ----
    def inline(self, n):
        s = ""
        for k in n.kids if isinstance(n, Node) else [n]:
            if isinstance(k, str):
                s += re.sub(r"([*_`<\[\]])", r"\\\1", re.sub(r"\s+", " ", k))
                continue
            t = self.inline(k)
            core = t.strip()
            pre, post = (" " if t[:1] == " " else ""), (" " if len(t) > 1 and t[-1:] == " " else "")
            if k.tag in ("b", "sc"):
                s += pre + "**" + core + "**" + post if core else t
            elif k.tag == "i":
                s += pre + "*" + core + "*" + post if core else t
            elif k.tag in ("code", "kbd"):
                s += "`" + re.sub(r"\\(.)", r"\1", core) + "`"
            elif k.tag == "ref":
                s += self.link(k, core)
            elif k.tag in ("a", "url"):
                u = k.a.get("href") or core
                s += "[%s](%s)" % (core, u)
            elif k.tag == "br":
                s += " "
            else:
                s += t
        return s

    def link(self, k, text):
        tid, book = k.a.get("id", ""), k.a.get("book")
        if not book or book == self.title:
            if tid in self.names:
                return "[%s](#%s)" % (text, slug(self.names[tid]))
        else:
            other = ALL.get(book.replace(" ", "").replace("&", "").lower())
            if other:
                return "[%s](%s.md)" % (text, other)
        return text

    # ---- blocks ----
    def image(self, k):
        stem = os.path.splitext(k.a["src"])[0]
        got = {}
        for m in ("dark", "light"):
            for name in ("%s-%s.png" % (stem, m), stem + ".png"):
                p = os.path.join(self.dir, name)
                if os.path.exists(p):
                    got[m] = self.page + "-" + name
                    os.makedirs(IMG, exist_ok=True)
                    shutil.copy(p, os.path.join(IMG, got[m]))
                    break
        if len(got) < 2:
            self.missing.append(k.a["src"])
            return ""
        # The website is dark; the PDF is printed on white.
        what = "The %s window" % self.title if "window" in stem else "%s: %s" % (
            self.title, self.topic.lower())
        return "".join("::::{only} %s\n![%s](../images/help/%s)\n::::\n\n" % (b, what, got[m])
                       for b, m in (("html", "dark"), ("latex", "light")))

    def blocks(self, n, late):
        o, text = "", []

        def flush():
            nonlocal o
            t = "".join(text).strip()
            text.clear()
            if t:
                o += t + "\n\n"
        for k in n.kids:
            if isinstance(k, str) or k.tag in ("b", "i", "code", "kbd", "ref", "a", "url", "br", "sc"):
                w = Node("x")
                w.kids = [k]
                text.append(self.inline(w))
                continue
            flush()
            if k.tag == "p":
                o += self.inline(k).strip() + "\n\n"
            elif k.tag in ("h1", "h2", "h3"):
                o += "**" + self.inline(k).strip() + "**\n\n"
            elif k.tag in ("ul", "ol"):
                for i, li in enumerate([x for x in k.kids if isinstance(x, Node) and x.tag == "li"], 1):
                    m = "%d. " % i if k.tag == "ol" else "- "
                    body = self.blocks(li, late).strip()
                    o += m + body.replace("\n\n- ", "\n- ").replace("\n", "\n" + " " * len(m)) + "\n"
                o += "\n"
            elif k.tag == "table":
                rows = [x for x in self.find(k, "tr")]
                cells = [[self.inline(c).strip().replace("|", "\\|") for c in r.kids
                          if isinstance(c, Node) and c.tag in ("td", "th")] for r in rows]
                w = max(map(len, cells))
                head = rows and any(isinstance(c, Node) and c.tag == "th" for c in rows[0].kids)
                cells = [c + [""] * (w - len(c)) for c in cells]
                if not head:
                    o += ":::{list-table}\n:header-rows: 0\n\n"
                    o += "".join("* - " + "\n  - ".join(c) + "\n" for c in cells) + ":::\n\n"
                    continue
                o += "| " + " | ".join(cells[0]) + " |\n|" + "---|" * w + "\n"
                o += "".join("| " + " | ".join(c) + " |\n" for c in cells[1:]) + "\n"
            elif k.tag == "img":
                o += self.image(k)
            elif k.tag == "legendfig":
                o += self.image(k)
                for x in self.find(k, "legend"):
                    o += "- " + self.inline(x).strip() + "\n"
                o += "\n"
            elif k.tag in ("tip", "note", "caution", "information"):
                kind = {"tip": "tip", "caution": "important"}.get(k.tag, "note")
                o += ":::{%s}\n%s\n:::\n\n" % (kind, self.blocks(k, late).strip())
            elif k.tag == "aside":
                late.append(self.blocks(k, late))
            elif k.tag in ("pre", "listing"):
                raw = "".join(x if isinstance(x, str) else "".join(y for y in x.kids if isinstance(y, str)) for x in k.kids)
                o += "```text\n" + raw.strip("\n") + "\n```\n\n"
            elif k.tag in TOPIC or k.tag in ("related", "header", "hr"):
                pass
            else:
                o += self.blocks(k, late)
        flush()
        return o

    def find(self, n, tag):
        for k in n.kids:
            if isinstance(k, Node):
                if k.tag == tag:
                    yield k
                else:
                    yield from self.find(k, tag)

    def write(self):
        o = "<!-- Made from %s's help book by tools/import-help.py. Edit the book, not this page. -->\n\n# %s\n\n" % (
            self.title, self.title)
        for level, name, t in self.tree:
            self.topic = name
            late = []
            body = self.blocks(t, late)
            o += "#" * level + " " + name + "\n\n" + body + "".join(late)
        extra = os.path.join(EXTRA, self.page + ".md")
        if os.path.exists(extra):
            o += open(extra, encoding="utf-8").read()
        with open(os.path.join(OUT, self.page + ".md"), "w", encoding="utf-8") as f:
            f.write(re.sub(r"\n{3,}", "\n\n", o).rstrip() + "\n")


base = sys.argv[1]
ALL = {}
for p, t, path, _ in BOOKS:
    ALL[os.path.basename(path)[:-5].lower()] = p
shutil.rmtree(OUT, ignore_errors=True)
shutil.rmtree(IMG, ignore_errors=True)
os.makedirs(OUT)
for b in BOOKS:
    k = Book(base, *b)
    k.load()
    k.write()
    print("%-22s %3d topics%s" % (k.page, len(k.tree), "  missing pictures: %s" % k.missing if k.missing else ""))
