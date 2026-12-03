"""Build the dark profile header from the editable light SVG."""

from pathlib import Path
import xml.etree.ElementTree as ET


def main():
    assets = Path(__file__).resolve().parents[1] / "assets"
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    tree = ET.parse(assets / "header-light.svg")
    for element in tree.iter():
        for attribute in ("fill", "stroke"):
            dark_color = element.attrib.pop(f"data-dark-{attribute}", None)
            if dark_color is not None:
                element.set(attribute, dark_color)

    output = assets / "header-dark.svg"
    with output.open("wb") as svg:
        svg.write(b"<!-- Generated from header-light.svg by scripts/sync_header.py. -->\n")
        tree.write(svg, encoding="utf-8")
        svg.write(b"\n")


if __name__ == "__main__":
    main()
