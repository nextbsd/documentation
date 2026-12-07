# NextBSD documentation. See README.md.
SPHINX = .venv/bin/sphinx-build
PORT   = 8000

all: html pdf

.venv: requirements.txt
	python3 -m venv .venv
	.venv/bin/pip -q install -r requirements.txt
	touch .venv

# The website pages. Warnings are errors, so broken links don't get in.
html: .venv
	$(SPHINX) -q -W --keep-going -b html source _build/html

# The PDF, from the same sources (needs tectonic).
pdf: .venv
	$(SPHINX) -q -b latex source _build/latex
	cd _build/latex && tectonic -X compile NextBSD-*.tex >tectonic.log 2>&1 || \
	    { echo "PDF build failed: see _build/latex/tectonic.log"; exit 1; }

# The docs inside a copy of www.nextbsd.org, at http://127.0.0.1:$(PORT)/
preview: html pdf
	tools/preview.sh
	python3 -m http.server $(PORT) --bind 127.0.0.1 --directory _preview

clean:
	rm -rf _build _preview

.PHONY: all html pdf preview clean
