"""Restores layer links lost to parse_config.layer_legend_map.

keymap-drawer only links a key to a layer when the key legend equals the
layer name, so keys renamed through layer_legend_map (for example
Programming -> "</>") lose their link and layer-activator style. This
wraps those legends back in <a href="#Layer">. Run it only on SVGs that
contain the target layers (all-layers.svg); it fails if a legend is not found.
Usage: python link-layer-legends.py <keymap-drawer.yaml> <file.svg>...
"""
import html
import re
import sys

import yaml


def link(svg, legends):
    for layer, legend in legends.items():
        pattern = re.compile(
            r'(<text [^>]*class="key[^"]* (?:tap|hold))(">)' + re.escape(html.escape(legend, quote=False)) + r"</text>"
        )
        svg, count = pattern.subn(
            lambda m: f'<a href="#{layer}">\n{m.group(1)} layer-activator{m.group(2)}'
            f"{html.escape(legend, quote=False)}</text>\n</a>",
            svg,
        )
        if count == 0:
            sys.exit(f"link-layer-legends: legend {legend!r} for layer {layer} not found")
    return svg


def main(config_path, svg_paths):
    with open(config_path, encoding="utf-8") as f:
        legends = yaml.safe_load(f)["parse_config"].get("layer_legend_map", {})
    for path in svg_paths:
        with open(path, encoding="utf-8") as f:
            svg = f.read()
        with open(path, "w", encoding="utf-8") as f:
            f.write(link(svg, legends))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("usage: python link-layer-legends.py <keymap-drawer.yaml> <file.svg>...")
    main(sys.argv[1], sys.argv[2:])
