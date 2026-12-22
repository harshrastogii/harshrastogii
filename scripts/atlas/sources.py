"""Where the artwork's data comes from.

Everything on the profile is drawn from Harsh's own project repositories, cloned
beside this one. Set PROFILE_SOURCES to point somewhere else.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOME = os.environ.get("PROFILE_SOURCES", os.path.dirname(ROOT))
WORK = os.environ.get("PROFILE_WORK", os.path.join(ROOT, ".work"))
ASSETS = os.path.join(ROOT, "assets")

FONT = os.path.join(ROOT, "scripts", "atlas", "overpass.woff2")
TILES = os.path.join(HOME, "reachnt", "web", "tiles")              # Landsat geomedian 2024, CC BY 4.0
FIRE = os.path.join(HOME, "pyrantis", "_site", "index.html")       # NAFI burnt area by month
BUSH = os.path.join(HOME, "bushmetrics", "backend", "app_data")    # CAPAD 2024, IBRA v7
TERRAIN = os.path.join(HOME, "underlink-nt", "web", "data", "terrain3d")
REPAIRS = os.path.join(HOME, "reachnt", "outputs")
CLOSURES = os.path.join(HOME, "roadstate", "data", "closure_register_2014_2025.csv")


def write(name, data):
    path = os.path.join(ASSETS, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data if isinstance(data, bytes) else data.encode())
    print(f"assets/{name}  {os.path.getsize(path) / 1024:.0f} KB")
