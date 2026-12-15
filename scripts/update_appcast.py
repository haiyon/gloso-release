#!/usr/bin/env python3
"""Prepend or update a release <item> in appcast.xml and validate XML structure."""

from __future__ import annotations

import argparse
import email.utils
from pathlib import Path
import xml.etree.ElementTree as ET

SPARKLE_NS = "http://www.andymatuschak.org/xml-namespaces/sparkle"
DC_NS = "http://purl.org/dc/elements/1.1/"

ET.register_namespace("sparkle", SPARKLE_NS)
ET.register_namespace("dc", DC_NS)


def build_item(args: argparse.Namespace) -> ET.Element:
    item = ET.Element("item")
    ET.SubElement(item, "title").text = f"Version {args.version}"
    if args.release_url:
        ET.SubElement(item, "link").text = args.release_url
    ET.SubElement(item, f"{{{SPARKLE_NS}}}version").text = str(args.build)
    ET.SubElement(item, f"{{{SPARKLE_NS}}}shortVersionString").text = args.version
    ET.SubElement(item, f"{{{SPARKLE_NS}}}minimumSystemVersion").text = args.min_macos
    ET.SubElement(item, "pubDate").text = args.pub_date or email.utils.formatdate(usegmt=False)
    if args.notes_html:
        ET.SubElement(item, "description").text = args.notes_html
    ET.SubElement(
        item,
        "enclosure",
        {
            "url": args.url,
            f"{{{SPARKLE_NS}}}edSignature": args.signature,
            "length": str(args.length),
            "type": "application/octet-stream",
        },
    )
    return item


def main() -> None:
    parser = argparse.ArgumentParser(description="Update Sparkle appcast.xml with a new release item.")
    parser.add_argument("--appcast", default="appcast.xml", help="Path to appcast.xml")
    parser.add_argument("--version", required=True, help="Marketing version (e.g. 1.0.0)")
    parser.add_argument("--build", required=True, help="Build number (e.g. 2026113007)")
    parser.add_argument("--url", required=True, help="Download URL for DMG or ZIP asset")
    parser.add_argument("--signature", required=True, help="Sparkle EdDSA signature from sign_update")
    parser.add_argument("--length", required=True, type=int, help="Asset byte size")
    parser.add_argument("--min-macos", default="12.0", help="Minimum macOS version (default: 12.0)")
    parser.add_argument("--release-url", default="https://gloso.app/download", help="Release page URL (default: https://gloso.app/download)")
    parser.add_argument("--pub-date", default="", help="RFC 2822 pubDate (defaults to now)")
    parser.add_argument("--notes-html", default="", help="HTML release notes snippet")
    args = parser.parse_args()

    appcast_path = Path(args.appcast)
    tree = ET.parse(appcast_path)
    root = tree.getroot()
    channel = root.find("channel")
    if channel is None:
        raise SystemExit("Invalid appcast.xml: missing <channel>")

    for existing in list(channel.findall("item")):
        if existing.findtext(f"{{{SPARKLE_NS}}}version") == str(args.build):
            channel.remove(existing)

    new_item = build_item(args)
    insert_idx = next((i for i, c in enumerate(list(channel)) if c.tag == "item"), len(channel))
    channel.insert(insert_idx, new_item)

    ET.indent(tree, space="  ")
    tree.write(appcast_path, encoding="utf-8", xml_declaration=True)
    appcast_path.write_text(appcast_path.read_text(encoding="utf-8").rstrip() + "\n", encoding="utf-8")
    print(f"Updated {appcast_path} with Version {args.version} ({args.build})")


if __name__ == "__main__":
    main()
