# Portfolio Risk Analytics: what eight large caps did when the market fell

The question is about downside behaviour, not average returns. Among eight established large-cap US stocks, how did each behave when the market fell, did the names that held up in one drawdown hold up in the next, and what did that protection cost in the rebound?

Short answer: the defensive names were genuinely defensive and stayed that way, they cost most of the rebound, and the equal-weight group of all eight took 41% of the 2022 decline while still capturing 97% of the recovery. That last number is the interesting one, and it comes from holding the group, not from picking the safe name.

## Data

- **Prices:** daily adjusted closes for JPM, AAPL, MSFT, JNJ, XOM, WMT, KO, CAT and the SPY ETF, from Yahoo Finance. 1,252 trading days, 16 December 2021 to 11 December 2026.
- **Rates:** the 10-year Treasury constant maturity yield (FRED series DGS10) as the economic backdrop for each drawdown. It ran from 1.41% to 5.31% and back to 4.88% across the window.
- Both sources are free and public, and `download_data.py` fetches them in about ten seconds.

## Method

The unit of analysis is a market drawdown, not a calendar period. The code finds every peak in the S&P 500, the low that followed, and the day the index got back to the old peak, and keeps the ones deeper than 8%. Nothing is picked by hand, and the threshold is the only judgement in the selection. Four episodes qualify, and the two deepest carry the analysis.

Inside each one:

- **Fall:** the stock's return from the index peak to the index low.
- **Downside capture:** that return divided by the index's return. 0.40 means the stock fell 40 cents for every dollar the index fell. Above 1.0 means it fell more than the market.
- **Rebound:** the stock's return from the index low to the day the index regained its old peak.
- **Upside capture:** that rebound divided by the index's rebound over the same stretch.
- **Recovery:** trading days from the index low until the stock was back above its own price at the index peak.
- **Total return and volatility** over the full window, for context.

## The four down periods

| # | Peak | Low | Index fall | Trading days down | Index back to peak | 10-year yield, peak to low |
|---|---|---|---:|---:|---|---|
| 1 | 4 Jan 2022 | 12 Oct 2022 | -24.5% | 195 | 13 Dec 2023 | 1.66% to 3.91% (+2.25 pts) |
| 2 | 20 Feb 2025 | 8 Apr 2025 | -18.4% | 34 | 26 Jun 2025 | 4.50% to 4.26% (-0.24 pts) |
| 3 | 28 Jan 2026 | 30 Mar 2026 | -8.9% | 43 | 14 Apr 2026 | 4.26% to 4.35% (+0.09 pts) |
| 4 | 7 Oct 2026 | 20 Nov 2026 | -11.3% | 33 | not yet | 5.28% to 4.92% (-0.36 pts) |

The first two are different tests of the same question. The 2022 decline was slow, almost a year of grinding lower, and it happened while the 10-year yield rose 2.25 points. The 2025 decline was 34 trading days, a policy shock, and the yield barely moved. If a name held up in both, that is worth knowing.

## Results

The two big drawdowns, for every stock and for the equal-weight sleeve:

| Series | 2022 fall | 2022 capture | 2022 rebound | 2022 rebound capture | 2025 fall | 2025 capture | Days to recover (2022) |
|---|---:|---:|---:|---:|---:|---:|---:|
| JPM | -36.3% | 1.48 | +60.1% | 1.77 | -18.2% | 0.99 | 287 |
| MSFT | -30.9% | 1.26 | +67.8% | 1.99 | -14.8% | 0.80 | 155 |
| AAPL | -22.7% | 0.93 | +44.1% | 1.30 | -29.9% | 1.62 | 159 |
| CAT | -16.3% | 0.67 | +53.4% | 1.57 | -21.5% | 1.17 | 12 |
| **Equal-weight sleeve** | **-10.0%** | **0.41** | **+33.1%** | **0.97** | **-14.7%** | **0.80** | **12** |
| WMT | -6.5% | 0.27 | +19.7% | 0.58 | -15.6% | 0.85 | 10 |
| KO | -6.5% | 0.27 | +12.9% | 0.38 | -1.6% | 0.09 | 10 |
| JNJ | -3.0% | 0.12 | -0.7% | -0.02 | -6.1% | 0.33 | 7 |
| XOM | +54.0% | -2.21 | +4.8% | 0.14 | -10.0% | 0.54 | 0 |
| S&P 500 (SPY) | -24.5% | 1.00 | +34.0% | 1.00 | -18.4% | 1.00 | 294 |

Over the full window: XOM +195%, CAT +184%, WMT +172%, the sleeve +138%, JPM +117%, AAPL +94%, KO +87%, JNJ +73%, the index +60%, MSFT +37%. Annual volatility ranged from 14.0% for the sleeve to 33.2% for CAT, against 17.5% for the index.

![The index drawdown and the four periods](charts/chart_1_drawdowns.png)

![Downside capture in one drawdown against the next](charts/chart_2_stability.png)

![What protection cost](charts/chart_3_tradeoff.png)

Every figure comes from `data/processed/metrics.json` and `data/processed/downside_summary.csv`, written by the code here.

## What the numbers say

**The defensive names did defend, and the protection was real.** In the 2022 decline the index lost 24.5%. JNJ lost 3.0%, KO and WMT lost 6.5% each, and the equal-weight sleeve lost 10.0%. On the other side, JPM lost 36.3%, MSFT 30.9% and AAPL 22.7%, all of which is what their higher volatility would predict. XOM is the outlier worth keeping in mind: it rose 54% while the market fell, because energy was the one sector that was paid for inflation rather than punished by it.

**The protection was paid for in the rebound, and the bill was large.** From the October 2022 low back to the index's old peak, the index rose 34.0%. JNJ returned -0.7% over that stretch, KO 12.9%, WMT 19.7%. The names that had taken the fall made it back and more: MSFT +67.8%, JPM +60.1%, CAT +53.4%. A portfolio manager choosing JNJ in January 2022 got exactly what the philosophy asks for and gave up almost the entire recovery. That is the trade, stated plainly.

**The group did better than either side of that trade.** The equal-weight sleeve took 41% of the 2022 fall and captured 97% of the rebound. It is worth being precise about why: the sleeve was not chosen for defence, it was eight names in equal weight, and the mix of XOM's inflation exposure with KO's and JNJ's rate sensitivity did the work. It also had the lowest volatility of any series here at 14.0%. That is a diversification result, not a stock-picking result, and it is the one number in this study I would expect to hold up out of sample better than the individual captures.

**The defensive names stayed defensive; the middle of the pack reshuffled.** Rank correlation of downside capture between the two drawdowns is 0.72, which is decent but not a rule you could rely on. KO went from 0.27 to 0.09 and JNJ from 0.12 to 0.33, so the two safest stayed safe. But WMT went from 0.27 to 0.85, CAT from 0.67 to 1.17, and XOM from -2.21 to 0.54. In 2022 XOM was the hedge; in 2025 it fell with everything else. Anyone sizing a position off one drawdown's capture number would have been surprised a second time.

**Time under water is a separate cost from depth.** JPM's fall was 36.3%, and it took 287 trading days from the index low to get back to its old high. JNJ fell 3.0% and was back in 7 days. More than a year apart in experience, and a portfolio measured quarterly feels the difference even though both names ended the window higher.

**The most recent slide looks like a third test, and it points the same way.** In the October to November 2026 fall (-11.3%) JNJ, KO, WMT and AAPL all rose slightly, while CAT fell 37.1%, more than three times the index. The same defensive names held up a third time. That is a useful check, with the caveat that the period is only 33 days long and the index had not recovered by the end of the window.

## What this analysis cannot tell you

- **Two drawdowns are not a sample.** A rate-driven bear market and a 34-day policy shock are different events. A name that held up in both has shown something, not proved it.
- **The eight names were chosen in December 2026.** The list was built knowing which of these companies compounded and which stalled. The captures are real, but the selection is hindsight.
- **Recovery days favour the names that fell least.** A stock that dropped 3% needs a 3% rally to get back; one that dropped 36% needs 56%. The recovery column measures the experience, not the quality of the business.
- **Downside capture mixes the market with the story.** CAT's 2026 fall had its own drivers, and a capture number cannot separate a stock-specific event from a market-wide one.
- **The 8% threshold is a judgement.** Lower it and there are many more, shallower episodes; raise it and there are two. The two big ones are the same either way, which is why they carry the analysis.
- **Daily closes only.** No bid-ask spread, no slippage, no commissions, no taxes, no currency exposure. The sleeve rebalances monthly at no cost, which is optimistic.
- **The rate series is context, not a cause.** The 2022 decline happened while rates rose 2.25 points, and that is worth knowing, but this project does not separate the rate effect from everything else that happened in those months.
- **This is history, not a forecast, and not investment advice.**

## Run it

```
pip install -r requirements.txt
python download_data.py    # prices and the 10-year yield into data/raw/
python analyze.py          # the drawdowns, captures and recovery days into data/processed/
python make_charts.py      # the three charts into charts/
```

A clean run takes about 12 seconds and needs an internet connection for the two public data sources. Raw downloads and the processed outputs are not committed; a run writes them, and the charts are committed so the figures above render here. Every number in this README comes from `data/processed/metrics.json`, which the run produces.

## Files

| File | What it holds |
|---|---|
| `download_data.py` | Fetches adjusted closes and the 10-year Treasury yield |
| `analyze.py` | Drawdown detection, capture, recovery, one small function each |
| `make_charts.py` | The three charts, from the saved outputs |
| `data/processed/metrics.json` | Every number quoted above, written by `analyze.py` |
| `data/processed/downside_summary.csv` | The results table, written by `analyze.py` |

Built by Mahesh M.
