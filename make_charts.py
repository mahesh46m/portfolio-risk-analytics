"""Draw the three charts in the README, from the files analyze.py writes."""
import json
import os

import matplotlib.pyplot as plt
import pandas as pd

INK = "#1b3a4b"
ACCENT = "#b5451b"
GREY = "#7c8b93"

HOLDINGS = ["JPM", "AAPL", "MSFT", "JNJ", "XOM", "WMT", "KO", "CAT"]
BENCHMARK = "SPY"


def load():
    prices = pd.read_csv("data/raw/prices.csv", index_col=0, parse_dates=True)
    table = pd.read_csv("data/processed/downside_summary.csv", index_col=0)
    metrics = json.load(open("data/processed/metrics.json"))
    return prices, table, metrics


def drawdown_map(prices, metrics):
    """The index drawdown, with the episodes this project measures marked on it."""
    index = prices[BENCHMARK]
    drawdown = (index / index.cummax() - 1) * 100
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.plot(drawdown.index, drawdown, color=INK, linewidth=1.4)
    ax.fill_between(drawdown.index, drawdown, 0, color=INK, alpha=0.08)
    for i, e in enumerate(metrics["episodes"], start=1):
        end = pd.Timestamp(e["recovered"]) if e["recovered"] else drawdown.index[-1]
        ax.axvspan(pd.Timestamp(e["peak"]), end, color=ACCENT, alpha=0.07)
        middle = pd.Timestamp(e["peak"]) + (end - pd.Timestamp(e["peak"])) / 2
        ax.annotate(f"{i}", (middle, -1.2), fontsize=10, color=ACCENT, ha="center", va="top",
                    bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="none", alpha=0.8))
    ax.set_title("S&P 500 drawdown, with the four down periods measured here")
    ax.set_ylabel("Percent below the previous peak")
    ax.grid(alpha=0.25)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig("charts/chart_1_drawdowns.png", dpi=150)
    plt.close(fig)


def stability_scatter(table, metrics):
    """Did the names that held up in the first drawdown hold up in the second?"""
    names = HOLDINGS + ["Portfolio"]
    fig, ax = plt.subplots(figsize=(6.8, 6.2))
    ax.plot([-2.4, 1.9], [-2.4, 1.9], color=GREY, linewidth=0.9, linestyle=":")
    ax.axhline(1.0, color=GREY, linewidth=0.7, alpha=0.6)
    ax.axvline(1.0, color=GREY, linewidth=0.7, alpha=0.6)
    for name in names:
        x, y = table.loc[name, "ep1_down_capture"], table.loc[name, "ep2_down_capture"]
        colour = ACCENT if name == "Portfolio" else INK
        size = 110 if name == "Portfolio" else 45
        ax.scatter(x, y, s=size, color=colour, zorder=3)
        label = "Equal-weight sleeve" if name == "Portfolio" else name
        offset = (-8, -14) if name == "Portfolio" else (6, 4)
        align = "right" if name == "Portfolio" else "left"
        ax.annotate(label, (x, y), fontsize=8, color=colour, xytext=offset, ha=align,
                    textcoords="offset points")
    ax.set_xlabel("Downside capture in the 2022 decline (1.0 = fell as much as the index)")
    ax.set_ylabel("Downside capture in the 2025 decline")
    ax.set_title(f"Same stocks, two drawdowns: rank correlation {metrics['down_capture_rank_correlation_ep1_ep2']:.2f}")
    ax.grid(alpha=0.2)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig("charts/chart_2_stability.png", dpi=150)
    plt.close(fig)


def tradeoff_scatter(table):
    """What protection cost: the fall they avoided against the rebound they gave up."""
    names = HOLDINGS + ["Portfolio"]
    fig, ax = plt.subplots(figsize=(7, 5.6))
    ax.axhline(1.0, color=GREY, linewidth=0.7, alpha=0.6)
    ax.axvline(1.0, color=GREY, linewidth=0.7, alpha=0.6)
    for name in names:
        x, y = table.loc[name, "ep1_down_capture"], table.loc[name, "ep1_up_capture"]
        colour = ACCENT if name == "Portfolio" else INK
        size = 110 if name == "Portfolio" else 45
        ax.scatter(x, y, s=size, color=colour, zorder=3)
        label = "Equal-weight sleeve" if name == "Portfolio" else name
        offset = (-8, -14) if name == "Portfolio" else (6, 4)
        align = "right" if name == "Portfolio" else "left"
        ax.annotate(label, (x, y), fontsize=8, color=colour, xytext=offset, ha=align,
                    textcoords="offset points")
    ax.set_xlabel("Share of the 2022 fall taken (lower is better)")
    ax.set_ylabel("Share of the rebound captured (higher is better)")
    ax.set_title("What protection cost in the 2022 cycle")
    ax.grid(alpha=0.2)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig("charts/chart_3_tradeoff.png", dpi=150)
    plt.close(fig)


def main():
    os.makedirs("charts", exist_ok=True)
    prices, table, metrics = load()
    drawdown_map(prices, metrics)
    stability_scatter(table, metrics)
    tradeoff_scatter(table)
    print("charts written to charts/")


if __name__ == "__main__":
    main()
