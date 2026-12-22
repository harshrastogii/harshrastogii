"""Underlink's plate: a radio chain across the real West MacDonnell Ranges.

The terrain and imagery are real. The towers are illustrative, as they are on the
Underlink site, and heights are drawn at 3.6 times true scale.
"""
import functools
import json

import numpy as np
from PIL import Image
from scipy import ndimage as nd

from . import sources

LIFT = 3.6


@functools.lru_cache(None)
def scene():
    with open(f"{sources.TERRAIN}/meta.json", encoding="utf-8") as fh:
        meta = json.load(fh)
    nx, ny = meta["grid"]
    raw = np.fromfile(f"{sources.TERRAIN}/height.bin", "<u2").reshape(ny, nx).astype(np.float32)
    lo, hi = meta["elev_min"], meta["elev_max"]
    if raw.max() > hi * 1.5:
        raw = lo + raw / 65535 * (hi - lo)
    colour = Image.open(f"{sources.TERRAIN}/imagery.jpg").convert("RGB")
    return meta, raw, np.asarray(colour, np.float32) / 255


class Camera:
    """Pinhole camera south of the block, looking north along the grid's rows."""

    def __init__(self, width, height, back=44000, up=25500, focal=0.945, top=-0.70):
        self.w, self.h = width, height
        self.back, self.up, self.f = back, up, focal * width
        self.horizon = top * height
        self.meta, self.z, self.rgb = scene()
        self.dx = self.meta["width_m"] / (self.z.shape[1] - 1)
        self.dy = self.meta["depth_m"] / (self.z.shape[0] - 1)
        self.floor = self.meta["elev_min"]

    def point(self, gx, gy, up=0.0):
        """Grid position to screen, `up` metres above the drawn surface."""
        z = nd.map_coordinates(self.z, [[gy], [gx]], order=1)[0]
        X = (gx - (self.z.shape[1] - 1) / 2) * self.dx
        D = (self.z.shape[0] - 1 - gy) * self.dy + self.back
        Y = (z - self.floor) * LIFT + up
        return float(self.w / 2 + X / D * self.f), float(self.horizon - (Y - self.up) / D * self.f)

    def render(self, ground):
        ny, nx = self.z.shape
        gy, gx = np.gradient(nd.gaussian_filter(self.z, 0.6) * LIFT * 0.62, self.dy, self.dx)
        normal = np.dstack([-gx, gy, np.ones_like(gx)])
        normal /= np.linalg.norm(normal, axis=2, keepdims=True)
        sun = np.array([-0.80, 0.30, 0.46])          # low, from the west
        light = np.clip((normal * (sun / np.linalg.norm(sun))).sum(2), 0, 1)

        out = np.tile(np.asarray(ground, np.float32), (self.h, self.w, 1))
        cols, rows = np.arange(self.w), np.arange(self.h)[:, None]
        lowest = np.full(self.w, self.h, np.int32)
        ih, iw = self.rgb.shape[:2]

        # the cut face at the front of the block
        u = (cols - self.w / 2) / self.f * self.back / self.dx + (nx - 1) / 2
        inside = (u >= 0) & (u <= nx - 1)
        z = nd.map_coordinates(self.z, [np.full(self.w, ny - 1), np.clip(u, 0, nx - 1)], order=1)
        lip = self.horizon - ((z - self.floor) * LIFT - self.up) / self.back * self.f
        base = self.horizon + (self.up + 1500) / self.back * self.f
        t = np.clip((rows - lip[None]) / np.maximum(base - lip[None], 1), 0, 1)[..., None]
        face = np.array([0.50, 0.23, 0.13]) * (1 - t) + np.array([0.13, 0.08, 0.07]) * t
        band = 0.90 + 0.10 * np.sin((rows - lip[None] * 0.8) * 0.42)[..., None]
        sel = (rows >= lip[None]) & (rows <= base) & inside[None]
        out = np.where(sel[..., None], face * band, out)
        lowest = np.where(inside, np.minimum(lip, self.h).astype(np.int32), self.h)

        depth, far = float(self.back), self.back + self.meta["depth_m"]
        while depth < far:
            u = (cols - self.w / 2) / self.f * depth / self.dx + (nx - 1) / 2
            inside = (u >= 0) & (u <= nx - 1)
            v = np.full(self.w, ny - 1 - (depth - self.back) / self.dy)
            cu = np.clip(u, 0, nx - 1)
            z = nd.map_coordinates(self.z, [v, cu], order=1)
            top = (self.horizon - ((z - self.floor) * LIFT - self.up) / depth * self.f).astype(np.int32)
            top = np.where(inside, np.clip(top, 0, self.h), self.h)
            if (top < lowest).any():
                lum = nd.map_coordinates(light, [v, cu], order=1)
                px, py = cu / (nx - 1) * (iw - 1), v / (ny - 1) * (ih - 1)
                c = np.stack([nd.map_coordinates(self.rgb[..., i], [py, px], order=1) for i in range(3)], 1)
                c = np.clip(c * (0.30 + 1.75 * lum[:, None] * np.array([1.12, 0.95, 0.80])), 0, 1)
                start = np.where(lowest == self.h, top + 3, lowest)      # columns first met behind the front edge
                yy, xx = np.nonzero((rows >= top[None]) & (rows < start[None]))
                out[yy, xx] = c[xx]
                lowest = np.minimum(lowest, top)
            depth += 34.0
        return out
