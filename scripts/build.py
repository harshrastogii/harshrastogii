"""Rebuilds the artwork on the profile.

    pip install numpy pillow scipy pandas pyarrow fonttools brotli uharfbuzz
    python scripts/build.py

Needs these repositories cloned next to this one (or PROFILE_SOURCES set):
reachnt, pyrantis, bushmetrics, underlink-nt, roadstate. The contributions chart
is separate: render_pulse.py redraws it every day with the standard library.
"""
from atlas import alphabet, plates, poster

if __name__ == "__main__":
    alphabet.export()
    poster.wide()
    poster.narrow()
    plates.underlink()
    plates.reachnt()
    plates.bushmetrics()
    plates.roadstate()
    plates.narrow()
