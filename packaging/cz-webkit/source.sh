#!/bin/bash
# Run by obs-release.py in the sources before packing them: adds librice (for video calls) with all it depends on, as few
# distributions have it and OBS builds have no network. The version is the one in cuarzo/Containerfile. Needs git and cargo.
set -e
commit=$(grep -oE 'git checkout -q [0-9a-f]{40}' cuarzo/Containerfile | cut -d' ' -f4)
[ -n "$commit" ]
git clone -q https://github.com/ystreet/librice.git cuarzo/librice
cd cuarzo/librice
git -c advice.detachedHead=false checkout -q "$commit"
rm -rf .git
cargo vendor --quiet --locked vendor > /dev/null
mkdir .cargo
cat > .cargo/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF
