#!/usr/bin/env python3
"""Deterministic dual-theme SVG generator for CrowdStrike-Knowledge-Base.

Bespoke plates for Falcon NG-SIEM & LogScale CQL Detection Engineering using
the unified Hacktron.ai x NLx64 Architectural Drafting palette & typography.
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
    "sweep_duration": "10.5s",
    "vec_nw_duration": "6.5s",
    "vec_ne_duration": "8.0s",
    "vec_se_duration": "9.5s",
    "pipe_cycle": "8.5s",
    "funnel_cycle": "7.5s",
    "scan_duration": "9.0s",
    "pulse_duration": "6.5s",
}


@dataclass(frozen=True)
class SectionBarSpec:
    slug: str
    code: str
    title: str
    meta: str
    glyph: str
    accent: str


SECTION_BARS: tuple[SectionBarSpec, ...] = (
    SectionBarSpec(
        slug="sec-sobre",
        code="SEC-01",
        title="SOBRE & ANATOMIA CQL",
        meta="FALCON LOGSCALE · SOC READY",
        glyph="triangle",
        accent="vermilion",
    ),
    SectionBarSpec(
        slug="sec-live",
        code="SEC-02",
        title="LIVE SESSION · CASOS CQL",
        meta="T1133 · T1078 · T1547.001",
        glyph="square",
        accent="sage",
    ),
    SectionBarSpec(
        slug="sec-regras",
        code="SEC-03",
        title="REGRAS & LOOKUPS",
        meta="ENDPOINT · IDENTITY · 25 UA CSV",
        glyph="circle",
        accent="slate",
    ),
    SectionBarSpec(
        slug="sec-uso",
        code="SEC-04",
        title="COMO USAR NO NG-SIEM",
        meta="UPLOAD → TESTE → CORRELATION",
        glyph="triangle",
        accent="vermilion",
    ),
)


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
        f'width="{size:.1f}" height="{size:.1f}" rx="0" fill="{fill}" />'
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


def _polar(cx: float, cy: float, radius: float, deg_clockwise_from_north: float) -> tuple[float, float]:
    """Convert compass bearing (0 deg = North / top, clockwise) to SVG (x, y)."""
    rad = math.radians(deg_clockwise_from_north - 90.0)
    return (round(cx + radius * math.cos(rad), 2), round(cy + radius * math.sin(rad), 2))


def _arc_sector_path(
    cx: float,
    cy: float,
    r_inner: float,
    r_outer: float,
    deg_start: float,
    deg_end: float,
) -> str:
    """Annular sector between compass bearings deg_start and deg_end (clockwise)."""
    ox1, oy1 = _polar(cx, cy, r_outer, deg_start)
    ox2, oy2 = _polar(cx, cy, r_outer, deg_end)
    ix2, iy2 = _polar(cx, cy, r_inner, deg_end)
    ix1, iy1 = _polar(cx, cy, r_inner, deg_start)
    large = 1 if abs(deg_end - deg_start) > 180.0 else 0
    return (
        f"M {ox1} {oy1} "
        f"A {r_outer} {r_outer} 0 {large} 1 {ox2} {oy2} "
        f"L {ix2} {iy2} "
        f"A {r_inner} {r_inner} 0 {large} 0 {ix1} {iy1} Z"
    )


def _corner_brackets(cx: float, cy: float, half: float, leg: float) -> str:
    """Four crisp precision reticle corner brackets centered at (cx, cy)."""
    x0, x1 = cx - half, cx + half
    y0, y1 = cy - half, cy + half
    return (
        f"M {x0:.1f} {y0 + leg:.1f} L {x0:.1f} {y0:.1f} L {x0 + leg:.1f} {y0:.1f} "
        f"M {x1 - leg:.1f} {y0:.1f} L {x1:.1f} {y0:.1f} L {x1:.1f} {y0 + leg:.1f} "
        f"M {x1:.1f} {y1 - leg:.1f} L {x1:.1f} {y1:.1f} L {x1 - leg:.1f} {y1:.1f} "
        f"M {x0 + leg:.1f} {y1:.1f} L {x0:.1f} {y1:.1f} L {x0:.1f} {y1 - leg:.1f}"
    )


# ---------------------------------------------------------------------------
# 1. HERO PLATE (840 x 384)
#    POLAR AZIMUTH THREAT INTERCEPTOR & FALCON LOGSCALE CQL COMPASS
# ---------------------------------------------------------------------------
def render_hero(palette: ThemePalette) -> str:
    w, h = 840, 384
    cx, cy = 420.0, 178.0

    # Intercept points strictly on concentric azimuth rings:
    # NW (C-01, T1133 VPN): bearing 308 deg on r=78 -> (358.5, 130.0)
    nw_hit_x, nw_hit_y = _polar(cx, cy, 78.0, 308.0)
    nw_src_x, nw_src_y = 282.0, 84.0
    nw_res_x, nw_res_y = _polar(cx, cy, 42.0, 308.0)

    # NE (C-02, T1078 Entra ID): bearing 52 deg on r=78 -> (481.5, 130.0)
    ne_hit_x, ne_hit_y = _polar(cx, cy, 78.0, 52.0)
    ne_src_x, ne_src_y = 558.0, 84.0
    ne_res_x, ne_res_y = _polar(cx, cy, 42.0, 52.0)

    # SE (C-03, T1547.001 ClickFix/Lumma): bearing 124 deg on r=42 -> (454.8, 201.5)
    se_hit_x, se_hit_y = _polar(cx, cy, 42.0, 124.0)
    se_src_x, se_src_y = 556.0, 258.0

    # Curved ballistic trajectories converging inward
    nw_path = f"M {nw_src_x:.1f} {nw_src_y:.1f} C 314.0 88.0 338.0 106.0 {nw_hit_x:.1f} {nw_hit_y:.1f}"
    ne_path = f"M {ne_src_x:.1f} {ne_src_y:.1f} C 526.0 88.0 502.0 106.0 {ne_hit_x:.1f} {ne_hit_y:.1f}"
    se_path = f"M {se_src_x:.1f} {se_src_y:.1f} C 516.0 254.0 484.0 232.0 {se_hit_x:.1f} {se_hit_y:.1f}"

    # Sweep sector (trailing 34 deg wedge behind the north vernier arm)
    sweep_wedge = _arc_sector_path(cx, cy, 22.0, 113.5, 326.0, 360.0)
    sweep_inner_arc = _arc_sector_path(cx, cy, 42.0, 78.0, 336.0, 360.0)

    # Hatched architectural calibration arcs on astrolabe rings
    hatch_arc_sw = _arc_sector_path(cx, cy, 78.0, 90.0, 200.0, 250.0)
    hatch_arc_ne = _arc_sector_path(cx, cy, 42.0, 52.0, 18.0, 76.0)

    # Sweep gradient stops tailored to theme
    sweep_opacity_hi = "0.22" if palette.name == "dark" else "0.17"
    sweep_opacity_lo = "0.01"

    defs_body = "\n".join(
        [
            '    <pattern id="hero-hatch-sage" width="4.5" height="4.5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(45)">',
            f'      <line x1="0" y1="0" x2="0" y2="4.5" '
            f'stroke="{palette.hatch_dark}" stroke-width="0.65" opacity="0.58" />',
            "    </pattern>",
            '    <pattern id="hero-hatch-light" width="5" height="5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">',
            f'      <line x1="0" y1="0" x2="0" y2="5" '
            f'stroke="{palette.hatch_light}" stroke-width="0.55" opacity="0.34" />',
            "    </pattern>",
            '    <linearGradient id="sweep-grad" x1="0%" y1="100%" x2="100%" y2="0%">',
            f'      <stop offset="0%" stop-color="{palette.signal_sage}" stop-opacity="{sweep_opacity_lo}" />',
            f'      <stop offset="100%" stop-color="{palette.signal_vermilion}" stop-opacity="{sweep_opacity_hi}" />',
            "    </linearGradient>",
            # Progressive-disclosure clipPaths for the 3 CAD intercept callouts
            '    <clipPath id="clip-c01">',
            '      <rect class="wipe-rect wipe-1" x="24" y="62" width="224" height="58" />',
            "    </clipPath>",
            '    <clipPath id="clip-c02">',
            '      <rect class="wipe-rect wipe-2" x="590" y="62" width="228" height="58" />',
            "    </clipPath>",
            '    <clipPath id="clip-c03">',
            '      <rect class="wipe-rect wipe-3" x="590" y="236" width="228" height="58" />',
            "    </clipPath>",
        ]
    )

    style_css = f"""
      @keyframes vernierSweep {{
        from {{ transform: rotate(0deg); }}
        to {{ transform: rotate(360deg); }}
      }}
      @keyframes inboundPulse {{
        0% {{ stroke-dashoffset: 100; opacity: 0.0; }}
        8% {{ opacity: 1.0; }}
        72% {{ stroke-dashoffset: 0; opacity: 0.98; }}
        86% {{ stroke-dashoffset: 0; opacity: 0.22; }}
        100% {{ stroke-dashoffset: 0; opacity: 0.0; }}
      }}
      @keyframes interceptLockNW {{
        0%, 56% {{ opacity: 0.34; transform: scale(0.86); }}
        68% {{ opacity: 1.0; transform: scale(1.16); }}
        78% {{ opacity: 0.92; transform: scale(1.0); }}
        92%, 100% {{ opacity: 0.34; transform: scale(0.86); }}
      }}
      @keyframes interceptLockNE {{
        0%, 54% {{ opacity: 0.36; transform: scale(0.88) rotate(0deg); }}
        68% {{ opacity: 1.0; transform: scale(1.14) rotate(45deg); }}
        80% {{ opacity: 0.85; transform: scale(1.0) rotate(45deg); }}
        94%, 100% {{ opacity: 0.36; transform: scale(0.88) rotate(0deg); }}
      }}
      @keyframes impactHitstopSE {{
        0%, 54% {{ opacity: 0.24; transform: scale(0.74) rotate(0deg); }}
        62% {{ opacity: 1.0; transform: scale(1.28) rotate(14deg); }}
        69% {{ opacity: 1.0; transform: scale(1.14) rotate(14deg); }}
        76% {{ opacity: 0.92; transform: scale(1.02) rotate(0deg); }}
        90%, 100% {{ opacity: 0.24; transform: scale(0.74) rotate(0deg); }}
      }}
      @keyframes impactFlashSE {{
        0%, 59% {{ opacity: 0; transform: scale(0.5); }}
        63% {{ opacity: 0.95; transform: scale(1.35); }}
        74% {{ opacity: 0; transform: scale(1.65); }}
        100% {{ opacity: 0; transform: scale(1.65); }}
      }}
      @keyframes corePulse {{
        0%, 100% {{ opacity: 0.42; transform: scale(0.93); }}
        50% {{ opacity: 0.95; transform: scale(1.06); }}
      }}
      @keyframes cadWipe {{
        from {{ transform: scaleX(0); }}
        to {{ transform: scaleX(1); }}
      }}
      @keyframes cadCursorSweep {{
        0% {{ opacity: 0; transform: translateX(0px); }}
        10% {{ opacity: 1; transform: translateX(0px); }}
        84% {{ opacity: 0.92; transform: translateX(212px); }}
        100% {{ opacity: 0; transform: translateX(220px); }}
      }}
      @keyframes leaderDraw {{
        from {{ stroke-dashoffset: 100; opacity: 0.15; }}
        to {{ stroke-dashoffset: 0; opacity: 1; }}
      }}
      @keyframes ruleScan {{
        from {{ stroke-dashoffset: 792; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes liveDotPulse {{
        0%, 100% {{ opacity: 0.45; }}
        50% {{ opacity: 1.0; }}
      }}
      .vernier-arm {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: vernierSweep {MOTION["sweep_duration"]} linear infinite;
      }}
      .vec-nw {{
        stroke-dashoffset: 100;
        animation: inboundPulse {MOTION["vec_nw_duration"]} {EASE_IN_OUT} infinite;
      }}
      .vec-ne {{
        stroke-dashoffset: 100;
        animation: inboundPulse {MOTION["vec_ne_duration"]} {EASE_IN_OUT} -1.8s infinite;
      }}
      .vec-se {{
        stroke-dashoffset: 100;
        animation: inboundPulse {MOTION["vec_se_duration"]} {EASE_IN_OUT} -3.1s infinite;
      }}
      .reticle-nw {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: interceptLockNW {MOTION["vec_nw_duration"]} {EASE_OUT} infinite;
      }}
      .reticle-ne {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: interceptLockNE {MOTION["vec_ne_duration"]} {EASE_OUT} -1.8s infinite;
      }}
      .reticle-se {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: impactHitstopSE {MOTION["vec_se_duration"]} {EASE_OUT} -3.1s infinite;
      }}
      .flash-se {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: impactFlashSE {MOTION["vec_se_duration"]} {EASE_OUT} -3.1s infinite;
      }}
      .core-datum {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: corePulse {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
      .wipe-rect {{
        transform-box: fill-box;
        transform-origin: left center;
        animation: cadWipe {MOTION["reveal_duration"]} {EASE_OUT} both;
      }}
      .wipe-1 {{ animation-delay: 0.12s; }}
      .wipe-2 {{ animation-delay: 0.30s; }}
      .wipe-3 {{ animation-delay: 0.48s; }}
      .draft-cursor {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: cadCursorSweep {MOTION["reveal_duration"]} {EASE_OUT} both;
      }}
      .cur-1 {{ animation-delay: 0.12s; }}
      .cur-2 {{ animation-delay: 0.30s; }}
      .cur-3 {{ animation-delay: 0.48s; }}
      .cad-leader {{
        stroke-dashoffset: 0;
        animation: leaderDraw 0.75s {EASE_OUT} both;
      }}
      .bottom-scan {{
        animation: ruleScan {MOTION["scan_duration"]} linear infinite;
      }}
      .live-dot {{
        animation: liveDotPulse {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .wipe-rect {
          transform: scaleX(1) !important;
        }
        .draft-cursor, .flash-se {
          opacity: 0 !important;
        }
        .vec-nw, .vec-ne, .vec-se {
          stroke-dashoffset: 0 !important;
          opacity: 0.85 !important;
        }
        .reticle-nw, .reticle-ne, .reticle-se, .core-datum, .live-dot {
          opacity: 1 !important;
          transform: none !important;
        }
        .vernier-arm {
          transform: rotate(28deg) !important;
        }
        .bottom-scan {
          stroke-dashoffset: 380 !important;
        }
    """.strip()

    # Build compass degree ticks (36 fine 10-deg ticks, 12 major 30-deg ticks)
    tick_lines: list[str] = []
    for deg in range(0, 360, 10):
        is_cardinal = deg % 90 == 0
        is_major = deg % 30 == 0
        r_in = 108.5 if is_cardinal else (110.5 if is_major else 112.0)
        r_out = 121.0 if is_cardinal else (118.5 if is_major else 116.0)
        x1, y1 = _polar(cx, cy, r_in, float(deg))
        x2, y2 = _polar(cx, cy, r_out, float(deg))
        stroke_c = palette.line_primary if is_cardinal else (palette.line_secondary if is_major else palette.rule_strong)
        stroke_w = "0.95" if is_cardinal else ("0.75" if is_major else "0.55")
        tick_lines.append(
            f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{stroke_c}" stroke-width="{stroke_w}" />'
        )

    # Subtle 12 radial azimuth guide rays from r=42 to r=114
    radial_rays: list[str] = []
    for deg in range(0, 360, 30):
        if deg % 90 == 0:
            continue
        x1, y1 = _polar(cx, cy, 42.0, float(deg))
        x2, y2 = _polar(cx, cy, 114.0, float(deg))
        radial_rays.append(
            f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{palette.rule_faint}" stroke-width="0.6" stroke-dasharray="2 4" />'
        )

    # Inner ring (r=42) micro vernier notches every 15 deg
    inner_ticks: list[str] = []
    for deg in range(0, 360, 15):
        r_in = 38.5 if deg % 45 == 0 else 40.0
        x1, y1 = _polar(cx, cy, r_in, float(deg))
        x2, y2 = _polar(cx, cy, 42.0, float(deg))
        inner_ticks.append(
            f'    <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
            f'stroke="{palette.line_secondary}" stroke-width="0.65" />'
        )

    body_parts: list[str] = [
        plate_backdrop(w, h, palette),
        registration_marks(w, h, palette, inset=12, radius=2.5, arm=4.8),
        # --- TOP BAR ---
        f'  <line x1="24" y1="38" x2="816" y2="38" stroke="{palette.rule_subtle}" stroke-width="0.7" />',
        f'  <text x="26" y="25.5" class="t-mono" font-size="9.5" letter-spacing="0.45" '
        f'fill="{palette.ink_muted}">FIG. 01 · FALCON NG-SIEM · LOGSCALE CQL</text>',
        f'  <text x="420" y="26.5" text-anchor="middle" class="t-display" font-size="13" '
        f'font-weight="700" letter-spacing="3.0" fill="{palette.ink_primary}">CROWDSTRIKE\u00a0\u00a0KB</text>',
        # Right status tags [LATAM '25] [MIT]
        '  <g aria-label="Session and License Metadata">',
        f'    <rect x="684" y="13.5" width="80" height="17" rx="0" fill="{palette.bg_plate}" '
        f'stroke="{palette.rule_strong}" stroke-width="0.8" />',
        f'    <text x="724" y="25.3" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.6" fill="{palette.ink_secondary}">LATAM \'25</text>',
        f'    <rect x="770" y="13.5" width="44" height="17" rx="0" fill="{palette.bg_plate}" '
        f'stroke="{palette.signal_vermilion}" stroke-opacity="0.78" stroke-width="0.85" />',
        f'    <text x="792" y="25.3" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'font-weight="700" letter-spacing="0.7" fill="{palette.signal_vermilion}">MIT</text>',
        "  </g>",
        # --- BACKGROUND ARCHITECTURAL DATUM GRID (SUBTLE) ---
        '  <g aria-hidden="true">',
        f'    <line x1="296" y1="{cy}" x2="544" y2="{cy}" stroke="{palette.rule_subtle}" '
        f'stroke-width="0.65" stroke-dasharray="3 4" />',
        f'    <line x1="{cx}" y1="59" x2="{cx}" y2="297" stroke="{palette.rule_subtle}" '
        f'stroke-width="0.65" stroke-dasharray="3 4" />',
        # Hatched astrolabe calibration sectors
        f'    <path d="{hatch_arc_sw}" fill="url(#hero-hatch-light)" stroke="{palette.rule_strong}" '
        f'stroke-width="0.55" opacity="0.85" />',
        f'    <path d="{hatch_arc_ne}" fill="url(#hero-hatch-sage)" stroke="{palette.signal_sage}" '
        f'stroke-opacity="0.45" stroke-width="0.55" />',
        *radial_rays,
        # Concentric Azimuth Rings (r=122 faint, r=114 outer, r=78 mid, r=42 core)
        f'    <circle cx="{cx}" cy="{cy}" r="122" fill="none" stroke="{palette.rule_subtle}" '
        f'stroke-width="0.55" stroke-dasharray="2 6" />',
        f'    <circle cx="{cx}" cy="{cy}" r="114" fill="none" stroke="{palette.line_primary}" '
        f'stroke-opacity="0.76" stroke-width="0.9" />',
        f'    <circle cx="{cx}" cy="{cy}" r="81" fill="none" stroke="{palette.rule_subtle}" '
        f'stroke-width="0.55" stroke-dasharray="4 3" />',
        f'    <circle cx="{cx}" cy="{cy}" r="78" fill="none" stroke="{palette.line_secondary}" '
        f'stroke-opacity="0.88" stroke-width="0.85" />',
        f'    <circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{palette.line_primary}" '
        f'stroke-opacity="0.72" stroke-width="0.85" />',
        *tick_lines,
        *inner_ticks,
        "  </g>",
        # --- CARDINAL AZIMUTH DEGREE LABELS ---
        '  <g aria-hidden="true">',
        f'    <text x="{cx}" y="54.5" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.5" fill="{palette.ink_muted}">000°</text>',
        f'    <text x="546.5" y="{cy + 3.2:.1f}" text-anchor="start" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.5" fill="{palette.ink_muted}">090°</text>',
        f'    <text x="{cx}" y="306.5" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.5" fill="{palette.ink_muted}">180°</text>',
        f'    <text x="293.5" y="{cy + 3.2:.1f}" text-anchor="end" class="t-mono" font-size="9.5" '
        f'letter-spacing="0.5" fill="{palette.ink_muted}">270°</text>',
        "  </g>",
        # --- ROTATING CALIBRATED VERNIER ARM & TAPERED SWEEP ARC ---
        # Concentric ring r=114 inside group guarantees exact fill-box center at (420, 178).
        '  <g class="vernier-arm" aria-hidden="true">',
        f'    <circle cx="{cx}" cy="{cy}" r="114" fill="none" stroke="{palette.line_contour}" '
        f'stroke-opacity="0.12" stroke-width="0.5" />',
        f'    <path d="{sweep_wedge}" fill="url(#sweep-grad)" />',
        f'    <path d="{sweep_inner_arc}" fill="{palette.signal_vermilion}" fill-opacity="0.06" />',
        # Main vernier needle (center to North perimeter r=114) + precision counterweight tail
        f'    <line x1="{cx}" y1="{cy - 21}" x2="{cx}" y2="{cy - 114}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.15" stroke-opacity="0.92" />',
        f'    <line x1="{cx}" y1="{cy + 21}" x2="{cx}" y2="{cy + 36}" '
        f'stroke="{palette.line_secondary}" stroke-width="0.8" stroke-opacity="0.7" />',
        # Calibrated vernier tip notch & reticle bead on r=114 and r=78
        f'    <polygon points="{cx},{cy - 117.5} {cx + 2.8},{cy - 111.5} {cx - 2.8},{cy - 111.5}" '
        f'fill="{palette.signal_vermilion}" />',
        f'    <circle cx="{cx}" cy="{cy - 78}" r="2.1" fill="{palette.bg_canvas}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="0.95" />',
        "  </g>",
        # --- CENTRAL CQL CORE TARGET CROSSHAIR ---
        '  <g aria-label="Falcon LogScale CQL Core">',
        f'    <circle cx="{cx}" cy="{cy}" r="22" fill="{palette.bg_canvas}" '
        f'stroke="{palette.line_primary}" stroke-width="1.0" />',
        f'    <circle class="core-datum" cx="{cx}" cy="{cy}" r="26.5" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="0.75" stroke-dasharray="6 4" />',
        f'    <path d="M {cx - 28} {cy} L {cx - 22} {cy} M {cx + 22} {cy} L {cx + 28} {cy} '
        f'M {cx} {cy - 28} L {cx} {cy - 22} M {cx} {cy + 22} L {cx} {cy + 28}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="0.9" />',
        f'    <text x="{cx}" y="{cy + 3.8:.1f}" text-anchor="middle" class="t-mono" '
        f'font-size="11" font-weight="700" letter-spacing="1.6" fill="{palette.ink_primary}">CQL</text>',
        "  </g>",
        # --- 3 CURVED BALLISTIC INBOUND THREAT TRAJECTORIES & INTERCEPTS ---
        # 1) NW Vector: T1133 VPN Malicious IP (intercepted at r=78)
        '  <g aria-label="NW Threat Vector T1133 VPN Malicious IP">',
        f'    <path d="M {nw_hit_x:.1f} {nw_hit_y:.1f} L {nw_res_x:.1f} {nw_res_y:.1f}" '
        f'fill="none" stroke="{palette.rule_strong}" stroke-width="0.7" stroke-dasharray="1.5 3.5" opacity="0.6" />',
        f'    <path d="{nw_path}" fill="none" stroke="{palette.line_secondary}" '
        f'stroke-width="0.85" stroke-dasharray="3 3" opacity="0.82" />',
        f'    <path class="vec-nw" d="{nw_path}" pathLength="100" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.8" stroke-dasharray="18 82" />',
        f'    <circle cx="{nw_src_x}" cy="{nw_src_y}" r="2.6" fill="{palette.bg_canvas}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.0" />',
        # Pulsing Vermilion Intercept Reticle at NW hit point
        '    <g class="reticle-nw">',
        f'      <path d="{_corner_brackets(nw_hit_x, nw_hit_y, 7.2, 3.0)}" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.05" />',
        f'      <circle cx="{nw_hit_x:.1f}" cy="{nw_hit_y:.1f}" r="11.0" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-opacity="0.45" stroke-width="0.7" />',
        "    </g>",
        glyph_triangle(nw_hit_x, nw_hit_y, 5.4, palette.signal_vermilion),
        "  </g>",
        # 2) NE Vector: T1078 Entra ID Suspicious (intercepted at r=78)
        '  <g aria-label="NE Threat Vector T1078 Entra ID">',
        f'    <path d="M {ne_hit_x:.1f} {ne_hit_y:.1f} L {ne_res_x:.1f} {ne_res_y:.1f}" '
        f'fill="none" stroke="{palette.rule_strong}" stroke-width="0.7" stroke-dasharray="1.5 3.5" opacity="0.6" />',
        f'    <path d="{ne_path}" fill="none" stroke="{palette.line_secondary}" '
        f'stroke-width="0.85" stroke-dasharray="3 3" opacity="0.82" />',
        f'    <path class="vec-ne" d="{ne_path}" pathLength="100" fill="none" '
        f'stroke="{palette.signal_slate}" stroke-width="1.8" stroke-dasharray="18 82" />',
        f'    <circle cx="{ne_src_x}" cy="{ne_src_y}" r="2.6" fill="{palette.bg_canvas}" '
        f'stroke="{palette.signal_slate}" stroke-width="1.0" />',
        # Contextual Scoring Lock Reticle at NE hit point
        '    <g class="reticle-ne">',
        f'      <rect x="{ne_hit_x - 7.0:.1f}" y="{ne_hit_y - 7.0:.1f}" width="14.0" height="14.0" rx="0" '
        f'fill="none" stroke="{palette.signal_slate}" stroke-width="1.0" />',
        f'      <circle cx="{ne_hit_x:.1f}" cy="{ne_hit_y:.1f}" r="11.0" fill="none" '
        f'stroke="{palette.signal_sage}" stroke-opacity="0.48" stroke-width="0.7" />',
        "    </g>",
        glyph_square(ne_hit_x, ne_hit_y, 4.8, palette.signal_slate),
        "  </g>",
        # 3) SE Vector: T1547.001 ClickFix / LummaStealer (surgical inner lock on r=42)
        '  <g aria-label="SE Threat Vector T1547.001 ClickFix LummaStealer">',
        f'    <path d="{se_path}" fill="none" stroke="{palette.line_secondary}" '
        f'stroke-width="0.85" stroke-dasharray="3 3" opacity="0.84" />',
        f'    <path class="vec-se" d="{se_path}" pathLength="100" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.9" stroke-dasharray="16 84" />',
        f'    <circle cx="{se_src_x}" cy="{se_src_y}" r="2.6" fill="{palette.bg_canvas}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.0" />',
        # Hitstop + Impact-Frame Lock Reticle on r=42
        '    <g class="flash-se">',
        f'      <circle cx="{se_hit_x:.1f}" cy="{se_hit_y:.1f}" r="11.5" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.15" />',
        "    </g>",
        '    <g class="reticle-se">',
        f'      <path d="{_corner_brackets(se_hit_x, se_hit_y, 8.2, 3.4)}" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.15" />',
        f'      <path d="M {se_hit_x - 11.5:.1f} {se_hit_y:.1f} L {se_hit_x - 5.5:.1f} {se_hit_y:.1f} '
        f'M {se_hit_x + 5.5:.1f} {se_hit_y:.1f} L {se_hit_x + 11.5:.1f} {se_hit_y:.1f} '
        f'M {se_hit_x:.1f} {se_hit_y - 11.5:.1f} L {se_hit_x:.1f} {se_hit_y - 5.5:.1f} '
        f'M {se_hit_x:.1f} {se_hit_y + 5.5:.1f} L {se_hit_x:.1f} {se_hit_y + 11.5:.1f}" '
        f'stroke="{palette.signal_vermilion}" stroke-width="0.9" />',
        "    </g>",
        glyph_circle(se_hit_x, se_hit_y, 5.2, palette.signal_vermilion),
        "  </g>",
        # --- CAD CALLOUT LEADERS (unboxed, hairline) ---
        '  <g aria-hidden="true">',
        f'    <path class="cad-leader" pathLength="100" d="M 248 84 L {nw_src_x - 3:.1f} {nw_src_y:.1f}" '
        f'fill="none" stroke="{palette.line_secondary}" stroke-width="0.8" />',
        f'    <path class="cad-leader" pathLength="100" d="M {ne_src_x + 3:.1f} {ne_src_y:.1f} L 588 84" '
        f'fill="none" stroke="{palette.line_secondary}" stroke-width="0.8" />',
        f'    <path class="cad-leader" pathLength="100" d="M {se_src_x + 3:.1f} {se_src_y:.1f} L 588 258" '
        f'fill="none" stroke="{palette.line_secondary}" stroke-width="0.8" />',
        "  </g>",
        # --- PROGRESSIVE-DISCLOSURE CAD CALLOUT C-01 (Upper-Left) ---
        '  <g clip-path="url(#clip-c01)">',
        f'    <rect x="26" y="67" width="2.2" height="45" rx="0" fill="{palette.signal_vermilion}" />',
        f'    <line x1="34" y1="84" x2="246" y2="84" stroke="{palette.rule_subtle}" stroke-width="0.65" />',
        f'    <text x="34" y="78" class="t-mono" font-size="9.5" font-weight="700" letter-spacing="0.45" '
        f'fill="{palette.ink_primary}"><tspan fill="{palette.signal_vermilion}">C-01</tspan>\u00a0\u00a0T1133\u00a0·\u00a0VPN MALICIOUS IP</text>',
        f'    <text x="34" y="96.5" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">#event.dataset="ngfw.connectra"</text>',
        f'    <text x="34" y="110.5" class="t-mono" font-size="9.5" fill="{palette.ink_muted}">| ioc:lookup(source.ip) <tspan fill="{palette.signal_vermilion}" font-weight="700">→ LOCK</tspan></text>',
        "  </g>",
        f'  <rect class="draft-cursor cur-1" x="26" y="66" width="1.6" height="47" rx="0" fill="{palette.signal_vermilion}" aria-hidden="true" />',
        # --- PROGRESSIVE-DISCLOSURE CAD CALLOUT C-02 (Upper-Right) ---
        '  <g clip-path="url(#clip-c02)">',
        f'    <rect x="592" y="67" width="2.2" height="45" rx="0" fill="{palette.signal_slate}" />',
        f'    <line x1="600" y1="84" x2="814" y2="84" stroke="{palette.rule_subtle}" stroke-width="0.65" />',
        f'    <text x="600" y="78" class="t-mono" font-size="9.5" font-weight="700" letter-spacing="0.45" '
        f'fill="{palette.ink_primary}"><tspan fill="{palette.signal_slate}">C-02</tspan>\u00a0\u00a0T1078\u00a0·\u00a0ENTRA ID</text>',
        f'    <text x="600" y="96.5" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">match("user-agent-blacklist.csv")</text>',
        f'    <text x="600" y="110.5" class="t-mono" font-size="9.5" fill="{palette.ink_muted}">25 UA Signatures\u00a0·\u00a0<tspan fill="{palette.signal_sage}">MFA / Geo</tspan></text>',
        "  </g>",
        f'  <rect class="draft-cursor cur-2" x="592" y="66" width="1.6" height="47" rx="0" fill="{palette.signal_vermilion}" aria-hidden="true" />',
        # --- PROGRESSIVE-DISCLOSURE CAD CALLOUT C-03 (Lower-Right) ---
        '  <g clip-path="url(#clip-c03)">',
        f'    <rect x="592" y="241" width="2.2" height="45" rx="0" fill="{palette.signal_vermilion}" />',
        f'    <line x1="600" y1="258" x2="814" y2="258" stroke="{palette.rule_subtle}" stroke-width="0.65" />',
        f'    <text x="600" y="252" class="t-mono" font-size="9.5" font-weight="700" letter-spacing="0.45" '
        f'fill="{palette.ink_primary}"><tspan fill="{palette.signal_vermilion}">C-03</tspan>\u00a0\u00a0T1547.001\u00a0·\u00a0CLICKFIX</text>',
        f'    <text x="600" y="270.5" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">RegSystemConfigValueUpdate</text>',
        f'    <text x="600" y="284.5" class="t-mono" font-size="9.5" fill="{palette.ink_muted}">\\Explorer\\RunMRU\u00a0·\u00a0<tspan fill="{palette.signal_vermilion}">LummaStealer</tspan></text>',
        "  </g>",
        f'  <rect class="draft-cursor cur-3" x="592" y="240" width="1.6" height="47" rx="0" fill="{palette.signal_vermilion}" aria-hidden="true" />',
        # --- LOWER-LEFT AZIMUTH RING CALIBRATION KEY (UNBOXED) ---
        '  <g aria-label="Concentric Azimuth Ring Scale">',
        f'    <path d="M 26 232 L 26 286 M 26 232 L 32 232 M 26 286 L 32 286" '
        f'fill="none" stroke="{palette.rule_strong}" stroke-width="0.75" />',
        f'    <text x="35" y="241" class="t-mono" font-size="9.5" letter-spacing="0.7" '
        f'fill="{palette.ink_muted}">AZIMUTH SCALE · 3 RINGS</text>',
        f'    <text x="35" y="256" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">'
        f'<tspan fill="{palette.ink_muted}">R114</tspan>\u00a0\u00a0INGEST HORIZON</text>',
        f'    <text x="35" y="270" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">'
        f'<tspan fill="{palette.signal_slate}">R078</tspan>\u00a0\u00a0IOC + CSV ENRICH</text>',
        f'    <text x="35" y="284" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">'
        f'<tspan fill="{palette.signal_vermilion}" font-weight="700">R042</tspan>\u00a0\u00a0SURGICAL TTP LOCK</text>',
        "  </g>",
        # --- BOTTOM EDITORIAL STRIP ---
        f'  <line x1="24" y1="316" x2="816" y2="316" stroke="{palette.rule_subtle}" stroke-width="0.7" />',
        f'  <line class="bottom-scan" x1="24" y1="316" x2="816" y2="316" pathLength="792" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.2" stroke-opacity="0.74" stroke-dasharray="54 738" />',
        f'  <text x="26" y="336.5" class="t-sans" font-size="12.5" font-weight="600" '
        f'fill="{palette.ink_primary}">Regras de detecção em Falcon LogScale CQL &amp; lookups para SOC.</text>',
        f'  <text x="26" y="353.5" class="t-sans" font-size="11" '
        f'fill="{palette.ink_secondary}">Correlação com IOCs, scoring contextual e precisão cirúrgica ATT&amp;CK.</text>',
        # Bottom status & ATT&CK legend row
        '  <g aria-label="ATT&amp;CK Coverage Legend">',
        f'    <circle class="live-dot" cx="29.5" cy="368.8" r="2.2" fill="{palette.signal_sage}" />',
        f'    <text x="38" y="372" class="t-mono" font-size="9.5" letter-spacing="0.55" '
        f'fill="{palette.ink_muted}">NLX64 · CROWDSTRIKE LATAM INVITED SESSION</text>',
        # Legend items right-aligned via explicit coordinates (no text collision)
        glyph_triangle(516.0, 368.8, 5.2, palette.signal_vermilion),
        f'    <text x="523" y="372" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">T1133 VPN</text>',
        glyph_square(596.0, 368.8, 4.8, palette.signal_slate),
        f'    <text x="603" y="372" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">T1078 Entra ID</text>',
        glyph_circle(705.0, 368.8, 5.2, palette.signal_vermilion),
        f'    <text x="712" y="372" class="t-mono" font-size="9.5" fill="{palette.ink_secondary}">T1547.001 Lumma</text>',
        "  </g>",
    ]

    return svg_document(
        width=w,
        height=h,
        title="CrowdStrike NG-SIEM Knowledge Base — Polar Azimuth Threat Interceptor & Falcon LogScale CQL Compass",
        desc=(
            "Architectural polar radar blueprint showing three inbound MITRE ATT&CK threat "
            "trajectories (T1133 VPN Malicious IP, T1078 Entra ID Suspicious, T1547.001 ClickFix "
            "LummaStealer) intercepted across Falcon LogScale CQL concentric azimuth rings."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body="\n".join(body_parts),
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# 2. ABOUT / LIVE CQL ANATOMY PLATE (840 x 346)
#    ASYMMETRIC 2-ZONE TECHNICAL PLATE:
#    LEFT:  Live 5-Stage CQL Pipe-Flow Dissector
#    RIGHT: Architectural Signal-to-Noise Wireframe Funnel + 3 Strategies
# ---------------------------------------------------------------------------
def render_about_cql(palette: ThemePalette) -> str:
    w, h = 840, 346
    fx = 667.0  # Funnel symmetry axis in right zone (518..816)

    defs_body = "\n".join(
        [
            '    <pattern id="about-hatch-noise" width="5" height="5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">',
            f'      <line x1="0" y1="0" x2="0" y2="5" '
            f'stroke="{palette.hatch_light}" stroke-width="0.55" opacity="0.28" />',
            "    </pattern>",
            '    <pattern id="about-hatch-filter" width="4.5" height="4.5" '
            'patternUnits="userSpaceOnUse" patternTransform="rotate(45)">',
            f'      <line x1="0" y1="0" x2="0" y2="4.5" '
            f'stroke="{palette.hatch_dark}" stroke-width="0.6" opacity="0.34" />',
            "    </pattern>",
        ]
    )

    style_css = f"""
      @keyframes pipeBeamCascade {{
        0% {{ stroke-dashoffset: 100; opacity: 0.25; }}
        10% {{ opacity: 1.0; }}
        86% {{ stroke-dashoffset: 0; opacity: 1.0; }}
        95% {{ stroke-dashoffset: 0; opacity: 0.35; }}
        100% {{ stroke-dashoffset: 0; opacity: 0.15; }}
      }}
      @keyframes stagePulse1 {{
        0%, 100% {{ opacity: 0.32; transform: scale(0.88); }}
        6%, 20% {{ opacity: 1.0; transform: scale(1.22); }}
        28% {{ opacity: 0.32; transform: scale(0.88); }}
      }}
      @keyframes stagePulse2 {{
        0%, 16%, 100% {{ opacity: 0.32; transform: scale(0.88); }}
        24%, 38% {{ opacity: 1.0; transform: scale(1.22); }}
        46% {{ opacity: 0.32; transform: scale(0.88); }}
      }}
      @keyframes stagePulse3 {{
        0%, 34%, 100% {{ opacity: 0.32; transform: scale(0.88); }}
        42%, 56% {{ opacity: 1.0; transform: scale(1.22); }}
        64% {{ opacity: 0.32; transform: scale(0.88); }}
      }}
      @keyframes stagePulse4 {{
        0%, 52%, 100% {{ opacity: 0.32; transform: scale(0.88); }}
        60%, 74% {{ opacity: 1.0; transform: scale(1.22); }}
        82% {{ opacity: 0.32; transform: scale(0.88); }}
      }}
      @keyframes stagePulse5 {{
        0%, 70%, 100% {{ opacity: 0.38; transform: scale(0.90); }}
        78%, 92% {{ opacity: 1.0; transform: scale(1.28); }}
        98% {{ opacity: 0.38; transform: scale(0.90); }}
      }}
      @keyframes noiseDropA {{
        0% {{ opacity: 0; transform: translate(0px, 0px); }}
        14% {{ opacity: 0.72; }}
        52% {{ opacity: 0.55; transform: translate(26px, 34px); }}
        62%, 100% {{ opacity: 0; transform: translate(30px, 38px); }}
      }}
      @keyframes noiseDropB {{
        0% {{ opacity: 0; transform: translate(0px, 0px); }}
        16% {{ opacity: 0.72; }}
        56% {{ opacity: 0.50; transform: translate(-26px, 34px); }}
        66%, 100% {{ opacity: 0; transform: translate(-30px, 38px); }}
      }}
      @keyframes noiseDropC {{
        0% {{ opacity: 0; transform: translate(0px, 0px); }}
        15% {{ opacity: 0.65; }}
        62% {{ opacity: 0.48; transform: translate(16px, 72px); }}
        72%, 100% {{ opacity: 0; transform: translate(18px, 76px); }}
      }}
      @keyframes noiseDropD {{
        0% {{ opacity: 0; transform: translate(0px, 0px); }}
        15% {{ opacity: 0.65; }}
        60% {{ opacity: 0.48; transform: translate(-16px, 72px); }}
        70%, 100% {{ opacity: 0; transform: translate(-18px, 76px); }}
      }}
      @keyframes surgicalPacket {{
        0% {{ opacity: 0; transform: translateY(0px); }}
        8% {{ opacity: 1.0; transform: translateY(6px); }}
        62% {{ opacity: 1.0; transform: translateY(96px); }}
        72% {{ opacity: 1.0; transform: translateY(104px); }}
        88% {{ opacity: 1.0; transform: translateY(124px); }}
        96%, 100% {{ opacity: 0; transform: translateY(128px); }}
      }}
      @keyframes gateSnap {{
        0%, 60% {{ opacity: 0.42; transform: scale(0.90); }}
        70% {{ opacity: 1.0; transform: scale(1.18); }}
        82% {{ opacity: 0.88; transform: scale(1.0); }}
        94%, 100% {{ opacity: 0.42; transform: scale(0.90); }}
      }}
      @keyframes aboutRuleScan {{
        from {{ stroke-dashoffset: 792; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      @keyframes aboutLiveDot {{
        0%, 100% {{ opacity: 0.45; }}
        50% {{ opacity: 1.0; }}
      }}
      .pipe-beam {{
        stroke-dashoffset: 100;
        animation: pipeBeamCascade {MOTION["pipe_cycle"]} {EASE_IN_OUT} infinite;
      }}
      .st-dot {{
        transform-box: fill-box;
        transform-origin: center center;
      }}
      .st-1 {{ animation: stagePulse1 {MOTION["pipe_cycle"]} {EASE_OUT} infinite; }}
      .st-2 {{ animation: stagePulse2 {MOTION["pipe_cycle"]} {EASE_OUT} infinite; }}
      .st-3 {{ animation: stagePulse3 {MOTION["pipe_cycle"]} {EASE_OUT} infinite; }}
      .st-4 {{ animation: stagePulse4 {MOTION["pipe_cycle"]} {EASE_OUT} infinite; }}
      .st-5 {{ animation: stagePulse5 {MOTION["pipe_cycle"]} {EASE_OUT} infinite; }}
      .noise-a {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: noiseDropA {MOTION["funnel_cycle"]} linear infinite;
      }}
      .noise-b {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: noiseDropB {MOTION["funnel_cycle"]} linear -1.6s infinite;
      }}
      .noise-c {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: noiseDropC 8.5s linear -2.8s infinite;
      }}
      .noise-d {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: noiseDropD 9.0s linear -4.1s infinite;
      }}
      .surgical-pkt {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: surgicalPacket {MOTION["funnel_cycle"]} {EASE_IN_OUT} infinite;
      }}
      .gate-lock {{
        transform-box: fill-box;
        transform-origin: center center;
        animation: gateSnap {MOTION["funnel_cycle"]} {EASE_OUT} infinite;
      }}
      .about-scan {{
        animation: aboutRuleScan {MOTION["scan_duration"]} linear infinite;
      }}
      .about-live {{
        animation: aboutLiveDot {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .pipe-beam {
          stroke-dashoffset: 0 !important;
          opacity: 0.88 !important;
        }
        .st-dot, .gate-lock, .about-live {
          opacity: 1 !important;
          transform: none !important;
        }
        .noise-a, .noise-b, .noise-c, .noise-d {
          opacity: 0.45 !important;
          transform: translateY(14px) !important;
        }
        .surgical-pkt {
          opacity: 1 !important;
          transform: translateY(104px) !important;
        }
        .about-scan {
          stroke-dashoffset: 380 !important;
        }
    """.strip()

    # 5 Authentic LogScale CQL Execution Stages (from case-01, case-02, case-03)
    stages = [
        (
            "01",
            "INGEST",
            "EDR · VPN · ENTRA ID",
            palette.ink_muted,
            '#event_simpleName=RegSystemConfigValueUpdate',
            ' · #Vendor="checkpoint"',
            "st-1",
            False,
        ),
        (
            "02",
            "ENRICH",
            "TI IOC + CSV LOOKUP",
            palette.signal_slate,
            "| ioc:lookup(source.ip)",
            ' · | match("user-agent-blacklist.csv")',
            "st-2",
            False,
        ),
        (
            "03",
            "DETECT",
            "REGEX · CASE LOGIC",
            palette.signal_sage,
            "| RegObjectName=/RunMRU/i",
            " · | case { threat := ... }",
            "st-3",
            False,
        ),
        (
            "04",
            "AGGREGATE",
            "CORRELATION WINDOW",
            palette.ink_muted,
            "| groupBy([source.ip, ioc_labels])",
            " · stats(FirstSeen, count)",
            "st-4",
            False,
        ),
        (
            "05",
            "ALERT",
            "MITRE ATT&CK · SOC",
            palette.signal_vermilion,
            '| riskLevel := "CRÍTICO"',
            " · T1133 / T1078 / T1547.001",
            "st-5",
            True,
        ),
    ]

    stage_elements: list[str] = []
    spine_x = 38.0
    base_y = 66.0
    pitch = 48.5

    for idx, (num, title_lbl, tag_lbl, tag_color, code_a, code_b, cls_name, is_final) in enumerate(stages):
        top_y = base_y + idx * pitch
        node_y = top_y + 18.0
        title_y = top_y + 15.5
        code_y = top_y + 33.5

        if is_final:
            stage_elements.append(
                f'    <rect x="49" y="{top_y + 1:.1f}" width="443" height="{pitch - 2:.1f}" rx="0" '
                f'fill="{palette.bg_plate}" fill-opacity="0.72" />'
            )
            stage_elements.append(
                f'    <rect x="49" y="{top_y + 1:.1f}" width="2.2" height="{pitch - 2:.1f}" rx="0" '
                f'fill="{palette.signal_vermilion}" />'
            )

        # Horizontal architectural rail divider
        stage_elements.append(
            f'    <line x1="49" y1="{top_y:.1f}" x2="492" y2="{top_y:.1f}" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />'
        )
        # Small horizontal connector from spine to stage rail
        stage_elements.append(
            f'    <line x1="{spine_x + 4:.1f}" y1="{node_y:.1f}" x2="49" y2="{node_y:.1f}" '
            f'stroke="{palette.rule_strong}" stroke-width="0.75" />'
        )
        # Spine node & animated active stage ring
        stage_elements.append(
            f'    <circle cx="{spine_x:.1f}" cy="{node_y:.1f}" r="3.4" fill="{palette.bg_canvas}" '
            f'stroke="{palette.signal_vermilion if is_final else palette.line_primary}" stroke-width="1.0" />'
        )
        stage_elements.append(
            f'    <circle class="st-dot {cls_name}" cx="{spine_x:.1f}" cy="{node_y:.1f}" r="6.6" '
            f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="1.05" />'
        )
        stage_elements.append(
            f'    <circle class="st-dot {cls_name}" cx="{spine_x:.1f}" cy="{node_y:.1f}" r="2.1" '
            f'fill="{palette.signal_vermilion}" />'
        )
        # Pipe operator glyph "|" centered along spine between consecutive stages
        if idx < len(stages) - 1:
            mid_y = node_y + (pitch / 2.0) + 2.8
            stage_elements.append(
                f'    <text x="27.5" y="{mid_y:.1f}" text-anchor="middle" class="t-mono" '
                f'font-size="9.5" fill="{palette.ink_callout}">|</text>'
            )

        # Stage header row
        title_fill = palette.signal_vermilion if is_final else palette.ink_primary
        code_a_fill = palette.ink_primary if is_final else palette.ink_secondary
        stage_elements.append(
            f'    <text x="56" y="{title_y:.1f}" class="t-mono" font-size="10" font-weight="700" '
            f'letter-spacing="0.75" fill="{title_fill}">'
            f'<tspan fill="{palette.signal_vermilion}">{num}</tspan>\u00a0\u00a0{esc(title_lbl)}</text>'
        )
        stage_elements.append(
            f'    <text x="488" y="{title_y:.1f}" text-anchor="end" class="t-mono" font-size="9.5" '
            f'letter-spacing="0.5" font-weight="{"700" if is_final else "400"}" '
            f'fill="{tag_color}">{esc(tag_lbl)}</text>'
        )
        # Authentic CQL syntax line
        stage_elements.append(
            f'    <text x="56" y="{code_y:.1f}" class="t-mono" font-size="9.5" '
            f'fill="{code_a_fill}">{esc(code_a)}'
            f'<tspan fill="{palette.ink_muted}">{esc(code_b)}</tspan></text>'
        )

    spine_top = base_y + 18.0
    spine_bot = base_y + 4 * pitch + 18.0

    body_parts: list[str] = [
        plate_backdrop(w, h, palette),
        registration_marks(w, h, palette, inset=12, radius=2.5, arm=4.8),
        # --- TOP BAR ---
        f'  <line x1="24" y1="36" x2="816" y2="36" stroke="{palette.rule_subtle}" stroke-width="0.7" />',
        f'  <text x="26" y="24" class="t-mono" font-size="9.5" font-weight="700" letter-spacing="0.85" '
        f'fill="{palette.ink_primary}">FIG. 02\u00a0\u00a0·\u00a0\u00a0ANATOMIA DE EXECUÇÃO CQL AO VIVO</text>',
        f'  <text x="814" y="24" text-anchor="end" class="t-mono" font-size="9.5" letter-spacing="0.65" '
        f'fill="{palette.ink_muted}">FALCON LOGSCALE PIPELINE\u00a0\u00a0·\u00a0\u00a0SIGNAL-TO-NOISE</text>',
        # --- ASYMMETRIC ZONE DIVIDER (x = 505) ---
        '  <g aria-hidden="true">',
        f'    <line x1="505" y1="45" x2="505" y2="309" stroke="{palette.rule_subtle}" stroke-width="0.75" />',
        f'    <line x1="502" y1="45" x2="508" y2="45" stroke="{palette.rule_strong}" stroke-width="0.75" />',
        f'    <line x1="502" y1="309" x2="508" y2="309" stroke="{palette.rule_strong}" stroke-width="0.75" />',
        "  </g>",
        # --- LEFT ZONE (x = 24..492): LIVE CQL PIPE-FLOW DISSECTOR ---
        '  <g aria-label="Live 5-Stage Falcon LogScale CQL Pipeline">',
        f'    <text x="26" y="56" class="t-mono" font-size="9.5" letter-spacing="0.65" '
        f'fill="{palette.ink_muted}">PIPE-FLOW DISSECTOR · 5 ESTÁGIOS REAIS (LOGSCALE CQL)</text>',
        # Execution spine base & animated vermilion beam
        f'    <line x1="{spine_x:.1f}" y1="{spine_top:.1f}" x2="{spine_x:.1f}" y2="{spine_bot:.1f}" '
        f'stroke="{palette.line_secondary}" stroke-width="1.0" />',
        f'    <path class="pipe-beam" pathLength="100" '
        f'd="M {spine_x:.1f} {spine_top:.1f} L {spine_x:.1f} {spine_bot:.1f}" '
        f'fill="none" stroke="{palette.signal_vermilion}" stroke-width="2.2" stroke-dasharray="22 78" />',
        *stage_elements,
        f'    <line x1="49" y1="{base_y + 5 * pitch:.1f}" x2="492" y2="{base_y + 5 * pitch:.1f}" '
        f'stroke="{palette.rule_strong}" stroke-width="0.75" />',
        "  </g>",
        # --- RIGHT ZONE (x = 518..816): ARCHITECTURAL SIGNAL-TO-NOISE FUNNEL ---
        '  <g aria-label="Signal-to-Noise Telemetry Wireframe Funnel">',
        f'    <text x="518" y="56" class="t-mono" font-size="9.5" letter-spacing="0.65" '
        f'fill="{palette.ink_muted}">FILTRO SINAL / RUÍDO · ALTA FIDELIDADE</text>',
        # Funnel top aperture label
        f'    <text x="{fx:.1f}" y="73" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'font-weight="600" letter-spacing="0.6" fill="{palette.ink_secondary}">100K+ RAW EVENTS</text>',
        # Upper intake trapezoid (y=80..118, x=542..792 -> 588..746)
        f'    <polygon points="542,80 792,80 746,118 588,118" fill="url(#about-hatch-noise)" '
        f'stroke="{palette.line_secondary}" stroke-width="0.85" />',
        # Aperture measurement end ticks
        f'    <path d="M 542 76 L 542 84 M 792 76 L 792 84 M {fx:.1f} 77 L {fx:.1f} 83" '
        f'stroke="{palette.line_primary}" stroke-width="0.8" />',
        # Middle filter chamber trapezoid (y=118..156, x=588..746 -> 634..700)
        f'    <polygon points="588,118 746,118 700,156 634,156" fill="url(#about-hatch-filter)" '
        f'stroke="{palette.line_primary}" stroke-opacity="0.75" stroke-width="0.85" />',
        # Sieve baffle line at y=118
        f'    <line x1="588" y1="118" x2="746" y2="118" stroke="{palette.line_primary}" '
        f'stroke-width="0.85" stroke-dasharray="4 3" />',
        # Lower surgical convergence throat (y=156..184, x=634..700 -> 662..672)
        f'    <polygon points="634,156 700,156 672,184 662,184" fill="{palette.bg_plate}" '
        f'stroke="{palette.line_secondary}" stroke-width="0.85" />',
        # Subtle center surgical datum line through entire funnel
        f'    <line x1="{fx:.1f}" y1="80" x2="{fx:.1f}" y2="184" stroke="{palette.rule_strong}" '
        f'stroke-width="0.65" stroke-dasharray="2 3" />',
        # Animated rejected raw noise dots (fade at upper & middle filter baffles)
        f'    <circle class="noise-a" cx="574" cy="82" r="1.9" fill="{palette.ink_muted}" />',
        f'    <circle class="noise-b" cx="760" cy="82" r="1.9" fill="{palette.ink_muted}" />',
        f'    <circle class="noise-c" cx="614" cy="82" r="1.9" fill="{palette.line_secondary}" />',
        f'    <circle class="noise-d" cx="720" cy="82" r="1.9" fill="{palette.line_secondary}" />',
        # Animated surgical vermilion detection packet passing through filter plate & lock gate
        '    <g class="surgical-pkt">',
        f'      <circle cx="{fx:.1f}" cy="80" r="2.8" fill="{palette.signal_vermilion}" />',
        f'      <circle cx="{fx:.1f}" cy="80" r="5.2" fill="none" stroke="{palette.signal_vermilion}" '
        f'stroke-opacity="0.55" stroke-width="0.75" />',
        "    </g>",
        # Label pill backdrop & text inside middle chamber (sits cleanly over passing packet)
        f'    <rect x="615" y="129.5" width="104" height="15" rx="0" fill="{palette.bg_canvas}" '
        f'stroke="{palette.rule_subtle}" stroke-width="0.6" />',
        f'    <text x="{fx:.1f}" y="140.2" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'font-weight="600" letter-spacing="0.45" fill="{palette.ink_primary}">LOOKUPS &amp; REGEX</text>',
        # Vermilion surgical lock gate at throat exit (667, 184)
        '    <g class="gate-lock">',
        f'      <path d="{_corner_brackets(fx, 184.0, 9.0, 3.6)}" fill="none" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.05" />',
        "    </g>",
        # Razor-thin vermilion output needle (y=184..206) + precision arrowhead
        f'    <line x1="{fx:.1f}" y1="184" x2="{fx:.1f}" y2="204" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.6" />',
        f'    <polygon points="{fx:.1f},208 {fx - 3.2:.1f},202 {fx + 3.2:.1f},202" '
        f'fill="{palette.signal_vermilion}" />',
        # High-fidelity alert readout
        f'    <text x="{fx:.1f}" y="221.5" text-anchor="middle" class="t-mono" font-size="9.5" '
        f'font-weight="700" letter-spacing="0.65" fill="{palette.signal_vermilion}">1 HIGH-FIDELITY ALERT</text>',
        "  </g>",
        # --- RIGHT ZONE BOTTOM: 3 REAL STRATEGIES SUMMARY (UNBOXED) ---
        '  <g aria-label="Three Authentic CQL Detection Strategies">',
        f'    <line x1="518" y1="232" x2="816" y2="232" stroke="{palette.rule_subtle}" stroke-width="0.7" />',
        # Strategy 01
        glyph_triangle(523.5, 246.5, 5.4, palette.signal_vermilion),
        f'    <text x="534" y="249.8" class="t-sans" font-size="10.5" font-weight="600" '
        f'fill="{palette.ink_primary}">Correlação IOC</text>',
        f'    <text x="814" y="249.8" text-anchor="end" class="t-mono" font-size="9.5" '
        f'fill="{palette.signal_vermilion}">[Case 01]</text>',
        # Strategy 02
        glyph_square(523.5, 265.5, 5.0, palette.signal_slate),
        f'    <text x="534" y="268.8" class="t-sans" font-size="10.5" font-weight="600" '
        f'fill="{palette.ink_primary}">Classificação Contextual</text>',
        f'    <text x="814" y="268.8" text-anchor="end" class="t-mono" font-size="9.5" '
        f'fill="{palette.signal_slate}">[Case 02]</text>',
        # Strategy 03
        glyph_circle(523.5, 284.5, 5.4, palette.signal_sage),
        f'    <text x="534" y="287.8" class="t-sans" font-size="10.5" font-weight="600" '
        f'fill="{palette.ink_primary}">Precisão Cirúrgica</text>',
        f'    <text x="814" y="287.8" text-anchor="end" class="t-mono" font-size="9.5" '
        f'fill="{palette.signal_sage}">[Case 03]</text>',
        # Scope line
        f'    <line x1="518" y1="296" x2="816" y2="296" stroke="{palette.rule_faint}" stroke-width="0.65" />',
        f'    <text x="518" y="308.5" class="t-mono" font-size="9.5" letter-spacing="0.3" '
        f'fill="{palette.ink_muted}">25 User-Agents\u00a0·\u00a0Endpoint / Identity / Network</text>',
        "  </g>",
        # --- BOTTOM STATUS RAIL ---
        '  <g aria-label="Pipeline Telemetry Footer">',
        f'    <line x1="24" y1="319" x2="816" y2="319" stroke="{palette.rule_subtle}" stroke-width="0.7" />',
        f'    <line class="about-scan" x1="24" y1="319" x2="816" y2="319" pathLength="792" '
        f'stroke="{palette.signal_vermilion}" stroke-width="1.2" stroke-opacity="0.72" stroke-dasharray="48 744" />',
        f'    <circle class="about-live" cx="29.5" cy="332.3" r="2.2" fill="{palette.signal_sage}" />',
        f'    <text x="38" y="335.5" class="t-mono" font-size="9.5" letter-spacing="0.6" '
        f'fill="{palette.ink_secondary}">CQL PIPE ENGINE\u00a0\u00a0·\u00a0\u00a0IOC &amp; LOOKUP ENRICHMENT\u00a0\u00a0·\u00a0\u00a0SOC READY</text>',
        f'    <text x="814" y="335.5" text-anchor="end" class="t-mono" font-size="9.5" letter-spacing="0.6" '
        f'fill="{palette.ink_muted}">3 CASES\u00a0\u00a0·\u00a0\u00a01 BLACKLIST CSV\u00a0\u00a0·\u00a0\u00a0MIT</text>',
        "  </g>",
    ]

    return svg_document(
        width=w,
        height=h,
        title="Anatomia de Execução Falcon LogScale CQL — Pipe-Flow Dissector & Filtro Sinal/Ruído",
        desc=(
            "Asymmetric two-zone technical plate showing the five-stage LogScale CQL execution "
            "pipeline (Ingest, Enrich, Detect, Aggregate, Alert) alongside an architectural "
            "signal-to-noise telemetry funnel and the three core detection strategies."
        ),
        style_css=style_css,
        defs_body=defs_body,
        body="\n".join(body_parts),
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# 3. SLIM ARCHITECTURAL SECTION HEADER BARS (840 x 34, rx="0")
# ---------------------------------------------------------------------------
def render_section_bar(
    code: str,
    title: str,
    meta: str,
    glyph: str,
    accent: str,
    palette: ThemePalette,
) -> str:
    w, h = 840, 34
    accent_c = resolve_accent(palette, accent)

    style_css = f"""
      @keyframes secTraceGlide {{
        from {{ stroke-dashoffset: 844; }}
        to {{ stroke-dashoffset: 0; }}
      }}
      .sec-trace {{
        animation: secTraceGlide {MOTION["scan_duration"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .sec-trace {
          stroke-dashoffset: 400 !important;
        }
    """.strip()

    body = "\n".join(
        [
            f'  <rect x="0" y="0" width="{w}" height="{h}" rx="0" fill="{palette.bg_canvas}" />',
            f'  <rect x="0.4" y="0.4" width="{w - 0.8:.1f}" height="{h - 0.8:.1f}" rx="0" '
            f'fill="none" stroke="{palette.rule_subtle}" stroke-width="0.8" />',
            f'  <rect x="0" y="0" width="2.5" height="{h}" rx="0" fill="{accent_c}" />',
            # Delicate 5px corner registration ticks
            '  <g aria-hidden="true">',
            f'    <path d="M 2.5 0.4 L 7.5 0.4 M 2.5 {h - 0.4:.1f} L 7.5 {h - 0.4:.1f} '
            f'M {w - 5.4:.1f} 0.4 L {w - 0.4:.1f} 0.4 L {w - 0.4:.1f} 5.4 '
            f'M {w - 5.4:.1f} {h - 0.4:.1f} L {w - 0.4:.1f} {h - 0.4:.1f} L {w - 0.4:.1f} {h - 5.4:.1f}" '
            f'fill="none" stroke="{palette.line_secondary}" stroke-width="0.8" />',
            render_glyph(glyph, 21.0, 17.0, 6.0, accent_c),
            "  </g>",
            f'  <text x="34" y="20.8" class="t-mono" font-size="11.5" font-weight="700" '
            f'letter-spacing="1.4" fill="{palette.ink_primary}">'
            f'<tspan font-size="10" font-weight="600" letter-spacing="0.8" fill="{palette.ink_muted}">{esc(code)}</tspan>'
            f'<tspan font-size="10.5" font-weight="700" letter-spacing="0.4" fill="{accent_c}">\u00a0\u00a0//\u00a0\u00a0</tspan>'
            f'{esc(title)}</text>',
            f'  <text x="822" y="20.5" text-anchor="end" class="t-mono" font-size="10" '
            f'letter-spacing="0.65" fill="{palette.ink_muted}">{esc(meta)}</text>',
            f'  <line class="sec-trace" x1="2.5" y1="33" x2="{w - 0.5:.1f}" y2="33" pathLength="844" '
            f'stroke="{accent_c}" stroke-width="1.2" stroke-opacity="0.78" '
            f'stroke-dasharray="44 800" aria-hidden="true" />',
        ]
    )

    return svg_document(
        width=w,
        height=h,
        title=f"{code} // {title} — {meta}",
        desc=f"Architectural section header bar for {title} ({meta}).",
        style_css=style_css,
        defs_body="",
        body=body,
        reduced_motion_rules=reduced_motion_rules,
    )


# ---------------------------------------------------------------------------
# 4. CLICKABLE ARCHITECTURAL NAV TILES (174 x 30, rx="0")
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
# 5. FOOTER PLATE (840 x 56)
#    ORIGINAL TARGET / RETICLE CROSSHAIR SEAL [⌖] (REPO-SPECIFIC COLOPHON)
# ---------------------------------------------------------------------------
def render_footer(palette: ThemePalette) -> str:
    w, h = 840, 56
    style_css = f"""
      @keyframes reticleSealPulse {{
        0%, 100% {{ opacity: 0.68; }}
        50% {{ opacity: 1.0; }}
      }}
      .reticle-seal {{
        animation: reticleSealPulse {MOTION["pulse_duration"]} {EASE_IN_OUT} infinite;
      }}
    """.strip()

    reduced_motion_rules = """
        .reticle-seal {
          opacity: 1 !important;
        }
    """.strip()

    colophon = (
        "NLX64\u00a0\u00a0·\u00a0\u00a0"
        "CROWDSTRIKE NG-SIEM KNOWLEDGE BASE\u00a0\u00a0·\u00a0\u00a0"
        "LOGSCALE CQL\u00a0\u00a0·\u00a0\u00a0"
        "MIT"
    )

    body = "\n".join(
        [
            plate_backdrop(w, h, palette),
            registration_marks(w, h, palette, inset=10, radius=2.0, arm=4.0),
            '  <g aria-hidden="true">',
            f'    <line x1="48" y1="17" x2="394" y2="17" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'    <line x1="446" y1="17" x2="792" y2="17" '
            f'stroke="{palette.rule_subtle}" stroke-width="0.7" />',
            f'    <line x1="48" y1="14.5" x2="48" y2="19.5" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />',
            f'    <line x1="792" y1="14.5" x2="792" y2="19.5" '
            f'stroke="{palette.rule_strong}" stroke-width="0.7" />',
            "  </g>",
            # Geometric Target / Reticle Crosshair Mark [⌖]
            '  <g class="reticle-seal" aria-label="Detection Engineering Target Reticle Seal">',
            f'    <path d="M 407.5 11.2 L 404.5 11.2 L 404.5 22.8 L 407.5 22.8 '
            f'M 432.5 11.2 L 435.5 11.2 L 435.5 22.8 L 432.5 22.8" '
            f'fill="none" stroke="{palette.line_secondary}" stroke-width="0.9" />',
            f'    <circle cx="420.0" cy="17.0" r="4.6" fill="none" '
            f'stroke="{palette.signal_vermilion}" stroke-width="0.95" />',
            f'    <path d="M 420.0 9.6 L 420.0 13.8 M 420.0 20.2 L 420.0 24.4 '
            f'M 412.6 17.0 L 416.8 17.0 M 423.2 17.0 L 427.4 17.0" '
            f'stroke="{palette.signal_vermilion}" stroke-width="0.85" />',
            f'    <circle cx="420.0" cy="17.0" r="1.35" fill="{palette.signal_vermilion}" />',
            "  </g>",
            f'  <text x="420" y="40.5" text-anchor="middle" class="t-mono" '
            f'font-size="10" letter-spacing="1.15" '
            f'fill="{palette.ink_muted}">{esc(colophon)}</text>',
        ]
    )

    return svg_document(
        width=w,
        height=h,
        title="NLx64 — CrowdStrike NG-SIEM Knowledge Base · LogScale CQL Footer",
        desc="Architectural target reticle seal and LogScale CQL colophon.",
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
            (f"about-cql-{palette.name}.svg", render_about_cql(palette)),
            (f"footer-{palette.name}.svg", render_footer(palette)),
        ]
        for sec in SECTION_BARS:
            targets.append(
                (
                    f"{sec.slug}-{palette.name}.svg",
                    render_section_bar(
                        code=sec.code,
                        title=sec.title,
                        meta=sec.meta,
                        glyph=sec.glyph,
                        accent=sec.accent,
                        palette=palette,
                    ),
                )
            )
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
