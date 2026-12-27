"""Draws the two pictures on my profile: the banner (by hand, rarely) and the stats (every day).

    python art/make.py banner
    GITHUB_TOKEN=... python art/make.py stats

Nothing to install. The letters are stored as shapes in glyphs.json, so they look the same everywhere.
"""
import json, math, os, random, re, sys, urllib.request
from pathlib import Path

HERE = Path(__file__).parent
FONTS = json.loads((HERE / "glyphs.json").read_text())
LOGIN = "Saagnik-Mondal"


def write(s, x, y, size, font="text", fill="#fff", anchor="start", track=0.0, extra=""):
    """A line of text as shapes. Returns the svg and its width."""
    f = FONTS[font]
    k, at, out = size / f["em"], 0, []
    for ch in s:
        w, d = f["g"][ch]
        if d:
            out.append(f'<path transform="translate({at:.0f} 0)" d="{d}"/>')
        at += w + track * f["em"]
    width = at * k
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    return f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({k:.4f} {-k:.4f})"{extra}>{"".join(out)}</g>', width


def dust(n, w, h, seed):
    """Tiny far-away stars in the background."""
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0, w):.0f}" cy="{h * r.random() ** 1.4:.0f}" r="{r.choice([.7, .7, 1, 1.4])}" fill="#dfe6ff" opacity="{r.uniform(.25, .7):.2f}"/>' for _ in range(n))


def clouds(w, y, size, seed, fill, cls):
    r = random.Random(seed)
    x, c = -160, []
    while x < w + 160:
        s = size * r.uniform(.55, 1.15)
        c.append(f'<circle cx="{x:.0f}" cy="{y + size * .55 - s * .35:.0f}" r="{s:.0f}"/>')
        x += s * r.uniform(.75, 1.05)
    return f'<g class="{cls}" fill="url(#{fill})">{"".join(c)}<rect x="-200" y="{y + size * .5:.0f}" width="{w + 400}" height="300"/></g>'


SKY = """<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#090e2b"/><stop offset=".55" stop-color="#1c2760"/><stop offset="1" stop-color="#4c4c98"/></linearGradient>"""


def owl():
    s = (HERE / "owl.svg").read_text()
    return s[s.index(">") + 1 : s.rindex("</svg>")]


def banner():
    w, h = 1000, 380
    name, nw = write("Saagnik Mondal", 52, 152, 148, "display", track=-.012)
    # the dot of the i is a small sunrise: you fly through it at the start of my portfolio
    i = FONTS["display"]["g"]["i"][1]
    parts = ["M" + p for p in i.split("M") if p]
    dot = max(parts, key=lambda p: float(re.search(r"M-?\d+[ ,]?(-?\d+)", p)[1]))
    name = name.replace(f'd="{i}"', f'd="{"".join(p for p in parts if p != dot)}"', 1).replace("</g>", "")
    f = FONTS["display"]["g"]
    ix = sum(f[c][0] - .012 * FONTS["display"]["em"] for c in "Saagn")
    name += f'<path class="sun" transform="translate({ix:.0f} 0)" d="{dot}" fill="#ffb37a"/></g>'
    line, _ = write("I build AI that checks its own answers.", 56, 230, 32, fill="#dfe6ff")
    go, gw = write("See my portfolio", 82, 299, 25, fill="#101b3a")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Saagnik Mondal. I build AI that checks its own answers. See my portfolio.">
<defs>{SKY}
<radialGradient id="dawn" cx=".78" cy="1.05" r=".75"><stop offset="0" stop-color="#ffb98f" stop-opacity=".95"/><stop offset=".4" stop-color="#e5829a" stop-opacity=".5"/><stop offset="1" stop-color="#e5829a" stop-opacity="0"/></radialGradient>
<linearGradient id="far" gradientUnits="userSpaceOnUse" x1="0" y1="270" x2="0" y2="380"><stop offset="0" stop-color="#a08fd0"/><stop offset="1" stop-color="#7f79c4"/></linearGradient>
<linearGradient id="near" gradientUnits="userSpaceOnUse" x1="0" y1="315" x2="0" y2="385"><stop offset="0" stop-color="#fff4ee"/><stop offset="1" stop-color="#e3d5f3"/></linearGradient>
<clipPath id="card"><rect width="{w}" height="{h}" rx="22"/></clipPath></defs>
<style>
.far{{animation:drift 26s ease-in-out infinite alternate}}.near{{animation:drift 15s ease-in-out infinite alternate-reverse}}
.fly{{animation:fly 3.2s ease-in-out infinite alternate}}.arm{{animation:arm .62s ease-in-out infinite alternate}}.tip{{animation:tip .62s -.18s ease-in-out infinite alternate}}
.scarf{{transform-origin:110px 119px;animation:scarf .9s ease-in-out infinite alternate}}.lids{{transform:translateY(-8px);animation:blink 5s infinite}}
.tw{{animation:tw 3.4s ease-in-out infinite alternate}}
@keyframes drift{{from{{transform:translateX(-36px)}}to{{transform:translateX(36px)}}}}
@keyframes fly{{from{{transform:translateY(-9px) rotate(-3deg)}}to{{transform:translateY(9px) rotate(2deg)}}}}
@keyframes arm{{from{{transform:rotate(34deg)}}to{{transform:rotate(-22deg)}}}}
@keyframes tip{{from{{transform:rotate(22deg)}}to{{transform:rotate(-24deg)}}}}
@keyframes scarf{{from{{transform:rotate(-48deg)}}to{{transform:rotate(-66deg)}}}}
@keyframes blink{{0%,94%,100%{{transform:translateY(-8px)}}96%,97.5%{{transform:translateY(53px)}}}}
@keyframes tw{{from{{opacity:.35}}to{{opacity:1}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="url(#sky)"/><rect width="{w}" height="{h}" fill="url(#dawn)"/>
{dust(90, w, 260, 4)}<g class="tw">{dust(14, w, 200, 9)}</g>
{clouds(w, 312, 46, 3, "far", "far")}
{name}{line}
<g transform="translate(776 100) scale(.94)"><g class="fly" style="transform-origin:80px 90px"><g transform="translate(80 178)"><rect x="-54" y="-10" width="108" height="66" rx="5" fill="#eef2fd"/><path d="M-54 53L-8 18M54 53L8 18" stroke="#a3b2dd" stroke-width="1.6"/><path d="M-51-10H51q3 0 1 3L5 27q-5 4-10 0L-52-7q-2-3 1-3Z" fill="#fff" stroke="#a3b2dd" stroke-width="1.6"/><circle cy="25" r="11" fill="#ec6a52"/></g>{owl()}</g></g>
{clouds(w, 356, 34, 12, "near", "near")}
<rect x="54" y="264" width="{gw + 94:.0f}" height="54" rx="27" fill="#fff"/>{go}<path d="M{gw + 94:.0f} 291h20m-8-8l8 8-8 8" fill="none" stroke="#101b3a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
</g></svg>
"""


QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount}}}}
 repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){totalCount nodes{stargazerCount primaryLanguage{name}}}}}"""


def ask():
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    q = urllib.request.Request("https://api.github.com/graphql", body, {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-stats"})
    with urllib.request.urlopen(q, timeout=30) as r:
        return json.load(r)["data"]["user"]  # an error stops here, and the last good picture stays up


THEMES = {
    "light": {"card": "#ffffff", "edge": "#dde2f7", "number": "#1b2a63", "label": "#5d689a"},
    "dark": {"card": "#1a2350", "edge": "#35418a", "number": "#ffffff", "label": "#b4bfec"},
}


def star(r=33, inner=.5):
    pts = [(36 + (r if i % 2 == 0 else r * inner) * math.sin(i * math.pi / 5), 38 - (r if i % 2 == 0 else r * inner) * math.cos(i * math.pi / 5)) for i in range(10)]
    return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


ICONS = {  # each is drawn in a 72 by 72 box
    "bolt": '<path d="M42 6L13 41h19l-4 25 31-37H39Z" fill="#6f7bf7" stroke="#6f7bf7" stroke-width="6" stroke-linejoin="round"/>',
    "flame": '<path d="M37 3C41 18 61 26 61 46a25 25 0 0 1-50 0C11 34 19 30 21 19c6 3 9 7 10 12C36 23 38 14 37 3Z" fill="#ff705c"/><path d="M37 34c2 8 12 11 12 21a13 13 0 0 1-26 0c0-7 5-9 6-14 2 1 4 3 5 6 2-4 3-8 3-13Z" fill="#ffc55c"/>',
    "star": f'<path d="{star()}" fill="#ffb72e" stroke="#ffb72e" stroke-width="7" stroke-linejoin="round"/><path d="M23 33q3-9 10-13" fill="none" stroke="#ffe3a3" stroke-width="5" stroke-linecap="round"/>',
    "code": '<rect x="4" y="9" width="64" height="55" rx="15" fill="#b277e6"/><path d="M20 27l11 9.5-11 9.5M38 47h14" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
}


def stats(u, theme):
    """Four cards and the owl: one icon, one number and a few words each."""
    cal, repos = u["contributionsCollection"]["contributionCalendar"], u["repositories"]
    best = run = 0
    for wk in cal["weeks"]:
        for d in wk["contributionDays"]:
            run = run + 1 if d["contributionCount"] else 0
            best = max(best, run)
    # notebooks are Python too
    python = sum((n["primaryLanguage"] or {}).get("name") in ("Python", "Jupyter Notebook") for n in repos["nodes"])
    stars = sum(n["stargazerCount"] for n in repos["nodes"])
    cards = [("bolt", cal["totalContributions"], "contributions"), ("flame", best, "day best streak"), ("star", stars, "stars earned"), ("code", python, "Python projects")]
    c, w, h, cw, ch = THEMES[theme], 1000, 344, 352, 152
    out = []
    for i, (icon, n, label) in enumerate(cards):
        x, y = 274 + (i % 2) * (cw + 20), 4 + (i // 2) * (ch + 24)
        out.append(f'<rect x="{x}" y="{y + 6}" width="{cw}" height="{ch}" rx="26" fill="{c["edge"]}"/><rect x="{x + 1.5}" y="{y + 1.5}" width="{cw - 3}" height="{ch - 3}" rx="24.5" fill="{c["card"]}" stroke="{c["edge"]}" stroke-width="3"/>'
                   f'<g transform="translate({x + 28} {y + 40})">{ICONS[icon]}</g>'
                   + write(f"{n:,}", x + 122, y + 78, 60, "bold", c["number"], track=-.02)[0] + write(label, x + 124, y + 118, 27, fill=c["label"])[0])
    label = ", ".join(f"{n} {t}" for _, n, t in cards)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
<style>
.arm{{transform:rotate(-66deg) scale(.62)}}.tip{{transform:rotate(-14deg)}}.lids{{transform:translateY(-8px);animation:blink 4.6s infinite}}
g[transform^=matrix] .arm{{animation:wave 5s ease-in-out infinite}}
@keyframes wave{{0%,48%,100%{{transform:rotate(-66deg) scale(.62)}}58%,74%,90%{{transform:rotate(58deg) scale(.7)}}66%,82%{{transform:rotate(26deg) scale(.7)}}}}
@keyframes blink{{0%,94%,100%{{transform:translateY(-8px)}}96%,97.5%{{transform:translateY(53px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<ellipse cx="119" cy="329" rx="68" ry="8" fill="{c["edge"]}"/><g transform="translate(20 122) scale(1.24)">{owl()}</g>
{"".join(out)}
</svg>
"""


if __name__ == "__main__":
    if sys.argv[1] == "banner":
        (HERE.parent / "banner.svg").write_text(banner())
    else:
        user = ask()
        for theme in THEMES:
            (HERE.parent / f"stats-{theme}.svg").write_text(stats(user, theme))
