"""Swaps key legends for macOS symbols in a keymap-drawer YAML.

Every layer gets the symbols; keys showing a symbol get the CSS classes
sym-tap / sym-hold (bigger text). On the Base layer they also get the
class accent (colored by scripts/keymap-drawer.yaml), and keys that
produce a symbol when held (home row mods and N -> Ñ) show both legends
stacked and centered, with the class hrm.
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
# Hold outputs that are not modifiers but still get the accent color.
EXTRA_HOLD_SYMBOLS = {"Ñ"}
SYMBOL_LEGENDS = set(SYMBOLS.values())
ACCENT_LAYER = "Base"


def is_symbol(legend):
    return isinstance(legend, str) and (legend in SYMBOL_LEGENDS or legend.startswith("$$"))


def convert(key, accent):
    key = dict(key) if isinstance(key, dict) else {"t": key}
    classes = [key["type"]] if key.get("type") else []
    for field in ("t", "h"):
        if field in key:
            key[field] = SYMBOLS.get(key[field], key[field])

    hold = key.get("h")
    if accent and (is_symbol(hold) or hold in EXTRA_HOLD_SYMBOLS):
        key["t"] = f"{key['t']}\n{key.pop('h')}"
        classes.append("hrm")
    else:
        if is_symbol(key.get("t")):
            classes.append("sym-tap")
        if is_symbol(hold):
            classes.append("sym-hold")
    if accent and classes and classes != [key.get("type")]:
        classes.append("accent")
    if classes:
        key["type"] = " ".join(classes)
    return key


def main(path):
    with open(path, encoding="utf-8") as f:
        keymap = yaml.safe_load(f)
    layers = {
        name: [convert(key, name == ACCENT_LAYER) for key in keys]
        for name, keys in keymap["layers"].items()
    }
    keymap["layers"] = layers
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(keymap, f, allow_unicode=True, sort_keys=False)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python symbols.py <keymap.yaml>")
    main(sys.argv[1])
