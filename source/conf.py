# NextBSD documentation: one source for the website pages and the PDF.
#
# The docs are written per release. `version` is the release these pages
# describe; the repo is tagged with the full release number (27.0.0, ...).
project = "NextBSD"
version = release = "27.0"
author = "The NextBSD Project"
copyright = "2026 The NextBSD Project"

extensions = ["myst_parser"]
myst_heading_anchors = 3
myst_enable_extensions = ["colon_fence"]
exclude_patterns = ["_theme"]

# ---- Website pages ----
html_theme = "nextbsd"
html_theme_path = ["_theme"]
html_title = "NextBSD %s Documentation" % version
html_copy_source = False
html_show_sourcelink = False
html_use_index = False
html_theme_options = {
    # Where the main website lives. The docs are served from the same domain
    # under /documentation/<version>/, and take the website's stylesheet, nav
    # script and favicon from here.
    "site_root": "/",
}
# Releases with published docs, newest first (the version menu).
html_context = {"versions": [version]}

# ---- PDF ----
latex_engine = "xelatex"
latex_documents = [
    ("index", "NextBSD-%s.tex" % version, "NextBSD %s Documentation" % version, author, "manual"),
]
latex_elements = {
    "papersize": "a4paper",
    "pointsize": "10pt",
    # Read on a screen, so a chapter starts on the next page, left or right.
    "extraclassoptions": "openany,oneside",
    # Sphinx would name the contents after the first group on the front page.
    "tableofcontents": r"\renewcommand{\contentsname}{Contents}\sphinxtableofcontents",
    # The PDF's bold font has no Command key symbol; use the regular one.
    "preamble": r"""
\usepackage{newunicodechar}
\newunicodechar{⌘}{{\mdseries\symbol{"2318}}}
""",
}
