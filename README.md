# Portfolio Risk Analytics

Eight large-cap US stocks held in equal weight, measured against the S&P 500 over five years of real daily prices.

The point is not to find a winning strategy. It is to answer the three questions someone holding these positions actually asks. How much did I earn for the risk I carried? How bad did it get along the way, and for how long? And how much of the movement was the market moving underneath me rather than the names I picked?

**Data:** daily adjusted closes for JPM, AAPL, MSFT, JNJ, XOM, WMT, KO, CAT and the SPY ETF, from 16 December 2021 to 11 December 2026 (1,252 trading days), pulled from Yahoo Finance. Cash earns the 3-month Treasury bill rate (FRED series DTB3), so every return below is measured net of what cash paid. That rate is worth looking at directly: it was 0.05% when the window opened, averaged 3.95% across the five years, and was 4.26% at the end. Cash went from paying nothing to paying over 4%, which changes what counts as a good year.

## The result

| Series | Annual return | Annual volatility | Sharpe | Sortino | Max drawdown | Recovery | Beta vs SPY |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Equal-weight sleeve** | **19.1%** | **14.0%** | **1.03** | **1.52** | **-15.7%** | **51 days** | **0.66** |
| S&P 500 (SPY) | 10.0% | 17.5% | 0.40 | 0.58 | -24.5% | 294 days | 1.00 |
| CAT | 23.4% | 33.2% | 0.68 | 1.00 | -51.9% | not yet | 1.10 |
| XOM | 24.3% | 26.7% | 0.80 | 1.14 | -20.5% | 68 days | 0.34 |
| WMT | 22.3% | 22.7% | 0.83 | 1.16 | -25.7% | 248 days | 0.39 |
| JPM | 16.9% | 24.5% | 0.60 | 0.86 | -37.9% | 294 days | 0.87 |
| AAPL | 14.2% | 28.0% | 0.47 | 0.69 | -33.4% | 134 days | 1.13 |
| KO | 13.5% | 16.7% | 0.60 | 0.89 | -17.3% | 146 days | 0.22 |
| JNJ | 11.7% | 18.2% | 0.48 | 0.70 | -18.4% | 433 days | 0.16 |
| MSFT | 6.5% | 28.6% | 0.23 | 0.33 | -37.0% | 153 days | 1.11 |

Every figure is written to `data/processed/metrics.json` and `data/processed/performance_summary.csv` by the code in this repo.

## What was measured

- **Daily and cumulative return.** Simple day-over-day change in adjusted close, chained into a growth series.
- **Annual volatility.** Standard deviation of daily returns times the square root of 252.
- **Sharpe ratio.** Average daily return above the T-bill rate, divided by the standard deviation of daily returns, annualised the same way. It answers "how much return per unit of total movement".
- **Sortino ratio.** The same idea, but only the downside is counted as risk. It answers "how much return per unit of the movement that hurt".
- **Maximum drawdown and recovery.** The deepest fall from a previous peak, and the number of trading days from that low back to the old peak.
- **Beta, and rolling beta.** How much the series moves when the S&P 500 moves 1%, measured over the full window and then over each trailing 60 trading days.
- **The sleeve itself.** Equal weight, put back to 1/8 on the first trading day of each month and left to drift inside the month. No transaction costs are charged.

## What the numbers say

**Diversification did most of the work.** Not one of the eight names was calm: the steadiest moved 16.7% a year and the wildest 33.2%. Held together the sleeve moved 14.0% a year, less than any single holding, because the average pair of names moved together only 0.22 (the tightest pair, AAPL and MSFT, at 0.53; KO and CAT at -0.01). Someone holding one of these stocks carried more risk than someone holding all eight, and five of the eight also earned less than the sleeve.

**The sleeve beat the index, and that is the least trustworthy number here.** 19.1% a year against 10.0%, with 3.5 points less volatility and a maximum drawdown of -15.7% against -24.5%. The arithmetic is correct on real prices. The interpretation is the problem: the eight names were chosen in December 2026, with five years of hindsight about which large caps would do well. A person building this sleeve in 2021 did not have that list. What this measures is what these positions did, not what anyone could have expected to earn.

**A five-year average hides the experience of owning the thing.** CAT returned 23.4% a year and still fell 51.9% from its June 2026 peak to its November low. At the end of the window it sits 50% below that peak, which is why its recovery column says "not yet": anyone who bought at the top is still under water even though the average looks excellent. MSFT is the mirror image: 6.5% a year, a -37.0% drawdown, and 153 trading days from that low back to its old high. AAPL and KO ended up in almost the same place (14.2% and 13.5% a year) by very different roads: 28.0% volatility and a -33.4% drawdown for AAPL, 16.7% and -17.3% for KO.

**Most of the risk was the market, but not a fixed amount of it.** The sleeve's correlation with the S&P 500 was 0.83 and its beta 0.66, so roughly two thirds of the index's daily move showed up in the sleeve. The rolling beta tells a more useful story: it ran from 0.03 in July 2026 to 0.88 in November 2022, and JPM's ran from 0.08 to 1.49. A single beta number would have been wrong most of the time it was used, which matters if anyone sizes a hedge or a position from it.

**Downside was smaller than upside for every series.** Sortino beats Sharpe everywhere here, 1.52 against 1.03 for the sleeve. That is a fact about five years that ended near a high for most of these names, not a permanent property of them.

**The screen, ranked by Sharpe over the same window:** WMT 0.83, XOM 0.80, CAT 0.68, KO 0.60, JPM 0.60, JNJ 0.48, AAPL 0.47, MSFT 0.23. This is a summary of what happened, not a rule to trade. Run as a rule it would have put CAT third and MSFT last, and CAT then lost half its value in five months. A ranking built on a finished window always looks wiser than the decision it implies.

## Charts

![Growth of $1](charts/chart_1_growth.png)

Grey lines are the eight holdings, the dark line is the equal-weight sleeve, the dashed line is the S&P 500. One name (CAT) runs to nearly 6x and then gives half of it back.

![Drawdown](charts/chart_2_drawdown.png)

Both series spent 2022 well below their previous peaks. The sleeve's worst fall was -15.7% and it took 51 trading days to recover; the index fell 24.5% and needed 294.

![Risk and return](charts/chart_3_risk_return.png)

Return against volatility for every holding. The sleeve sits up and to the left of every individual name, which is the diversification point in one picture.

![Rolling beta](charts/chart_4_rolling_beta.png)

Sixty-day beta against the S&P 500. The sleeve stayed mostly between 0.4 and 0.85, but JPM reached 1.49 and fell to 0.08 at different points in the same window.

![Correlation](charts/chart_5_correlation.png)

Daily correlation of the eight names. The two technology names move together (0.53); most other pairs are between 0.1 and 0.4, which is why the sleeve is calmer than its parts.

## What this analysis cannot tell you

- **The universe was chosen with hindsight.** These eight names were picked in December 2026. That single fact makes the sleeve's outperformance the least reliable result here.
- **One window, one regime.** Five years that include the 2022 decline, the April 2025 selloff (the sleeve's worst day, -5.5%, and its best, +7.4%, are three trading days apart) and a violent rotation in 2026. A different window gives a different ranking.
- **Daily closes only.** No intraday path, no bid-ask spread, no slippage, no commissions, no taxes. Monthly rebalancing of eight liquid names is cheap but it is not free.
- **Adjusted close is not a portfolio.** It assumes dividends are reinvested without friction, and everything here is in US dollars with no currency exposure.
- **Sharpe and Sortino assume a stable distribution.** Returns have fat tails and volatility clusters. Both ratios compress that into one number.
- **Beta on 60 days is noisy.** Change the window and the number changes; the chart shows how much.
- **Equal weight monthly is one rule among many.** Risk parity, cap weights or a buy-and-hold sleeve would produce different numbers from the same prices.
- **This is history, not a forecast.** Nothing here is investment advice or a recommendation to buy or sell anything.

## Run it

```
pip install -r requirements.txt
python download_data.py    # prices and T-bill yields into data/raw/
python analyze.py          # returns, risk measures, screen into data/processed/
python make_charts.py      # the five charts into charts/
```

A clean run takes about 12 seconds and needs an internet connection for the two public data sources. Raw downloads are not committed; the processed outputs and charts are, so the numbers in this README can be checked without running anything.

## Files

| File | What it holds |
|---|---|
| `download_data.py` | Fetches adjusted closes and the 3-month T-bill rate |
| `analyze.py` | Every calculation, one plain function per measure |
| `make_charts.py` | The five charts, from the saved outputs |
| `data/processed/metrics.json` | Every number quoted above |
| `data/processed/performance_summary.csv` | The result table |
| `data/processed/daily_returns.csv` | Daily returns for the eight names, SPY and the sleeve |
| `data/processed/correlation.csv`, `rolling_beta.csv` | The two matrices behind the last charts |

Built by Mahesh M.
