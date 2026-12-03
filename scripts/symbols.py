"""Swaps key legends for macOS symbols in a keymap-drawer YAML.

Every layer gets the symbols; keys showing a symbol get the CSS classes
sym-tap / sym-hold (bigger text). On the Base layer they also get the
class neon, which scripts/keymap-drawer.yaml paints neon green.
Usage: python symbols.py <keymap.yaml>  (edits the file in place)
"""
import sys

import yaml

SYMBOLS = {
    "TAB": "⇥",
    "ESC": "⎋",
    "RET": "↩",
    "BSPC": "⌫",
    "SPACE": "␣",
    "LSHFT": "⇧",
    "RSHFT": "⇧",
    "LGUI": "⌘",
    "RGUI": "⌘",
    "LCTRL": "⌃",
    "RCTRL": "⌃",
    "LALT": "⌥",
    "RALT": "⌥",
}
SYMBOL_LEGENDS = set(SYMBOLS.values())
NEON_LAYER = "Base"


def is_symbol(legend):
    return isinstance(legend, str) and (legend in SYMBOL_LEGENDS or legend.startswith("$$"))


def convert(key, neon):
    key = dict(key) if isinstance(key, dict) else {"t": key}
    classes = [key["type"]] if key.get("type") else []
    for field, css_class in (("t", "sym-tap"), ("h", "sym-hold")):
        if field in key:
            key[field] = SYMBOLS.get(key[field], key[field])
            if is_symbol(key[field]):
                classes.append(css_class)
    if neon and any(c.startswith("sym-") for c in classes):
        classes.append("neon")
    if classes:
        key["type"] = " ".join(classes)
    return key


path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    keymap = yaml.safe_load(f)
for name, keys in keymap["layers"].items():
    keymap["layers"][name] = [convert(key, name == NEON_LAYER) for key in keys]
with open(path, "w", encoding="utf-8") as f:
    yaml.safe_dump(keymap, f, allow_unicode=True, sort_keys=False)
