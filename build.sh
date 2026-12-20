#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/ref"
export CARGO_PROFILE_RELEASE_OPT_LEVEL=2
cargo build --locked --release -p xtask --bin xtask
bash ../art.sh
if [[ ! -e io.local.orbitpanel.sdPlugin ]]; then
    ln -s com.cloudimperiumgames.stardeck.sdPlugin io.local.orbitpanel.sdPlugin
fi
if [[ "${1:-}" == "--static" ]]; then
    cargo build --locked --release -p sc-streamdeck --bin sc-streamdeck --target x86_64-unknown-linux-musl
    binary=target/x86_64-unknown-linux-musl/release/sc-streamdeck
else
    cargo build --locked --release -p sc-streamdeck --bin sc-streamdeck
    binary=target/release/sc-streamdeck
fi
python3 ../bundle.py "$binary"
strip ../OrbitPanel/io.local.orbitpanel/orbitpanel
cp ../OrbitPanel/README.md ../OrbitPanel/io.local.orbitpanel/README.md
cp ../OrbitPanel/io.local.orbitpanel/orbitpanel ../OrbitPanel-XL-Fix/orbitpanel
