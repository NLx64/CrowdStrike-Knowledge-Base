#!/usr/bin/env python3
"""Static integrity checker for CrowdStrike-Knowledge-Base SVGs and README.md.

Zero third-party dependencies (Python stdlib only).
"""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET


REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
README_PATH = REPO_ROOT / "README.md"

MAX_SVG_BYTES = 55_000
MAX_SECTION_BAR_BYTES = 5_000
MIN_INFINITE_DURATION_SECONDS = 6.0
MIN_FONT_SIZE = 9.5

EXPECTED_SPECS: dict[str, tuple[int, int]] = {
    "hero": (840, 384),
    "about-cql": (840, 346),
    "footer": (840, 56),
    "sec-sobre": (840, 34),
    "sec-live": (840, 34),
    "sec-regras": (840, 34),
    "sec-uso": (840, 34),
    "nav-live-session": (174, 30),
    "nav-detection-rules": (174, 30),
    "nav-lookups-csv": (174, 30),
    "nav-como-usar": (174, 30),
    "nav-nlx64-profile": (174, 30),
    "nav-research-lab": (174, 30),
    "nav-cybersec-skills": (174, 30),
    "nav-linkedin": (174, 30),
}

REQUIRED_NAV_ANCHORS: tuple[str, ...] = (
    "live-session",
    "regras-de-detecção",
    "arquivos-de-lookup",
    "como-usar",
)

BANNED_README_DOMAINS: tuple[str, ...] = (
    "shields.io",
    "img.shields.io",
    "vercel.app",
    "demolab.com",
    "komarev.com",
)

ALLOWED_XMLNS_RE = re.compile(
    r"""xmlns(?::[a-zA-Z0-9_-]+)?\s*=\s*["']http://www\.w3\.org/(?:2000/svg|1999/xlink)["']""",
    re.IGNORECASE,
)
URL_SCHEME_RE = re.compile(r"https?://", re.IGNORECASE)
EVENT_ATTR_RE = re.compile(r"^on[a-z]+$", re.IGNORECASE)
RAW_EVENT_ATTR_RE = re.compile(r"\bon[a-z]+\s*=", re.IGNORECASE)
REDUCED_MOTION_RE = re.compile(
    r"@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)\s*\{",
    re.IGNORECASE,
)
TIME_TOKEN_RE = re.compile(r"\b(\d+(?:\.\d+)?)(m?s)\b", re.IGNORECASE)
KEYFRAMES_HEAD_RE = re.compile(r"@keyframes\s+[a-zA-Z0-9_-]+\s*\{", re.IGNORECASE)

PICTURE_BLOCK_RE = re.compile(r"<picture\b[^>]*>.*?</picture>", re.DOTALL | re.IGNORECASE)
DARK_MEDIA_RE = re.compile(r"prefers-color-scheme\s*:\s*dark", re.IGNORECASE)
LIGHT_MEDIA_RE = re.compile(r"prefers-color-scheme\s*:\s*light", re.IGNORECASE)
ASSET_MODULE_RE = re.compile(r"^\./assets/([a-z0-9_-]+)-(dark|light)\.svg$")
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
HTML_HREF_RE = re.compile(r"""href\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
HTML_ANCHOR_ID_RE = re.compile(r"""<a\b[^>]*\bid\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
MD_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)
PLAIN_H2_RE = re.compile(r"^##\s+(.+?)\s*$", re.MULTILINE)


class _PictureParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.sources: list[dict[str, str]] = []
        self.imgs: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "source":
            self.sources.append(attr_map)
        elif t == "img":
            self.imgs.append(attr_map)


def _local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[1] if "}" in tag else tag


def _extract_brace_block(css: str, open_brace_idx: int) -> str:
    depth = 0
    for idx in range(open_brace_idx, len(css)):
        ch = css[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return css[open_brace_idx + 1 : idx]
    return css[open_brace_idx + 1 :]


def _split_top_level_commas(value: str) -> list[str]:
    parts: list[str] = []
    depth = 0
    start = 0
    for idx, ch in enumerate(value):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "," and depth == 0:
            parts.append(value[start:idx].strip())
            start = idx + 1
    parts.append(value[start:].strip())
    return [p for p in parts if p]


def _parse_seconds(match: re.Match[str]) -> float:
    amount = float(match.group(1))
    return amount / 1000.0 if match.group(2).lower() == "ms" else amount


def _parse_svg_length(raw: str | None) -> float | None:
    if raw is None:
        return None
    cleaned = raw.strip()
    if cleaned.endswith("px"):
        cleaned = cleaned[:-2].strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def _github_slug(heading_text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"\1", heading_text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip().lower()
    out: list[str] = []
    for ch in text:
        if ch == " " or ch == "-":
            out.append("-")
            continue
        cat = unicodedata.category(ch)
        if cat[0] in ("L", "N", "M"):
            out.append(ch)
    return "".join(out)


def _check_infinite_durations(css: str, rel: str) -> list[str]:
    violations: list[str] = []

    for anim_match in re.finditer(r"\banimation\s*:\s*([^;{}]+)", css, re.IGNORECASE):
        decl = anim_match.group(1)
        for item in _split_top_level_commas(decl):
            if not re.search(r"\binfinite\b", item, re.IGNORECASE):
                continue
            time_match = TIME_TOKEN_RE.search(item)
            if not time_match:
                violations.append(
                    f"{rel}: infinite animation missing explicit duration: '{item}'"
                )
                continue
            seconds = _parse_seconds(time_match)
            if seconds < MIN_INFINITE_DURATION_SECONDS:
                violations.append(
                    f"{rel}: infinite animation duration {seconds}s < {MIN_INFINITE_DURATION_SECONDS}s ('{item}')"
                )

    for block_match in re.finditer(r"\{([^{}]*)\}", css):
        body = block_match.group(1)
        if not re.search(
            r"animation-iteration-count\s*:\s*[^;]*\binfinite\b", body, re.IGNORECASE
        ):
            continue
        dur_match = re.search(r"animation-duration\s*:\s*([^;]+)", body, re.IGNORECASE)
        if not dur_match:
            violations.append(
                f"{rel}: animation-iteration-count: infinite without animation-duration"
            )
            continue
        for item in _split_top_level_commas(dur_match.group(1)):
            time_match = TIME_TOKEN_RE.search(item)
            if not time_match:
                violations.append(
                    f"{rel}: invalid animation-duration for infinite rule: '{item}'"
                )
                continue
            seconds = _parse_seconds(time_match)
            if seconds < MIN_INFINITE_DURATION_SECONDS:
                violations.append(
                    f"{rel}: infinite animation-duration {seconds}s < {MIN_INFINITE_DURATION_SECONDS}s"
                )

    return violations


def _check_single_svg(mod: str, theme: str, expected_w: int, expected_h: int) -> list[str]:
    violations: list[str] = []
    svg_path = ASSETS_DIR / f"{mod}-{theme}.svg"
    rel = svg_path.relative_to(REPO_ROOT).as_posix()

    if not svg_path.exists():
        return [f"{rel}: expected SVG asset does not exist"]

    raw_bytes = svg_path.read_bytes()
    size_limit = MAX_SECTION_BAR_BYTES if mod.startswith("sec-") else MAX_SVG_BYTES
    if len(raw_bytes) >= size_limit:
        violations.append(
            f"{rel}: file size {len(raw_bytes)} bytes exceeds limit ({size_limit} bytes)"
        )

    content = raw_bytes.decode("utf-8", errors="replace")
    try:
        root = ET.fromstring(content)
    except ET.ParseError as exc:
        return [*violations, f"{rel}: invalid XML: {exc}"]

    expected_vb = f"0 0 {expected_w} {expected_h}"
    if root.attrib.get("width") != str(expected_w):
        violations.append(
            f"{rel}: root width='{root.attrib.get('width')}', expected '{expected_w}'"
        )
    if root.attrib.get("height") != str(expected_h):
        violations.append(
            f"{rel}: root height='{root.attrib.get('height')}', expected '{expected_h}'"
        )
    if root.attrib.get("viewBox") != expected_vb:
        violations.append(
            f"{rel}: root viewBox='{root.attrib.get('viewBox')}', expected '{expected_vb}'"
        )

    for elem in root.iter():
        local = _local_name(elem.tag).lower()
        if local == "script":
            violations.append(f"{rel}: banned <script> element detected")
        if local == "foreignobject":
            violations.append(f"{rel}: banned <foreignObject> element detected")
        for attr in elem.attrib:
            if EVENT_ATTR_RE.match(_local_name(attr)):
                violations.append(f"{rel}: banned event handler attribute '{attr}'")

        # Sharp architectural outer plates (rx=0, ry=0)
        if local == "rect":
            raw_width = (elem.attrib.get("width") or "").strip()
            width_val = _parse_svg_length(raw_width)
            is_outer_plate = raw_width == "100%" or (
                width_val is not None
                and (width_val >= expected_w - 2 or width_val >= 800.0)
            )
            if is_outer_plate:
                for corner_attr in ("rx", "ry"):
                    corner_val = _parse_svg_length(elem.attrib.get(corner_attr))
                    if corner_val is not None and corner_val > 0:
                        violations.append(
                            f"{rel}: outer plate <rect width='{raw_width}' {corner_attr}='{elem.attrib.get(corner_attr)}'> "
                            "must use sharp corners (rx=0, ry=0)"
                        )

        # Mobile typography floor (>= 9.5)
        if local in ("text", "tspan") and "font-size" in elem.attrib:
            raw_fs = elem.attrib.get("font-size")
            fs_val = _parse_svg_length(raw_fs)
            if fs_val is not None and fs_val < MIN_FONT_SIZE:
                snippet = "".join(elem.itertext()).strip().replace("\n", " ")[:40]
                violations.append(
                    f"{rel}: <{local}> ({snippet!r}) font-size={fs_val:g} < {MIN_FONT_SIZE}"
                )

    if RAW_EVENT_ATTR_RE.search(content):
        if not any("event handler attribute" in v for v in violations):
            violations.append(f"{rel}: banned inline event handler pattern detected")
    if "javascript:" in content.lower():
        violations.append(f"{rel}: banned 'javascript:' URI detected")
    if "紅姫" in content or "benihime" in content.lower():
        violations.append(f"{rel}: profile-only Benihime/紅姫 motif must not appear in CrowdStrike-Knowledge-Base")

    sanitized_ns = ALLOWED_XMLNS_RE.sub("", content)
    if URL_SCHEME_RE.search(sanitized_ns):
        violations.append(f"{rel}: external http:// or https:// URL detected inside SVG")

    style_chunks = [
        elem.text
        for elem in root.iter()
        if _local_name(elem.tag).lower() == "style" and elem.text
    ]
    css = "\n".join(style_chunks)

    if "@keyframes" in css.lower():
        rm_match = REDUCED_MOTION_RE.search(css)
        if not rm_match:
            violations.append(
                f"{rel}: @keyframes present without @media (prefers-reduced-motion: reduce)"
            )
        else:
            rm_body = _extract_brace_block(css, rm_match.end() - 1)
            if not re.search(r"animation\s*:\s*none", rm_body, re.IGNORECASE):
                violations.append(
                    f"{rel}: prefers-reduced-motion block must include 'animation: none'"
                )

    violations.extend(_check_infinite_durations(css, rel))

    has_transform_kf = False
    for kf_match in KEYFRAMES_HEAD_RE.finditer(css):
        kf_body = _extract_brace_block(css, kf_match.end() - 1)
        if re.search(r"\btransform\s*:", kf_body, re.IGNORECASE):
            has_transform_kf = True
            break

    if has_transform_kf:
        if not re.search(r"transform-box\s*:\s*fill-box", css, re.IGNORECASE):
            violations.append(
                f"{rel}: transform @keyframes requires 'transform-box: fill-box' in <style>"
            )
        if not re.search(r"transform-origin\s*:", css, re.IGNORECASE):
            violations.append(
                f"{rel}: transform @keyframes requires 'transform-origin:' in <style>"
            )

    return violations


def check_svgs() -> list[str]:
    violations: list[str] = []
    expected_files: set[str] = set()

    for mod, (w, h) in EXPECTED_SPECS.items():
        for theme in ("dark", "light"):
            expected_files.add(f"{mod}-{theme}.svg")
            violations.extend(_check_single_svg(mod, theme, w, h))

    if ASSETS_DIR.exists():
        for svg_file in sorted(ASSETS_DIR.rglob("*.svg")):
            rel_name = svg_file.relative_to(ASSETS_DIR).as_posix()
            if rel_name not in expected_files:
                violations.append(
                    f"assets/{rel_name}: unexpected/stale SVG asset not in EXPECTED_SPECS"
                )

    return violations


def _check_relative_target(
    target: str,
    context: str,
    valid_anchors: set[str],
    violations: list[str],
    *,
    explicit_anchor_ids: set[str] | None = None,
) -> None:
    cleaned = target.strip()
    if not cleaned:
        violations.append(f"README.md ({context}): empty link target")
        return

    if cleaned.startswith(("http://", "https://", "mailto:")):
        if cleaned.rstrip("/") in ("https://linkedin.com", "https://www.linkedin.com", "https://github.com"):
            violations.append(
                f"README.md ({context}): generic unlinked profile URL '{cleaned}' detected"
            )
        return

    if cleaned.startswith("#"):
        slug = cleaned[1:]
        if explicit_anchor_ids is not None:
            if slug not in explicit_anchor_ids:
                violations.append(
                    f"README.md ({context}): fragment '#{slug}' must target an explicit <a id=\"{slug}\"> tag "
                    f"(found ids: {sorted(explicit_anchor_ids)})"
                )
        elif slug not in valid_anchors:
            violations.append(
                f"README.md ({context}): broken anchor '#{slug}' (valid anchors: {sorted(valid_anchors)})"
            )
        return

    path_part = cleaned.split("#", 1)[0].split("?", 1)[0]
    resolved = (REPO_ROOT / path_part).resolve()
    try:
        resolved.relative_to(REPO_ROOT.resolve())
    except ValueError:
        violations.append(f"README.md ({context}): relative path escapes repo root: '{cleaned}'")
        return

    if not resolved.exists():
        violations.append(f"README.md ({context}): broken relative path '{cleaned}'")


def check_readme() -> list[str]:
    if not README_PATH.exists():
        return ["README.md: file does not exist"]

    content = README_PATH.read_text(encoding="utf-8")
    lower = content.lower()
    violations: list[str] = []

    for domain in BANNED_README_DOMAINS:
        if domain in lower:
            violations.append(f"README.md: banned external badge/widget domain '{domain}' detected")
    if "紅姫" in content or "benihime" in lower:
        violations.append("README.md: profile-only Benihime/紅姫 motif must not appear in CrowdStrike-Knowledge-Base")

    # Extract valid GitHub heading slugs and explicit <a id="..."> anchors (outside fenced code blocks)
    no_code = FENCED_CODE_RE.sub("", content)
    for h2_match in PLAIN_H2_RE.finditer(no_code):
        violations.append(
            f"README.md: plain '##' heading '{h2_match.group(1)}' should use an architectural section bar"
        )

    heading_slugs: set[str] = set()
    slug_counts: dict[str, int] = {}
    for m in MD_HEADING_RE.finditer(no_code):
        base_slug = _github_slug(m.group(1))
        if not base_slug:
            continue
        count = slug_counts.get(base_slug, 0)
        slug = base_slug if count == 0 else f"{base_slug}-{count}"
        slug_counts[base_slug] = count + 1
        heading_slugs.add(slug)

    explicit_anchor_ids: set[str] = {
        m.group(1).strip() for m in HTML_ANCHOR_ID_RE.finditer(no_code) if m.group(1).strip()
    }
    for req_id in REQUIRED_NAV_ANCHORS:
        if req_id not in explicit_anchor_ids:
            violations.append(
                f"README.md: missing required explicit anchor <a id=\"{req_id}\"></a> for nav tile"
            )
    valid_anchors = heading_slugs | explicit_anchor_ids

    # Validate <picture> blocks
    picture_blocks = PICTURE_BLOCK_RE.findall(content)
    if not picture_blocks:
        violations.append("README.md: no <picture> elements found")

    seen_modules: set[str] = set()
    for idx, block in enumerate(picture_blocks, start=1):
        parser = _PictureParser()
        parser.feed(block)
        ctx = f"<picture> #{idx}"

        dark_sources = [s for s in parser.sources if DARK_MEDIA_RE.search(s.get("media", ""))]
        light_sources = [s for s in parser.sources if LIGHT_MEDIA_RE.search(s.get("media", ""))]
        if not dark_sources:
            violations.append(f"README.md ({ctx}): missing dark <source>")
        if not light_sources:
            violations.append(f"README.md ({ctx}): missing light <source>")

        mod: str | None = None
        for src_tag in dark_sources:
            srcset = src_tag.get("srcset", "").strip()
            m = ASSET_MODULE_RE.match(srcset)
            if not m or m.group(2) != "dark":
                violations.append(f"README.md ({ctx}): invalid dark srcset '{srcset}'")
            else:
                mod = mod or m.group(1)
                if not (REPO_ROOT / srcset.removeprefix("./")).exists():
                    violations.append(f"README.md ({ctx}): missing dark asset '{srcset}'")

        for src_tag in light_sources:
            srcset = src_tag.get("srcset", "").strip()
            m = ASSET_MODULE_RE.match(srcset)
            if not m or m.group(2) != "light":
                violations.append(f"README.md ({ctx}): invalid light srcset '{srcset}'")
            else:
                mod = mod or m.group(1)
                if not (REPO_ROOT / srcset.removeprefix("./")).exists():
                    violations.append(f"README.md ({ctx}): missing light asset '{srcset}'")

        if len(parser.imgs) != 1:
            violations.append(f"README.md ({ctx}): expected 1 <img>, found {len(parser.imgs)}")
            continue

        img = parser.imgs[0]
        img_src = img.get("src", "").strip()
        m_img = ASSET_MODULE_RE.match(img_src)
        if not m_img:
            violations.append(f"README.md ({ctx}): invalid <img> src '{img_src}'")
        else:
            mod = mod or m_img.group(1)
            if not (REPO_ROOT / img_src.removeprefix("./")).exists():
                violations.append(f"README.md ({ctx}): missing <img> asset '{img_src}'")

        if not img.get("alt", "").strip():
            violations.append(f"README.md ({ctx}): <img> missing non-empty alt text")

        raw_w = img.get("width", "").strip()
        raw_h = img.get("height", "").strip()
        if not raw_w.isdigit() or not raw_h.isdigit():
            violations.append(
                f"README.md ({ctx}): <img> requires integer width & height (got '{raw_w}' x '{raw_h}')"
            )
        elif mod and mod in EXPECTED_SPECS:
            exp_w, exp_h = EXPECTED_SPECS[mod]
            if int(raw_w) != exp_w or int(raw_h) != exp_h:
                violations.append(
                    f"README.md ({ctx}): <img> {raw_w}x{raw_h} != expected {exp_w}x{exp_h} for '{mod}'"
                )

        if mod and mod in EXPECTED_SPECS:
            seen_modules.add(mod)

    for expected_mod in EXPECTED_SPECS:
        if expected_mod not in seen_modules:
            violations.append(f"README.md: expected SVG module '{expected_mod}' is not referenced")

    # Check all Markdown and HTML links (outside fenced code blocks)
    for m in MD_LINK_RE.finditer(no_code):
        label = m.group(1).strip()
        target = m.group(2).strip()
        _check_relative_target(target, f"md link [{label}]", valid_anchors, violations)

    for m in HTML_HREF_RE.finditer(no_code):
        target = m.group(1).strip()
        _check_relative_target(
            target,
            f"html href='{target}'",
            valid_anchors,
            violations,
            explicit_anchor_ids=explicit_anchor_ids,
        )

    return violations


def main() -> int:
    violations: list[str] = []
    violations.extend(check_svgs())
    violations.extend(check_readme())

    if violations:
        print(f"FAILED: {len(violations)} violation(s) found:", file=sys.stderr)
        for v in violations:
            print(f"  - {v}", file=sys.stderr)
        return 1

    print(
        f"PASSED: {len(EXPECTED_SPECS) * 2} dual-theme SVGs and README.md verified "
        "(XML, <55KB, rx=0, font>=9.5, reduced-motion, infinite>=6s, fill-box, zero external URLs, zero broken links)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
