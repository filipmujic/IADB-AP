"""Bubble matrix: identified actors by country, sector and value-chain stage.

Reproduces the chart presented in Mexico City (Dec 2026) for the IDB study of
the audiovisual, animation and video game industries in the Pacific Alliance.
Usage: python src/plot_value_chain.py  ->  figures/value_chain_bubbles.(png|svg)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INK, MUTED, GRID = "#1a1a1a", "#6b6b6b", "#dcdcdc"
MARK = "#5b1a2e"  # one hue: stage is already encoded by position

SECTORS = ["Film and TV", "Animation", "Video games"]
STAGES = ["Creation or development", "Distribution, exhibition or publishing", "Support"]
STAGE_LABELS = ["Creation /\ndevelopment", "Distribution,\nexhibition,\npublishing", "Support"]
COUNTRIES = ["Chile", "Colombia", "Mexico", "Peru"]


def main():
    df = pd.read_csv(ROOT / "data" / "actors_by_country_sector_stage.csv")
    vmax = df["actors"].max()
    area = lambda n: 1300 * n / vmax  # bubble AREA proportional to count

    fig, axes = plt.subplots(1, 3, figsize=(12, 5.2), sharey=True)
    for ax, sector in zip(axes, SECTORS):
        d = df[df["sector"] == sector]
        for i, stage in enumerate(STAGES):
            for j, country in enumerate(COUNTRIES):
                n = int(d[(d["stage"] == stage) & (d["country"] == country)]["actors"].iloc[0])
                y = len(COUNTRIES) - 1 - j
                if n > 0:
                    ax.scatter(i, y, s=max(area(n), 12), color=MARK, edgecolor="white", linewidth=1.5, zorder=3)
                else:
                    ax.plot([i - 0.08, i + 0.08], [y, y], color=MUTED, lw=1.5)
                ax.text(i, y - 0.44, f"{n:,}", ha="center", va="center", fontsize=9, color=INK, fontweight="bold")
        ax.set_title(sector, loc="left", fontsize=13, fontweight="bold", color=INK, pad=48)
        ax.set_xticks(range(3))
        ax.set_xticklabels(STAGE_LABELS, fontsize=8.5, color=MUTED)
        ax.xaxis.tick_top()
        ax.set_xlim(-0.6, 2.6)
        ax.set_ylim(-0.75, len(COUNTRIES) - 0.4)
        for y in range(len(COUNTRIES)):
            ax.axhline(y - 0.6, color=GRID, lw=0.8, zorder=0)
        ax.tick_params(length=0)
        for s in ax.spines.values():
            s.set_visible(False)
    axes[0].set_yticks(range(len(COUNTRIES)))
    axes[0].set_yticklabels(COUNTRIES[::-1], fontsize=11, color=INK)

    fig.suptitle("Identified actors by country, sector and value-chain stage",
                 x=0.01, ha="left", fontsize=15, fontweight="bold", color=INK)
    fig.text(0.01, 0.895, "Nearly 9 in 10 actors are in creation or development; few take content to market.",
             fontsize=10.5, color=MUTED)
    fig.text(0.01, 0.015, "Bubble area proportional to number of actors; dash = none. n = 4,098 actors. "
             "Source: IDB study of the audiovisual, animation and video game industries in the Pacific Alliance (2026); "
             "mapping by F. Mujica Cominetti.", fontsize=7.5, color=MUTED)
    fig.subplots_adjust(left=0.08, right=0.99, top=0.68, bottom=0.07, wspace=0.08)
    out = ROOT / "figures"
    out.mkdir(exist_ok=True)
    fig.savefig(out / "value_chain_bubbles.png", dpi=200)
    fig.savefig(out / "value_chain_bubbles.svg")


if __name__ == "__main__":
    main()
