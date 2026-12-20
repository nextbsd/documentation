#!/bin/sh
# Put the built docs in DIR the way they are served at
# www.nextbsd.org/documentation/. Run after `make html pdf`.
#
# usage: tools/site.sh DIR
set -e
cd "$(dirname "$0")/.."
out=$1
version=$(sed -n 's/^version = release = "\(.*\)"$/\1/p' source/conf.py)

mkdir -p "$out"
cp -R _build/html "$out/$version"
cp "_build/latex/NextBSD-$version.pdf" "$out/$version/"

# /documentation/ lands on the newest release.
cat > "$out/index.html" <<HTML
<!DOCTYPE html>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="0; url=$version/">
<link rel="canonical" href="$version/">
<title>NextBSD Documentation</title>
<a href="$version/">NextBSD $version Documentation</a>
HTML
