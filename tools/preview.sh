#!/bin/sh
# Assemble _preview/: a copy of the www.nextbsd.org website with these docs
# at /documentation/<version>/, the way they will be served. Run after
# `make html` (and `make pdf`).
#
# usage: tools/preview.sh [website-checkout]
#
# Without an argument, a copy of nextbsd.github.io is cloned into .website/.
# The website itself is never changed.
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
mkdir -p _preview
( cd "$website" && tar cf - --exclude .git . ) | ( cd _preview && tar xf - )

tools/site.sh _preview/documentation
echo "preview: _preview/ is ready (NextBSD $version)"
