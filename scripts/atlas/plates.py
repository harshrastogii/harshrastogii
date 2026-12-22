"""The plates under the poster. Each takes the form its own data suggests."""
import json
import math

import numpy as np

from . import land, sources
from .lettering import text
from .terrain import Camera

GROUND = tuple(float(c) * 0.8 for c in land.SEA)
PAPER = "rgb(" + ",".join(str(round(c * 255)) for c in GROUND) + ")"
CREAM, SOFT, QUIET = "#f6eedd", "#b9b3a6", "#22384a"
FLAME, EMBER, WATER = "#ffde8c", "#ff8022", "#4fb3b0"
W = 846


def svg(name, h, title, desc, css, body, w=W):
    still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    sources.write(name, f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
                        f'aria-labelledby="a b"><title id="a">{title}</title><desc id="b">{desc}</desc>'
                        f'<style>{css}{still}</style><rect width="{w}" height="{h}" fill="{PAPER}"/>{body}</svg>')


# --- Underlink -------------------------------------------------------------

def underlink(name="underlink.svg", size=17.5):
    head = size * 2.2                       # room above the block for the end labels
    h = round(head + 232 + size * 2.6)
    cam = Camera(W * 2, h * 2, top=(head - 262) / h)
    art = land.webp(cam.render(GROUND), quality=80)
    sites = cam.meta["sites"]
    alt = cam.meta["alt"]
    foot = [tuple(v / 2 for v in cam.point(s["gx"], s["gy"])) for s in sites]
    top = [tuple(v / 2 for v in cam.point(s["gx"], s["gy"], 3300)) for s in sites]
    afoot = tuple(v / 2 for v in cam.point(alt["gx"], alt["gy"]))
    atop = tuple(v / 2 for v in cam.point(alt["gx"], alt["gy"], 3300))
    line = lambda pts: "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)

    # 16 s: the whole chain works; relay 2 fails and the signal goes round;
    # it comes back; relay 3 fails and there is no way round.
    css = """
.a,.b,.c,.d,.p,.q{animation:16s linear infinite}
.a{animation-name:a}@keyframes a{0%,24%,49%,100%{opacity:1}25%,48%{opacity:0}}
.b{opacity:0;animation-name:b}@keyframes b{0%,25%,48%,100%{opacity:0}26%,47%{opacity:1}}
.c{animation-name:c}@keyframes c{0%,64%,97%,100%{opacity:1}65%,96%{opacity:.08}}
.d{opacity:0;animation-name:d}@keyframes d{0%,65%,96%,100%{opacity:0}66%,95%{opacity:1}}
.r2{animation:16s linear infinite r2}@keyframes r2{0%,24%,49%,100%{fill:#ffde8c}25%,48%{fill:#e4391b}}
.r3{animation:16s linear infinite r3}@keyframes r3{0%,64%,97%,100%{fill:#ffde8c}65%,96%{fill:#e4391b}}
.ok{animation:16s linear infinite ok}@keyframes ok{0%,24%,49%,64%,97%,100%{opacity:1}25%,48%,65%,96%{opacity:0}}
.f{stroke-dasharray:3 13;animation:f 1.1s linear infinite}@keyframes f{to{stroke-dashoffset:-16}}
"""
    beam = lambda pts, cls="": (f'<g class="{cls}"><path d="{line(pts)}" fill="none" stroke="{FLAME}" stroke-opacity=".38" stroke-width="1.6"/>'
                                f'<path class="f" d="{line(pts)}" fill="none" stroke="#fff6dc" stroke-width="2.6" stroke-linecap="round"/></g>')
    mast = lambda f_, t_: f'<path d="M{f_[0]:.1f},{f_[1]:.1f}V{t_[1]:.1f}" stroke="{CREAM}" stroke-width="1.8"/>'
    lamp = lambda t_, cls="", r=4.6: f'<circle class="{cls}" cx="{t_[0]:.1f}" cy="{t_[1]:.1f}" r="{r}" fill="{FLAME}"/>'
    b = [f'<image width="{W}" height="{h}" href="{art}"/>']
    b += [mast(f_, t_) for f_, t_ in zip(foot, top)] + [mast(afoot, atop)]
    b.append(beam([top[0], top[1]]))
    b.append(beam([top[1], top[2], top[3]], "a"))
    b.append(beam([top[1], atop, top[3]], "b"))
    b.append(beam([top[3], top[4]], "c"))
    b += [lamp(top[0]), lamp(top[1]), lamp(top[2], "r2"), lamp(top[3], "r3"), lamp(atop, "", 3.4), lamp(top[4], "c", 5.6)]
    up = size * .95
    b.append(text("Fibre", top[0][0], top[0][1] - up, size, CREAM, 600, "middle"))
    b.append(text("Community", max(top[4][0], 12), top[4][1] - up, size, CREAM, 600, "start" if top[4][0] < 70 else "middle"))
    say = lambda words, cls: f'<g class="{cls}">{text(words, W / 2, h - size * 1.0, size, CREAM, 600, "middle")}</g>'
    b += [say("Every relay up. The community has signal.", "ok"), say("One relay down. The signal goes round.", "b"),
          say("Another down. There is no way round.", "d")]
    svg(name, h, "Underlink: a radio chain across the West MacDonnell Ranges",
        "A relief model of real terrain with five radio towers. When one relay fails the signal goes round it. "
        "When another fails there is no other path and the community goes dark.", css, "".join(b))


# --- ReachNT ---------------------------------------------------------------

def reachnt(name="reachnt.svg", size=17.5):
    import pandas as pd
    left, right, per_day = 30, W - 30, 0.72
    first = 18 + size * 2.7
    second = first + 366 * per_day + 26 + size * 3.2
    h = round(second + 100)
    runs = [("cheapest_1", "Cheapest jobs first", "9 in 10 urgent repairs fixed within 62 days", first, EMBER),
            ("guarantee_0.2_h3", "ReachNT", "9 in 10 fixed within 3 days", second, FLAME)]
    scale = (right - left) / 366
    css = """.w{animation:w 5s cubic-bezier(.3,0,.2,1) both}@keyframes w{from{clip-path:inset(0 0 100% 0)}to{clip-path:inset(0 0 0 0)}}"""
    b, counts = [], {}
    for run, label, sub, y0, colour in runs:
        d = pd.read_parquet(f"{sources.REPAIRS}/jobs_{run}.parquet")
        d = d[~d.town & d.category.isin(["urgent", "immediate"]) & (d.week < 52)]     # as simulate.summarise does
        counts[run] = (len(d), float(np.percentile(d.wait_days, 90)))
        rng = np.random.default_rng(3)
        x = left + (d.available_day.to_numpy() + rng.random(len(d))) * scale
        length = d.wait_days.to_numpy() * per_day
        # threads share a few strokes, split by how long the wait was
        for lo, hi, op in ((-1, 14, .34), (14, 60, .30), (60, 1e9, .34)):
            sel = (length / per_day > lo) & (length / per_day <= hi)
            path = "".join(f"M{px:.1f},{y0:.1f}v{max(l, .9):.1f}" for px, l in zip(x[sel], length[sel]))
            if path:
                b.append(f'<path class="w" d="{path}" stroke="{colour}" stroke-opacity="{op}" stroke-width=".8" fill="none"/>')
        b.append(f'<path d="M{left},{y0 - .5}H{right}" stroke="{colour}" stroke-width="1"/>')
        b.append(text(label, left, y0 - size * 1.75, size * 1.12, CREAM, 700))
        b.append(text(sub, left, y0 - size * .55, size, SOFT))
    print("   urgent remote repairs, p90 wait:", counts)
    svg(name, h, "ReachNT: how long remote households wait",
        "Two sets of hanging threads, one per urgent remote repair in a simulated year. Each thread is as long as the wait. "
        "Under cheapest-first they hang for months; under ReachNT they barely leave the line.", css, "".join(b))


# --- BushMetrics -----------------------------------------------------------

def bushmetrics(name="bushmetrics.svg", size=16, across=4):
    with open(f"{sources.BUSH}/protected_areas.geojson", encoding="utf-8") as fh:
        areas = json.load(fh)["features"]
    with open(f"{sources.BUSH}/summary.json", encoding="utf-8") as fh:
        share = json.load(fh)["by_governance_pct_of_protected"]
    panels = [("ipa", ["Indigenous", "Protected Areas"]), ("joint", ["Parks run with", "Traditional Owners"]),
              ("government", ["Government", "alone"]), ("private", ["Private", "land"])]
    pad, gap = 24, 18
    pw = (W - 2 * pad - gap * (across - 1)) / across
    ph = pw * land.H / land.W
    small = (round(pw * 2), round(ph * 2))
    colour = np.asarray(land.graded(1.12, 0.45, 1.3))
    from PIL import Image
    shrink = lambda a: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).resize(small, Image.LANCZOS), np.float32) / 255
    base = shrink(colour)
    body = shrink(np.repeat(land.territory()[..., None].astype(np.float32), 3, 2))
    ground = np.array(GROUND, np.float32)
    ghost = ground + body * (np.array([30, 48, 62]) / 255 - ground)
    block = ph + size * 5.6
    b = []
    for i, (kind, words) in enumerate(panels):
        m = shrink(np.repeat(land.mask([f for f in areas if f["properties"]["governance"] == kind])[..., None].astype(np.float32), 3, 2))
        x, y = pad + (i % across) * (pw + gap), 22 + (i // across) * block
        b.append(f'<image x="{x:.1f}" y="{y:.1f}" width="{pw:.1f}" height="{ph:.1f}" href="{land.webp(ghost * (1 - m) + base * m, quality=82)}"/>')
        b.append(text(f"{share[kind]:.1f}%", x + 2, y + ph + size * 1.95, size * 2.0, CREAM, 700, track=-.02))
        for j, word in enumerate(words):
            b.append(text(word, x + 2, y + ph + size * (3.25 + j * 1.2), size, SOFT))
    h = round(22 + block * math.ceil(len(panels) / across) + 10)
    svg(name, h, "BushMetrics: who protects the Northern Territory",
        "Four maps of the Territory showing satellite imagery only where land is protected, split by who manages it: "
        + ", ".join(f"{' '.join(w)} {share[k]:.1f}%" for k, w in panels) + ".", "", "".join(b))


# --- RoadState -------------------------------------------------------------

def roadstate(name="roadstate.svg", size=15.5, row=44):
    with open(f"{sources.HOME}/roadstate/public/editions/2025.json", encoding="utf-8") as fh:
        register = [r for r in json.load(fh)["register"] if r["category"] == "Road Closed"]
    count = {}
    for r in register:
        for m in r["affectedMonths"]:
            count[r["year"], m] = count.get((r["year"], m), 0) + 1
    seasons = range(2014, 2023)              # complete July to June years; the 2024 register is missing
    order = [7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6]
    names = ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    left, right, y0 = 30 + size * 4.0, W - 24, 34 + size * 1.4
    step = (right - left) / 12
    rows = [[count.get((s if m >= 7 else s + 1, m), 0) for m in order] for s in seasons]
    peak = max(map(max, rows))
    wet = sum(sum(r[4:10]) for r in rows) / sum(map(sum, rows))
    print(f"   closures by month {sum(map(sum, rows))}, peak {peak}, share Nov-Apr {wet:.0%}")
    amp = 128
    h = round(y0 + row * len(rows) + 30)
    b = [f'<rect x="{left + 4 * step:.1f}" y="{y0 - 8:.1f}" width="{6 * step:.1f}" height="{h - y0 + 8:.1f}" fill="#fff" fill-opacity=".03"/>']
    for i, n in enumerate(names):
        on = 4 <= i < 10
        if size < 24 or i % 2 == 0:
            b.append(text(n, left + (i + .5) * step, 18 + size, size, CREAM if on else SOFT, 600 if on else 400, "middle"))
    from scipy.interpolate import PchipInterpolator
    shapes, labels = [], []
    for k, (season, r) in enumerate(zip(seasons, rows)):
        y = y0 + row * (k + .5) + 8
        labels.append(text(f"{season}–{(season + 1) % 100:02d}", 24, y + size * .34, size, SOFT))
        xs = np.linspace(0, 12, 193)
        half = np.maximum(PchipInterpolator(np.arange(12) + .5, r)(np.clip(xs, .5, 11.5)) / peak * amp / 2, .6)
        up = "L".join(f"{left + x * step:.1f},{y - q:.1f}" for x, q in zip(xs, half))
        dn = "L".join(f"{left + x * step:.1f},{y + q:.1f}" for x, q in zip(xs[::-1], half[::-1]))
        shapes.append(f'<path class="r" style="animation-delay:{k * .18:.2f}s" d="M{up}L{dn}Z" fill="{WATER}" fill-opacity=".62"/>')
    b += shapes + labels
    top = rows.index(max(rows, key=max))
    ty = y0 + row * (top + .5) + 8
    b.append(text(f"{peak} closed", left + 6.5 * step, ty + size * .36, size * 1.05, CREAM, 700, "middle"))
    css = ".r{animation:r 2.8s cubic-bezier(.4,0,.2,1) both}@keyframes r{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}"
    svg(name, h, "RoadState: the wet cuts the roads",
        f"Nine bands, one for each July to June year, as wide as the number of Northern Territory roads closed that month. "
        f"Every band swells between November and April. The widest point is January 2017, with {peak} closures.", css, "".join(b))


def narrow():
    """Phone versions: the same art, lettered at twice the size."""
    underlink("underlink-narrow.svg", 33)
    reachnt("reachnt-narrow.svg", 34)
    bushmetrics("bushmetrics-narrow.svg", 33, across=2)
    roadstate("roadstate-narrow.svg", 29, row=52)
