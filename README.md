# Mapping the audiovisual, animation and video game industries of the Pacific Alliance

Code and aggregated data behind the firm and actor mapping of the IDB study of the audiovisual, animation and video game industries in Chile, Colombia, Mexico and Peru (2025–2026). Author of the mapping: **Felipe Mujica Cominetti** (project director).

**Authorship note.** I designed the classification funnel and ran the original Jupyter notebooks on the national registries of Chile, Colombia, Mexico and Peru. This repository is a cleaned, AI-assisted reproduction built from those notebooks (with Claude as coding assistant): it generalizes the funnel, publishes only aggregated counts and rebuilds the chart presented in Mexico City.

![Identified actors by country, sector and value-chain stage](figures/value_chain_bubbles.png)

## What the mapping did

| Step | Sources | Result |
|---|---|---|
| 1. Registered firms | Chile SII, Colombia RUES, Mexico DENUE (INEGI), Peru RENCA and SUNAT. More than 9.5 million records screened | 18,983 registered firms |
| 2. Identified actors | Public repositories, databases and directories, classified by sub-sector and value-chain stage | 4,098 actors; 3,364 with an active online presence; 64 operating in more than one Pacific Alliance country |

The national registries were too large for spreadsheet tools (Colombia alone has about 2.3 million records), so they were processed in Python (pandas) in Jupyter notebooks, one per country, with a common **classification funnel** (`src/funnel.py`):

1. **Direct route**: any of the firm's activity codes is an audiovisual ISIC Rev. 4 class (5911–5914). Software (6201) is not a direct route: video game studios registered there enter only through step 2, which keeps out thousands of generic IT firms (the *strict filter*). National codes (SCIAN in Mexico, six-digit SII codes in Chile) are mapped to ISIC first.
2. **Semantic rescue**: firms registered under other codes are kept if their name contains a sector keyword (FILM, ANIMACIÓN, VIDEOJUEGOS, GAMES...).
3. **False-friend purge**: rescued firms are dropped when their main code is on a blacklist (car-window "films", TV repair, toy retail, cable TV...).

Applying the same funnel in all four countries keeps the counts comparable, although sources differ: DENUE records physical establishments and misses digital firms without premises, and in Peru only a partial SUNAT register was available.

## Repository

```
data/actors_by_country_sector_stage.csv   aggregated counts behind the chart
data/registered_firms_by_country.csv      registered firms and actors by country
src/funnel.py                             classification funnel (generic version)
src/plot_value_chain.py                   reproduces the figure
tests/test_funnel.py                      tests on synthetic firms
figures/                                  PNG and SVG output
```

```bash
pip install -r requirements.txt
python src/plot_value_chain.py
pytest tests
```

## Data note

Only aggregated counts are published here. Firm-level directories (names, tax IDs, contacts) stay with the study and are not included.
