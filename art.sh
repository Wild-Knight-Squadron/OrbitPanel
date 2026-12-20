set -eu
node ../symbols.mjs
x=target/release/xtask
"$x" generate || test -f com.cloudimperiumgames.stardeck.sdPlugin/manifest.json
for task in placeholder-art brand-art ann-art asset-art generate; do "$x" "$task"; done
