"""The top of the profile: the Territory, coast to desert, burning month by month."""
from . import fire, land, sources
from .lettering import text, width

CREAM, SOFT, DARK = "#f6eedd", "#d5ccb9", "#070b10"
SECONDS_PER_YEAR = 3

NOTES = [  # lon, lat, name, lines, side
    (130.84, -12.46, "Darwin", ["Home, and the sea sensors", "Conflux checks every three hours."], "start"),
    (133.55, -16.35, "Sturt Plateau", ["0.7% protected. BushMetrics mapped", "the gaps down the pastoral middle."], "start"),
    (130.64, -18.33, "Lajamanu", ["6,575 days of fire records", "tested TerraIQ's fire score."], "start"),
    (133.88, -23.70, "Alice Springs", ["Landcare country: 8 areas mapped", "from 124 weed records."], "start"),
]


def build(name, w, sea, base_px, quality, notes, sizes):
    k = w / land.W
    map_h = land.H * k
    h = round(sea + map_h)
    cols, rows, years, sheets = fire.sheets()
    n, loop = len(years), len(years) * SECONDS_PER_YEAR
    burnt = fire.share_burnt()
    pad, big, lead, note, digits = (sizes[s] for s in ("pad", "name", "lead", "note", "year"))

    css = f"""
.y{{visibility:hidden;animation:y {loop}s steps(1) infinite}}
@keyframes y{{0%{{visibility:visible}}{100 / n:.4f}%{{visibility:hidden}}}}
.m{{animation:m {SECONDS_PER_YEAR}s steps(12) infinite}}
@keyframes m{{to{{transform:translateY(-{(rows + fire.GUTTER) * 12}px)}}}}
.t{{animation:t {SECONDS_PER_YEAR}s steps(12) infinite}}
@keyframes t{{to{{transform:translateX({sizes['month'] * 12}px)}}}}
@media (prefers-reduced-motion:reduce){{.y,.m,.t{{animation:none}}.still{{visibility:visible}}.still .m{{transform:translateY(-{(rows + fire.GUTTER) * 8}px)}}.t{{transform:translateX({sizes['month'] * 8}px)}}}}
"""
    out = [f'<rect width="{w}" height="{h}" fill="rgb({",".join(str(round(c * 0.8 * 255)) for c in land.SEA)})"/>',
           f'<image y="{sea}" width="{w}" height="{map_h:.1f}" preserveAspectRatio="none" '
           f'href="{land.webp(land.dusk(), (base_px, round(base_px * land.H / land.W)), quality)}"/>']

    # fire
    for i, (year, sheet) in enumerate(zip(years, sheets)):
        still = " still" if year == 2011 else ""
        out.append(f'<g class="y{still}" style="animation-delay:{i * SECONDS_PER_YEAR}s">'
                   f'<svg y="{sea}" width="{w}" height="{map_h:.1f}" viewBox="0 0 {cols} {rows}" preserveAspectRatio="none">'
                   f'<image class="m" width="{cols}" height="{(rows + fire.GUTTER) * 12}" href="{sheet}"/></svg></g>')

    # the ground darkens under the annual record
    out.append(f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{DARK}" stop-opacity="0"/>'
               f'<stop offset=".7" stop-color="{DARK}" stop-opacity=".78"/><stop offset="1" stop-color="{DARK}" stop-opacity=".9"/></linearGradient></defs>'
               f'<rect y="{h - sizes["ground"]}" width="{w}" height="{sizes["ground"]}" fill="url(#g)"/>')

    # name, on the Arafura Sea
    size = big * (w - 2 * pad) / width("Harsh Rastogi", big, 700, -.028)
    base = sizes["name_y"]
    out.append(text("Harsh Rastogi", pad - size * .06, base, size, CREAM, 700, track=-.028))
    for i, line in enumerate(sizes["lines"]):
        out.append(text(line, pad, base + lead * (1.75 + i * 1.3), lead, SOFT, 400))

    # places
    for lon, lat, place, lines, _ in NOTES:
        x, y = (v * k for v in land.project(lon, lat))
        y += sea
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{note * .22:.1f}" fill="{CREAM}" stroke="{DARK}" stroke-opacity=".6" stroke-width="{note * .12:.1f}"/>')
        out.append(text(place, x + note * .65, y + note * .34, note * 1.08, CREAM, 700, halo=DARK))
        if notes:
            for i, line in enumerate(lines):
                out.append(text(line, x + note * .65, y + note * (1.62 + i * 1.22), note, CREAM, 400, halo=DARK))

    # the year, on the Gulf of Carpentaria
    gx, gy = (v * k for v in land.project(*sizes["gulf"]))
    gy += sea
    for i, year in enumerate(years):
        still = " still" if year == 2011 else ""
        out.append(f'<g class="y{still}" style="animation-delay:{i * SECONDS_PER_YEAR}s">{text(str(year), gx, gy, digits, CREAM, 700, track=-.02)}</g>')
    mw = sizes["month"]
    if mw < 9:                                   # too small to letter on a phone
        out.append(f'<rect x="{gx + mw * .1:.1f}" y="{gy + mw * 2.1:.1f}" width="{mw * 11.8:.1f}" height="{mw * .2:.1f}" fill="{CREAM}" fill-opacity=".3"/>')
    for i, letter in enumerate("JFMAMJJASOND" if mw >= 9 else ""):
        out.append(text(letter, gx + mw * (i + .5), gy + mw * 1.75, mw * 1.02, SOFT, 600, "middle"))
    out.append(f'<rect class="t" x="{gx + mw * .1:.1f}" y="{gy + mw * 2.1:.1f}" width="{mw * .8:.1f}" height="{mw * .2:.1f}" fill="#ffb050"/>')

    # share of the Territory burned, every year on record
    left, right, foot = pad, w - pad, h - sizes["foot"]
    step = (right - left) / n
    tall = sizes["bars"] / max(sum(v) for v in burnt.values())
    for i, year in enumerate(years):
        early, late = burnt[year]
        x, bw = left + i * step + step * .14, step * .72
        still = " still" if year == 2011 else ""
        shape = lambda fill_e, fill_l: (f'<rect x="{x:.1f}" y="{foot - late * tall:.1f}" width="{bw:.1f}" height="{late * tall:.1f}" fill="{fill_l}"/>'
                                        f'<rect x="{x:.1f}" y="{foot - (late + early) * tall:.1f}" width="{bw:.1f}" height="{early * tall - 1:.1f}" fill="{fill_e}"/>')
        out.append(shape("#a98c55", "#8f4526"))
        out.append(f'<g class="y{still}" style="animation-delay:{i * SECONDS_PER_YEAR}s">{shape("#ffde8c", "#ff8022")}'
                   + text(f"{early + late:.0f}%", x + bw / 2, foot - (late + early) * tall - note * .45, note * 1.05, CREAM, 700, "middle", halo=DARK) + "</g>")
    cap = sizes["caption"]
    out.append(text(str(years[0]), left + step * .14, foot + cap * 1.45, cap, SOFT))
    out.append(text(str(years[-1]), right - step * .14, foot + cap * 1.45, cap, SOFT, anchor="end"))
    for i, line in enumerate(sizes["legend"]):
        out.append(text(line, w / 2, foot + cap * (1.45 + i * 1.35), cap, SOFT, anchor="middle"))

    title = "Harsh Rastogi, environmental data scientist in Darwin"
    desc = ("Satellite image of the Northern Territory from the coast to the desert. Every mapped fire from 2000 to 2025 "
            "burns across it month by month.")
    sources.write(name, f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
                        f'aria-labelledby="a b"><title id="a">{title}</title><desc id="b">{desc}</desc><style>{css}</style>{"".join(out)}</svg>')


def wide():
    build("territory.svg", 846, 172, 1692, 80, True, dict(
        pad=44, name=120, name_y=112, lead=21, lines=["Environmental data scientist, Darwin"], note=14.5, year=62, month=11.6,
        gulf=(136.12, -15.05), ground=330, foot=58, bars=104, caption=13.5,
        legend=["Share of the Territory burned each year, before and after 31 July"]))


def narrow():
    build("territory-narrow.svg", 400, 100, 900, 74, False, dict(
        pad=20, name=58, name_y=58, lead=15.5, lines=["Environmental data scientist, Darwin"], note=12.5, year=33, month=6.6,
        gulf=(135.75, -14.95), ground=250, foot=52, bars=74, caption=11.5,
        legend=["Share of the Territory burned", "each year, before and after 31 July"]))
