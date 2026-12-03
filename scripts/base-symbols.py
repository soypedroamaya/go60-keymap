"""Swaps Base-layer legends for macOS key symbols in a keymap-drawer YAML.

Only the Base layer changes: the same keys keep their text in other layers.
Usage: python base-symbols.py <keymap.yaml>  (edits the file in place)
"""
import sys

import yaml

BASE_SYMBOLS = {
    "TAB": "⇥",
    "ESC": "⎋",
    "RET": "↩",
    "BSPC": "⌫",
    "RALT": "⌥",
    "SPACE": "␣",
    "LSHFT": "⇧",
    "RSHFT": "⇧",
}


def swap(legend):
    if isinstance(legend, str):
        return BASE_SYMBOLS.get(legend, legend)
    if isinstance(legend, dict):
        return {k: BASE_SYMBOLS.get(v, v) if k in ("t", "h") else v for k, v in legend.items()}
    return legend


path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    keymap = yaml.safe_load(f)
keymap["layers"]["Base"] = [swap(key) for key in keymap["layers"]["Base"]]
with open(path, "w", encoding="utf-8") as f:
    yaml.safe_dump(keymap, f, allow_unicode=True, sort_keys=False)
