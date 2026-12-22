"""Renders assets/pulse.svg: a year of GitHub contributions, one blade a day.

    GITHUB_TOKEN=... python scripts/render_pulse.py          # fetch, save data/pulse.json, render
    python scripts/render_pulse.py --offline                 # re-render from data/pulse.json

Standard library only, so it runs on a bare Actions runner. Every number printed
on the instrument comes from the contribution calendar GitHub returns.
"""

import datetime as dt
import json
import math
import os
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "pulse.json")
OUT = {"pulse.svg": 15.5, "pulse-narrow.svg": 32}     # file: lettering size
LOGIN = os.environ.get("PROFILE_LOGIN", "harshrastogii")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
}
"""


def fetch(token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-pulse"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    user = payload["data"]["user"]
    days = [{"date": d["date"], "count": d["contributionCount"]}
            for w in user["contributionsCollection"]["contributionCalendar"]["weeks"]
            for d in w["contributionDays"]]
    sizes = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            sizes[edge["node"]["name"]] = sizes.get(edge["node"]["name"], 0) + edge["size"]
    total = sum(sizes.values()) or 1
    langs = [{"name": n, "share": round(s / total, 4)}
             for n, s in sorted(sizes.items(), key=lambda kv: -kv[1])[:6]]
    return {"login": LOGIN, "generated": dt.date.today().isoformat(),
            "source": "GitHub GraphQL contribution calendar", "days": days, "languages": langs}


def streaks(counts):
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current = 0
    tail = counts[:-1] if counts and counts[-1] == 0 else counts  # today may not have started
    for c in reversed(tail):
        if not c:
            break
        current += 1
    return current, longest


with open(os.path.join(ROOT, "data", "alphabet.json"), encoding="utf-8") as _fh:
    ALPHABET = json.load(_fh)


def line(text, x, y, size, fill, weight=400, anchor="start"):
    """One line of outlined lettering, from data/alphabet.json."""
    table, k = ALPHABET[str(weight)], size / ALPHABET["upem"]
    glyphs = [table.get(c, table[" "]) for c in text]
    if anchor != "start":
        x -= sum(g[0] for g in glyphs) * k * (1 if anchor == "end" else 0.5)
    out, at = [], 0
    for advance, path in glyphs:
        if path:
            out.append(f'<path transform="translate({at})" d="{path}"/>')
        at += advance
    return f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>'


def render(data, size=15.5):
    days = data["days"][-365:]
    counts = [d["count"] for d in days]
    dates = [dt.date.fromisoformat(d["date"]) for d in days]
    total, busiest = sum(counts), max(counts)
    top, peak = counts.index(busiest), busiest or 1
    active = sum(1 for c in counts if c)
    current, longest = streaks(counts)

    w, left, right, tall = 846, 30, 816, 120
    ground = 34 + size * 1.6 + tall
    h = round(ground + size * 5.2)
    step = (right - left) / len(days)
    out = []
    # grass: one blade a day, burnt brighter the busier it was
    for lo, hi, colour in ((0, .12, "#8f4526"), (.12, .4, "#ff8022"), (.4, 1.01, "#ffde8c")):
        d = "".join(f"M{left + (i + .5) * step:.1f},{ground:.1f}v{-max(2.5, math.sqrt(c / peak) * tall):.1f}"
                    for i, c in enumerate(counts) if c and lo < c / peak <= hi)
        if d:
            out.append(f'<path class="b" d="{d}" stroke="{colour}" stroke-width="{step * .62:.2f}"/>')
    out.append(f'<path d="M{left},{ground + .5:.1f}H{right}" stroke="#22384a"/>')
    big = size > 24
    for i, d in enumerate(dates):
        if d.day == 1 and i < len(dates) - 14 and (not big or d.month % 3 == 1):
            out.append(line(f"{d:%b}", left + i * step, ground + size * 1.5, size, "#b9b3a6"))
    x = left + (top + .5) * step
    side = "end" if x > w / 2 else "start"
    if busiest:
        out.append(line(f"{busiest} on {dates[top].day} {dates[top]:%B}", x + (6 if side == "end" else -4), ground - tall - size * .6, size, "#f6eedd", 400, side))
    words = [f"{total:,} contributions on {active} days."]
    tail = f"Current streak {current} {'day' if current == 1 else 'days'}, longest {longest}."
    if big:
        words.append(tail)
        h += round(size * 1.3)
    else:
        words[0] += " " + tail
    for i, sentence in enumerate(words):
        out.append(line(sentence, left, ground + size * (3.7 + i * 1.35), size, "#f6eedd"))
    label = (f"{total:,} GitHub contributions in the year to {dates[-1].day} {dates[-1]:%B %Y}, on {active} days. "
             f"Busiest day {busiest}. {tail}")
    css = (".b{animation:b 1.8s cubic-bezier(.3,0,.2,1) both}@keyframes b{from{clip-path:inset(100% 0 0 0)}to{clip-path:inset(0)}}"
           "@media (prefers-reduced-motion:reduce){.b{animation:none}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="a">'
            f'<title id="a">{label}</title><style>{css}</style><rect width="{w}" height="{h}" fill="rgb(10,24,37)"/>{"".join(out)}</svg>\n')


def main():
    token = os.environ.get("GITHUB_TOKEN")
    if "--offline" not in sys.argv and token:
        data = fetch(token)
        os.makedirs(os.path.dirname(DATA), exist_ok=True)
        with open(DATA, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=1)
    else:
        with open(DATA, encoding="utf-8") as fh:
            data = json.load(fh)
    for name, size in OUT.items():
        with open(os.path.join(ROOT, "assets", name), "w", encoding="utf-8") as fh:
            fh.write(render(data, size))
    print(f"wrote {', '.join(OUT)} from {len(data['days'])} days")


if __name__ == "__main__":
    main()
