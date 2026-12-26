#!/usr/bin/env python3
"""Wildstyle palette tool.

palette/palette.json is the single source of every Wildstyle colour. This
script reads it and:

  contrast          prints WCAG 2 contrast ratios for every role and fails
                    if a colour set as type drops below 4.5:1, or a rule
                    below 2:1, on a reading surface
  check FILE.css    checks that a port's --gf-* declarations match the JSON
                    (used for the Obsidian port)
  ports [--accept]  checks every folder in ports/: a README and a LICENSE,
                    files that parse, no address on the network, and no
                    colour that is neither in palette.json nor listed in
                    palette/blends.json; --accept rewrites that list
  build [--check]   writes the generated files (CSS variables, GIMP
                    palettes, swatch images); with --check it only reports
                    files that are out of date

Standard library only, no network access. Run from anywhere:

  python3 tools/palette.py contrast
"""

from __future__ import annotations

import argparse
import configparser
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    import tomllib
except ImportError:  # before Python 3.11
    tomllib = None

ROOT = Path(__file__).resolve().parent.parent
PALETTE = ROOT / "palette" / "palette.json"
BLENDS = ROOT / "palette" / "blends.json"
PORTS = ROOT / "ports"

TYPE_MIN = 4.5   # WCAG 2 AA for normal text
RULE_MIN = 2.0   # Wildstyle's own floor for 1 to 6 px decorative lines
READING = ("void", "night")  # the editor sheet and the sidebars


# ---------------------------------------------------------------- colour

def rgb(hex_: str) -> tuple[int, int, int]:
    h = hex_.lstrip("#")
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", h):
        raise ValueError(f"not a #RRGGBB colour: {hex_!r}")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def luminance(hex_: str) -> float:
    def lin(c: int) -> float:
        s = c / 255
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = rgb(hex_)
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def ratio(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def load() -> dict:
    with PALETTE.open(encoding="utf-8") as f:
        data = json.load(f)
    for key, s in data["schemes"].items():
        for group in ("surfaces", "ink", "text"):
            for name, value in s[group].items():
                rgb(value)
        for hue in data["crew_order"]:
            for role in ("fill", "rule", "deep"):
                rgb(s["crew"][hue][role])
        if len(s["terminal"]["colors"]) != 16:
            raise ValueError(f"{key}: terminal needs 16 colours")
    return data


# --------------------------------------------------------------- contrast

def contrast(data: dict, markdown: bool) -> int:
    failures = 0
    for key, s in data["schemes"].items():
        surf = {n: s["surfaces"][n] for n in READING}
        rows = []
        for name, value in s["text"].items():
            rows.append((name, "type", value, TYPE_MIN))
        for hue in data["crew_order"]:
            c = s["crew"][hue]
            if c["deep"] == c["fill"] == c["rule"]:
                rows.append((hue, "fill, rule, type", c["deep"], TYPE_MIN))
                continue
            rows.append((f"{hue} fill", "fill", c["fill"], None))
            rows.append((f"{hue} rule", "rule", c["rule"], RULE_MIN))
            rows.append((f"{hue} deep", "type", c["deep"], TYPE_MIN))

        title = f"{s['name']} ({s['appearance']}), against " + " and ".join(
            f"{n} {v}" for n, v in surf.items())
        if markdown:
            print(f"\n#### {title}\n")
            print("| Colour | Role | Hex | " + " | ".join(f"on {n}" for n in surf) + " | Floor |")
            print("| --- | --- | --- | " + " | ".join("---:" for _ in surf) + " | ---: |")
        else:
            print(f"\n{title}")
        for name, role, value, floor in rows:
            ratios = [ratio(value, bg) for bg in surf.values()]
            ok = floor is None or min(ratios) >= floor
            failures += 0 if ok else 1
            mark = "" if ok else "  FAIL"
            if markdown:
                cells = " | ".join(f"{r:.2f}" for r in ratios)
                fl = "none" if floor is None else f"{floor:g}"
                print(f"| {name} | {role} | `{value}` | {cells} | {fl} |")
            else:
                cells = "  ".join(f"{r:5.2f}" for r in ratios)
                fl = "  -  " if floor is None else f"{floor:5.2f}"
                print(f"  {name:<14} {role:<17} {value}  {cells}   floor {fl}{mark}")

        t = s["terminal"]
        names = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
        names += [f"bright {n}" for n in names]
        if markdown:
            print(f"\n#### {s['name']} terminal ({t['status']}), against {t['background']}\n")
            print("| Slot | Hex | Ratio |")
            print("| --- | --- | ---: |")
            for n, v in zip(names, t["colors"]):
                print(f"| {n} | `{v}` | {ratio(v, t['background']):.2f} |")
        else:
            print(f"  terminal ({t['status']}, not gated):")
            for n, v in zip(names, t["colors"]):
                print(f"    {n:<15} {v}  {ratio(v, t['background']):5.2f}")
    if not markdown:
        print("\nOK" if failures == 0 else f"\n{failures} colour(s) below their floor")
    return 1 if failures else 0


# ------------------------------------------------------------------ check

def css_blocks(css: str, selector: str) -> dict[str, str]:
    """Merge the --gf-*: #hex declarations of every top-level `selector {}`."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    found: dict[str, str] = {}
    for m in re.finditer(r"(?m)^" + re.escape(selector) + r"\s*\{", css):
        depth, i = 1, m.end()
        while depth and i < len(css):
            depth += {"{": 1, "}": -1}.get(css[i], 0)
            i += 1
        body = css[m.end():i - 1]
        for name, value in re.findall(r"--gf-([a-z0-9-]+)\s*:\s*(#[0-9A-Fa-f]{6})\s*;", body):
            found[name] = value.upper()
    return found


def check(data: dict, css_path: Path) -> int:
    css = css_path.read_text(encoding="utf-8")
    selectors = {"night-yard": ".theme-dark", "chrome-wall": ".theme-light"}
    problems = []
    for key, sel in selectors.items():
        s = data["schemes"][key]
        decl = css_blocks(css, sel)
        if not decl:
            problems.append(f"{sel}: no --gf-* colour declarations found")
            continue
        want: dict[str, str] = {}
        for group in ("surfaces", "ink", "text"):
            want.update(s[group])
        for hue in data["crew_order"]:
            c = s["crew"][hue]
            want[hue] = c["fill"]
            for role in ("rule", "deep"):
                if f"{hue}-{role}" in decl:
                    want[f"{hue}-{role}"] = c[role]
                elif c[role] != c["fill"]:
                    problems.append(f"{sel}: --gf-{hue}-{role} missing, JSON has {c[role]}")
        for name, value in want.items():
            got = decl.get(name)
            if got is None:
                problems.append(f"{sel}: --gf-{name} missing, JSON has {value}")
            elif got != value.upper():
                problems.append(f"{sel}: --gf-{name} is {got}, JSON has {value}")
    for p in problems:
        print(p)
    print(f"{css_path.name}: " + ("in sync with palette.json" if not problems else f"{len(problems)} difference(s)"))
    return 1 if problems else 0


# ------------------------------------------------------------------ build

HEADER = ("Wildstyle {v} palette. Generated from palette/palette.json by "
          "tools/palette.py: edit the JSON, not this file.\n"
          "MIT License, https://github.com/HexRelic/wildstyle")


def gen_css(data: dict) -> str:
    def block(s: dict) -> list[str]:
        out = [f"  color-scheme: {s['appearance']};"]
        for group in ("surfaces", "ink", "text"):
            for name, value in s[group].items():
                out.append(f"  --wildstyle-{name}: {value};")
        for hue in data["crew_order"]:
            c = s["crew"][hue]
            out.append(f"  --wildstyle-{hue}: {c['fill']};")
            out.append(f"  --wildstyle-{hue}-rule: {c['rule']};")
            out.append(f"  --wildstyle-{hue}-deep: {c['deep']};")
        for i, value in enumerate(s["terminal"]["colors"]):
            out.append(f"  --wildstyle-ansi-{i}: {value};")
        return out

    night = data["schemes"]["night-yard"]
    chrome = data["schemes"]["chrome-wall"]
    lines = ["/* " + HEADER.format(v=data["version"]).replace("\n", "\n   ") + "\n",
             "   Night Yard is the default; [data-wildstyle=\"chrome-wall\"] or a light",
             "   system preference switches to Chrome Wall. */", "",
             ":root,", "[data-wildstyle=\"night-yard\"] {", *block(night), "}", "",
             "[data-wildstyle=\"chrome-wall\"] {", *block(chrome), "}", "",
             "@media (prefers-color-scheme: light) {",
             "  :root:not([data-wildstyle]) {",
             *("  " + ln for ln in block(chrome)), "  }", "}", ""]
    return "\n".join(lines)


def gen_gpl(data: dict, key: str) -> str:
    s = data["schemes"][key]
    lines = ["GIMP Palette", f"Name: Wildstyle {s['name']}", "Columns: 8",
             "# " + HEADER.format(v=data["version"]).replace("\n", "\n# ")]

    def row(value: str, name: str) -> str:
        r, g, b = rgb(value)
        return f"{r:3d} {g:3d} {b:3d}\t{name}"

    for hue in data["crew_order"]:
        lines.append(row(s["crew"][hue]["fill"], hue))
    for role in ("rule", "deep"):
        if any(s["crew"][h][role] != s["crew"][h]["fill"] for h in data["crew_order"]):
            for hue in data["crew_order"]:
                lines.append(row(s["crew"][hue][role], f"{hue}-{role}"))
    for group in ("surfaces", "ink", "text"):
        for name, value in s[group].items():
            lines.append(row(value, name))
    return "\n".join(lines) + "\n"


def gen_svg(data: dict, key: str) -> str:
    """A swatch card drawn in the house style: stickers with an ink cut and
    a hard, blur-free slap shadow on the scheme's own wall."""
    s = data["schemes"][key]
    sf, tx, ink = s["surfaces"], s["text"], s["ink"]
    W, H, X0, STEP, SIZE = 1000, 386, 39, 118, 96
    display = "Anton, 'Bebas Neue', Oswald, Impact, 'Arial Narrow', sans-serif"
    mono = "'JetBrains Mono', 'DejaVu Sans Mono', Menlo, Consolas, monospace"
    dot = "#FFFFFF" if s["appearance"] == "dark" else "#0B1026"
    head = s["crew"]["lime"]["deep"] if s["appearance"] == "dark" else tx["text"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Wildstyle {s["name"]} palette">',
         f'  <title>Wildstyle {s["name"]} palette</title>',
         '  <defs>',
         '    <pattern id="dots" width="9" height="9" patternUnits="userSpaceOnUse">',
         f'      <circle cx="2" cy="2" r="1.1" fill="{dot}" fill-opacity="0.07"/>',
         '    </pattern>',
         '  </defs>',
         f'  <rect width="{W}" height="{H}" rx="22" fill="{sf["void"]}"/>',
         f'  <rect width="{W}" height="{H}" rx="22" fill="url(#dots)"/>',
         f'  <text x="{X0}" y="50" font-family="{display}" font-size="34" font-weight="900" letter-spacing="1.5" fill="{head}">WILDSTYLE {s["name"].upper()}</text>',
         f'  <text x="{W - X0}" y="50" text-anchor="end" font-family="{mono}" font-size="14" fill="{tx["text-dim"]}">{s["appearance"]} · v{data["version"]}</text>']
    y = 76
    for i, hue in enumerate(data["crew_order"]):
        c = s["crew"][hue]
        x = X0 + i * STEP
        o += [f'  <rect x="{x + 6}" y="{y + 6}" width="{SIZE}" height="{SIZE}" rx="14" fill="{ink["shadow"]}"/>',
              f'  <rect x="{x}" y="{y}" width="{SIZE}" height="{SIZE}" rx="14" fill="{c["fill"]}" stroke="{ink["ink"]}" stroke-width="3"/>',
              f'  <rect x="{x}" y="{y + SIZE + 14}" width="{SIZE}" height="6" rx="3" fill="{c["rule"]}"/>',
              f'  <text x="{x}" y="{y + SIZE + 42}" font-family="{display}" font-size="19" letter-spacing="0.8" fill="{c["deep"]}">{hue.upper()}</text>',
              f'  <text x="{x}" y="{y + SIZE + 62}" font-family="{mono}" font-size="13" fill="{tx["text-dim"]}">{c["fill"]}</text>']
        if c["deep"] != c["fill"]:
            o.append(f'  <text x="{x}" y="{y + SIZE + 80}" font-family="{mono}" font-size="13" fill="{tx["text-faint"]}">{c["deep"]}</text>')
    y = 282
    for i, (name, value) in enumerate(sf.items()):
        x = X0 + i * STEP
        o += [f'  <rect x="{x}" y="{y}" width="{SIZE}" height="38" rx="9" fill="{value}" stroke="{sf["line-hot"]}" stroke-width="2"/>',
              f'  <text x="{x}" y="{y + 58}" font-family="{mono}" font-size="12" fill="{tx["text-dim"]}">{name}</text>',
              f'  <text x="{x}" y="{y + 74}" font-family="{mono}" font-size="12" fill="{tx["text-faint"]}">{value}</text>']
    x = X0 + 7 * STEP
    for j, (name, value) in enumerate(tx.items()):
        o.append(f'  <text x="{x}" y="{y + 14 + j * 22}" font-family="{mono}" font-size="14" fill="{value}">Aa {name.replace("text-", "")}</text>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def outputs(data: dict) -> dict[Path, str]:
    return {
        ROOT / "palette" / "wildstyle.css": gen_css(data),
        ROOT / "palette" / "wildstyle-night-yard.gpl": gen_gpl(data, "night-yard"),
        ROOT / "palette" / "wildstyle-chrome-wall.gpl": gen_gpl(data, "chrome-wall"),
        ROOT / "docs" / "assets" / "palette-night-yard.svg": gen_svg(data, "night-yard"),
        ROOT / "docs" / "assets" / "palette-chrome-wall.svg": gen_svg(data, "chrome-wall"),
    }


def build(data: dict, check_only: bool) -> int:
    stale = 0
    for path, text in outputs(data).items():
        rel = path.relative_to(ROOT)
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == text:
            continue
        stale += 1
        if check_only:
            print(f"out of date: {rel}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(f"wrote {rel}")
    if check_only:
        print("generated files are up to date" if not stale else "run: python3 tools/palette.py build")
    return 1 if (check_only and stale) else 0


# ----------------------------------------------------------------- ports

# Names of formats, not addresses anything connects to
NAMES = ("http://www.w3.org/", "http://www.apple.com/DTDs/", "https://zed.dev/schema/", "https://opencode.ai/desktop-theme.json",
         "https://github.com/HexRelic")
INI = {".colors", ".colorscheme", ".dconf", ".desktop", ".palette", ".plymouth", ".ini"}


def problem_in(path: Path, text: str) -> str:
    """What is wrong with a file, in the formats Python can read."""
    try:
        if path.suffix == ".json":
            json.loads(text)
        elif path.suffix == ".jsonc":
            json.loads(re.sub(r"^\s*//.*$", "", text, flags=re.M))
        elif path.suffix == ".toml" and tomllib:
            tomllib.loads(text)
        elif path.suffix in (".svg", ".xml", ".tmTheme"):
            ET.fromstring(text)
        elif path.suffix in INI or path.name == "index.theme" or path.parent.name == "qtct":
            configparser.ConfigParser(interpolation=None).read_string(text)
        elif path.suffix == ".css":
            bare = re.sub(r"/\*.*?\*/|\"[^\"\n]*\"", "", text, flags=re.S)
            if bare.count("{") != bare.count("}"):
                return "braces don't match"
    except (ValueError, ET.ParseError, configparser.Error) as e:
        return str(e).splitlines()[0]
    return ""


def hexes(node) -> set[str]:
    if isinstance(node, (dict, list)):
        parts = node.values() if isinstance(node, dict) else node
        return set().union(*(hexes(v) for v in parts))
    return {node.lower()} if isinstance(node, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", node) else set()


def ports(data: dict, accept: bool) -> int:
    """Icons and pictures are drawings with colours of their own, and the
    Obsidian port has a stricter check. Everything else is compared."""
    own = {k: hexes(v) for k, v in data["schemes"].items()}
    known = json.loads(BLENDS.read_text(encoding="utf-8")) if BLENDS.exists() else {k: [] for k in own}
    found: dict[str, set[str]] = {k: set() for k in own}
    bad: list[str] = []
    folders = sorted(p for p in PORTS.iterdir() if p.is_dir())
    for d in folders:
        bad += [f"{d.name}: no {n}" for n in ("README.md", "LICENSE") if not (d / n).is_file()]
        for f in sorted(d.rglob("*")):
            rel = f.relative_to(PORTS).as_posix()
            if f.is_symlink():
                if not f.exists() or ROOT not in f.resolve().parents:
                    bad.append(f"{rel}: a link that leads nowhere, or out of the repository")
                continue
            if not f.is_file() or f.name in ("README.md", "LICENSE") or f.suffix in (".png", ".xpm"):
                continue
            try:
                text = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue  # a mouse pointer
            problem = problem_in(f, text)
            if problem:
                bad.append(f"{rel}: {problem}")
            for url in re.findall(r"(?:https?:|ftp:|wss?:)//[^\s\"'<>)]+|url\(\s*[\"']?//[^)]*", text):
                if not url.startswith(NAMES):
                    bad.append(f"{rel}: names an address: {url[:80]}")
            if f.suffix == ".svg" or d.name == "obsidian":
                continue
            flat = rel.lower().replace("_", "-")
            schemes = [k for k in own if k in flat] or list(own)
            for h in sorted({"#" + x.lower() for x in re.findall(r"#([0-9A-Fa-f]{6})(?![0-9A-Za-z])", text)}):
                if any(h in own[k] for k in schemes):
                    continue
                for k in schemes:
                    found[k].add(h)
                if not accept and not any(h in known[k] for k in schemes):
                    bad.append(f"{rel}: {h} is neither in palette.json nor in blends.json")
    if accept:
        BLENDS.write_text(json.dumps({k: sorted(v) for k, v in found.items()}, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {BLENDS.relative_to(ROOT)}: " + ", ".join(f"{len(v)} blends in {k}" for k, v in found.items()))
    for b in bad:
        print("  " + b)
    print(f"{len(folders)} ports: " + (f"{len(bad)} problems" if bad else "OK"))
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("contrast", help="contrast report, fails below the floors")
    c.add_argument("--markdown", action="store_true", help="print markdown tables")
    k = sub.add_parser("check", help="compare a port's CSS with palette.json")
    k.add_argument("css", type=Path)
    q = sub.add_parser("ports", help="check every port")
    q.add_argument("--accept", action="store_true", help="write the blended colours in use to palette/blends.json")
    b = sub.add_parser("build", help="write the generated files")
    b.add_argument("--check", action="store_true", help="only report out-of-date files")
    args = ap.parse_args()
    data = load()
    if args.cmd == "contrast":
        return contrast(data, args.markdown)
    if args.cmd == "check":
        return check(data, args.css)
    if args.cmd == "ports":
        return ports(data, args.accept)
    return build(data, args.check)


if __name__ == "__main__":
    sys.exit(main())
