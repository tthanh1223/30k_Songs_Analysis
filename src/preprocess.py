"""Derived columns and filters shared by the analysis questions (Q1-Q6).

load.py reads the data and sets the row unit; this module adds columns and removes rows.
Decisions come from 01a (2.2) and 01b (2.3, 2.6). Steps used by only one question
stay in that question's notebook.

Usage (notebooks/ is the working directory):

    import sys; sys.path.append('..')
    from src.load import load_tracks
    from src import preprocess as pp

    tracks = pp.add_duration_min(load_tracks())
    tracks = pp.flag_variant(tracks)
    tracks_d6 = pp.drop_zero_popularity(tracks)     # robustness check (D6)

Every function returns a new DataFrame and never changes its input.
Filters print the row count before and after.
"""
import pandas as pd

# Keywords in track_name (lower case), same as 01b section 2.3.
# Checked in this order: a "Remix / Radio Edit" counts as remix.
VARIANT_PATTERNS = {
    "remix": r"remix",
    "remaster": r"remaster",
    "live": r"(?:-|\()\s*live\b",      # '- Live' / '(Live ...', not 'alive' or 'live forever'
    "edit": r"\bedit\b",               # Radio Edit, Single Edit, ...
    "acoustic": r"acoustic",
}
FEAT_PATTERN = r"\bfeat\b|\bft\.|\(with "


def _report(step: str, before: int, after: int, verbose: bool) -> None:
    if verbose:
        print(f"{step}: {before:,} -> {after:,} rows (removed {before - after:,})")


# ---------- derived columns ----------

def add_duration_min(d: pd.DataFrame) -> pd.DataFrame:
    """duration_min = duration_ms / 60000."""
    return d.assign(duration_min=d["duration_ms"] / 60000)


def add_decade(d: pd.DataFrame) -> pd.DataFrame:
    """decade = 1960, 1970, ... from release_year."""
    return d.assign(decade=d["release_year"] // 10 * 10)


def add_period(d: pd.DataFrame, bins: list, labels: list, col: str = "period") -> pd.DataFrame:
    """Release-year groups with pd.cut (right-closed): bins=[1950, 1989, 1999] -> (1950, 1989], (1989, 1999]."""
    return d.assign(**{col: pd.cut(d["release_year"], bins=bins, labels=labels)})


def flag_variant(d: pd.DataFrame) -> pd.DataFrame:
    """Columns from track_name keywords (missing names count as no keyword):
    - variant_type: first matching type in VARIANT_PATTERNS, or 'original'
    - is_variant: variant_type != 'original'
    - has_feat: feat. / ft. / (with ...) in the name; kept apart, a featured artist is not a new version
    """
    name = d["track_name"].fillna("").str.lower()
    vtype = pd.Series("original", index=d.index)
    for label, pat in reversed(list(VARIANT_PATTERNS.items())):   # earlier patterns win
        vtype = vtype.mask(name.str.contains(pat, regex=True), label)
    return d.assign(
        variant_type=pd.Categorical(vtype, categories=["original"] + list(VARIANT_PATTERNS)),
        is_variant=vtype != "original",
        has_feat=name.str.contains(FEAT_PATTERN, regex=True),
    )


# ---------- filters ----------

def drop_short(d: pd.DataFrame, min_minutes: float = 1.0, verbose: bool = True) -> pd.DataFrame:
    """Drop tracks shorter than min_minutes (intros, skits; 01a 2.2)."""
    dur = d["duration_ms"] / 60000
    out = d[dur >= min_minutes]
    _report(f"drop_short (< {min_minutes} min)", len(d), len(out), verbose)
    return out


def drop_zero_popularity(d: pd.DataFrame, verbose: bool = True) -> pd.DataFrame:
    """Drop track_popularity == 0. Robustness check only (01b 2.6, item 4), not the main analysis."""
    out = d[d["track_popularity"] > 0]
    _report("drop_zero_popularity", len(d), len(out), verbose)
    return out


def drop_missing_meta(d: pd.DataFrame, verbose: bool = True) -> pd.DataFrame:
    """Drop rows without track_name or track_artist (5 rows in the raw data; 01b 2.4)."""
    out = d.dropna(subset=["track_name", "track_artist"])
    _report("drop_missing_meta", len(d), len(out), verbose)
    return out


def drop_variants(d: pd.DataFrame, verbose: bool = True) -> pd.DataFrame:
    """Keep only rows whose track_name has no variant keyword (feat. does not count)."""
    if "is_variant" not in d:
        d = flag_variant(d)
    out = d[~d["is_variant"]]
    _report("drop_variants", len(d), len(out), verbose)
    return out
