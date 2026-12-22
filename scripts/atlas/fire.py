"""Twenty-six years of fire, one frame a month, from the PYRANTIS atlas.

Each 0.05 degree cell carries the month it burned. A cell flares along the fire
front, cools to an ember, stays as a scar through the dry and fades in the wet.
"""
import base64
import functools
import io
import json
from multiprocessing import Pool

import numpy as np
from PIL import Image
from scipy import ndimage as nd

from . import land, sources

GUTTER = 3          # empty rows between frames, so scaling never bleeds one into the next
MONTH = {**{str(i): i for i in range(10)}, ":": 10, ";": 11, "<": 12}
PALETTE = np.array([
    (0, 0, 0, 0),
    (255, 222, 140, 245),    # front
    (255, 128, 34, 205),     # behind the front
    (214, 66, 20, 170),      # interior of a very large fire
    (120, 26, 10, 150),      # ember, a month on
    (12, 7, 6, 116), (12, 7, 6, 74), (12, 7, 6, 34),   # scar, fading
], np.uint8)


@functools.lru_cache(None)
def atlas():
    with open(sources.FIRE, encoding="utf-8") as fh:
        page = fh.read()
    start = page.index(">", page.index('id="atlas-data"')) + 1
    return json.loads(page[start:page.index("</script>", start)])


def _encode(sheet):
    buf = io.BytesIO()
    Image.fromarray(PALETTE[sheet]).save(buf, "WEBP", lossless=True, quality=60, method=4)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()


def sheets():
    """(columns, rows, years, one 12-frame sheet per year)."""
    d = atlas()
    grid = d["grid"]
    rows, cols, cell = grid["rows"], grid["cols"], grid["cell"]
    months = np.array([[MONTH.get(c, 0) for c in d["monthGrid"][str(y)]] for y in d["years"]])
    months = months.reshape(len(d["years"]), rows, cols)

    # the source grid is in degrees; resample its rows to the map projection
    px = cell / 360 * land.SPAN * land.SCALE
    out_rows = round(land.H / px)
    source = np.array([int((grid["latTop"] - land.latitude((r + 0.5) * px)) // cell) for r in range(out_rows)])
    ok = (source >= 0) & (source < rows)

    pitch = out_rows + GUTTER
    box = np.ones((3, 3))
    last = np.full((rows, cols), -99)
    out = []
    for i in range(len(months)):
        sheet = np.zeros((12 * pitch, cols), np.uint8)
        for m in range(12):
            now = i * 12 + m
            last[months[i] == m + 1] = now
            age = now - last
            f = np.zeros((rows, cols), np.uint8)
            burning = age == 0
            inner = nd.binary_erosion(burning, box)
            f[burning] = 1
            f[inner] = 2
            f[nd.binary_erosion(inner, box, iterations=2)] = 3
            f[age == 1] = 4
            f[(age >= 2) & (age <= 5)] = 5
            f[(age >= 6) & (age <= 7)] = 6
            f[(age >= 8) & (age <= 9)] = 7
            sheet[m * pitch:m * pitch + out_rows][ok] = f[source[ok]]
        out.append(sheet)
    with Pool(4) as pool:
        return cols, out_rows, d["years"], pool.map(_encode, out)


def share_burnt():
    """Percent of the Territory burned each year: {year: (early, late)}."""
    return {int(y): (v["early"], v["late"]) for y, v in atlas()["annual"].items()}
