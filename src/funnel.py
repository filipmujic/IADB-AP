"""Classification funnel used to identify audiovisual, animation and video game
firms in national business registries (Chile SII, Colombia RUES, Mexico DENUE,
Peru SUNAT).

Three steps, applied the same way in every country so results are comparable:
1. Direct route: any of the firm's activity codes is an audiovisual ISIC Rev. 4
   class (5911-5914).
2. Semantic rescue: the firm's legal or trade name contains a sector keyword,
   which catches firms registered under generic codes (e.g. software, advertising).
3. False-friend purge: firms rescued by name are dropped if their main activity
   code is on a blacklist ("TV" repair shops, window "films", toy retail...).

This is a cleaned, generic version of the per-country notebooks. National codes
(SCIAN in Mexico, SII six-digit codes in Chile) are first mapped to ISIC Rev. 4.
"""
from __future__ import annotations

import re

import pandas as pd

# ISIC Rev. 4: 5911 production, 5912 post-production, 5913 distribution,
# 5914 exhibition. Software (6201) is NOT a direct route: video game studios
# registered there are kept only if their name matches (strict filter), which
# drops thousands of generic IT firms.
DIRECT_CODES = {"5911", "5912", "5913", "5914"}

KEYWORDS = re.compile(
    r"\b(AUDIOVISUAL|FILMS?|VIDEOJUEGOS|VIDEOGAMES|ANIMACI[OÓ]N|ANIMATION|"
    r"POSTPRODUCCI[OÓ]N|CINE|TELEVISI[OÓ]N|TV|GAMES)\b"
)

# Codes whose firms match the keywords for the wrong reason.
FALSE_FRIEND_CODES = {
    "4530", "4330",          # car window films, building finishing
    "4762", "4764", "4769",  # toy and game retail
    "6110", "6120", "6190",  # cable TV and telecoms
    "9521", "9529",          # TV and electronics repair
    "2221", "2229",          # plastic and stretch film manufacturing
}


def normalize_code(code) -> str:
    """Return the 4-digit ISIC class from a raw code ('591100', 5911.0, ' 5911')."""
    digits = re.sub(r"\D", "", str(code).replace(".0", ""))
    return digits[:4]


def classify(df: pd.DataFrame, code_col: str = "isic", name_col: str = "name") -> pd.DataFrame:
    """Add a `route` column: 'direct', 'rescued', 'purged' or None (not in scope)."""
    out = df.copy()
    isic = out[code_col].map(normalize_code)
    names = out[name_col].fillna("").str.upper()

    direct = isic.isin(DIRECT_CODES)
    by_name = names.str.contains(KEYWORDS) & ~direct
    purged = by_name & isic.isin(FALSE_FRIEND_CODES)

    out["route"] = None
    out.loc[direct, "route"] = "direct"
    out.loc[by_name & ~purged, "route"] = "rescued"
    out.loc[purged, "route"] = "purged"
    return out


def in_scope(df: pd.DataFrame, **kwargs) -> pd.DataFrame:
    """Firms kept by the funnel (direct + rescued)."""
    c = classify(df, **kwargs)
    return c[c["route"].isin(["direct", "rescued"])]
