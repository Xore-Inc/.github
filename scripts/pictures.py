#!/usr/bin/env python3
"""Write the profile's pictures, one for light and one for dark. `--check` fails when they differ.

Colours are those of the dashboard's theme (apiary-dashboard, public/brand/verbatim), and so are
the mark and wordmark. Change this file, not the SVGs.
"""

from __future__ import annotations

import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "profile" / "assets"
BRAND = Path(__file__).resolve().parent / "wordmark.path"

MARK, ON_MARK = "#ffe600", "#17171a"
THEMES = {
    "light": {
        "paper": "#f6f5f1",
        "box": "#ffffff",
        "ink": "#17171a",
        "soft": "#55555b",
        "rule": "#8b8b90",
    },
    "dark": {
        "paper": "#232327",
        "box": "#313137",
        "ink": "#ecebe6",
        "soft": "#b4b4ae",
        "rule": "#74747a",
    },
}
TAPE, TAPE_INK = "#303036", "#ecebe6"
SANS = "system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif"


def header(colour: dict[str, str]) -> str:
    """The wordmark with the tagline beside it."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 48" width="440" height="48" '
        'role="img" aria-label="APIARY. How far did they get?">\n'
        f'<svg width="221.4" height="48" viewBox="0 0 111.2 24.1">\n'
        f'<rect width="111.2" height="24.1" fill="{MARK}"/>\n'
        f'<path transform="translate(-3.5 -3.5)" d="{BRAND.read_text().strip()}" fill="{ON_MARK}"/>\n'
        "</svg>\n"
        f'<text x="236" y="31" font-family="{SANS}" font-size="18" fill="{colour["ink"]}">'
        "How far did they get?</text>\n</svg>\n"
    )


def box(
    y: int,
    height: int,
    title: str,
    lines: tuple[str, ...],
    fill: str,
    ink: str,
    rule: str,
) -> str:
    out = [
        f'<rect x="12" y="{y}" width="336" height="{height}" rx="10" fill="{fill}" stroke="{rule}"/>'
    ]
    out.append(
        f'<text x="180" y="{y + 23}" text-anchor="middle" font-size="15" font-weight="600" fill="{ink}">{title}</text>'
    )
    for number, line in enumerate(lines):
        out.append(
            f'<text x="180" y="{y + 43 + 18 * number}" text-anchor="middle" font-size="13" fill="{ink}">{line}</text>'
        )
    return "\n".join(out)


def arrow(y: int, label: str, colour: dict[str, str]) -> str:
    return (
        f'<path d="M180 {y} v22 m-5 -7 l5 7 l5 -7" fill="none" stroke="{colour["ink"]}" stroke-width="1.5"/>\n'
        f'<text x="192" y="{y + 16}" font-size="12" fill="{colour["soft"]}">{label}</text>'
    )


def diagram(colour: dict[str, str]) -> str:
    """One column, so that it can be read on a phone without zooming."""
    paper = (colour["box"], colour["ink"], colour["rule"])
    parts = [
        box(
            12,
            56,
            "Visitor on the internet",
            ("scans, signs in, sends files",),
            TAPE,
            TAPE_INK,
            colour["rule"],
        ),
        arrow(72, "", colour),
        box(
            98,
            74,
            "Public server",
            ("takes the connections and", "watches the traffic"),
            *paper,
        ),
        arrow(176, "WireGuard tunnel", colour),
        box(
            202,
            74,
            "Decoys, on your hardware",
            ("answer like real services and", "write down what they receive"),
            MARK,
            ON_MARK,
            MARK,
        ),
        arrow(280, "log files and captured files", colour),
        box(
            306,
            92,
            "Store and workers",
            ("add where it came from,", "group events into attackers,", "raise alerts"),
            *paper,
        ),
        arrow(402, "a file is picked by its hash", colour),
        box(
            428,
            74,
            "Analysis lab",
            ("reads files and runs them in", "throwaway virtual machines"),
            *paper,
        ),
        arrow(506, "results", colour),
        box(
            532,
            74,
            "Dashboard",
            ("you follow each visit", "from first line to verdict"),
            *paper,
        ),
    ]
    label = (
        "How APIARY works: a visitor reaches a public server, which passes the connection through a "
        "WireGuard tunnel to decoys on your own hardware. What they record is stored and grouped. "
        "Captured files are analysed in a lab, and the dashboard shows the result."
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 618" width="360" height="618" '
        f'role="img" aria-label="{label}" font-family="{SANS}">\n'
        f'<rect width="360" height="618" rx="14" fill="{colour["paper"]}"/>\n'
        + "\n".join(parts)
        + "\n</svg>\n"
    )


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for theme, colour in THEMES.items():
        for name, make in (("header", header), ("how-it-works", diagram)):
            path = ASSETS / f"{name}-{theme}.svg"
            text = make(colour)
            if not check:
                path.write_text(text)
            elif not path.exists() or path.read_text() != text:
                stale.append(path.name)
    if stale:
        print(f"out of date, run scripts/pictures.py: {', '.join(stale)}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
