"""How did these stocks behave when the market fell?

The unit of analysis is a market drawdown: a peak in the S&P 500, the low that
followed, and the day the index got back to the old peak. Inside each drawdown
we measure what each stock did, using plain arithmetic a reader can check:

  return in the drawdown   price at the S&P low / price at the S&P peak - 1
  downside capture         that return divided by the S&P's return. 0.60 means
                           the stock fell 60 cents for every dollar the index fell
  own drawdown             the stock's own worst fall from its own peak in the window
  recovery                 trading days from the market low until the stock was
                           back above where it stood at the market peak
  upside capture           average daily return on days the index rose, divided by
                           the index's average on those days (same idea for down days)

The rate backdrop is the 10-year Treasury yield (FRED DGS10) on the day the
market peaked and on the day it bottomed.
"""
import json
import os

import numpy as np
import pandas as pd

HOLDINGS = ["JPM", "AAPL", "MSFT", "JNJ", "XOM", "WMT", "KO", "CAT"]
BENCHMARK = "SPY"
TRADING_DAYS = 252
MIN_DEPTH = 0.08  # ignore wobbles shallower than 8% in the index


def load():
    prices = pd.read_csv("data/raw/prices.csv", index_col=0, parse_dates=True)
    yields = pd.read_csv("data/raw/yield_10y.csv", parse_dates=["observation_date"])
    yields = yields.set_index("observation_date")["DGS10"]
    yields = yields.reindex(prices.index.union(yields.index)).ffill().reindex(prices.index)
    return prices, yields


def equal_weight_portfolio(returns):
    """Equal weight, reset to 1/8 on the first trading day of each month, left to drift."""
    weights = pd.Series(1 / len(HOLDINGS), index=HOLDINGS)
    daily, last_month = [], None
    for date, row in returns[HOLDINGS].iterrows():
        if date.month != last_month:
            weights = pd.Series(1 / len(HOLDINGS), index=HOLDINGS)
            last_month = date.month
        daily.append(float((weights * row).sum()))
        weights = weights * (1 + row)
        weights = weights / weights.sum()
    return pd.Series(daily, index=returns.index, name="Portfolio")


def market_drawdowns(prices, min_depth=MIN_DEPTH):
    """Every peak-to-trough-to-recovery episode in the index deeper than min_depth."""
    index = prices[BENCHMARK]
    growth = index / index.cummax() - 1
    episodes, start, trough = [], None, None
    for date, drawdown in growth.items():
        if start is None and drawdown < 0:
            start, trough = date, date
        elif start is not None:
            if index[date] < index[trough]:
                trough = date
            if drawdown >= 0:
                depth = index[trough] / index[start] - 1
                if depth <= -min_depth:
                    episodes.append({"peak": start, "trough": trough, "recovered": date, "depth": float(depth)})
                start, trough = None, None
    if start is not None:  # still under water at the end of the window
        depth = index[trough] / index[start] - 1
        if depth <= -min_depth:
            episodes.append({"peak": start, "trough": trough, "recovered": None, "depth": float(depth)})
    return episodes


def episode_row(prices, name, episode):
    """What one stock did in the fall of a market drawdown, and in the rebound after it."""
    series = prices[name]
    peak, trough, recovered = episode["peak"], episode["trough"], episode["recovered"]
    fall = series[trough] / series[peak] - 1
    own = series.loc[peak:trough]
    after = series.loc[trough:]
    back = after[after >= series[peak]]
    row = {
        "decline": float(fall),
        "down_capture": float(fall / episode["depth"]),
        "own_drawdown": float((own / own.cummax() - 1).min()),
        "recovery_days": int(prices.index.get_loc(back.index[0]) - prices.index.get_loc(trough)) if len(back) else None,
    }
    if recovered is not None:  # the rebound from the index low to the index's old peak
        rebound = series[recovered] / series[trough] - 1
        index_rebound = prices[BENCHMARK][recovered] / prices[BENCHMARK][trough] - 1
        row["rebound"] = float(rebound)
        row["up_capture"] = float(rebound / index_rebound)
    return row


def main():
    os.makedirs("data/processed", exist_ok=True)
    prices, yields = load()
    returns = prices.pct_change().dropna()
    portfolio = equal_weight_portfolio(returns)

    episodes = sorted(market_drawdowns(prices), key=lambda e: e["peak"])  # oldest first
    for e in episodes:
        e["yield_at_peak"] = float(yields[e["peak"]])
        e["yield_at_trough"] = float(yields[e["trough"]])
        e["yield_change"] = round(e["yield_at_trough"] - e["yield_at_peak"], 2)
        e["index_days_down"] = int(len(prices.loc[e["peak"]:e["trough"]]))

    price_series = prices.copy()
    price_series["Portfolio"] = (1 + portfolio).cumprod() * prices[BENCHMARK].iloc[0]

    rows = {}
    for name in HOLDINGS + ["Portfolio", BENCHMARK]:
        row = {}
        for i, e in enumerate(episodes, start=1):
            for key, value in episode_row(price_series, name, e).items():
                row[f"ep{i}_{key}"] = value
        rows[name] = row
    episodes_table = pd.DataFrame(rows).T

    overall = pd.DataFrame({
        name: {
            "total_return": float((1 + (returns[name] if name != "Portfolio" else portfolio)).prod() - 1),
            "annual_return": float((1 + (returns[name] if name != "Portfolio" else portfolio)).prod() ** (TRADING_DAYS / len(returns)) - 1),
            "annual_volatility": float((returns[name] if name != "Portfolio" else portfolio).std() * np.sqrt(TRADING_DAYS)),
        }
        for name in HOLDINGS + ["Portfolio", BENCHMARK]
    }).T

    table = overall.join(episodes_table).round(4)
    table.to_csv("data/processed/downside_summary.csv")

    names = HOLDINGS + ["Portfolio"]
    rank_corr = float(table.loc[names, "ep1_down_capture"].rank().corr(table.loc[names, "ep2_down_capture"].rank()))

    metrics = {
        "window": {"first_day": str(prices.index[0].date()), "last_day": str(prices.index[-1].date()),
                   "trading_days": int(len(returns))},
        "episodes": [
            {"peak": str(e["peak"].date()), "trough": str(e["trough"].date()),
             "recovered": str(e["recovered"].date()) if e["recovered"] is not None else None,
             "index_depth": round(e["depth"], 4), "index_days_down": e["index_days_down"],
             "yield_at_peak": round(e["yield_at_peak"], 2), "yield_at_trough": round(e["yield_at_trough"], 2),
             "yield_change_points": e["yield_change"]}
            for e in episodes
        ],
        "table": table.to_dict(orient="index"),
        "down_capture_rank_correlation_ep1_ep2": round(rank_corr, 3),
        "index": {"days_up": int((returns[BENCHMARK] > 0).sum()), "days_down": int((returns[BENCHMARK] < 0).sum())},
    }
    with open("data/processed/metrics.json", "w") as f:
        json.dump(metrics, f, indent=1)

    pd.set_option("display.width", 250)
    print(table.to_string(float_format=lambda x: f"{x: .3f}"))
    print("\nepisodes:")
    for e in metrics["episodes"]:
        print(" ", e)


if __name__ == "__main__":
    main()
