"""Download the prices and the interest rate series into data/raw/.

Two free public sources, no API keys:
  prices  Yahoo Finance via yfinance, adjusted close (splits and dividends included)
  rates   the 10-year Treasury yield, FRED series DGS10, in percent per year
"""
import pandas as pd
import os
import yfinance as yf

# Eight large caps from different industries, plus the S&P 500 ETF as a reference.
HOLDINGS = ["JPM", "AAPL", "MSFT", "JNJ", "XOM", "WMT", "KO", "CAT"]
BENCHMARK = "SPY"

START = "2021-12-15"
END = "2026-12-12"  # yfinance end date is exclusive, so the last close is 2026-12-11
YIELD_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10"


def main():
    os.makedirs("data/raw", exist_ok=True)
    prices = yf.download(
        HOLDINGS + [BENCHMARK], start=START, end=END, auto_adjust=True, progress=False
    )["Close"]
    prices = prices.dropna()  # keep only days every ticker traded
    prices.to_csv("data/raw/prices.csv")

    yields = pd.read_csv(YIELD_URL, na_values=".")  # date, DGS10
    yields.to_csv("data/raw/yield_10y.csv", index=False)

    print(f"prices: {len(prices)} trading days, {prices.index[0].date()} to {prices.index[-1].date()}")
    print(f"tickers: {', '.join(prices.columns)}")
    clean = yields["DGS10"].dropna()
    print(f"10-year yield: {clean.iloc[0]:.2f}% to {clean.iloc[-1]:.2f}%")


if __name__ == "__main__":
    main()
