#!/usr/bin/env python3
"""Regenerate the static SVGs under assets/ (banner, 2x2 summary cards, radar,
language bar, timeline, official school/company logo badges, developer icon).

Numbers come from the public GitHub API for saturnone1 (snapshot taken
2026-12-28 via `gh api` / GraphQL). Commits are those authored by the
saturnone1 account since 2025-12-28 on the default branch of the 21 featured
public, non-fork repositories. Edit DATA below and re-run:

    python tools/build_assets.py

The 2x2 summary cards follow the four-card layout popularized by
vn7n24fzkq/github-profile-summary-cards (profile details, repos per language,
most commit language, stats), rendered as static theme-independent SVGs so the
README has no runtime dependency on an external card service.
"""
import math
import re
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
OUT = TOOLS.parent / "assets"

# axis -> {repo: authored commits in the last 12 months}
AXES = {
    "AI tools & RAG": {"Cline_for_VisualStudio_2022_17.12": 300, "LIGClaw": 54, "RAGFlow-LIG": 49,
                       "MCP-Servers-LIG": 41, "vs_2022_mcp": 11, "Link16_RAG": 6},
    "Windows & .NET apps": {"stock-trader": 184, "antiblocker": 12, "dna-office": 4},
    "Infra & delivery": {"Neuxs-Gitea": 9, "Engineering-Standards": 4},
    "Real-time messaging": {
        "HORAI": 67, "DDS_Nuget": 11, "DDSClient": 9, "DDS_CPP": 9,
        "MAKRTI_Client": 7, "DDS_Discovery_Service": 5,
    },
    "Remote desktop & media": {"Selene": 94, "Helios": 12, "VNC_Window": 4, "DesktopSplitter": 3},
}

# GitHub "primary language" of the repositories featured on the profile
LANGS = [("C#", 10, "#7355dd"), ("C++", 3, "#f34b7d"), ("PowerShell", 2, "#3b82f6"),
         ("Rust", 2, "#dea584"), ("TypeScript", 1, "#3178c6"), ("Go", 1, "#00add8"),
         ("Python", 1, "#3572a5"), ("No language detected", 1, "#8b949e")]

# Public account profile + contribution totals (GraphQL contributionsCollection, 12 months)
PROFILE = dict(public_repos=51, stars=2, forks=1, followers=2, following=6,
               joined="Feb 2020", contributions=2289, commits=1929, prs=289, issues=13)
# Weekly contribution totals, 2025-12-28 .. 2026-12-28 (53 GitHub calendar weeks)
CALENDAR_WEEKLY = [0, 0, 0, 0, 0, 0, 0, 114, 164, 229, 30, 7, 0, 0, 0, 0, 25, 51,
                   4, 48, 37, 83, 43, 17, 0, 4, 0, 182, 312, 35, 81, 113, 8, 131,
                   1, 0, 0, 0, 0, 0, 0, 7, 4, 2, 0, 0, 0, 15, 214, 0, 9, 62, 257]

# Primary language of the 41 public non-fork repositories (GitHub API)
REPO_LANGS = [("C#", 14, "#7355dd"), ("Rust", 4, "#dea584"), ("C++", 3, "#f34b7d"),
              ("Python", 3, "#3572a5"), ("HTML", 3, "#e34c26"), ("TypeScript", 2, "#3178c6"),
              ("Other", 12, "#64748b")]
REPO_LANG_TOTAL = 41

# Language of the default-branch commits authored in the last 12 months (21 featured repos)
COMMIT_LANGS = [("C#", 331, "#7355dd"), ("TypeScript", 300, "#3178c6"),
                ("Rust", 161, "#dea584"), ("Go", 49, "#00add8"),
                ("C++", 28, "#f34b7d"), ("PowerShell", 18, "#3b82f6"),
                ("Other", 8, "#8b949e")]
COMMIT_TOTAL = 895

# One dark card that reads on both GitHub themes (no <picture> / media queries).
CARD = dict(bg="#0f1530", fg="#e6edf3", mute="#a5b4fc", grid="#2c3566", fill="#7c93ff", ring="#8fa2ff")
THEMES = {"card": CARD}
FONT = "font-family=\"'Segoe UI',system-ui,-apple-system,Arial,sans-serif\""
KOREAN_FONT = "font-family=\"'Segoe UI','Malgun Gothic','Apple SD Gothic Neo','Noto Sans CJK KR',system-ui,Arial,sans-serif\""


def scores():
    totals = {a: sum(r.values()) for a, r in AXES.items()}
    top = math.log1p(max(totals.values()))
    return totals, {a: round(100 * math.log1p(t) / top) for a, t in totals.items()}


def card_frame(title, subtitle, badge=""):
    t = CARD
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 200" width="340" height="200" role="img" '
         f'aria-label="{title.replace(chr(38), "&amp;")}">',
         f'<rect x="1" y="1" width="338" height="198" rx="14" fill="{t["bg"]}" stroke="{t["grid"]}"/>',
         f'<circle cx="24" cy="27" r="5" fill="{t["fill"]}"/>',
         f'<text x="36" y="32" {FONT} font-size="14" font-weight="700" fill="{t["fg"]}">{title.replace("&", "&amp;")}</text>']
    if badge:
        s.append(f'<text x="318" y="31" text-anchor="end" {FONT} font-size="9" fill="{t["mute"]}">{badge}</text>')
    s.append(f'<text x="22" y="49" {FONT} font-size="9.5" fill="{t["mute"]}">{subtitle.replace("&", "&amp;")}</text>')
    return s


def card_profile():
    t = CARD
    s = card_frame("Profile details", "12-month contribution activity", "since " + PROFILE["joined"])
    x0, x1, y0, y1 = 22, 318, 66, 130
    data = CALENDAR_WEEKLY
    step = (x1 - x0) / (len(data) - 1)
    top = max(data) or 1
    pts = [(x0 + i * step, y1 - (v / top) * (y1 - y0)) for i, v in enumerate(data)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    s.append(f'<defs><linearGradient id="area" x1="0" y1="0" x2="0" y2="1">'
             f'<stop offset="0" stop-color="{t["fill"]}" stop-opacity="0.50"/>'
             f'<stop offset="1" stop-color="{t["fill"]}" stop-opacity="0.04"/></linearGradient></defs>')
    s.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{t["grid"]}"/>')
    s.append(f'<polygon points="{x0:.1f},{y1} {line} {x1:.1f},{y1}" fill="url(#area)"/>')
    s.append(f'<polyline points="{line}" fill="none" stroke="{t["ring"]}" stroke-width="1.8" stroke-linejoin="round"/>')
    s.append(f'<text x="22" y="150" {FONT} font-size="12" font-weight="700" fill="{t["fg"]}">'
             f'{PROFILE["contributions"]:,} <tspan font-size="9.5" font-weight="400" fill="{t["mute"]}">contributions · {PROFILE["commits"]:,} commits · {PROFILE["prs"]} PRs</tspan></text>')
    for x, val, label in ((22, PROFILE["public_repos"], "public repos"),
                          (132, PROFILE["followers"], "followers"),
                          (232, PROFILE["following"], "following")):
        s.append(f'<circle cx="{x + 4}" cy="172" r="3" fill="{t["ring"]}"/>')
        s.append(f'<text x="{x + 13}" y="176" {FONT} font-size="11" font-weight="700" fill="{t["fg"]}">{val}'
                 f' <tspan font-size="9" font-weight="400" fill="{t["mute"]}">{label}</tspan></text>')
    s.append("</svg>")
    return "\n".join(s)


def donut_paths(cx, cy, outer, inner, slices):
    total = sum(v for _, v, _ in slices) or 1
    angle = -math.pi / 2
    paths = []
    for _, value, color in slices:
        sweep = 2 * math.pi * value / total
        a0, a1 = angle + 0.015, angle + sweep - 0.015
        if a1 <= a0:
            angle += sweep
            continue
        p0 = (cx + outer * math.cos(a0), cy + outer * math.sin(a0))
        p1 = (cx + outer * math.cos(a1), cy + outer * math.sin(a1))
        p2 = (cx + inner * math.cos(a1), cy + inner * math.sin(a1))
        p3 = (cx + inner * math.cos(a0), cy + inner * math.sin(a0))
        large = 1 if sweep > math.pi else 0
        paths.append(f'<path d="M{p0[0]:.1f} {p0[1]:.1f} A{outer} {outer} 0 {large} 1 {p1[0]:.1f} {p1[1]:.1f} '
                     f'L{p2[0]:.1f} {p2[1]:.1f} A{inner} {inner} 0 {large} 0 {p3[0]:.1f} {p3[1]:.1f} Z" fill="{color}"/>')
        angle += sweep
    return paths


def card_donut(title, subtitle, slices, total, unit):
    t = CARD
    s = card_frame(title, subtitle)
    s += donut_paths(82, 124, 47, 29, slices)
    s.append(f'<text x="82" y="124" text-anchor="middle" {FONT} font-size="17" font-weight="700" fill="{t["fg"]}">{total}</text>')
    s.append(f'<text x="82" y="138" text-anchor="middle" {FONT} font-size="9" fill="{t["mute"]}">{unit}</text>')
    for i, (name, value, color) in enumerate(slices):
        y = 75 + i * 17
        s.append(f'<circle cx="154" cy="{y - 3.5}" r="4" fill="{color}"/>')
        s.append(f'<text x="164" y="{y}" {FONT} font-size="10" fill="{t["fg"]}">{name}</text>')
        s.append(f'<text x="318" y="{y}" text-anchor="end" {FONT} font-size="10" fill="{t["mute"]}">{value}</text>')
    s.append("</svg>")
    return "\n".join(s)


def stat_icon(kind, x, y):
    col = CARD["ring"]
    glyphs = {
        "star": f'<path d="M{x+5} {y} l1.5 3.2 3.5 .5 -2.5 2.5 .6 3.5 -3.1 -1.7 -3.1 1.7 .6 -3.5 -2.5 -2.5 3.5 -.5z"/>',
        "fork": f'<circle cx="{x+2.5}" cy="{y+1.5}" r="1.8"/><circle cx="{x+9.5}" cy="{y+1.5}" r="1.8"/>'
                f'<circle cx="{x+6}" cy="{y+9.5}" r="1.8"/><path d="M{x+2.5} {y+3.3}v2a3.5 3.5 0 0 0 3.5 3.5h0a3.5 3.5 0 0 0 3.5 -3.5v-2" fill="none" stroke="{col}" stroke-width="1.2"/>',
        "repo": f'<rect x="{x}" y="{y}" width="11" height="10" rx="1.5" fill="none" stroke="{col}" stroke-width="1.2"/>'
                f'<path d="M{x+2} {y+3}h7M{x+2} {y+6}h5" stroke="{col}" stroke-width="1.2"/>',
        "commit": f'<circle cx="{x+6}" cy="{y+5}" r="2.5" fill="none" stroke="{col}" stroke-width="1.3"/>'
                  f'<path d="M{x+6} {y}v2.5M{x+6} {y+7.5}V{y+10}" stroke="{col}" stroke-width="1.2"/>',
        "pr": f'<circle cx="{x+2.5}" cy="{y+2}" r="1.6"/><circle cx="{x+2.5}" cy="{y+9}" r="1.6"/>'
              f'<circle cx="{x+9.5}" cy="{y+9}" r="1.6"/><path d="M{x+2.5} {y+3.6}v3.8M{x+9.5} {y+7.4}V{y+3}h-4l1.5 -1.5M{x+6.5} {y+1.5}L{x+8} {y+3}L{x+6.5} {y+4.5}" '
              f'fill="none" stroke="{col}" stroke-width="1.1"/>',
        "issue": f'<circle cx="{x+6}" cy="{y+5}" r="4.5" fill="none" stroke="{col}" stroke-width="1.2"/>'
                 f'<path d="M{x+6} {y+2.5}v3M{x+6} {y+7}h.01" stroke="{col}" stroke-width="1.3" stroke-linecap="round"/>',
    }
    return f'<g fill="{col}">{glyphs[kind]}</g>'


def card_stats():
    t = CARD
    s = card_frame("Stats", "public GitHub totals · 12-month activity", "2026-12-28")
    cells = [("star", f'{PROFILE["stars"]:,}', "total stars"),
             ("fork", f'{PROFILE["forks"]:,}', "total forks"),
             ("repo", f'{PROFILE["public_repos"]}', "public repos"),
             ("commit", f'{PROFILE["commits"]:,}', "commits (12m)"),
             ("pr", f'{PROFILE["prs"]}', "pull requests"),
             ("issue", f'{PROFILE["issues"]}', "issues")]
    for i, (kind, value, label) in enumerate(cells):
        cx = 22 + (i % 3) * 100
        cy = 62 + (i // 3) * 62
        s.append(f'<rect x="{cx}" y="{cy}" width="94" height="54" rx="8" fill="#151d40" stroke="{t["grid"]}"/>')
        s.append(stat_icon(kind, cx + 9, cy + 10))
        s.append(f'<text x="{cx + 27}" y="{cy + 23}" {FONT} font-size="14" font-weight="700" fill="{t["fg"]}">{value}</text>')
        s.append(f'<text x="{cx + 10}" y="{cy + 43}" {FONT} font-size="9" fill="{t["mute"]}">{label}</text>')
    s.append("</svg>")
    return "\n".join(s)


def logo_badge(source, label, width=220, height=52):
    """Wrap an official public-domain SVG logo in a light tile that reads on both GitHub themes.

    Upstream logo sources (Wikimedia Commons, public domain):
      - tools/logos/hanyang-university.svg: File:Hanyang_University_KORENG_logo.svg
      - tools/logos/lig-defense-aerospace.svg: File:LIG_Defense_%26_Aerospace_CI_Logo.svg
    """
    svg = (TOOLS / "logos" / source).read_text(encoding="utf-8")
    body = re.sub(r"^.*?<svg[^>]*>", "", svg, count=1, flags=re.S).rsplit("</svg>", 1)[0]
    vb = re.search(r'viewBox="\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)"', svg)
    vx, vy, vw, vh = (float(v) for v in vb.groups())
    pad = 9
    scale = min((width - 2 * pad) / vw, (height - 2 * pad) / vh)
    tx = (width - vw * scale) / 2 - vx * scale
    ty = (height - vh * scale) / 2 - vy * scale
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{label.replace("&", "&amp;")}">'
            f'<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>'
            f'<g transform="translate({tx:.3f} {ty:.3f}) scale({scale:.6f})">{body}</g></svg>')


def icon_developer():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40" width="40" height="40" role="img" aria-label="Developer">
<rect x="1" y="1" width="38" height="38" rx="9" fill="{CARD["bg"]}" stroke="{CARD["grid"]}"/>
<path d="M14 14 L8 20 L14 26 M26 14 L32 20 L26 26 M22.5 12 L17.5 28" fill="none" stroke="#7dd3fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M9 32h22" stroke="#f0abfc" stroke-width="1.5" stroke-linecap="round"/>
</svg>'''


def radar(theme):
    t = THEMES[theme]
    totals, sc = scores()
    names = list(AXES)
    cx, cy, R = 360, 295, 160
    ang = [-math.pi / 2 + i * 2 * math.pi / len(names) for i in range(len(names))]
    pt = lambda i, r: (cx + r * math.cos(ang[i]), cy + r * math.sin(ang[i]))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 540" width="720" height="540" role="img" '
         f'aria-label="Radar chart of commits per focus area in the last 12 months">',
         f'<rect width="720" height="540" rx="16" fill="{t["bg"]}" stroke="#2c3566"/>',
         f'<text x="360" y="34" text-anchor="middle" {FONT} font-size="18" font-weight="700" fill="{t["fg"]}">Where my commits went</text>',
         f'<text x="360" y="54" text-anchor="middle" {FONT} font-size="12" fill="{t["mute"]}">public repositories, last 12 months, log-scaled</text>']
    for k in (25, 50, 75, 100):
        pts = " ".join("%.1f,%.1f" % pt(i, R * k / 100) for i in range(len(names)))
        s.append(f'<polygon points="{pts}" fill="none" stroke="{t["grid"]}" stroke-width="1"/>')
    for i in range(len(names)):
        x, y = pt(i, R)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{t["grid"]}"/>')
    poly = " ".join("%.1f,%.1f" % pt(i, R * sc[n] / 100) for i, n in enumerate(names))
    s.append(f'<polygon points="{poly}" fill="{t["fill"]}" fill-opacity="0.28" stroke="{t["ring"]}" stroke-width="2.5" stroke-linejoin="round"/>')
    for i, n in enumerate(names):
        x, y = pt(i, R * sc[n] / 100)
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{t["ring"]}"/>')
        lx, ly = pt(i, R + 22)
        anchor = "middle" if abs(math.cos(ang[i])) < 0.2 else ("start" if math.cos(ang[i]) > 0 else "end")
        dy = -6 if math.sin(ang[i]) < -0.5 else (14 if math.sin(ang[i]) > 0.5 else 0)
        s.append(f'<text x="{lx:.1f}" y="{ly + dy:.1f}" text-anchor="{anchor}" {FONT} font-size="14" font-weight="600" fill="{t["fg"]}">{n.replace("&","&amp;")}</text>')
        s.append(f'<text x="{lx:.1f}" y="{ly + dy + 16:.1f}" text-anchor="{anchor}" {FONT} font-size="12" fill="{t["mute"]}">{totals[n]} commits · {len(AXES[n])} repos</text>')
    s.append(f'<text x="360" y="526" text-anchor="middle" {FONT} font-size="11" fill="{t["mute"]}">axis = 100 × ln(1 + commits) / ln(1 + commits of the busiest axis); each repo counted once</text>')
    s.append("</svg>")
    return "\n".join(s)


def languages(theme):
    t = THEMES[theme]
    total = sum(n for _, n, _ in LANGS)
    W, x0, bw = 720, 40, 640
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 190" width="{W}" height="190" role="img" aria-label="Primary language of featured repositories">',
         f'<rect width="{W}" height="190" rx="16" fill="{t["bg"]}" stroke="#2c3566"/>',
         f'<text x="{x0}" y="38" {FONT} font-size="18" font-weight="700" fill="{t["fg"]}">Languages across featured repositories</text>',
         f'<text x="{x0}" y="58" {FONT} font-size="12" fill="{t["mute"]}">GitHub primary language per repository ({total} repos), not lines of code</text>',
         f'<clipPath id="c{theme}"><rect x="{x0}" y="74" width="{bw}" height="18" rx="9"/></clipPath><g clip-path="url(#c{theme})">']
    x = x0
    for _, n, col in LANGS:
        w = bw * n / total
        s.append(f'<rect x="{x:.1f}" y="74" width="{w + 0.5:.1f}" height="18" fill="{col}"/>')
        x += w
    s.append("</g>")
    for i, (name, n, col) in enumerate(LANGS):
        lx = x0 + (i % 4) * 160
        ly = 124 + (i // 4) * 28
        s.append(f'<circle cx="{lx + 6}" cy="{ly - 4}" r="6" fill="{col}"/>')
        s.append(f'<text x="{lx + 18}" y="{ly}" {FONT} font-size="13" fill="{t["fg"]}">{name} <tspan fill="{t["mute"]}">{n}</tspan></text>')
    s.append("</svg>")
    return "\n".join(s)


TIMELINE = {
    "en": ("2026 timeline", "Repository creation dates; December shows the latest merged work", [
        ("May – Jun", ["Cline for VS 2022", "VS MCP server", "MCP server bundle", "DDS libraries"]),
        ("Jul – Aug", ["LIGClaw", "RAGFlow-LIG", "HORAI", "Neuxs-Gitea", "StockTrader"]),
        ("Oct – Nov", ["Selene and Helios", "DesktopSplitter", "DnA Office"]),
        ("Dec", ["Selene and Helios rebrand", "HORAI Rust rewrite"])]),
    "ko": ("2026 타임라인", "저장소 생성일 기준, 12월은 최근 병합된 작업", [
        ("5~6월", ["Cline for VS 2022", "VS MCP 서버", "MCP 서버 번들", "DDS 라이브러리"]),
        ("7~8월", ["LIGClaw", "RAGFlow-LIG", "HORAI", "Neuxs-Gitea", "StockTrader"]),
        ("10~11월", ["Selene과 Helios", "DesktopSplitter", "DnA Office"]),
        ("12월", ["Selene과 Helios 리브랜드", "HORAI Rust 재작성"])]),
}


def timeline(data, lang):
    t = CARD
    title, sub, cols = data
    font = KOREAN_FONT
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 330" width="720" height="330" role="img" aria-label="{title}">',
         f'<rect width="720" height="330" rx="16" fill="{t["bg"]}" stroke="#2c3566"/>',
         f'<text x="40" y="40" {font} font-size="18" font-weight="700" fill="{t["fg"]}">{title}</text>',
         f'<text x="40" y="60" {font} font-size="12" fill="{t["mute"]}">{sub}</text>',
         f'<line x1="40" y1="100" x2="680" y2="100" stroke="{t["ring"]}" stroke-width="2"/>']
    for i, (h, items) in enumerate(cols):
        x = 40 + i * 165
        s.append(f'<circle cx="{x + 6}" cy="100" r="6" fill="{t["ring"]}"/>')
        s.append(f'<text x="{x}" y="128" {font} font-size="14" font-weight="700" fill="{t["fg"]}">{h}</text>')
        for j, it in enumerate(items):
            s.append(f'<text x="{x}" y="{154 + j * 26}" {font} font-size="12" fill="{t["fg"]}">{it}</text>')
    s.append("</svg>")
    return "\n".join(s)


def banner():
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 320" width="1280" height="320" role="img" aria-label="saturnone1: remote desktop, real-time messaging and AI developer tools">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1020"/><stop offset="0.6" stop-color="#141a3d"/><stop offset="1" stop-color="#1d1650"/></linearGradient>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7dd3fc"/><stop offset="0.5" stop-color="#818cf8"/><stop offset="1" stop-color="#f0abfc"/></linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#6366f1" stop-opacity="0.55"/><stop offset="1" stop-color="#6366f1" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity="0.05"/></pattern>
</defs>
<rect width="1280" height="320" rx="24" fill="url(#bg)"/>
<rect width="1280" height="320" rx="24" fill="url(#grid)"/>
<circle cx="1030" cy="160" r="230" fill="url(#glow)"/>
<g stroke="#818cf8" stroke-opacity="0.55" stroke-width="2" fill="none">
<path d="M900 90 L1030 160 L1160 80"/><path d="M1030 160 L930 250"/><path d="M1030 160 L1170 240"/><path d="M900 90 L930 250" stroke-dasharray="4 6"/><path d="M1160 80 L1170 240" stroke-dasharray="4 6"/>
</g>
<g fill="#0b1020" stroke="url(#ac)" stroke-width="3">
<circle cx="1030" cy="160" r="30"/><circle cx="900" cy="90" r="16"/><circle cx="1160" cy="80" r="16"/><circle cx="930" cy="250" r="16"/><circle cx="1170" cy="240" r="16"/>
</g>
<g fill="none" stroke="#e0e7ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
<rect x="1014" y="146" width="32" height="22" rx="3"/><path d="M1024 176h12M1030 168v8"/>
</g>
<text x="72" y="148" {FONT} font-size="84" font-weight="800" fill="url(#ac)">saturnone1</text>
<text x="76" y="196" {FONT} font-size="28" fill="#e0e7ff">Remote desktop · Real-time messaging · AI developer tools</text>
<text x="76" y="240" {FONT} font-size="20" fill="#a5b4fc">Windows &amp; .NET engineer · C++ · Rust · TypeScript</text>
</svg>'''
    return s


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "icons").mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner(), encoding="utf-8")
    for th in THEMES:
        (OUT / "radar.svg").write_text(radar(th), encoding="utf-8")
        (OUT / "languages.svg").write_text(languages(th), encoding="utf-8")
    for lang, rows in TIMELINE.items():
        (OUT / f"timeline-{lang}.svg").write_text(timeline(rows, lang), encoding="utf-8")
    (OUT / "card-profile.svg").write_text(card_profile(), encoding="utf-8")
    (OUT / "card-repos-language.svg").write_text(
        card_donut("Repos per language", "41 public non-fork repositories",
                   REPO_LANGS, REPO_LANG_TOTAL, "repos"), encoding="utf-8")
    (OUT / "card-commit-language.svg").write_text(
        card_donut("Most commit language", "21 featured repos · authored commits, 12 months",
                   COMMIT_LANGS, COMMIT_TOTAL, "commits"), encoding="utf-8")
    (OUT / "card-stats.svg").write_text(card_stats(), encoding="utf-8")
    (OUT / "logos").mkdir(exist_ok=True)
    (OUT / "logos" / "hanyang-university.svg").write_text(
        logo_badge("hanyang-university.svg", "Hanyang University logo"), encoding="utf-8")
    (OUT / "logos" / "lig-defense-aerospace.svg").write_text(
        logo_badge("lig-defense-aerospace.svg", "LIG Defense & Aerospace logo"), encoding="utf-8")
    (OUT / "icons" / "developer.svg").write_text(icon_developer(), encoding="utf-8")
    totals, sc = scores()
    for a in AXES:
        print(a, totals[a], sc[a])
    print("repos", sum(len(r) for r in AXES.values()), "commits", sum(totals.values()))
