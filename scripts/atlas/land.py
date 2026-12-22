"""The Territory from Landsat, in Web Mercator, cropped to the NT's own borders."""
import base64
import functools
import io
import json
import math
import re

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

from . import sources

ZOOM = 9
SPAN = 2 ** ZOOM * 256
WEST, EAST, NORTH, SOUTH = 129.0, 138.0, -10.62, -26.0
W = 1692                                   # retina width of the image
SEA = np.array([12, 30, 46], np.float32) / 255


def _mx(lon):
    return (lon + 180) / 360 * SPAN


def _my(lat):
    return (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * SPAN


SCALE = W / (_mx(EAST) - _mx(WEST))
H = round((_my(SOUTH) - _my(NORTH)) * SCALE)


def project(lon, lat):
    """Longitude, latitude to pixels in the W x H image."""
    return (_mx(lon) - _mx(WEST)) * SCALE, (_my(lat) - _my(NORTH)) * SCALE


def latitude(y):
    return math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y / SCALE + _my(NORTH)) / SPAN))))


def rings(geometry):
    if geometry["type"] == "GeometryCollection":
        for part in geometry["geometries"]:
            yield from rings(part)
    elif geometry["type"] == "MultiPolygon":
        yield from geometry["coordinates"]
    elif geometry["type"] == "Polygon":
        yield geometry["coordinates"]


def mask(features, size=(W, H)):
    """Rasterise GeoJSON features, holes included."""
    kx, ky = size[0] / W, size[1] / H
    img = Image.new("L", size, 0)
    for f in features:
        for poly in rings(f["geometry"]):
            part = Image.new("L", size, 0)
            d = ImageDraw.Draw(part)
            for i, ring in enumerate(poly):
                pts = [(x * kx, y * ky) for x, y in (project(*c[:2]) for c in ring)]
                if len(pts) > 2:
                    d.polygon(pts, fill=0 if i else 255)
            img.paste(255, mask=part)
    return np.asarray(img) > 127


@functools.lru_cache(None)
def territory():
    with open(f"{sources.BUSH}/bioregions.geojson", encoding="utf-8") as fh:
        return nd.binary_closing(mask(json.load(fh)["features"]), iterations=3)


@functools.lru_cache(None)
def imagery():
    """The raw mosaic, cropped and scaled, as floats 0..1."""
    with open(f"{sources.TILES}/dea_z{ZOOM}.js", encoding="utf-8") as fh:
        tiles = json.loads(re.search(r"DEA_TILES\[\d+\]=(\{.*?\})", fh.read(), re.S)[1])
    keys = [tuple(map(int, k.split("/"))) for k in tiles]
    x0, y0 = min(k[0] for k in keys), min(k[1] for k in keys)
    x1, y1 = max(k[0] for k in keys), max(k[1] for k in keys)
    big = Image.new("RGB", ((x1 - x0 + 1) * 256, (y1 - y0 + 1) * 256))
    for (x, y), data in zip(keys, tiles.values()):
        big.paste(Image.open(io.BytesIO(base64.b64decode(data))), ((x - x0) * 256, (y - y0) * 256))
    box = (_mx(WEST) - x0 * 256, _my(NORTH) - y0 * 256, _mx(EAST) - x0 * 256, _my(SOUTH) - y0 * 256)
    return np.asarray(big.crop(tuple(map(round, box))).resize((W, H), Image.LANCZOS), np.float32) / 255


def graded(brightness, contrast, saturation=1.12):
    a = imagery()
    grey = a.mean(2, keepdims=True)
    a = np.clip(grey + (a - grey) * saturation, 0, 1) ** 0.92
    return np.clip(a * (brightness + contrast * a), 0, 1)


def dusk():
    """Dusk grade, with the open sea settled to one colour so scene seams vanish."""
    a = graded(0.84, 0.26)
    t = np.clip((nd.distance_transform_edt(~territory()) - 6) / 62, 0, 1)
    t = (t * t * (3 - 2 * t))[..., None]
    return a * (1 - t) + SEA * 0.8 * t


def webp(arr, size=None, quality=78):
    img = Image.fromarray((np.clip(arr, 0, 1) * 255).astype("uint8"))
    if size:
        img = img.resize(size, Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "WEBP", quality=quality, method=5)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
