#!/bin/sh
# Assemble _preview/: a copy of the www.nextbsd.org website with these docs
# at /documentation/<version>/, the way they will be served. Run after
# `make html` (and `make pdf`).
#
# usage: tools/preview.sh [website-checkout]
#
# Without an argument, a copy of nextbsd.github.io is cloned into .website/.
# The website itself is never changed: its nav link is only repointed in
# the copy under _preview/.
set -e
cd "$(dirname "$0")/.."

version=$(sed -n 's/^version = release = "\(.*\)"$/\1/p' source/conf.py)
website=$1
if [ -z "$website" ]; then
    website=.website
    if [ -d .website/.git ]; then
        git -C .website pull -q --ff-only || echo "preview: using the website copy as it is"
    else
        git clone -q --depth 1 https://github.com/nextbsd/nextbsd.github.io.git .website
    fi
fi

rm -rf _preview
mkdir -p _preview/documentation
( cd "$website" && tar cf - --exclude .git . ) | ( cd _preview && tar xf - )

# What the website's nav will say once the docs are published.
for page in _preview/*.html; do
    sed 's|<a href="https://github.com/nextbsd/nextbsd/wiki">Documentation</a>|<a href="documentation/" data-nav="documentation">Documentation</a>|' \
        "$page" > "$page.tmp" && mv "$page.tmp" "$page"
done

cp -R _build/html "_preview/documentation/$version"
if [ -f "_build/latex/NextBSD-$version.pdf" ]; then
    cp "_build/latex/NextBSD-$version.pdf" "_preview/documentation/$version/"
fi

# /documentation/ lands on the newest release.
cat > _preview/documentation/index.html <<HTML
<!DOCTYPE html>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="0; url=$version/">
<link rel="canonical" href="$version/">
<title>NextBSD Documentation</title>
<a href="$version/">NextBSD $version Documentation</a>
HTML
echo "preview: _preview/ is ready (NextBSD $version)"
