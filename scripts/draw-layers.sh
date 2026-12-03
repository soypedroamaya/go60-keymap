#!/bin/bash
# Draws every keymap layer into imgs_layers/ with keymap-drawer:
# one SVG per layer plus all-layers.svg. Run from anywhere.

set -euo pipefail

KEYMAP_DRAWER_VERSION="0.23.0"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/imgs_layers"
CONFIG="$ROOT/scripts/keymap-drawer.yaml"
keymap() { uvx --from "keymap-drawer==$KEYMAP_DRAWER_VERSION" keymap -c "$CONFIG" "$@"; }

rm -rf "$OUT"
mkdir -p "$OUT"
keymap parse -z "$ROOT/config/go60.keymap" > "$OUT/keymap.yaml"
uvx --from "keymap-drawer==$KEYMAP_DRAWER_VERSION" python "$ROOT/scripts/symbols.py" "$OUT/keymap.yaml" "$CONFIG"

layers=$(grep -E '^  [A-Za-z0-9_]+:$' "$OUT/keymap.yaml" | tr -d ' :')
for layer in $layers; do
  keymap draw -j "$ROOT/config/info.json" "$OUT/keymap.yaml" -s "$layer" > "$OUT/$layer.svg"
done
keymap draw -j "$ROOT/config/info.json" "$OUT/keymap.yaml" > "$OUT/all-layers.svg"
uvx --from "keymap-drawer==$KEYMAP_DRAWER_VERSION" python "$ROOT/scripts/link-layer-legends.py" "$CONFIG" "$OUT/all-layers.svg"

echo "Layer images written to $OUT: $(echo $layers | tr '\n' ' ')"
