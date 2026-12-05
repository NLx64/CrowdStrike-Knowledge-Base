#!/usr/bin/env python3
"""Deterministic dual-theme SVG generator for CrowdStrike-Knowledge-Base.

Follows the unified Hacktron.ai x NLx64 Architectural Drafting design system.
Zero third-party dependencies (Python stdlib only).
"""

from __future__ import annotations

from dataclasses import dataclass
from html import escape
import math
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"


@dataclass(frozen=True)
class ThemePalette:
    name: str
    bg_canvas: str
    bg_plate: str
    rule_faint: str
    rule_subtle: str
    rule_strong: str
    ink_primary: str
    ink_secondary: str
    ink_muted: str
    ink_callout: str
    line_primary: str
    line_secondary: str
    line_contour: str
    signal_vermilion: str
    signal_vermilion_soft: str
    signal_sage: str
    signal_slate: str
    hatch_light: str
    hatch_dark: str


DARK_PALETTE = ThemePalette(
    name="dark",
    bg_canvas="#151412",
    bg_plate="#191815",
    rule_faint="#23211D",
    rule_subtle="#2E2B26",
    rule_strong="#46423A",
    ink_primary="#ECE6D6",
    ink_secondary="#B8B0A0",
    ink_muted="#7A7468",
    ink_callout="#6E695E",
    line_primary="#E6DFCE",
    line_secondary="#6A655B",
    line_contour="#34312B",
    signal_vermilion="#C94A38",
    signal_vermilion_soft="#8F3528",
    signal_sage="#6A907A",
    signal_slate="#5A7EA6",
    hatch_light="#CFC8B8",
    hatch_dark="#5A7D6A",
)

LIGHT_PALETTE = ThemePalette(
    name="light",
    bg_canvas="#F4F1E8",
    bg_plate="#ECE8DC",
    rule_faint="#E3DFD3",
    rule_subtle="#D5D0C2",
    rule_strong="#B0AA9B",
    ink_primary="#1A1916",
    ink_secondary="#4A463E",
    ink_muted="#736E63",
    ink_callout="#7D786C",
    line_primary="#22201C",
    line_secondary="#7B7569",
    line_contour="#CBC5B6",
    signal_vermilion="#B8391E",
    signal_vermilion_soft="#D46A52",
    signal_sage="#34624B",
    signal_slate="#3A5F87",
    hatch_light="#B5AFA0",
    hatch_dark="#2E5B45",
)

PALETTES: tuple[ThemePalette, ThemePalette] = (DARK_PALETTE, LIGHT_PALETTE)

FONT_DISPLAY = (
    'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, '
    '"Liberation Mono", monospace'
)
FONT_MONO = (
    'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, '
    '"Liberation Mono", monospace'
)
FONT_SANS = (
    'ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", '
    "Helvetica, Arial, sans-serif"
)

EASE_OUT = "cubic-bezier(0.16, 1, 0.3, 1)"
EASE_IN_OUT = "cubic-bezier(0.45, 0, 0.55, 1)"

MOTION = {
    "reveal_duration": "0.85s",
    "trace_fast": "6.5s",
    "trace_mid": "8.0s",
    "trace_slow": "10.5s",
    "scan_duration": "9.0s",
    "orbit_duration": "22s",
    "pulse_duration": "6.5s",
}


@dataclass(frozen=True)
class NavTileSpec:
    slug: str
    label: str
    glyph: str
    accent: str
    code: str
    title: str


NAV_TILES: tuple[NavTileSpec, ...] = (
    NavTileSpec(
        slug="nav-live-session",
        label="LIVE SESSION",
        glyph="triangle",
        accent="vermilion",
        code="01",
        title="Jump to Live Session CQL cases",
    ),
    NavTileSpec(
        slug="nav-detection-rules",
        label="DETECTION RULES",
        glyph="square",
        accent="ink",
        code="02",
        title="Jump to Detection Rules categories",
    ),
    NavTileSpec(
        slug="nav-lookups-csv",
        label="LOOKUPS CSV",
        glyph="circle",
        accent="slate",
        code="03",
        title="Jump to Lookup CSV enrichment files",
    ),
    NavTileSpec(
        slug="nav-como-usar",
        label="COMO USAR",
        glyph="diamond",
        accent="sage",
        code="04",
        title="Jump to Implementation and Usage guide",
    ),
    NavTileSpec(
        slug="nav-nlx64-profile",
        label="NLX64 PROFILE",
        glyph="triangle",
        accent="vermilion",
        code="↗",
        title="Open NLx64 GitHub Profile",
    ),
    NavTileSpec(
        slug="nav-research-lab",
        label="RESEARCH LAB",
        glyph="diamond",
        accent="sage",
        code="↗",
        title="Open NLx64 Research Lab",
    ),
    NavTileSpec(
        slug="nav-cybersec-skills",
        label="CYBERSEC-SKILLS",
        glyph="square",
        accent="ink",
        code="↗",
        title="Open CyberSec-Skills repository",
    ),
    NavTileSpec(
        slug="nav-linkedin",
        label="LINKEDIN",
        glyph="circle",
        accent="slate",
        code="↗",
        title="Connect with Nathan Ferreira on LinkedIn",
    ),
)


def esc(text: str) -> str:
    return escape(text, quote=True)


def optical_text_y(center_y: float, font_size: float) -> float:
    return round(center_y + (font_size * 0.34), 2)


def resolve_accent(palette: ThemePalette, accent: str) -> str:
    if accent == "vermilion":
        return palette.signal_vermilion
    if accent == "sage":
        return palette.signal_sage
    if accent == "slate":
        return palette.signal_slate
    return palette.ink_primary


def svg_document(
    width: int,
    height: int,
    title: str,
    desc: str,
    style_css: str,
    defs_body: str,
    body: str,
    reduced_motion_rules: str = "",
) -> str:
    rm_block = ""
    if "@keyframes" in style_css.lower():
        rm_block = (
            "\n      @media (prefers-reduced-motion: reduce) {\n"
            "        * {\n"
            "          animation: none !important;\n"
            "          transition: none !important;\n"
            "        }\n"
            f"        {reduced_motion_rules}\n"
            "      }"
        )

    base_css = (
        f"      .t-sans {{ font-family: {FONT_SANS}; }}\n"
        f"      .t-display {{ font-family: {FONT_DISPLAY}; }}\n"
        f"      .t-mono {{ font-family: {FONT_MONO}; font-variant-numeric: tabular-nums; }}\n"
        f"{style_css}"
        f"{rm_block}"
    ).strip()

    defs_chunk = f"  <defs>\n{defs_body}\n  </defs>\n" if defs_body.strip() else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="{esc(title)}">\n'
        f"  <title>{esc(title)}</title>\n"
        f"  <desc>{esc(desc)}</desc>\n"
        f"  <style><![CDATA[\n{base_css}\n  ]]></style>\n"
        f"{defs_chunk}"
        f"{body}\n"
        f"</svg>\n"
    )


def plate_backdrop(width: int, height: int, palette: ThemePalette) -> str:
    return (
        f'  <rect x="0" y="0" width="{width}" height="{height}" rx="0" '
        f'fill="{palette.bg_canvas}" />\n'
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="0" '
        f'fill="none" stroke="{palette.rule_faint}" stroke-width="1" />'
    )


def registration_marks(
    width: int,
    height: int,
    palette: ThemePalette,
    inset: int = 12,
    radius: float = 2.6,
    arm: float = 5.0,
) -> str:
    points = (
        (inset, inset),
        (width - inset, inset),
        (inset, height - inset),
        (width - inset, height - inset),
    )
    marks: list[str] = []
    for cx, cy in points:
        marks.append(
            f'    <circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />'
        )
        marks.append(
            f'    <path d="M {cx - arm} {cy} L {cx + arm} {cy} '
            f'M {cx} {cy - arm} L {cx} {cy + arm}" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />'
        )
    return '  <g aria-hidden="true">\n' + "\n".join(marks) + "\n  </g>"


def glyph_triangle(cx: float, cy: float, size: float, fill: str) -> str:
    half = size / 2.0
    return (
        f'    <polygon points="{cx:.1f},{cy - half:.1f} '
        f'{cx + half:.1f},{cy + half:.1f} {cx - half:.1f},{cy + half:.1f}" '
        f'fill="{fill}" />'
    )


def glyph_square(cx: float, cy: float, size: float, fill: str) -> str:
    half = size / 2.0
    return (
        f'    <rect x="{cx - half:.1f}" y="{cy - half:.1f}" '
        f'width="{size:.1f}" height="{size:.1f}" fill="{fill}" />'
    )


def glyph_circle(cx: float, cy: float, size: float, fill: str) -> str:
    return f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size / 2.0:.1f}" fill="{fill}" />'


def glyph_diamond(cx: float, cy: float, size: float, fill: str) -> str:
    half = size / 2.0
    return (
        f'    <polygon points="{cx:.1f},{cy - half:.1f} '
        f'{cx + half:.1f},{cy:.1f} {cx:.1f},{cy + half:.1f} '
        f'{cx - half:.1f},{cy:.1f}" fill="{fill}" />'
    )


def render_glyph(kind: str, cx: float, cy: float, size: float, fill: str) -> str:
    if kind == "triangle":
        return glyph_triangle(cx, cy, size, fill)
    if kind == "square":
        return glyph_square(cx, cy, size, fill)
    if kind == "diamond":
        return glyph_diamond(cx, cy, size, fill)
    return glyph_circle(cx, cy, size, fill)


def _hex_vertices(cx: float, cy: float, radius: float) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    for k in range(6):
        rad = math.radians(k * 60.0)
        pts.append((round(cx + radius * math.cos(rad), 1), round(cy + radius * math.sin(rad), 1)))
    return pts


def _poly_str(pts: list[tuple[float, float]]) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


# ---------------------------------------------------------------------------
# 1. HERO PLATE (840 x 336)
# ---------------------------------------------------------------------------
def render_hero(palette: ThemePalette) -> str:
    w, h = 840, 336
    cx, cy = 420.0, 142.0

    defs_body = "\n".join(
        [
            '    <clipPath id="hero-draft-zone">',
            '      <rect x="28" y="44" width="784" height="192" />',
            "    </clipPath>",
            '    <pattern id="hero-hatch-sage" width="4.5" height="4.5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(45)">',
            f'      <line x1="0" y1="0" x2="0" y2="4.5" '
            f'stroke="{palette.hatch_dark}" stroke-width="0.65" opacity="0.58" />',
            "    </pattern>",
            '    <pattern id="hero-hatch-light" width="5" height="5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">',
            f'      <line x1="0" y1="0" x2="0" y2="5" '
            f'stroke="{palette.hatch_light}" stroke-width="0.55" opacity="0.28" />',
            "    </pattern>",
        ]
    )

    style_css = f"""
      @keyframes coreOrbit {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
      @keyframes packetFlow {{
        from {{ stroke-dashoffset: 100; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes lockBeamCycle {{
        0%, 10% {{ stroke-dashoffset: 100; opacity: 0.15; }}
        26%, 35% {{ stroke-dashoffset: 0; opacity: 1; }}
        66% {{ stroke-dashoffset: 0; opacity: 0.72; }}
        82%, 100% {{ stroke-dashoffset: 100; opacity: 0.15; }}
      }}
      @keyframes impactSnap {{
        0%, 24% {{ opacity: 0.18; transform: scale(0.76) rotate(0deg); }}
        27% {{ opacity: 1; transform: scale(1.22) rotate(9deg); }}
        33% {{ opacity: 0.96; transform: scale(1.12) rotate(9deg); }}
        42%, 66% {{ opacity: 0.62; transform: scale(1) rotate(0deg); }}
        80%, 100% {{ opacity: 0.18; transform: scale(0.76) rotate(0deg); }}
      }}
      @keyframes coreDatumPulse {{
        0%, 100% {{ opacity: 0.35; transform: scale(0.94); }}
        48% {{ opacity: 0.92; transform: scale(1.08); }}
      }}
      @keyframes calloutLeaderDraw {{
        from {{ stroke-dashoffset: 100; opacity: 0.1; }}
        to {{ stroke-dashoffset: 0; opacity: 1; }}
      }}
      @keyframes calloutTextIn {{
        from {{ opacity: 0; transform: translateX(-5px); }}
        to {{ opacity: 1; transform: translateX(0); }}
      }}
      @keyframes liveDotPulse {{
        0%, 100% {{ opacity: 0.42; }}
        50% {{ opacity: 1; }}
      }}
      .core-orbit {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: coreOrbit {MOTION["orbit_duration"]} linear infinite;
      }}
      .core-datum {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: coreDatumPulse {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
      .sig-fast {{
        animation: packetFlow {MOTION["trace_fast"]} linear infinite;
      }}
      .sig-mid {{
        animation: packetFlow {MOTION["trace_mid"]} linear -2.2s infinite;
      }}
      .sig-slow {{
        animation: packetFlow {MOTION["trace_slow"]} linear -3.6s infinite;
      }}
      .lock-beam {{
        stroke-dashoffset: 100;
        animation: lockBeamCycle {MOTION["scan_duration"]} {EASE_IN_OUT} infinite;
      }}
      .impact-reticle {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: impactSnap {MOTION["scan_duration"]} {EASE_OUT} infinite;
      }}
      .callout-leader {{
        stroke-dashoffset: 0;
        animation: calloutLeaderDraw 0.9s {EASE_OUT} both;
      }}
      .callout-copy {{
        transform-box: fill-box;
        transform-origin: left center;
        animation: calloutTextIn {MOTION["reveal_duration"]} {EASE_OUT} both;
      }}
      .live-dot {{
        animation: liveDotPulse {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .core-orbit,
        .core-datum,
        .impact-reticle,
        .callout-copy {
          opacity: 1 !important;
          transform: none !important;
        }
        .sig-fast,
        .sig-mid,
        .sig-slow,
        .lock-beam,
        .callout-leader {
          opacity: 0.85 !important;
          stroke-dashoffset: 0 !important;
        }
        .live-dot {
          opacity: 1 !important;
        }
    """.strip()

    # Header bar
    tag_y = 17.0
    tag_h = 20.0
    tag_cy = tag_y + tag_h / 2.0
    tag_ty = optical_text_y(tag_cy, 10.0)
    header_svg = "\n".join(
        [
            '  <g aria-label="Plate Header">',
            f'    <text x="28" y="30" class="t-mono" font-size="10" '
            f'letter-spacing="0.8" fill="{palette.ink_callout}">'
            f"FIG. 01\u00a0\u00a0·\u00a0\u00a0FALCON LOGSCALE CQL</text>",
            f'    <text x="420" y="32" text-anchor="middle" class="t-display" '
            f'font-size="15.5" font-weight="700" letter-spacing="4.6" '
            f'fill="{palette.ink_primary}">CROWDSTRIKE\u00a0KB</text>',
            f'    <rect x="670" y="{tag_y:.1f}" width="74" height="{tag_h:.1f}" rx="3" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.85" />',
            f'    <text x="707" y="{tag_ty:.1f}" text-anchor="middle" class="t-mono" '
            f'font-size="10" fill="{palette.ink_secondary}">[NG-SIEM]</text>',
            f'    <rect x="750" y="{tag_y:.1f}" width="66" height="{tag_h:.1f}" rx="3" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.85" />',
            f'    <text x="783" y="{tag_ty:.1f}" text-anchor="middle" class="t-mono" '
            f'font-size="10" fill="{palette.ink_secondary}">[ATT&amp;CK]</text>',
            "  </g>",
        ]
    )

    # Background drafting axes + concentric guides + rotating Vernier ring
    axis_ticks: list[str] = []
    for tx in range(56, 800, 48):
        axis_ticks.append(
            f'      <line x1="{tx}" y1="{cy - 2.0:.1f}" x2="{tx}" y2="{cy + 2.0:.1f}" '
            f'stroke="{palette.line_contour}" stroke-width="0.55" opacity="0.7" />'
        )
    orbit_r = 72.0
    t_in, t_out = orbit_r - 4.5, orbit_r + 4.5
    drafting_bg = "\n".join(
        [
            '  <g clip-path="url(#hero-draft-zone)" aria-hidden="true">',
            f'    <line x1="36" y1="{cy:.1f}" x2="804" y2="{cy:.1f}" '
            f'stroke="{palette.line_contour}" stroke-width="0.5" opacity="0.65" />',
            f'    <line x1="{cx:.1f}" y1="54" x2="{cx:.1f}" y2="232" '
            f'stroke="{palette.line_contour}" stroke-width="0.5" opacity="0.55" />',
            f'    <circle cx="{cx:.1f}" cy="{cy:.1f}" r="94" fill="none" '
            f'stroke="{palette.line_contour}" stroke-width="0.55" stroke-dasharray="3 5" />',
            f'    <line x1="188" y1="86" x2="600" y2="198" '
            f'stroke="{palette.line_contour}" stroke-width="0.45" stroke-dasharray="3 6" opacity="0.6" />',
            f'    <line x1="188" y1="198" x2="600" y2="86" '
            f'stroke="{palette.line_contour}" stroke-width="0.45" stroke-dasharray="3 6" opacity="0.6" />',
            *axis_ticks,
            '    <g class="core-orbit">',
            f'      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{orbit_r:.1f}" fill="none" '
            f'stroke="{palette.line_secondary}" stroke-width="0.65" '
            f'stroke-dasharray="4 6" stroke-opacity="0.75" />',
            f'      <path d="M {cx:.1f} {cy - t_out:.1f} L {cx:.1f} {cy - t_in:.1f} '
            f'M {cx:.1f} {cy + t_in:.1f} L {cx:.1f} {cy + t_out:.1f} '
            f'M {cx - t_out:.1f} {cy:.1f} L {cx - t_in:.1f} {cy:.1f} '
            f'M {cx + t_in:.1f} {cy:.1f} L {cx + t_out:.1f} {cy:.1f}" '
            f'stroke="{palette.line_secondary}" stroke-width="0.85" stroke-opacity="0.82" />',
            "    </g>",
            f'    <text x="{cx:.1f}" y="58" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.7" fill="{palette.ink_callout}">'
            f"LOGSCALE CORRELATION PIPELINE\u00a0\u00a0·\u00a0\u00a0x 0420 y 0142</text>",
            "  </g>",
        ]
    )

    # Left telemetry emitters (VPN, ENTRA ID, EDR SENSOR)
    emitters = (
        (67.0, "VPN", "SRC-01", "Checkpoint · Connectra", "triangle", palette.signal_vermilion),
        (123.0, "ENTRA ID", "SRC-02", "Sign-In · MFA · UA-CSV", "square", palette.signal_sage),
        (179.0, "EDR SENSOR", "SRC-03", "Falcon · RunMRU Reg", "circle", palette.signal_slate),
    )
    emitter_parts: list[str] = [
        '  <g aria-label="Telemetry Emitters">',
        f'    <line x1="34" y1="86" x2="34" y2="198" stroke="{palette.rule_strong}" stroke-width="0.6" />',
        f'    <path d="M 34 86 L 40 86 M 34 142 L 40 142 M 34 198 L 40 198" '
        f'stroke="{palette.rule_strong}" stroke-width="0.6" />',
    ]
    for ey, title_txt, code_txt, sub_txt, glyph_k, accent_c in emitters:
        ey_mid = ey + 19.0
        emitter_parts.extend(
            [
                f'    <rect x="42" y="{ey:.1f}" width="146" height="38" rx="0" '
                f'fill="{palette.bg_plate}" stroke="{palette.rule_strong}" stroke-width="0.95" />',
                f'    <rect x="42" y="{ey:.1f}" width="2.5" height="38" rx="0" fill="{accent_c}" />',
                render_glyph(glyph_k, 54.0, ey + 12.2, 5.5, accent_c),
                f'    <text x="63" y="{ey + 15.5:.1f}" class="t-mono" font-size="10.5" '
                f'font-weight="700" letter-spacing="0.5" fill="{palette.ink_primary}">{esc(title_txt)}</text>',
                f'    <text x="180" y="{ey + 15.2:.1f}" text-anchor="end" class="t-mono" '
                f'font-size="9.5" fill="{palette.ink_callout}">{esc(code_txt)}</text>',
                f'    <text x="51" y="{ey + 30.2:.1f}" class="t-mono" font-size="9.5" '
                f'fill="{palette.ink_muted}">{esc(sub_txt)}</text>',
                f'    <rect x="186" y="{ey_mid - 2.2:.1f}" width="4.4" height="4.4" '
                f'fill="{palette.bg_canvas}" stroke="{accent_c}" stroke-width="0.95" />',
            ]
        )
    emitter_parts.append("  </g>")
    emitters_svg = "\n".join(emitter_parts)

    # Telemetry signal buses (emitters -> CQL engine)
    in_lanes = (
        ("M 190.4 86 L 266 86 L 302 118 L 378 118", "sig-fast", palette.signal_vermilion, (266.0, 86.0)),
        ("M 190.4 142 L 364 142", "sig-mid", palette.signal_sage, (266.0, 142.0)),
        ("M 190.4 198 L 266 198 L 302 166 L 378 166", "sig-slow", palette.signal_slate, (266.0, 198.0)),
    )
    in_parts: list[str] = ['  <g aria-label="Telemetry Signal Conduits">']
    for path_d, anim_cls, sig_color, (jx, jy) in in_lanes:
        in_parts.extend(
            [
                f'    <path d="{path_d}" fill="none" stroke="{palette.line_secondary}" '
                f'stroke-width="0.85" stroke-opacity="0.72" />',
                f'    <path class="{anim_cls}" d="{path_d}" pathLength="100" fill="none" '
                f'stroke="{sig_color}" stroke-width="1.65" stroke-linecap="round" '
                f'stroke-dasharray="14 86" />',
                f'    <rect x="{jx - 2.0:.1f}" y="{jy - 2.0:.1f}" width="4.0" height="4.0" '
                f'fill="{palette.bg_canvas}" stroke="{palette.line_secondary}" stroke-width="0.8" />',
            ]
        )
    in_parts.append("  </g>")
    in_conduits_svg = "\n".join(in_parts)

    # Central Hexagonal / Isometric CQL Correlation Engine
    hex_outer_dash = _hex_vertices(cx, cy, 62.0)
    hex_main = _hex_vertices(cx, cy, 56.0)
    hex_inner = _hex_vertices(cx, cy, 34.0)
    # Isometric facet polygons (upper-left & lower-right hatched with sage)
    facet_top = f"{cx:.1f},{cy:.1f} {hex_main[4][0]},{hex_main[4][1]} {hex_main[5][0]},{hex_main[5][1]}"
    facet_bot = f"{cx:.1f},{cy:.1f} {hex_main[1][0]},{hex_main[1][1]} {hex_main[2][0]},{hex_main[2][1]}"
    facet_side = f"{cx:.1f},{cy:.1f} {hex_main[2][0]},{hex_main[2][1]} {hex_main[3][0]},{hex_main[3][1]}"

    iso_spokes: list[str] = []
    for idx, (vx, vy) in enumerate(hex_main):
        if idx in (0, 2, 4):
            iso_spokes.append(
                f'    <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{vx}" y2="{vy}" '
                f'stroke="{palette.line_secondary}" stroke-width="0.8" />'
            )
        else:
            iso_spokes.append(
                f'    <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{vx}" y2="{vy}" '
                f'stroke="{palette.line_contour}" stroke-width="0.65" stroke-dasharray="3 3" />'
            )

    manifold_pins = (
        (378.0, 118.0, palette.signal_vermilion),
        (364.0, 142.0, palette.signal_sage),
        (378.0, 166.0, palette.signal_slate),
        (462.0, 118.0, palette.signal_vermilion),
        (476.0, 142.0, palette.signal_vermilion),
        (462.0, 166.0, palette.signal_vermilion),
    )
    pin_marks = [
        f'    <rect x="{px - 2.3:.1f}" y="{py - 2.3:.1f}" width="4.6" height="4.6" '
        f'fill="{palette.bg_canvas}" stroke="{pc}" stroke-width="1.0" />'
        for px, py, pc in manifold_pins
    ]

    engine_svg = "\n".join(
        [
            '  <g aria-label="Hexagonal CQL Correlation Engine">',
            f'    <polygon points="{_poly_str(hex_outer_dash)}" fill="none" '
            f'stroke="{palette.line_contour}" stroke-width="0.65" stroke-dasharray="3 3.5" />',
            f'    <polygon points="{_poly_str(hex_main)}" fill="{palette.bg_canvas}" '
            f'fill-opacity="0.94" stroke="none" />',
            f'    <polygon points="{facet_top}" fill="url(#hero-hatch-sage)" stroke="none" />',
            f'    <polygon points="{facet_bot}" fill="url(#hero-hatch-sage)" opacity="0.72" stroke="none" />',
            f'    <polygon points="{facet_side}" fill="url(#hero-hatch-light)" stroke="none" />',
            *iso_spokes,
            f'    <polygon points="{_poly_str(hex_inner)}" fill="none" '
            f'stroke="{palette.rule_strong}" stroke-width="0.75" />',
            f'    <polygon points="{_poly_str(hex_main)}" fill="none" '
            f'stroke="{palette.line_primary}" stroke-width="1.25" stroke-linejoin="miter" />',
            '    <g class="core-datum">',
            f'      <polygon points="{_poly_str(_hex_vertices(cx, cy, 48.0))}" fill="none" '
            f'stroke="{palette.signal_sage}" stroke-width="0.75" stroke-dasharray="6 5" />',
            "    </g>",
            *pin_marks,
            # Central plaque
            f'    <rect x="372" y="124" width="96" height="36" rx="0" '
            f'fill="{palette.bg_canvas}" fill-opacity="0.96" '
            f'stroke="{palette.rule_strong}" stroke-width="0.95" />',
            f'    <path d="M 372 129 L 372 124 L 377 124 M 463 124 L 468 124 L 468 129 '
            f'M 468 155 L 468 160 L 463 160 M 377 160 L 372 160 L 372 155" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.15" />',
            f'    <circle class="live-dot" cx="381.0" cy="135.5" r="2.1" fill="{palette.signal_sage}" />',
            f'    <text x="424" y="139" text-anchor="middle" class="t-mono" font-size="10.5" '
            f'font-weight="700" letter-spacing="0.5" fill="{palette.ink_primary}">CQL ENGINE</text>',
            f'    <text x="420" y="152.5" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.6" fill="{palette.signal_sage}">CORRELATION</text>',
            # CAD width dimension ruler below engine
            f'    <line x1="364" y1="202" x2="364" y2="226" stroke="{palette.line_secondary}" stroke-width="0.55" />',
            f'    <line x1="476" y1="202" x2="476" y2="226" stroke="{palette.line_secondary}" stroke-width="0.55" />',
            f'    <line x1="364" y1="223" x2="399" y2="223" stroke="{palette.line_secondary}" stroke-width="0.6" />',
            f'    <line x1="441" y1="223" x2="476" y2="223" stroke="{palette.line_secondary}" stroke-width="0.6" />',
            f'    <circle cx="364" cy="223" r="1.3" fill="{palette.line_secondary}" />',
            f'    <circle cx="476" cy="223" r="1.3" fill="{palette.line_secondary}" />',
            f'    <text x="{cx:.1f}" y="226.2" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" fill="{palette.ink_callout}">112.0</text>',
            "  </g>",
        ]
    )

    # Right Vermilion Detection Locks -> 3 MITRE ATT&CK Targets + Progressive CAD Callouts
    targets = (
        (
            "M 462 118 L 516 118 L 548 86 L 588 86",
            600.0,
            86.0,
            "sig-fast",
            "0.0s",
            "0.15s",
            "triangle",
            palette.signal_vermilion,
            "C-01",
            "T1133",
            "VPN · IOC Correlation",
        ),
        (
            "M 476 142 L 588 142",
            600.0,
            142.0,
            "sig-mid",
            "-0.25s",
            "0.35s",
            "square",
            palette.ink_primary,
            "C-02",
            "T1078",
            "Entra ID · Risk Scoring",
        ),
        (
            "M 462 166 L 516 166 L 548 198 L 588 198",
            600.0,
            198.0,
            "sig-slow",
            "-0.5s",
            "0.55s",
            "circle",
            palette.signal_slate,
            "C-03",
            "T1547.001",
            "ClickFix · RunMRU TTP",
        ),
    )

    lock_parts: list[str] = ['  <g aria-label="MITRE ATT&amp;CK High-Fidelity Detection Locks">']
    for (
        vec_d,
        tx,
        ty,
        sig_cls,
        lock_delay,
        callout_delay,
        glyph_k,
        glyph_c,
        cid,
        mitre_id,
        sublabel,
    ) in targets:
        lock_parts.extend(
            [
                f'    <path d="{vec_d}" fill="none" stroke="{palette.signal_vermilion_soft}" '
                f'stroke-width="0.9" stroke-opacity="0.52" />',
                f'    <path class="lock-beam" d="{vec_d}" pathLength="100" fill="none" '
                f'stroke="{palette.signal_vermilion}" stroke-width="1.25" '
                f'stroke-dasharray="100" style="animation-delay: {lock_delay};" />',
                f'    <path class="{sig_cls}" d="{vec_d}" pathLength="100" fill="none" '
                f'stroke="{palette.signal_vermilion}" stroke-width="1.85" '
                f'stroke-linecap="round" stroke-dasharray="16 84" />',
                # Hitstop + impact-frame reticle lock
                f'    <g class="impact-reticle" style="animation-delay: {lock_delay};">',
                f'      <circle cx="{tx:.1f}" cy="{ty:.1f}" r="11.5" fill="none" '
                f'stroke="{palette.signal_vermilion}" stroke-width="0.95" />',
                f'      <path d="M {tx - 10:.1f} {ty - 5.5:.1f} L {tx - 10:.1f} {ty - 10:.1f} '
                f'L {tx - 5.5:.1f} {ty - 10:.1f} '
                f'M {tx + 5.5:.1f} {ty - 10:.1f} L {tx + 10:.1f} {ty - 10:.1f} L {tx + 10:.1f} {ty - 5.5:.1f} '
                f'M {tx + 10:.1f} {ty + 5.5:.1f} L {tx + 10:.1f} {ty + 10:.1f} L {tx + 5.5:.1f} {ty + 10:.1f} '
                f'M {tx - 5.5:.1f} {ty + 10:.1f} L {tx - 10:.1f} {ty + 10:.1f} L {tx - 10:.1f} {ty + 5.5:.1f}" '
                f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.15" />',
                "    </g>",
                f'    <rect x="{tx - 5.5:.1f}" y="{ty - 5.5:.1f}" width="11.0" height="11.0" '
                f'fill="{palette.bg_canvas}" stroke="{palette.signal_vermilion}" stroke-width="1.05" />',
                render_glyph(glyph_k, tx, ty, 5.2, glyph_c),
                # Progressive-disclosure CAD callout
                f'    <rect x="{tx + 13.0:.1f}" y="{ty - 2.0:.1f}" width="4.0" height="4.0" '
                f'fill="{palette.bg_canvas}" stroke="{palette.line_secondary}" stroke-width="0.8" />',
                f'    <path class="callout-leader" d="M {tx + 17.0:.1f} {ty:.1f} L 642.0 {ty:.1f}" '
                f'pathLength="100" fill="none" stroke="{palette.line_secondary}" '
                f'stroke-width="0.75" stroke-dasharray="2.5 2.5" '
                f'style="animation-delay: {callout_delay};" />',
                f'    <g class="callout-copy" style="animation-delay: {callout_delay};">',
                f'      <text x="648" y="{ty - 1.5:.1f}" class="t-mono" font-size="10.5" '
                f'font-weight="700" fill="{palette.ink_primary}">'
                f'<tspan fill="{palette.signal_vermilion}">{esc(cid)}</tspan>'
                f"\u00a0\u00a0{esc(mitre_id)}</text>",
                f'      <text x="648" y="{ty + 11.5:.1f}" class="t-mono" font-size="9.5" '
                f'fill="{palette.ink_callout}">{esc(sublabel)}</text>',
                "    </g>",
            ]
        )
    lock_parts.append("  </g>")
    locks_svg = "\n".join(lock_parts)

    # Bottom Editorial Manifesto
    legend_y = 314.0
    glyph_cy = legend_y - 3.6
    editorial_svg = "\n".join(
        [
            f'  <line x1="28" y1="242" x2="812" y2="242" '
            f'stroke="{palette.rule_faint}" stroke-width="0.6" />',
            '  <g aria-label="Editorial Manifesto">',
            f'    <text x="28" y="268" class="t-mono" font-size="14.5" '
            f'fill="{palette.ink_primary}">Production Falcon NG-SIEM detections &amp; lookups.</text>',
            f'    <text x="28" y="289" class="t-mono" font-size="14.5" '
            f'fill="{palette.ink_primary}">High-fidelity CQL rules for threat hunting and SOC engineering.</text>',
            f'    <text x="28" y="{legend_y:.1f}" class="t-mono" font-size="10.5" '
            f'fill="{palette.ink_muted}">NLx64 Research Lab · CrowdStrike LATAM Invited Session (Aug 2025)</text>',
            "  </g>",
            '  <g aria-label="ATT&amp;CK Technique Legend">',
            glyph_triangle(582.0, glyph_cy, 6.5, palette.signal_vermilion),
            f'    <text x="590" y="{legend_y:.1f}" class="t-mono" font-size="10.5" '
            f'fill="{palette.ink_secondary}">T1133</text>',
            glyph_square(646.0, glyph_cy, 6.2, palette.ink_primary),
            f'    <text x="654" y="{legend_y:.1f}" class="t-mono" font-size="10.5" '
            f'fill="{palette.ink_secondary}">T1078</text>',
            glyph_circle(710.0, glyph_cy, 6.5, palette.signal_slate),
            f'    <text x="718" y="{legend_y:.1f}" class="t-mono" font-size="10.5" '
            f'fill="{palette.ink_secondary}">T1547.001</text>',
            "  </g>",
        ]
    )

    body = "\n".join(
        [
            plate_backdrop(w, h, palette),
            registration_marks(w, h, palette, inset=12),
            header_svg,
            drafting_bg,
            in_conduits_svg,
            emitters_svg,
            engine_svg,
            locks_svg,
            editorial_svg,
        ]
    )

    return svg_document(
        width=w,
        height=h,
        title="CrowdStrike NG-SIEM Knowledge Base — Falcon LogScale CQL Detection Pipeline",
        desc=(
            "Architectural CAD schematic of the CrowdStrike Falcon NG-SIEM CQL correlation "
            "pipeline mapping VPN, Entra ID, and Falcon EDR telemetry to MITRE ATT&CK "
            "techniques T1133, T1078, and T1547.001."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body=body,
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# 2. CASES TRIPTYCH PLATE (840 x 278)
# ---------------------------------------------------------------------------
def _render_case01_plate(palette: ThemePalette) -> str:
    contours = (
        "M -8 12 L 42 58 L 22 100 L 58 144 L 38 176",
        "M 6 -6 L 58 50 L 38 94 L 74 138 L 58 176",
        "M 24 -8 L 78 44 L 56 90 L 94 134 L 82 176",
        "M 46 -8 L 100 38 L 76 86 L 114 130 L 110 176",
        "M 70 -8 L 122 34 L 98 84 L 136 126 L 142 176",
        "M 96 -8 L 148 30 L 122 80 L 160 122 L 178 174",
        "M 126 -6 L 178 26 L 152 76 L 188 118 L 222 168",
        "M 158 -6 L 210 22 L 184 72 L 218 112 L 258 152",
        "M 114 12 C 136 4 166 10 172 26 C 178 40 160 52 138 50 C 118 48 104 24 114 12 Z",
    )
    bastions = (
        "M 254 14 L 224 32 L 212 70 L 186 92 L 210 124 L 254 140",
        "M 254 22 L 230 38 L 218 74 L 194 92 L 216 120 L 254 132",
        "M 8 164 L 44 124 L 26 84 L 58 50 L 16 12",
    )
    vectors = (
        ("M 8 24 L 38 42 L 92 74 L 148 92 L 218 62", "cs-trace-fast", "0s"),
        ("M 14 148 L 62 116 L 92 74 L 148 92 L 198 134", "cs-trace-mid", "-2.8s"),
        ("M 246 106 L 196 92 L 148 92 L 124 44 L 168 20", "cs-trace-slow", "-5.1s"),
    )
    nodes = ((38.0, 42.0), (92.0, 74.0), (196.0, 92.0), (124.0, 44.0), (62.0, 116.0))

    parts: list[str] = []
    for idx, d in enumerate(contours):
        stroke = palette.line_secondary if idx in (3, 4, 8) else palette.line_contour
        op = "0.74" if idx in (3, 4, 8) else "0.9"
        parts.append(
            f'      <path d="{d}" fill="none" stroke="{stroke}" '
            f'stroke-width="0.75" stroke-opacity="{op}" />'
        )
    for d in bastions:
        parts.append(
            f'      <path d="{d}" fill="none" stroke="{palette.line_secondary}" '
            f'stroke-width="0.75" stroke-opacity="0.72" />'
        )

    sweep_id = f"cs-sweep-{palette.name}"
    parts.extend(
        [
            '      <g class="cs-radar-sweep">',
            f'        <rect x="-32" y="0" width="32" height="168" fill="url(#{sweep_id})" />',
            f'        <line x1="0" y1="0" x2="0" y2="168" '
            f'stroke="{palette.signal_vermilion}" stroke-width="1.15" stroke-opacity="0.82" />',
            f'        <line x1="0" y1="0" x2="0" y2="10" stroke="{palette.signal_sage}" stroke-width="1.6" />',
            f'        <line x1="0" y1="158" x2="0" y2="168" stroke="{palette.signal_sage}" stroke-width="1.6" />',
            "      </g>",
        ]
    )

    for d, anim_cls, delay in vectors:
        parts.append(
            f'      <path d="{d}" fill="none" stroke="{palette.signal_vermilion_soft}" '
            f'stroke-width="1.0" stroke-opacity="0.6" />'
        )
        parts.append(
            f'      <path class="cs-trace {anim_cls}" d="{d}" pathLength="100" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.8" '
            f'stroke-dasharray="16 84" style="animation-delay: {delay};" />'
        )

    for nx, ny in nodes:
        parts.append(
            f'      <rect x="{nx - 2.0:.1f}" y="{ny - 2.0:.1f}" width="4.0" height="4.0" '
            f'fill="{palette.bg_plate}" stroke="{palette.signal_vermilion}" stroke-width="1.0" />'
        )

    lx, ly = 148.0, 92.0
    parts.extend(
        [
            f'      <circle cx="{lx:.1f}" cy="{ly:.1f}" r="19.0" fill="none" '
            f'stroke="{palette.signal_vermilion_soft}" stroke-width="0.8" '
            f'stroke-dasharray="3 4" stroke-opacity="0.72" />',
            f'      <circle class="cs-lock-ring" cx="{lx:.1f}" cy="{ly:.1f}" r="12.5" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.25" />',
            '      <g class="cs-lock-brackets">',
            f'        <path d="M {lx - 10:.1f} {ly - 5.5:.1f} L {lx - 10:.1f} {ly - 10:.1f} '
            f'L {lx - 5.5:.1f} {ly - 10:.1f} '
            f'M {lx + 5.5:.1f} {ly - 10:.1f} L {lx + 10:.1f} {ly - 10:.1f} L {lx + 10:.1f} {ly - 5.5:.1f} '
            f'M {lx + 10:.1f} {ly + 5.5:.1f} L {lx + 10:.1f} {ly + 10:.1f} L {lx + 5.5:.1f} {ly + 10:.1f} '
            f'M {lx - 5.5:.1f} {ly + 10:.1f} L {lx - 10:.1f} {ly + 10:.1f} L {lx - 10:.1f} {ly + 5.5:.1f}" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.2" />',
            "      </g>",
            f'      <rect x="{lx - 2.5:.1f}" y="{ly - 2.5:.1f}" width="5.0" height="5.0" '
            f'fill="{palette.bg_plate}" stroke="{palette.signal_vermilion}" stroke-width="1.25" />',
            f'      <circle cx="{lx:.1f}" cy="{ly:.1f}" r="1.35" fill="{palette.signal_vermilion}" />',
        ]
    )

    annotations = (
        (36.0, 18.0, 58.0, 14.0, 40.0, 28.5, "start", "VPN · NGW", palette.ink_secondary),
        (67.0, 48.0, 68.0, 14.0, 71.0, 58.5, "start", "IOC:LOOKUP", palette.ink_secondary),
        (106.0, 126.0, 84.0, 15.0, 148.0, 137.0, "middle", "T1133 · LOCK", palette.signal_vermilion),
    )
    for rx, ry, rw, rh, tx, ty, anchor, txt, col in annotations:
        parts.append(
            f'      <rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" '
            f'fill="{palette.bg_plate}" fill-opacity="0.88" />'
        )
        parts.append(
            f'      <text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" '
            f'class="t-mono" font-size="9.5" font-weight="600" fill="{col}">{esc(txt)}</text>'
        )

    return "\n".join(parts)


def _render_case02_plate(palette: ThemePalette) -> str:
    blocks = (
        (6, 6, 16, 11, False),
        (26, 6, 22, 11, False),
        (52, 6, 18, 11, True),
        (74, 6, 14, 16, False),
        (102, 6, 20, 16, False),
        (126, 6, 22, 12, True),
        (152, 6, 18, 18, False),
        (174, 6, 22, 15, True),
        (200, 6, 20, 12, False),
        (224, 6, 20, 18, False),
        (6, 22, 8, 22, False),
        (74, 26, 12, 20, False),
        (102, 26, 24, 15, True),
        (130, 22, 18, 19, False),
        (152, 28, 18, 16, False),
        (174, 24, 22, 20, False),
        (200, 22, 20, 22, True),
        (224, 28, 20, 16, False),
        (6, 52, 20, 18, True),
        (30, 52, 22, 18, False),
        (56, 52, 24, 18, True),
        (102, 44, 46, 12, False),
        (174, 48, 20, 18, True),
        (198, 48, 22, 18, False),
        (224, 48, 20, 18, False),
        (6, 76, 20, 22, False),
        (30, 76, 22, 22, True),
        (56, 76, 24, 22, False),
        (174, 70, 24, 20, False),
        (202, 70, 20, 20, True),
        (226, 70, 18, 20, False),
        (6, 104, 22, 20, False),
        (32, 104, 24, 20, False),
        (60, 104, 24, 20, True),
        (98, 96, 24, 22, False),
        (126, 96, 28, 22, True),
        (236, 98, 10, 24, False),
    )
    canals = (
        "M -6 136 C 36 131 70 143 110 136 C 150 129 192 141 258 134",
        "M -6 146 C 38 141 72 153 114 146 C 154 139 196 151 258 144",
    )

    parts: list[str] = []
    for bx, by, bw, bh, emph in blocks:
        stroke = palette.line_secondary if emph else palette.line_contour
        op = "0.75" if emph else "0.92"
        parts.append(
            f'      <rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" '
            f'fill="none" stroke="{stroke}" stroke-width="0.75" stroke-opacity="{op}" />'
        )
    for d in canals:
        parts.append(
            f'      <path d="{d}" fill="none" stroke="{palette.line_contour}" '
            f'stroke-width="0.75" stroke-opacity="0.88" />'
        )

    spine = "M 4 32 L 88 32 L 88 74 L 166 74 L 166 112 L 248 112"
    feedback = "M 44 45 L 44 112 L 166 112 L 166 128 L 248 128"
    bus = "M 88 4 L 88 32 L 126 32 L 126 60"

    for d, col, op in (
        (spine, palette.signal_vermilion_soft, "0.68"),
        (feedback, palette.signal_sage, "0.48"),
        (bus, palette.line_secondary, "0.52"),
    ):
        parts.append(
            f'      <path d="{d}" fill="none" stroke="{col}" '
            f'stroke-width="1.2" stroke-opacity="{op}" />'
        )

    for d, anim_cls, col, dash, delay in (
        (spine, "cs-trace-fast", palette.signal_vermilion, "16 84", "0s"),
        (spine, "cs-trace-mid", palette.signal_sage, "12 88", "-3.4s"),
        (feedback, "cs-trace-slow", palette.signal_vermilion, "14 86", "-5.8s"),
    ):
        parts.append(
            f'      <path class="cs-trace {anim_cls}" d="{d}" pathLength="100" '
            f'fill="none" stroke="{col}" stroke-width="1.85" '
            f'stroke-dasharray="{dash}" style="animation-delay: {delay};" />'
        )

    stages = (
        (16.0, 19.0, 56.0, 26.0, palette.signal_sage, "0.18", "1.35", "ENTRA", palette.signal_sage),
        (98.0, 60.0, 58.0, 28.0, palette.signal_vermilion, "0.20", "1.45", "UA-CSV", palette.signal_vermilion),
        (178.0, 98.0, 58.0, 28.0, palette.signal_vermilion, "0.15", "1.3", "SCORE", palette.ink_primary),
    )
    for sx, sy, sw, sh, stroke, fill_op, sw_px, lbl, tcol in stages:
        parts.append(
            f'      <rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" '
            f'fill="{palette.bg_plate}" />'
        )
        parts.append(
            f'      <rect x="{sx:.1f}" y="{sy:.1f}" width="{sw:.1f}" height="{sh:.1f}" '
            f'fill="{stroke}" fill-opacity="{fill_op}" stroke="{stroke}" stroke-width="{sw_px}" />'
        )
        if lbl == "SCORE":
            parts.append(
                f'      <rect x="{sx + 3.5:.1f}" y="{sy + 3.5:.1f}" '
                f'width="{sw - 7.0:.1f}" height="{sh - 7.0:.1f}" '
                f'fill="none" stroke="{palette.signal_sage}" stroke-width="0.85" />'
            )
        parts.append(
            f'      <text x="{sx + sw / 2.0:.1f}" y="{sy + sh / 2.0 + 3.4:.1f}" '
            f'text-anchor="middle" class="t-mono" font-size="9.5" font-weight="700" '
            f'fill="{tcol}">{esc(lbl)}</text>'
        )

    gates = (
        (88.0, 32.0, palette.signal_sage, "0s"),
        (88.0, 74.0, palette.signal_vermilion, "-2.1s"),
        (166.0, 74.0, palette.signal_vermilion, "-4.2s"),
        (166.0, 112.0, palette.signal_sage, "-1.3s"),
    )
    for gx, gy, col, delay in gates:
        parts.append(
            f'      <circle class="cs-gate-pulse" cx="{gx:.1f}" cy="{gy:.1f}" r="5.8" '
            f'fill="none" stroke="{col}" stroke-width="0.95" style="animation-delay: {delay};" />'
        )
        parts.append(
            f'      <rect x="{gx - 2.2:.1f}" y="{gy - 2.2:.1f}" width="4.4" height="4.4" '
            f'fill="{palette.bg_plate}" stroke="{col}" stroke-width="1.15" />'
        )

    # Bottom contextual risk strip inside Panel 2
    parts.extend(
        [
            f'      <rect x="10" y="144" width="232" height="17" fill="{palette.bg_plate}" '
            f'fill-opacity="0.92" stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'      <text x="16" y="155.8" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_callout}">MFA · GEO · CA · 25 UA</text>',
            f'      <text x="236" y="155.8" text-anchor="end" class="t-mono" '
            f'font-size="9.5" font-weight="700" fill="{palette.signal_vermilion}">CRIT</text>',
        ]
    )

    return "\n".join(parts)


def _render_case03_plate(palette: ThemePalette) -> str:
    parts: list[str] = []

    # Subtle architectural drafting grid background
    grid_segs: list[str] = []
    for gx in range(18, 240, 22):
        grid_segs.append(f"M {gx} 10 L {gx} 118")
    for gy in range(18, 120, 22):
        grid_segs.append(f"M 10 {gy} L 242 {gy}")
    parts.append(
        f'      <path d="{" ".join(grid_segs)}" fill="none" '
        f'stroke="{palette.line_contour}" stroke-width="0.55" stroke-opacity="0.7" />'
    )

    # Process-tree orthogonal surgical conduits
    path_main = "M 48 44 L 48 76 L 60 76"
    path_benign = "M 134 68 L 146 68 L 146 31 L 158 31"
    path_kill = "M 134 79 L 154 79"
    path_chain = "M 48 44 L 48 76 L 60 76 M 134 79 L 154 79"

    parts.extend(
        [
            f'      <path d="{path_benign}" fill="none" stroke="{palette.line_secondary}" '
            f'stroke-width="0.85" stroke-dasharray="3 3" stroke-opacity="0.65" />',
            f'      <path d="{path_main}" fill="none" stroke="{palette.signal_sage}" '
            f'stroke-width="1.15" stroke-opacity="0.72" />',
            f'      <path d="{path_kill}" fill="none" stroke="{palette.signal_vermilion_soft}" '
            f'stroke-width="1.2" stroke-opacity="0.72" />',
            f'      <path class="cs-trace cs-trace-fast" d="M 48 44 L 48 76 L 60 76" '
            f'pathLength="100" fill="none" stroke="{palette.signal_sage}" '
            f'stroke-width="1.8" stroke-dasharray="22 78" />',
            f'      <path class="cs-trace cs-trace-mid" d="{path_kill}" '
            f'pathLength="100" fill="none" stroke="{palette.signal_vermilion}" '
            f'stroke-width="2.0" stroke-dasharray="34 66" style="animation-delay: -1.8s;" />',
        ]
    )

    # Node 1: explorer.exe (Win+R Run dialog parent)
    parts.extend(
        [
            f'      <rect x="12" y="18" width="84" height="26" fill="{palette.bg_plate}" '
            f'stroke="{palette.line_primary}" stroke-width="1.0" />',
            f'      <rect x="12" y="18" width="2.5" height="26" fill="{palette.signal_slate}" />',
            f'      <text x="55" y="34.4" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" font-weight="600" fill="{palette.ink_primary}">explorer.exe</text>',
        ]
    )

    # Node 2: RunMRU Registry key
    parts.extend(
        [
            f'      <rect x="60" y="62" width="74" height="28" fill="{palette.bg_plate}" />',
            f'      <rect x="60" y="62" width="74" height="28" fill="{palette.signal_sage}" '
            f'fill-opacity="0.16" stroke="{palette.signal_sage}" stroke-width="1.25" />',
            f'      <text x="97" y="79.4" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" font-weight="700" fill="{palette.signal_sage}">RunMRU</text>',
            f'      <rect x="45.8" y="73.8" width="4.4" height="4.4" '
            f'fill="{palette.bg_plate}" stroke="{palette.signal_sage}" stroke-width="1.0" />',
        ]
    )

    # Benign ignored branch: MRUList
    parts.extend(
        [
            f'      <rect x="158" y="20" width="80" height="22" fill="{palette.bg_plate}" '
            f'stroke="{palette.line_secondary}" stroke-width="0.8" stroke-dasharray="3 2.5" />',
            f'      <text x="198" y="34.2" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" fill="{palette.ink_callout}">MRUList · OK</text>',
        ]
    )

    # Surgical kill-chain target: mshta / pwsh + pulsing vermilion lock
    kx, ky, kw, kh = 154.0, 62.0, 86.0, 32.0
    kcx, kcy = kx + kw / 2.0, ky + kh / 2.0
    parts.extend(
        [
            f'      <circle class="cs-beacon" cx="{kcx:.1f}" cy="{kcy:.1f}" r="22.0" fill="none" '
            f'stroke="{palette.signal_vermilion}" stroke-width="0.9" stroke-dasharray="3 4" />',
            f'      <rect x="{kx:.1f}" y="{ky:.1f}" width="{kw:.1f}" height="{kh:.1f}" '
            f'fill="{palette.bg_plate}" />',
            f'      <rect x="{kx:.1f}" y="{ky:.1f}" width="{kw:.1f}" height="{kh:.1f}" '
            f'fill="{palette.signal_vermilion}" fill-opacity="0.20" '
            f'stroke="{palette.signal_vermilion}" stroke-width="1.45" />',
            '      <g class="cs-lock-brackets">',
            f'        <path d="M {kx - 3.5:.1f} {ky + 5:.1f} L {kx - 3.5:.1f} {ky - 3.5:.1f} L {kx + 5:.1f} {ky - 3.5:.1f} '
            f'M {kx + kw - 5:.1f} {ky - 3.5:.1f} L {kx + kw + 3.5:.1f} {ky - 3.5:.1f} L {kx + kw + 3.5:.1f} {ky + 5:.1f} '
            f'M {kx + kw + 3.5:.1f} {ky + kh - 5:.1f} L {kx + kw + 3.5:.1f} {ky + kh + 3.5:.1f} L {kx + kw - 5:.1f} {ky + kh + 3.5:.1f} '
            f'M {kx + 5:.1f} {ky + kh + 3.5:.1f} L {kx - 3.5:.1f} {ky + kh + 3.5:.1f} L {kx - 3.5:.1f} {ky + kh - 5:.1f}" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.15" />',
            "      </g>",
            f'      <text x="{kcx:.1f}" y="{ky + 14.5:.1f}" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" font-weight="700" fill="{palette.signal_vermilion}">mshta / pwsh</text>',
            f'      <text x="{kcx:.1f}" y="{ky + 26.2:.1f}" text-anchor="middle" class="t-mono" '
            f'font-size="9.5" fill="{palette.ink_primary}">KILL-CHAIN</text>',
        ]
    )

    # Bottom architectural stage ruler inside Panel 3 (matching telemetry Panel 3 aesthetic)
    tick_segs = " ".join(
        f"M {tx:.1f} 118.5 L {tx:.1f} 123.5" for tx in (12.0, 92.0, 160.0, 240.0)
    )
    parts.extend(
        [
            f'      <line x1="12" y1="121" x2="240" y2="121" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.65" />',
            f'      <path d="{tick_segs}" fill="none" stroke="{palette.rule_strong}" stroke-width="0.7" />',
            f'      <text x="52" y="138" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="600" fill="{palette.ink_secondary}">REG EVENT</text>',
            f'      <text x="126" y="138" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="600" fill="{palette.ink_secondary}">5 BRANCH</text>',
            f'      <text x="200" y="138" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="700" fill="{palette.signal_vermilion}">LOCKED</text>',
            f'      <text x="52" y="156" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_callout}">Falcon EDR</text>',
            f'      <text x="126" y="156" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'fill="{palette.ink_callout}">ClickFix</text>',
            f'      <text x="200" y="156" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="600" fill="{palette.signal_vermilion}">LUMMA</text>',
        ]
    )
    _ = path_chain
    return "\n".join(parts)


def render_cases(palette: ThemePalette) -> str:
    w, h = 840, 278
    cols = ((24.0, 252.0), (294.0, 252.0), (564.0, 252.0))

    defs_parts: list[str] = [
        f'    <linearGradient id="cs-sweep-{palette.name}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
        f'      <stop offset="0%" stop-color="{palette.signal_vermilion}" stop-opacity="0" />\n'
        f'      <stop offset="100%" stop-color="{palette.signal_vermilion}" stop-opacity="0.22" />\n'
        f"    </linearGradient>"
    ]
    for idx in range(3):
        defs_parts.append(
            f'    <clipPath id="cs-clip-{idx}-{palette.name}">\n'
            f'      <rect x="0" y="0" width="252" height="168" />\n'
            f"    </clipPath>"
        )
    defs_body = "\n".join(defs_parts)

    style_css = f"""
      @keyframes csDashFlow {{
        from {{ stroke-dashoffset: 100; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes csRadarSweep {{
        0% {{ transform: translateX(-8px); opacity: 0; }}
        8% {{ opacity: 0.92; }}
        88% {{ opacity: 0.92; }}
        100% {{ transform: translateX(284px); opacity: 0; }}
      }}
      @keyframes csLockRing {{
        0% {{ opacity: 0.85; transform: scale(0.76); }}
        65% {{ opacity: 0.14; transform: scale(1.42); }}
        100% {{ opacity: 0.85; transform: scale(0.76); }}
      }}
      @keyframes csLockBrackets {{
        0%, 100% {{ opacity: 0.65; transform: scale(1.08); }}
        50% {{ opacity: 1; transform: scale(0.96); }}
      }}
      @keyframes csGateRing {{
        0%, 100% {{ opacity: 0.25; transform: scale(0.84); }}
        50% {{ opacity: 0.88; transform: scale(1.24); }}
      }}
      @keyframes csBeaconRing {{
        0%, 100% {{ opacity: 0.22; transform: scale(0.88); }}
        50% {{ opacity: 0.84; transform: scale(1.16); }}
      }}
      @keyframes csScanGlide {{
        from {{ stroke-dashoffset: 792; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes csLivePulse {{
        0%, 100% {{ opacity: 0.42; }}
        50% {{ opacity: 1; }}
      }}
      .cs-trace-fast {{
        animation: csDashFlow {MOTION["trace_fast"]} linear infinite;
      }}
      .cs-trace-mid {{
        animation: csDashFlow {MOTION["trace_mid"]} linear infinite;
      }}
      .cs-trace-slow {{
        animation: csDashFlow {MOTION["trace_slow"]} linear infinite;
      }}
      .cs-radar-sweep {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: csRadarSweep {MOTION["scan_duration"]} {EASE_IN_OUT} -3.2s infinite;
      }}
      .cs-lock-ring {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: csLockRing {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
      .cs-lock-brackets {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: csLockBrackets {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
      .cs-gate-pulse {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: csGateRing {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
      .cs-beacon {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: csBeaconRing {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
      .cs-scan-line {{
        animation: csScanGlide {MOTION["scan_duration"]} linear infinite;
      }}
      .cs-live-dot {{
        animation: csLivePulse {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .cs-trace {
          stroke-dasharray: none !important;
          stroke-dashoffset: 0 !important;
          opacity: 0.82 !important;
        }
        .cs-radar-sweep {
          transform: translateX(148px) !important;
          opacity: 0.42 !important;
        }
        .cs-lock-ring,
        .cs-lock-brackets,
        .cs-gate-pulse,
        .cs-beacon {
          opacity: 0.68 !important;
          transform: none !important;
        }
        .cs-scan-line {
          stroke-dashoffset: 380 !important;
          opacity: 0.35 !important;
        }
        .cs-live-dot {
          opacity: 1 !important;
        }
    """.strip()

    panels = (
        (
            "CASE 01 · T1133",
            "IOC",
            palette.signal_vermilion,
            "VPN Malicious IP · Threat Intel Enrichment",
            _render_case01_plate(palette),
            "triangle",
            palette.signal_vermilion,
        ),
        (
            "CASE 02 · T1078",
            "RISK",
            palette.signal_sage,
            "Entra ID Suspicious · Behavioral Scoring",
            _render_case02_plate(palette),
            "square",
            palette.ink_primary,
        ),
        (
            "CASE 03 · T1547.001",
            "TTP",
            palette.signal_vermilion,
            "ClickFix / LummaStealer · Surgical TTP",
            _render_case03_plate(palette),
            "circle",
            palette.signal_slate,
        ),
    )

    body_parts: list[str] = [
        plate_backdrop(w, h, palette),
        registration_marks(w, h, palette, inset=12),
    ]

    for idx, ((col_x, col_w), (title, tag, tag_color, subcaption, artwork, glyph_k, glyph_c)) in enumerate(
        zip(cols, panels)
    ):
        clip_id = f"cs-clip-{idx}-{palette.name}"
        body_parts.extend(
            [
                f'  <g aria-label="{esc(title)} detection panel">',
                f'    <rect x="{col_x:.1f}" y="22" width="{col_w:.1f}" height="168" rx="0" '
                f'fill="{palette.bg_plate}" stroke="{palette.rule_subtle}" stroke-width="0.85" />',
                f'    <g transform="translate({col_x:.1f}, 22)" clip-path="url(#{clip_id})">\n'
                f"{artwork}\n"
                f"    </g>",
                f'    <rect x="{col_x:.1f}" y="22" width="{col_w:.1f}" height="168" rx="0" '
                f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.85" />',
                render_glyph(glyph_k, col_x + 4.8, 206.4, 6.5, glyph_c),
                f'    <text x="{col_x + 14.0:.1f}" y="210" class="t-mono" font-size="12" '
                f'font-weight="700" fill="{palette.ink_primary}">{esc(title)}</text>',
                f'    <text x="{col_x + col_w:.1f}" y="210" text-anchor="end" class="t-mono" '
                f'font-size="10" font-weight="700" letter-spacing="0.6" '
                f'fill="{tag_color}">{esc(tag)}</text>',
                f'    <text x="{col_x:.1f}" y="227" class="t-mono" font-size="9.5" '
                f'letter-spacing="-0.15" fill="{palette.ink_muted}">{esc(subcaption)}</text>',
                "  </g>",
            ]
        )

    # Bottom architectural status ruler
    body_parts.extend(
        [
            '  <g aria-label="Detection Suite Status Ruler">',
            f'    <line x1="24" y1="242" x2="816" y2="242" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.8" />',
            f'    <line class="cs-scan-line" x1="24" y1="242" x2="816" y2="242" '
            f'pathLength="792" stroke="{palette.signal_vermilion}" stroke-width="1.2" '
            f'stroke-opacity="0.72" stroke-dasharray="48 744" />',
            f'    <circle class="cs-live-dot" cx="27.5" cy="257.6" r="2.2" '
            f'fill="{palette.signal_sage}" />',
            f'    <text x="36" y="261" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.65" fill="{palette.ink_secondary}">'
            f"3 PRODUCTION CQL CASES\u00a0\u00a0·\u00a0\u00a01 LOOKUP CSV</text>",
            f'    <text x="816" y="261" text-anchor="end" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.65" fill="{palette.ink_muted}">'
            f"ENDPOINT / IDENTITY / NETWORK\u00a0\u00a0·\u00a0\u00a0MIT LICENSE</text>",
            "  </g>",
        ]
    )

    return svg_document(
        width=w,
        height=h,
        title="CrowdStrike NG-SIEM Detection Cases Triptych — T1133, T1078, T1547.001",
        desc=(
            "Three-panel architectural drafting triptych illustrating Case 01 VPN Malicious IP "
            "(T1133), Case 02 Entra ID Suspicious Behavior (T1078), and Case 03 ClickFix / "
            "LummaStealer RunMRU detection (T1547.001)."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body="\n".join(body_parts),
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# 3. CLICKABLE ARCHITECTURAL NAV TILES (174 x 30, rx="0")
# ---------------------------------------------------------------------------
def render_nav_tile(tile: NavTileSpec, palette: ThemePalette) -> str:
    w, h = 174, 30
    accent_c = resolve_accent(palette, tile.accent)
    is_external = tile.code == "↗"
    code_color = palette.signal_vermilion if is_external else palette.ink_callout

    body = "\n".join(
        [
            f'  <rect x="0" y="0" width="{w}" height="{h}" rx="0" fill="{palette.bg_plate}" />',
            f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="0" '
            f'fill="none" stroke="{palette.rule_strong}" stroke-width="1" />',
            f'  <line x1="1" y1="1.5" x2="{w - 1}" y2="1.5" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.6" />',
            f'  <rect x="1" y="1" width="2.5" height="{h - 2}" rx="0" fill="{accent_c}" />',
            # Precision micro corner ticks on right edge
            f'  <path d="M {w - 5} 1.5 L {w - 1.5} 1.5 L {w - 1.5} 5 '
            f'M {w - 5} {h - 1.5} L {w - 1.5} {h - 1.5} L {w - 1.5} {h - 5}" '
            f'fill="none" stroke="{palette.line_secondary}" stroke-width="0.7" />',
            '  <g aria-hidden="true">',
            render_glyph(tile.glyph, 13.5, 15.0, 5.4, accent_c),
            f'    <line x1="146" y1="7" x2="146" y2="23" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            "  </g>",
            f'  <text x="23" y="18.4" class="t-mono" font-size="10" font-weight="700" '
            f'letter-spacing="0.55" fill="{palette.ink_primary}">{esc(tile.label)}</text>',
            f'  <text x="160" y="18.4" text-anchor="middle" class="t-mono" font-size="9.5" '
            f'font-weight="600" fill="{code_color}">{esc(tile.code)}</text>',
        ]
    )

    return svg_document(
        width=w,
        height=h,
        title=f"{tile.label} — {tile.title}",
        desc=f"Architectural hardware-key navigation tile for {tile.label}.",
        style_css="",
        defs_body="",
        body=body,
    )


# ---------------------------------------------------------------------------
# 4. FOOTER PLATE (840 x 56)
# ---------------------------------------------------------------------------
def render_footer(palette: ThemePalette) -> str:
    w, h = 840, 56
    style_css = f"""
      @keyframes benihimeMonogramPulse {{
        0%, 100% {{ opacity: 0.72; }}
        50% {{ opacity: 1; }}
      }}
      .benihime-monogram {{
        animation: benihimeMonogramPulse {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .benihime-monogram {
          opacity: 1 !important;
        }
    """.strip()

    colophon = (
        "NLX64 RESEARCH LAB\u00a0\u00a0·\u00a0\u00a0"
        "CROWDSTRIKE NG-SIEM KNOWLEDGE BASE\u00a0\u00a0·\u00a0\u00a0"
        "MIT"
    )
    diamond_points = "406.5,13.2 410.3,17.0 406.5,20.8 402.7,17.0"

    body = "\n".join(
        [
            plate_backdrop(w, h, palette),
            registration_marks(w, h, palette, inset=10, radius=2.0, arm=4.0),
            '  <g aria-hidden="true">',
            f'    <line x1="48" y1="17" x2="390" y2="17" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'    <line x1="450" y1="17" x2="792" y2="17" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'    <line x1="48" y1="14.5" x2="48" y2="19.5" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />',
            f'    <line x1="792" y1="14.5" x2="792" y2="19.5" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />',
            "  </g>",
            '  <g class="benihime-monogram" aria-label="Benihime Monogram">',
            f'    <polygon points="{diamond_points}" fill="none" '
            f'stroke="{palette.signal_vermilion}" stroke-width="0.95" />',
            f'    <circle cx="406.5" cy="17.0" r="1.2" fill="{palette.signal_vermilion}" />',
            f'    <text x="415.5" y="20.4" class="t-mono" font-size="10" '
            f'letter-spacing="1.0" fill="{palette.signal_vermilion}">紅姫</text>',
            "  </g>",
            f'  <text x="420" y="40" text-anchor="middle" class="t-mono" '
            f'font-size="10" letter-spacing="1.2" '
            f'fill="{palette.ink_muted}">{esc(colophon)}</text>',
        ]
    )

    return svg_document(
        width=w,
        height=h,
        title="NLx64 Research Lab — CrowdStrike NG-SIEM Knowledge Base Footer",
        desc="Benihime vermilion monogram divider and architectural colophon.",
        style_css=style_css,
        defs_body="",
        body=body,
        reduced_motion_rules=reduced_motion_rules,
    )


def build_all() -> list[Path]:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    for palette in PALETTES:
        targets: list[tuple[str, str]] = [
            (f"hero-{palette.name}.svg", render_hero(palette)),
            (f"cases-{palette.name}.svg", render_cases(palette)),
            (f"footer-{palette.name}.svg", render_footer(palette)),
        ]
        for tile in NAV_TILES:
            targets.append((f"{tile.slug}-{palette.name}.svg", render_nav_tile(tile, palette)))

        for filename, content in targets:
            out_path = ASSETS_DIR / filename
            out_path.write_text(content, encoding="utf-8")
            written.append(out_path)

    return written


def main() -> int:
    written = build_all()
    print(f"Generated {len(written)} dual-theme SVG assets in {ASSETS_DIR.relative_to(REPO_ROOT)}/")
    for path in sorted(written):
        size_kb = path.stat().st_size / 1024.0
        print(f"  - {path.relative_to(REPO_ROOT).as_posix()} ({size_kb:.2f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
