# NextBSD documentation

The source of NextBSD's documentation. One set of Markdown pages builds both
the documentation pages for [www.nextbsd.org](https://www.nextbsd.org) and a
PDF.

The documentation is written **per release**: the pages describe one release
of NextBSD, with screenshots of that release. There are no rolling docs that
follow Continuous builds.

## Layout

| Path | What it is |
| --- | --- |
| `source/*.md` | The pages, in Markdown (MyST). |
| `source/index.md` | The front page and the table of contents: sections and page order. |
| `source/apps/`, `source/images/help/` | Made from the apps' help books by `tools/import-help.py`. Edit the help book, not these. |
| `source/images/` | Screenshots and figures. |
| `source/conf.py` | Sphinx settings, including the release these pages describe. |
| `source/_theme/nextbsd/` | The website look: the site's nav and footer, plus `static/docs.css`. |
| `tools/site.sh` | Lays the built docs out the way they are served. |
| `tools/preview.sh` | Puts the built docs inside a copy of the website for a local preview. |
| `WIKI.md` | Which wiki pages these docs replace. |

## Building

Needs Python 3, and [tectonic](https://tectonic-typesetting.github.io/) for
the PDF (`brew install tectonic`).

```sh
make html      # the pages          -> _build/html/
make pdf       # the PDF            -> _build/latex/NextBSD-<version>.pdf
make preview   # both, inside a copy of the website, at http://127.0.0.1:8000/
```

The pages take their stylesheet and nav script from the website, so on their
own (`_build/html/`) they look unstyled. Use `make preview` to see them as
they will be served, at `/documentation/<version>/`.

## The apps' help books

The app and settings pages are the apps' own Help, pictures included. For a
new release, check out the `nextbsd/apps-*` repositories side by side in one
folder, then:

```sh
python3 tools/import-help.py FOLDER
```

## Publishing

Every push to `main` builds the pages and the PDF and publishes them at
[www.nextbsd.org/documentation](https://www.nextbsd.org/documentation/)
(`.github/workflows/docs.yml`). Pull requests are built but not published.

## Writing

- One page per file. Start it with a single `# Title`, then `##` sections.
- Add a new page to a section in `source/index.md`, or it fails the build.
- Link to another page by its file: `[ZFS](zfs.md)`, or a section of it:
  `[boot environments](zfs.md#boot-environments)`.
- Describe only what is in the release. Try commands on it first.
- Put images in `source/images/` and give each one alt text.
