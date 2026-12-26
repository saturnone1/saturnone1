#!/usr/bin/env python3
"""Regenerate the static SVGs under assets/ (banner, radar, language bar).

Numbers come from the GitHub API for public, non-fork repositories owned by
saturnone1 (snapshot taken 2026-12-27). Commits are those authored by the
saturnone1 account since 2025-12-27. Edit DATA below and re-run:

    python tools/build_assets.py
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

# axis -> {repo: authored commits in the last 12 months}
AXES = {
    "AI tools & RAG": {
        "Cline_for_VisualStudio_2022_17.12": 300, "LIGClaw": 54, "RAGFlow-LIG": 47,
        "MCP-Servers-LIG": 41, "vs_2022_mcp": 11, "Link16_RAG": 6,
    },
    "Windows & .NET apps": {"stock-trader": 184, "antiblocker": 12, "dna-office": 4},
    "Infra & delivery": {"Neuxs-Gitea": 9, "Engineering-Standards": 4},
    "Real-time messaging": {
        "Signal-Forge": 37, "DDS_Nuget": 11, "DDSClient": 9, "DDS_CPP": 9,
        "MAKRTI_Client": 7, "DDS_Discovery_Service": 5,
    },
    "Remote desktop & media": {"Selene": 12, "Helios": 10, "VNC_Window": 4, "DesktopSplitter": 3},
}

# GitHub "primary language" of the repositories featured on the profile
LANGS = [("C#", 11, "#9b6cf0"), ("C++", 4, "#f34b7d"), ("PowerShell", 2, "#3b82f6"),
         ("TypeScript", 1, "#3178c6"), ("Go", 1, "#00add8"), ("Python", 1, "#facc15"),
         ("No language detected", 1, "#8b949e")]

THEMES = {
    "light": dict(bg="#ffffff", fg="#1f2328", mute="#59636e", grid="#d1d9e0", fill="#4f6bff", ring="#4f6bff"),
    "dark": dict(bg="#0d1117", fg="#e6edf3", mute="#9198a1", grid="#30363d", fill="#7c93ff", ring="#7c93ff"),
}
FONT = "font-family=\"'Segoe UI',system-ui,-apple-system,Arial,sans-serif\""


def scores():
    totals = {a: sum(r.values()) for a, r in AXES.items()}
    top = math.log1p(max(totals.values()))
    return totals, {a: round(100 * math.log1p(t) / top) for a, t in totals.items()}


def radar(theme):
    t = THEMES[theme]
    totals, sc = scores()
    names = list(AXES)
    cx, cy, R = 360, 295, 160
    ang = [-math.pi / 2 + i * 2 * math.pi / len(names) for i in range(len(names))]
    pt = lambda i, r: (cx + r * math.cos(ang[i]), cy + r * math.sin(ang[i]))
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 540" width="720" height="540" role="img" '
         f'aria-label="Radar chart of commits per focus area in the last 12 months">',
         f'<rect width="720" height="540" rx="16" fill="{t["bg"]}"/>',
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
         f'<rect width="{W}" height="190" rx="16" fill="{t["bg"]}"/>',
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
    (OUT / "banner.svg").write_text(banner(), encoding="utf-8")
    for th in THEMES:
        (OUT / f"radar-{th}.svg").write_text(radar(th), encoding="utf-8")
        (OUT / f"languages-{th}.svg").write_text(languages(th), encoding="utf-8")
    totals, sc = scores()
    for a in AXES:
        print(a, totals[a], sc[a])
    print("repos", sum(len(r) for r in AXES.values()), "commits", sum(totals.values()))
