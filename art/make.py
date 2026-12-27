"""Draws the two pictures on my profile: banner.svg (by hand, rarely) and stats.svg (every day).

    python art/make.py banner
    GITHUB_TOKEN=... python art/make.py stats

Nothing to install. The letters are stored as shapes in glyphs.json, so they look the same everywhere.
"""
import json, math, os, random, re, sys, urllib.request
from datetime import date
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
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount}}}}
 repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){totalCount nodes{stargazerCount primaryLanguage{name}}}}}"""


def ask():
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    q = urllib.request.Request("https://api.github.com/graphql", body, {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-stats"})
    with urllib.request.urlopen(q, timeout=30) as r:
        return json.load(r)["data"]["user"]  # an error stops here, and the last good picture stays up


def stats():
    u = ask()
    cal, repos = u["contributionsCollection"]["contributionCalendar"], u["repositories"]
    days = [(i, d) for i, wk in enumerate(cal["weeks"]) for d in wk["contributionDays"]]
    best = run = 0
    for _, d in days:
        run = run + 1 if d["contributionCount"] else 0
        best = max(best, run)
    # notebooks are Python too
    python = sum((n["primaryLanguage"] or {}).get("name") in ("Python", "Jupyter Notebook") for n in repos["nodes"])
    w, h, left, right, low, high = 1000, 400, 84, 916, 322, 208
    out = []
    many = lambda n, one, more: (str(n), one if n == 1 else more)
    numbers = [many(cal["totalContributions"], "contribution in 12 months", "contributions in 12 months"), many(best, "day, longest streak", "days, longest streak"),
               many(sum(n["stargazerCount"] for n in repos["nodes"]), "star earned", "stars earned"), (f"{python} of {repos['totalCount']}", "projects in Python")]
    for (big, small), x in zip(numbers, (50, 340, 580, 750)):
        out += [write(big, x - 2, 98, 84, "display", track=-.01)[0], write(small, x, 134, 21, fill="#c3cdf6")[0]]
    # one star for each of the last 12 months; the more I did, the higher it sits
    months = {}
    for _, d in days:
        months[d["date"][:7]] = months.get(d["date"][:7], 0) + d["contributionCount"]
    months = sorted(months.items())[-12:]
    most = max(n for _, n in months) or 1
    step = (right - left) / (len(months) - 1)
    spots = [(left + i * step, low - (low - high) * math.sqrt(n / most), m, n) for i, (m, n) in enumerate(months)]
    out.append('<path d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y, *_ in spots) + '" fill="none" stroke="#aab6f2" stroke-opacity=".38" stroke-width="1.5"/>')
    for i, (x, y, m, n) in enumerate(spots):
        out.append(write(date.fromisoformat(m + "-01").strftime("%b"), x, 372, 20, fill="#aeb9ea", anchor="middle")[0])
        if not n:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#aab6f2"/>')
            continue
        r = 8 + 5 * math.sqrt(n / most)
        q = r * .13
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * .8:.1f}" fill="url(#glow)"/><path class="s" style="animation-delay:-{i * 7 % 28 / 10}s" transform="translate({x:.1f} {y:.1f})" d="M0-{r:.1f}Q{q:.1f}-{q:.1f} {r:.1f} 0Q{q:.1f} {q:.1f} 0 {r:.1f}Q-{q:.1f} {q:.1f}-{r:.1f} 0Q-{q:.1f}-{q:.1f} 0-{r:.1f}Z" fill="#ffe6bd"/>')
        out.append(write(str(n), x, y - r - 9, 19, fill="#ffe6bd", anchor="middle")[0])
    label = ", ".join(f"{a} {b}" for a, b in numbers)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
<defs>{SKY}<radialGradient id="glow"><stop offset="0" stop-color="#ffcf97" stop-opacity=".75"/><stop offset="1" stop-color="#ffb07a" stop-opacity="0"/></radialGradient></defs>
<style>.s{{animation:tw 2.8s ease-in-out infinite alternate}}@keyframes tw{{from{{opacity:.7}}to{{opacity:1}}}}@media (prefers-reduced-motion:reduce){{.s{{animation:none}}}}</style>
<rect width="{w}" height="{h}" rx="22" fill="url(#sky)"/>
{"".join(out)}
</svg>
"""


if __name__ == "__main__":
    which = sys.argv[1]
    (HERE.parent / f"{which}.svg").write_text({"banner": banner, "stats": stats}[which]())
