---
layout: default
title: Gold × the Warsh Fed — Where Are We? (Nov 19, 2026)
---

# Gold × the Warsh Fed — Where Are We?
## A re-review of every gold call in this repo, plus the hiking cycle
### November 19, 2026 — Macro / Cycle-Position Analysis (gold ~US$3,590)

> **The user's ask:** *"Gold has gone down pretty fast, now at 3,600. Re-review everything we talked about on gold, take in the whole Fed rate-hike thing, and see where we are."* Decision context: **cycle position only** (no buy/sell decision), **2–5 year horizon**.

> **TL;DR**
> - **The move:** gold **~US$3,590** (19-Nov evening futures quote), **−32.6% from the US$5,318 closing high of 29 Jan 2026** and **−21.0% since our [3 Sep gold-miners report](../gold_miners/report_en)**. The high came **the day before Warsh was nominated**. On 30 Jan silver futures fell **31.4%** *(press)*; silver is now **−63%** from its high.
> - **The Fed:** one hike so far (16 Sep, to 3.75–4.00%). It **held on 28 Oct by 10–2**, with both dissenters wanting a hike. The minutes say *"nearly all"* officials expect a December hike; futures price it at **~95%** *(press)*. Inflation is re-accelerating: **3-month annualised 5.7% headline / 3.75% core**.
> - **Market rates moved further than the policy rate.** The 10-year real yield is **2.88%, the highest since November 2008**. The dollar index is **+7.9%** since the gold peak. Against CPI, though, the policy rate is still only **+0.16pp (headline) / +1.31pp (core)**.
> - **Rates and the dollar fit only part of the fall.** Using the stable 2006–21 relationship, the **factor-only fitted share is 30% (95% CI 24–35%)**. Using the 2026 coefficients it is 42%, but with a CI of **13–71%** that is too wide to rely on. **What drives the remainder is not identified.**
> - **January's peak was the most stretched of the four modern peaks tested:** +92% in 12 months and **41% above its 200-day average**, vs 26–29% at the 2008, 2011 and 2020 peaks. Today gold is **19% *below*** its 200-day. Since 2001 only **two** earlier episodes crossed −15% below the 200-day (60-trading-day separation rule): 2008 (then +36% in 12 months) and 2013 (then −2.5%, after a further −12%). **n = 2 cannot be relied on.**
> - **Hiking cycles:** in every Fed tightening upswing since 1971 that ended with a **real policy rate ≥ +5pp**, gold fell (**5 of 5**, all in 1980–86, so not independent). Below that, the record is **mixed** (6 rose, 5 fell). Today's +0.2/+1.3pp is far from that zone. **No reliable threshold can be drawn.**
> - **Demand and positioning:** central banks bought **321t in Q3** (five-year average 227t); global gold-ETF holdings hit a **record 4,275t in October** (WGC). Futures funds are still **+112k net long** (63rd percentile since 2013). They were net short at **4 of 8** objectively selected lows since 2013 (vs only 7.6% of all weeks), so **net-short capitulation is not a necessary condition for a low**; positioning's predictive value has not been estimated here.
> - **Where we are:** a **deep correction** after a record-stretched peak, inside a bull market whose survival is **genuinely undecided**. Gold has already fallen further than in 2008 (−29.7%). If it fell as far as in earlier bear markets, from the 2026 peak that would mean **US$2,819 (1974–76), US$2,957 (2011–15) or US$1,856 (1980–82, initial leg)**. These are conditional arithmetic, not forecasts.
> - **🔴 Our own corrections:** (1) the [Volcker→Warsh report](../volcker_warsh/report_en) published Aug CPI as **3.71%/2.76%**. The correct figures are **3.35%/2.45%**, caused by a 13-month comparison bug, now fixed in place. (2) The **Sep-3 miner torque *ordering* was confirmed**: Kinross fell 2.3×, Agnico 1.2× and Newmont 1.1× as much as gold, the same order as predicted. (3) Zhaojin, ranked 1st on Sep 18, has already **breached its Conservative-case target** (HK$15.19 vs 15.88) with gold above that case's US$3,400.
> - **Education/analysis, NOT investment advice.**

---

## ⚠️ Protocol & data-hygiene notice

Two-Step Research Protocol: §2 is the Step-1 draft and §3 is the Step-2 peer review, which is **not a rewrite**. Gold is a commodity price, so **Cyclical CRules 1/2/5/6/8 apply**. Rule 4b: §11 records the **gpt-6-astra adversarial review**, which judged the first draft **"not safe to publish"** (7 blocking findings). All 7 were verified and acted on; the withdrawn claims are listed there.

| # | Rule-4 flag |
|---|---|
| **G1** | **Oct-2025 CPI was never published** (federal shutdown). All YoY figures are **date-aligned**. Oct-2026 YoY is **estimated** against an interpolated Oct-2025 (3.95% / 2.77%) and labelled as an estimate. |
| **G2** | **Pre-2000 drawdowns** use monthly averages, which **understate** peak-to-trough. The 1974–76 (**−47.0%**, 195.25→103.50) and 1980–82 (**−65.1%**, 850→296.75) figures use **London fixings from secondary sources**. 1980–82 is the **initial leg** of a bear market that lasted until 1999. |
| **G3** | **Factor regressions use weekly changes with Newey-West (4-lag) errors.** "Fitted contribution" ≠ cause. The intercept drift is **excluded** and shown separately. |
| **G4** | **2026 Fed, WGC, Hormuz and price-event facts are web-sourced and point-in-time.** The Fed statement and WGC releases are primary; the minutes summary, CME odds and September dot distribution come via press reports. **Data vintages are not archived**: FRED and yfinance may revise. |
| **G5** | **AISC definitions changed in 2026** (Agnico re-based; Newmont reports by-product AISC). **Cross-period AISC comparisons are not like-for-like and are not used for conclusions.** Only Kinross's own same-definition y/y is quoted. |
| **G6** | **Prices and timing.** The headline price is the 19-Nov evening **GC=F front-month** quote. All **scorecards use the 18-Nov close**, the last session closed in every market. GC=F vs GLD basis drift since the peak is **~1.6pp** (−29.6% vs −31.2% to 18 Nov). |
| **G7** | **Scenario weights in §10 are subjective judgement, not data.** |

---

## §1 — Method

1. **Score every gold claim this repo has made** ([portfolio](../portfolio/report_en) Aug 4 · [gold_miners](../gold_miners/report_en) Sep 3 · [volcker_warsh](../volcker_warsh/report_en) Sep 17 · [zijin_stakes](../zijin_stakes/report_en) Sep 18) against what happened, on matched instruments and dates.
2. **Fit the fall** to the Fed channel (real yields, dollar, breakevens), with uncertainty bands, and state what the fit cannot identify.
3. **Gold across every Fed tightening upswing since 1971**, selected by a **mechanical rule** (zigzag on monthly fed funds; 0.75pp reversal; ≥1.0pp rise), not a hand-picked list.
4. **Place the drawdown** against all ≥20% underwater episodes since 1971, against **every** deep sub-200-day reading since 2001, and against positioning at **objectively selected** lows (lowest close within ±126 trading days).
5. **State the signposts** that would separate the outcomes, rather than forecast.

All numbers come from `run_gold_fed.py` (§12) unless flagged G4.

---

## §2 — Step 1: Concise Research Draft

### Core conclusion

**Gold is in a deep correction after the most stretched peak in its modern record, and the Warsh Fed is one identifiable headwind, not the whole story. Higher real yields and a stronger dollar fit roughly 30% of the fall on stable historical coefficients; the rest is not identified. History offers no reliable rule for whether a correction of this kind ends as 2008 did (new highs within ~18 months) or as 2011 did (a four-year bear market). Over 2–5 years the outcome hinges on two observable things: whether the 10-year real yield keeps rising above ~3%, and whether official and ETF buying keeps absorbing supply.**

### Supporting point 1
**Claim → the Fed/dollar channel fits only part of the decline.**
*Evidence needed:* a factor model with uncertainty, applied to the actual moves. **Obtained, §6.** On 2006–21 betas the fitted share is **30% [24–35%]** since the peak and **28% [23–34%]** since 3 Sep.

### Supporting point 2
**Claim → the January peak was an outlier, so a large retracement is not surprising.**
*Evidence needed:* stretch at prior peaks. **Obtained, §8.2.** +92% over 12 months vs +37–54%; **+41%** above the 200-day vs +26–29%. *Caveat:* "not surprising" is not "explained". Stretch describes the starting point; it does not cause the fall.

### Supporting point 3
**Claim → the policy rate is far from the levels at which gold has historically fallen through a whole tightening.**
*Evidence needed:* gold across objectively selected tightening upswings, conditioned on the real policy rate. **Obtained, §7.1.** Gold fell in all 5 upswings ending at ≥ +5pp real (1980–86 only). Today it is +0.2/+1.3pp. *Caveat:* the market real yield matters more for gold than the policy rate (§7.2).

### Opposing point 1 (against my own conclusion)
**Claim → this is the 1980 pattern, not 2008.** A hawkish new Fed chair, gold peaking on his nomination, silver collapsing and real yields at an 18-year high are all 1980 features. The *market* real rate already looks restrictive (2.88%).
*Evidence needed:* a path of real yields well above 3%, plus a break in official and ETF demand. **Not yet observed. Not refuted, and this is the main risk to the conclusion.**

### Opposing point 2 (against my own conclusion)
**Claim → "central banks are a floor" is falsified by this episode.** They bought 321t in Q3 and ETF holdings set records, yet the price fell ~21% after September.
*Evidence needed:* Q4 official demand, and whether official buying is price-sensitive. **Unknown until the WGC Q4 report (early Feb 2027).** What is established: positive aggregate demand coexisted with a large fall, so it is **not a price floor** on a horizon of months.

### Explicitly marked **unknown**
- The size of the **December 8–9 hike** (25 vs 50bp) and the new dots — **unknown**.
- **Q4-2026 central-bank buying** — **unknown**.
- **Hormuz**: closed since 28 Feb, 0.4 tankers/day in the week to 15 Nov — **unknown and unforecastable**.
- **Who sold** in Oct–Nov (futures funds, Asian or US retail, CTAs, official) — **unknown**. COT covers only COMEX, and aggregate ETF and official flows are net figures.
- **China / SGE** premiums and withdrawals — **not examined** here.

---

## §3 — Step 2: Strict Peer Review (of §2, not a rewrite)

### 1. Facts that need verification
- The **CME ~95%** December odds and the **September dot distribution** come via press (G4).
- **30 Jan 2026 event sizes** (silver −31.4%, gold's "largest daily fall since the early 1980s") come via press.
- **1974–76 and 1980–82 daily drawdowns** come from secondary-sourced fixings (G2).
- **WGC Q3 timing:** the report is dated **3 Nov 2026** *(corrected from 28 Oct in the draft)*.

### 2. Logical leaps / equivocation
- **"Fitted share" ≠ "caused share".** The residual may hold omitted Fed channels (forward guidance, balance sheet), other shocks and model error. It is **not** evidence of "blow-off unwinding". *(The draft said it was; withdrawn, see §11.)*
- **Two meanings of "real rate":** the policy rate minus CPI (~0–1.3pp) and the 10-year TIPS yield (2.88%) tell **different stories**. §7.2 separates them.
- **"Not near the damaging zone"** rests on n = 5 upswings from **one decade** (1980–86), so the observations are not independent.

### 3. Missing counterexamples / competing explanations
- **2013: a real-yield shock with no hikes.** Gold fell **−28.2%** in 2013 while the 10-year real yield rose **+147bp** (−0.67% → +0.80%) and fed funds stayed at ~0.1%. **This is the closest analog for "the market tightens before the Fed"**, and it ended in a further two years of decline.
- **Currency framing:** since the peak, gold is −29.6% in USD, **−23.3% in EUR** and **−32.6% in CNY** (to 18 Nov). The "dollar" story is weaker in EUR terms; in CNY terms the fall is *larger*.
- **Liquidity selling:** WGC links October's North-American ETF outflows partly to *"market stress… a ready source of liquidity."*
- **The 2008 real-yield level** (2.95% at the Nov-2008 trough) was distorted by TIPS illiquidity during the crisis. It is **not** a clean like-for-like with today's 2.88%.

### 4. The most important primary sources to add
- The **December FOMC statement and SEP** (9 Dec).
- **WGC Gold Demand Trends Q4-2026**; IMF IFS official-reserve data.
- **Shanghai Gold Exchange** premiums and withdrawals.
- **LBMA historical daily fixes** (1974–82), to replace the secondary daily drawdowns.
- **ALFRED vintages** of CPI and TIPS series, to freeze point-in-time data.

### 5. Which sentences are at most speculation
- Every **scenario weight** (§10.2).
- Any claim about **seller identity**.
- Whether **1980**, **2011** or **2008** is "the" analog: **unknowable in advance**.

---

## §4 — The scorecard: what this repo said about gold, and what happened

*Scorecards run to the **18-Nov close** (G6). Gold: −17.6% since 3 Sep; −15.4% since 18 Sep.*

| Date | Report | What we said | What happened | Verdict |
|---|---|---|---|---|
| Aug 4 | [Portfolio](../portfolio/report_en) | "**30% gold is a macro bet**, not a neutral weight." GLD/S&P corr 0.08 (monthly) | GLD **−13.9% YTD**, SPY **+7.9%**. Since the Aug-4 report: GLD **−8.8%**, SPY **−5.1%**, **both down** | ✅ **The named risk materialised.** Weekly GLD/SPY corr 2026 **0.31 [0.02–0.55]** vs 0.07 [0.01–0.13] long-run; the difference is **not significant** (p ≈ 0.11) |
| Sep 3 | [Gold miners §9](../gold_miners/report_en) | Equity gold-torque ranking: **Kinross 1.48 > Agnico 1.39 > Newmont 1.37** | Realised move ÷ gold since 3 Sep: **Kinross 2.27×, Agnico 1.24×, Newmont 1.13×** | ✅ **Ordering confirmed.** Only Kinross's realised ratio exceeded its published torque figure |
| Sep 3 | Gold miners §6/§9 | "The AISC gap is a **downside hedge**"; "more torque up AND more pain down" | Kinross fell most. Kinross's own same-definition AISC rose **+20% y/y** (Q3: US$1,588 → US$1,917 by-product) | ⚠️ **Consistent, not a test.** Cross-company AISC is not comparable (G5) |
| Sep 3 | Gold miners §1 | "**Agnico is the lowest-cost major at US$1,339**" | Agnico Q3-2026 AISC **US$1,648** on a **re-based** definition (old basis Q3-25: US$1,373) | ⚠️ **Cannot be re-tested like-for-like** (G5). Not claimed either way |
| Sep 3 | Gold miners §10.2 | "Zijin is a **copper-gold basket**" | Copper ≈ −15% and gold −18% → Zijin H **−33.3%** (1.89× gold) | ✅ Both legs fell, consistent with the description |
| Sep 17 | [Volcker→Warsh](../volcker_warsh/report_en) | Aug CPI **3.71% / 2.76%**; real policy rate +0.16 / +1.11pp | Correct: **3.35% / 2.45%** → **+0.52 / +1.43pp** | 🔴 **Our data error.** Fixed in place; conclusion unchanged |
| Sep 17 | Volcker→Warsh §8 | "**Warsh is at the 1979 starting line**" | Held in October, a December hike ~95% priced, "several" more discussed | ✅ **Holding** |
| Sep 17 | Volcker→Warsh §10.3 | S1 "Hormuz normalises within ~2 qtrs": 35%; S2 "war grinds on, 2–4 more hikes": 25% | Hormuz **still closed**; Brent fell to **~US$90** anyway; Fed on a hiking path | ⚠️ **An S2-like Fed path with lower oil than assumed.** Not yet resolved |
| Sep 18 | [Zijin stakes Part II](../zijin_stakes/report_en) | Risk-adjusted rank 1st Zhaojin, 2nd Allied, 3rd Chifeng. Conservative case at gold **US$3,400** | Realised to 18 Nov: **Zhaojin −24.7%** (now **below** its Conservative target HK$15.88), **Chifeng A −22.0%**, **Allied −12.3%** | ⚠️ **Observation, not a model test.** The scenarios changed AISC and P/E, not only gold, and the targets are 12/24-month. Zhaojin's breach of its Conservative case with gold still above US$3,400 **is** a real warning on that name |
| Sep 18 | Zijin stakes anti-bias | "**Recency bias** in treating US$4,416 gold as permanent" | Gold ~US$3,590 | ✅ The right bias to have flagged |

![Miners vs gold since 3 Sep](charts/miners_since_sep3.png)

| 3 Sep → 18 Nov | Newmont | Agnico | Kinross | GDX | Zijin H | Zijin A | Shandong A | Zhaojin H | Chifeng H | Allied |
|---|---|---|---|---|---|---|---|---|---|---|
| Return | −19.9% | −21.9% | **−39.9%** | −26.3% | −33.3% | −26.4% | −37.9% | −32.1% | −32.4% | −14.4% |
| ÷ gold (−17.6%) | 1.13× | 1.24× | **2.27×** | 1.50× | 1.89× | 1.50× | 2.16× | 1.82× | 1.84× | 0.82× |
| Sep-3 equity torque | 1.37 | 1.39 | 1.48 | — | 0.49 | 0.49 | 1.32 | 1.27 | — | — |

**Note the China names:** Zijin's equity gold-torque was **0.49**, yet it fell 1.9× gold. That is consistent with its copper leg and a broader China/HK equity factor. **The published torque ordering matched for the three Western pure-plays; nothing here explains the China names' level.**

---

## §5 — What happened, dated

| Date | Event | Gold |
|---|---|---|
| 28 Jan 2026 | FOMC holds (Powell); dollar slides | Above **US$5,500** intraday *(press)* |
| **29 Jan** | **Closing high** | **US$5,318** |
| **30 Jan** | **Trump nominates Warsh.** Dollar spikes; silver futures **−31.4%** *(press)* | Large one-day fall *(press: largest since the early 1980s)* |
| 22 May | Warsh becomes Chair *(press)* | — |
| 3 Sep | Our gold-miners report | US$4,540 (futures) |
| **16 Sep** | **First hike since 2023** → 3.75–4.00% | US$4,388 |
| 28 Oct | **Hold, 10–2** (Cook, Hammack dissent for a hike) | — |
| 3 Nov | WGC Q3: central banks **321t**, ETFs **+211t** | — |
| 18 Nov | Minutes: *"nearly all"* expect a December hike; two floated 50bp *(press)* | US$3,742 (close) |
| **19 Nov** | — | **~US$3,590** |

| | Gold peak (29 Jan) | Our report (3 Sep) | Warsh hike (16 Sep) | **19 Nov** |
|---|---|---|---|---|
| Gold (GC=F) | 5,318 | 4,540 | 4,388 | **3,587** |
| Silver | 114.04 | 66.97 | 64.29 | **42.10** |
| Gold/silver ratio | 46.6 | 67.8 | 68.2 | **85.2** |
| DXY | 96.28 | 99.00 | 100.31 | **103.89** |
| 10y real yield | 1.89% | 2.42% | 2.68% | **2.88%** |
| 10y breakeven | 2.35% | 2.35% | 2.33% | **2.16%** |
| 10y nominal | 4.24% | 4.77% | 5.01% | **5.07%** |
| Effective fed funds | 3.64% | 3.63% | 3.63% | **3.88%** |

![Gold vs rates and the dollar](charts/gold_rates_dollar.png)

---

## §6 — How much of the fall do rates and the dollar fit?

**Weekly-change regression of log gold on Δ10y real yield, Δlog DXY and Δ10y breakeven; Newey-West (4 lags) 95% CIs (G3):**

| Window | Weeks | Gold % per +100bp real yield [95% CI] | DXY elasticity [95% CI] | R² |
|---|---|---|---|---|
| 2006–2021 | 835 | **−4.0% [−6.6, −1.4]** | −1.02 [−1.24, −0.81] | 0.26 |
| 2022–2025 | 208 | −2.4% [−5.2, +0.5] | −0.84 [−1.19, −0.50] | 0.19 |
| 2026 | 46 | −12.5% [−27.1, +2.1] | −0.77 [−2.27, +0.73] | 0.19 |

**Is 2026's sensitivity really higher? Not established:** difference vs 2006–21, **z = −1.12, p = 0.26**. The 2026 point estimate is more negative, but too imprecise to say the relationship changed.

**Factor-only fitted contributions to the actual moves (log-%, daily endpoints; intercept drift excluded):**

| Since | Betas | Gold (log-%) | Real yield → | DXY → | Breakeven → | **Fitted** | **Fitted share [95% CI]** | Excluded drift |
|---|---|---|---|---|---|---|---|---|
| Peak | 2006–21 | −39.4 | +99bp → −4.0 | +7.9% → −7.8 | −19bp → +0.1 | −11.6 | **30% [24–35%]** | +6.0 |
| Peak | 2026 | −39.4 | → −12.4 | → −5.9 | → +1.7 | −16.6 | 42% [13–71%] | +0.8 |
| 3 Sep | 2006–21 | −23.6 | +46bp → −1.9 | +4.9% → −4.9 | −19bp → +0.1 | −6.6 | **28% [23–34%]** | +1.6 |
| 3 Sep | 2026 | −23.6 | → −5.8 | → −3.7 | → +1.7 | −7.8 | 33% [3–63%] | +0.2 |

*(−39.4 log-% = −32.6% simple; −23.6 log-% = −21.0% simple.)*

**Readings:**
1. **On the stable long-run relationship, rates and the dollar fit about 30% of the move.** The rest is **unexplained**: omitted channels, other shocks or model error. **I do not attribute it to any specific cause.**
2. **The 2006–21 betas also carry a positive drift** (+0.14%/week), worth +6.0 log-points since the peak. In other words, the historical relationship would have expected gold to *rise* a little, all else equal.
3. **The level model is useless.** A 2006–21 *levels* regression says gold "should" be about **US$629** at a 2.88% real yield; gold has traded at 2–6× that since 2022. **Do not anchor on a real-yield "fair value".**

---

## §7 — The Fed and gold

### 7.1 Every tightening upswing since 1971 (mechanical selection)

*Rule: zigzag on monthly effective fed funds, 0.75pp reversal threshold, keep upswings ≥ 1.0pp. Gold = monthly averages at the trough and peak months (not exact event-day returns).*

| FF trough | FF peak | Rise (pp) | Real FF at start | **Real FF at end** | Real FF max | **Gold, trough → peak** |
|---|---|---|---|---|---|---|
| 1971-01 | 1971-08 | 1.43 | −1.1 | +1.2 | +1.2 | +13.2% |
| 1972-02 | 1973-09 | 7.48 | −0.5 | +3.4 | +4.7 | **+114.6%** |
| 1974-02 | 1974-07 | 3.95 | −1.0 | +1.4 | +1.4 | −4.7% |
| 1975-05 | 1975-09 | 1.02 | −4.0 | −1.7 | −1.7 | −13.8% |
| 1977-01 | 1980-04 | 13.00 | −0.6 | +3.0 | +3.0 | **+291.7%** |
| 1980-07 | 1981-01 | 10.05 | −4.1 | **+7.3** | +7.3 | −13.4% |
| 1981-03 | 1981-06 | 4.40 | +4.1 | **+9.4** | +9.4 | −7.6% |
| 1981-12 | 1982-04 | 2.57 | +3.5 | **+8.3** | +8.3 | −14.6% |
| 1983-02 | 1984-08 | 3.13 | +5.0 | **+7.3** | +7.3 | −29.1% |
| 1986-10 | 1986-12 | 1.06 | +4.3 | **+5.7** | +5.7 | −7.8% |
| 1987-02 | 1989-03 | 3.75 | +4.2 | +5.0 (4.96) | +5.0 | −2.7% |
| 1992-12 | 1995-04 | 3.13 | −0.0 | +2.9 | +3.2 | +16.7% |
| 1999-01 | 2000-07 | 1.91 | +3.0 | +2.9 | +3.1 | −1.7% |
| 2003-12 | 2007-02 | 4.28 | −1.1 | +2.8 | +3.8 | **+63.4%** |
| 2011-07 | 2019-04 | 2.35 | −3.5 | +0.4 | +0.9 | −18.2% |
| 2020-04 | 2023-08 | 5.28 | −0.3 | +1.6 | +2.0 | +14.0% |

**What it shows:**
- **All 5 upswings ending at ≥ +5pp real fell** (−8% to −29%). **But all 5 fall within 1980–86**: one regime, not five independent tests. (1987–89 ended at 4.96pp, just below.)
- **Below +5pp the record is mixed:** 6 rose (including +115% and +63% with real rates reaching +4.7 and +3.8pp) and 5 fell.
- **Caveat:** zigzag intervals run from the fed-funds trough, which can precede the first hike by years (2011–19 starts more than four years before the Dec-2015 hike). These are **not** returns strictly during hiking.
- **"Hiking is bad for gold" is false as a rule, and so is any precise threshold.** *(The draft's "+4pp" threshold is withdrawn; see §11.)*

### 7.2 Where the real policy rate is today (corrected CPI)

| | Headline | Core |
|---|---|---|
| Aug-2026 YoY (corrected) | 3.35% | 2.45% |
| Sep-2026 YoY | **3.72%** | **2.57%** |
| Oct-2026 YoY (**estimate**, G1) | 3.95% | 2.77% |
| 3-month annualised to Oct | **5.72%** | **3.75%** |
| Real policy rate at target mid 3.875% (Sep CPI) | **+0.16pp** | **+1.31pp** |
| After a 25bp December hike (Oct estimate) | +0.18pp | +1.35pp |

**Two different real rates are telling two stories.** The **policy** real rate is low, and by the §7.1 history far from the 1980s zone. The **market** real rate (10y TIPS **2.88%**) is at an 18-year high. Restrictiveness depends on expected inflation and the neutral rate, neither observed directly. **This page does not claim policy is "not restrictive"; it claims the policy rate is far below the 1980–89 levels at which gold fell in every tightening.**

**For gold, the more useful single question is: does the 10-year real yield go meaningfully above 3%?** In the 2013 analog (§3.3), a +147bp real-yield rise with no hikes **coincided with** a fall of more than a quarter. Co-movement, not proof that rates alone did it.

---

## §8 — Where are we in the gold cycle?

### 8.1 All underwater episodes ≥ 20% from a prior cumulative high, since 1971

| Basis | Peak | Peak price | Trough | **Depth** | Months to trough | Months to recover |
|---|---|---|---|---|---|---|
| monthly avg | 1973-06 | 120 | 1973-11 | −20.8% | 5 | 7 |
| monthly avg | 1974-12 | 184 | 1976-08 | −40.2% (*fixings −47.0%, G2*) | 20 | 39 |
| monthly avg | 1980-01 | 675 | 1999-07 | −62.1% (*initial leg to Jun-1982: fixings −65.1%, G2*) | 234 | not by 1999 |
| daily | 2006-05-11 | 720 | 2006-10-04 | −21.9% | 5 | 16 |
| daily | 2008-03-18 | 1,003 | 2008-11-13 | −29.7% | 8 | 18 |
| daily | 2011-08-22 | 1,889 | 2015-12-17 | −44.4% | 52 | 107 |
| daily | 2020-08-06 | 2,069 | 2022-11-03 | −21.2% | 27 | 40 |
| **daily** | **2026-01-29** | **5,318** | **ongoing** | **−32.6%** | **10+** | — |

*This lists episodes measured from cumulative highs. It does **not** list every local 20% decline. Same-basis check: on monthly averages, Feb-2026 (US$5,020) → Nov-2026 MTD (US$3,938) is −21.6%.*

![Drawdown paths](charts/drawdown_paths.png)

**Conditional arithmetic, not a forecast: the 2026 peak × each analog's depth:**

| Analog | Depth | Level | vs ~US$3,587 | Date if same timing |
|---|---|---|---|---|
| 2008 | −29.7% | US$3,739 | +4.2% | Sep-2026, **already exceeded** |
| 1974–76 (fixings) | −47.0% | **US$2,819** | −21.4% | Sep-2027 |
| 2011–15 | −44.4% | **US$2,957** | −17.6% | May-2030 |
| 1980–82 initial leg (fixings) | −65.1% | **US$1,856** | −48.2% | Jun-2028 |

### 8.2 Stretch: the peak, and every deep sub-200-day reading since 2001

| Peak | 12-month gain | Above 200-day | Gold/silver |
|---|---|---|---|
| Mar-2008 | +54% | +29% | 50.4 |
| Aug-2011 | +54% | +28% | 43.6 |
| Aug-2020 | +37% | +26% | 72.9 |
| **Jan-2026** | **+92%** | **+41%** | 46.6 |

**Every episode since 2001 in which gold first closed ≥ 15% below its 200-day average** (no hindsight selection of "troughs"):

| First close ≤ −15% | Gold | Gap | +3m | +6m | +12m | Further fall within 12m |
|---|---|---|---|---|---|---|
| 2008-09-11 | 741 | −17% | +8.9% | +25.4% | **+35.6%** | −4.9% |
| 2013-04-15 | 1,361 | −18% | −5.6% | −6.8% | **−2.5%** | −12.2% |
| **2026-11-18** | 3,742 | −16% | — | — | — | (already −4.2% to 19 Nov) |

**Two prior cases, two opposite outcomes.** Today gold is **−19%** below its 200-day. **This measure does not tell us whether the low is in.** *(The draft compared today only with selected final troughs; that was hindsight selection and is withdrawn, see §11.)*

### 8.3 Positioning at objectively selected lows

*Lows = the lowest daily close within ±126 trading days, 2013 onward; COT = the latest Tuesday position date on or before the low.*

| Gold low | Gold | COT position date | Managed-money net | % OI |
|---|---|---|---|---|
| 2013-12-19 | 1,195 | 2013-12-17 | +13,762 | +3.6% |
| 2014-11-06 | 1,142 | 2014-11-04 | +38,805 | +9.3% |
| 2015-12-17 | 1,051 | 2015-12-15 | **−27,219** | −7.0% |
| 2016-12-15 | 1,128 | 2016-12-13 | +68,718 | +17.3% |
| 2018-08-16 | 1,176 | 2018-08-14 | **−83,324** | −17.5% |
| 2021-03-08 | 1,678 | 2021-03-02 | +45,960 | +9.8% |
| 2022-11-03 | 1,631 | 2022-11-01 | **−41,401** | −8.9% |
| 2023-10-05 | 1,832 | 2023-10-03 | **−7,561** | −1.8% |
| **Latest** | — | **2026-11-10** | **+112,341** | **+27.8%** |

**Funds were net short at 4 of 8 lows**, against only **55 of 723 weeks (7.6%)** since 2013. Net-short capitulation is **not necessary** for a low, though it is over-represented at lows; its predictive value has **not** been estimated (selection, dependence and timing all matter). Today's +112k is the **63rd percentile** since 2013 and down from **+144,747** (25 Aug). Gold has fallen another **11.0%** since that latest position date. **Treat positioning as context.** *(The draft's "every major low since 2013 was net short" came from hand-picked windows and is withdrawn, see §11.)*

![COT positioning](charts/cot_positioning.png)

### 8.4 Official and ETF demand (WGC, primary)

| | Reading | Context |
|---|---|---|
| Central-bank buying, Q3-2026 | **321t** | Five-year quarterly average 227t; YTD **675t (+6% y/y)** |
| Of which *reported* | 120t | PBoC 63t, NBP 40t |
| Gold-ETF flows, Q3 | **+211t** | Holdings record 4,256t |
| Gold-ETF flows, October | **+19t / +US$2.7bn** | Holdings record **4,275t**; North America **−US$512m**, the only outflow region |

**Official demand was positive in Q3; ETF demand remained positive through October; October official demand is not established here.** That is unlike 2013–15, when ETF holdings fell for years. **It does not identify who sold**, and it did not prevent a ~21% fall in under three months.

### 8.5 Real price

US$850 (21-Jan-1980 fix) = **US$3,678 in October-2026 dollars** (SA CPI-U; NSA gives ~US$3,687). **Gold today is ~0.98× the 1980 real peak.** Measured in January-2026 dollars, the January-2026 peak was **1.49×** it.

### 8.6 Evidence by mechanism (no tally; the measures overlap)

| Mechanism | Readings | What it says |
|---|---|---|
| **Price & stretch** (depth, 200-day gap, silver froth; these overlap) | −32.6%; −19% vs 200-day; silver −63%; gold/silver 85 | A **large** correction has already happened. The only two prior sub-200-day analogs **disagree** on what followed |
| **Speculative positioning** | +112k, 63rd percentile | Net short is **not necessary** for a low (4/8), though over-represented; predictive value not estimated |
| **Rates: policy** | +0.2 / +1.3pp real; December hike ~95%; officials talking about "several" | Far below the 1980–86 zone. **Further nominal hikes expected; backward-looking real policy rates have recently declined** (Aug +0.52/+1.43 → Sep +0.16/+1.31) |
| **Rates: market** | 10y real 2.88% (18-yr high); DXY +7.9% since peak | The **active headwind** on the fitted model. In 2013 a similar real-yield rise without hikes coincided with a −28% year |
| **Structural demand** | CB 321t/qtr; ETF holdings record | Supports a **2008-type** path *if it persists*. Not a short-horizon floor |

---

## §9 — What this means for the positions this repo discussed (position-only, not advice)

- **30/30/40 portfolio:** at a hypothetical 30% *starting* weight, GLD's YTD **−13.9%** costs about **−4.2pp** while SPY's +7.9% adds about +2.4pp (18-Nov close). Since the Aug-4 report **both legs fell** (GLD −8.8%, SPY −5.1%). That is the "regime bet" risk the report named. Whether a rebalance would now *add* gold depends on the 40% alpha sleeve's performance and the rebalancing rule, **neither of which is measured here**.
- **Western miners:** the Sep-3 torque ordering held (Kinross > Agnico > Newmont), and torque cut both ways as described. **Cost inflation** (Kinross same-definition AISC +20% y/y, diesel from the oil shock) is the new variable: the oil shock that drives the Fed also raises mining costs.
- **China names / Zijin followers:** they fell more than their gold-torque implied (a China/HK equity factor plus copper). **Zhaojin's breach of its Conservative target with gold above US$3,400 is a name-specific warning.** The Sep-18 report already flagged the Haiyu delay; whether it is the cause is **not tested here**.

---

## §10 — Cycle positioning summary, scenarios and signposts

### 10.1 CRule-1 summary

```
Current cycle position:  DEEP CORRECTION after a record-stretched peak, inside a bull market
                         whose survival is undecided.
Evidence:                −32.6% from a peak that was +92% over 12m and +41% vs the 200-day;
                         deeper than 2008 (−29.7%), shallower than 1974–76 / 2011–15 / 1980–82.
                         10y real 2.88% (18-yr high); policy real rate +0.2/+1.3pp, more hikes expected.
                         CB 321t/qtr; ETF holdings record. Positioning uninformative.
Historical analog:       The Fed-regime profile resembles 1980; the market-real-yield profile
                         resembles 2013. No analog is identified by the data.
Predicted next move:     NOT forecast. Discriminators in 10.3.
Key risk:                10y real yield well above 3% AND official/ETF demand fading (2013 → 2015 path,
                         or 1980 in the extreme).
```

### 10.2 Outcomes at end-2028 (mutually exclusive; ⚠️ G7: weights are subjective)

| Gold at end-2028 | Typical path | What it needs | Weight* |
|---|---|---|---|
| **P ≥ US$5,318** (at/above the previous peak) | 2008 / 1974–76-type: correction ends 2026–27, recovery within ~18–39 months of the peak | Real yields roll over; CB ≥ ~200t/qtr; or a Fed reversal / fiscal or dollar scare | **25%** |
| **US$3,600 ≤ P < US$5,318** | Partial recovery; range trade | Real yields plateau ~2.5–3%; demand steady | **35%** |
| **US$2,500 ≤ P < US$3,600** | 2011–15-type grind (the 2011 depth implies ~US$2,957) | Real yields ≥ 3%; ETF outflows begin; CB buying slows | **30%** |
| **P < US$2,500** | 1980-type regime shock | Real policy rate driven several points higher; official buying breaks; dollar > 110 | **10%** |

*\*Subjective (G7). The buckets are mutually exclusive by construction; replace the weights with your own.*

### 10.3 Signposts

| Signpost | Now | Points to the higher buckets | Points to the lower buckets |
|---|---|---|---|
| **10y real yield** | 2.88% | Rolls over below 2.5% | Sustained > 3.25% |
| **Central-bank buying** (WGC Q4, Feb-2027) | 321t (Q3) | ≥ 227t/qtr | < 150t for two quarters |
| **Gold-ETF holdings** | 4,275t record | Flat or rising | Sustained outflows (> 5% from the high) |
| **December dots / hike size** | Sep median 4.125% | Terminal ≤ 4.50% | Terminal ≥ 5.00%, or 50bp in December |
| **Core CPI, 3-month annualised** | 3.75% | < 3% | > 4% |
| **DXY** | 103.9 | Below 100 | > 108 |
| *CFTC managed money (context only)* | +112k | — | — |

### 10.4 Observations that would change the scenario weights

| If this happened | Weight shift |
|---|---|
| The 10y real yield goes above 3.5% and gold holds above US$3,400 | Toward the upper buckets: other demand would be offsetting the rate headwind |
| CB buying < 150t/qtr **and** ETF holdings fall for two quarters | Toward the two lower buckets |
| The Fed pauses with core 3m-annualised above 3.5% | Toward the top bucket (credibility loss) |
| Gold makes new highs while the 10y real yield is still rising | Toward the top bucket. Other forces would be dominating the conditional rate effect |

---

## §11 — GPT-6-Astra adversarial review (Rule 4b)

**Verdict on the first draft: "Not safe to publish as written."** 7 blocking, 7 should-fix. Every finding was checked against the data; all were upheld.

| # | Finding | Severity | Verdict | Action |
|---|---|---|---|---|
| 1 | "Every major low since 2013 had funds net short" was built from **minimum positioning within hand-picked windows**. At objectively selected lows, funds were net long in 2013, 2014, 2016 and 2021 | BLOCKING | ✅ Correct (reproduced: net short at **4 of 8** lows) | **Withdrawn.** §8.3 rebuilt on objective lows; chart retitled; positioning demoted to "context" in signposts |
| 2 | Volcker report: remaining "~0%" in §2, obsolete "contested CPI" warning, banner date wording; the script's "~0.02pp SA/NSA" claim is wrong (0.04pp) | SHOULD-FIX | ✅ Correct | All fixed in EN/CN; script comment corrected |
| 3 | Drawdown table mixes scope (1980 row is 1980–99); 1980–82 is an initial leg; the Jan-2026 peak is **1.49×** (not 1.45×) the inflation-aligned 1980 peak | SHOULD-FIX | ✅ Correct | Table renamed and labelled; 1.49× used |
| 4 | The "sensitivity is back, and stronger" claim: 2026 beta CI spans zero; difference vs 2006–21 **not significant** | BLOCKING | ✅ Correct (my Newey-West re-run: z = −1.12, **p = 0.26**) | **Withdrawn.** CIs and difference test published; partial final week dropped |
| 5 | "30–45% explained" is neither a CI nor causal; "the rest is blow-off unwinding" is unsupported; intercept drift omitted | BLOCKING | ✅ Correct | Relabelled **"factor-only fitted share"** with 95% CIs; drift shown; **residual attribution withdrawn** |
| 6 | Hiking-cycle list omitted 1980–81 (and others); "+4pp damage threshold" unsupported; endpoint conditioning is descriptive only | BLOCKING | ✅ Correct | Rebuilt with a **mechanical zigzag rule** (16 upswings); **threshold withdrawn**; "1980–89 = one regime" caveat added |
| 7 | Miner scorecard mixed torque definitions (Newmont **1.56 unadjusted** vs Kinross **1.48 adjusted**). On the published equity torque the ordering was **confirmed** | BLOCKING | ✅ Correct | **"Newmont wrong / cost trajectory beat elasticity" withdrawn.** The scorecard now uses equity torque; cross-company AISC comparisons dropped (G5) |
| 8 | The Zijin pro-rata interpolation does not test gold sensitivity (the scenarios also change AISC and P/E) | BLOCKING | ✅ Correct | **"Ranking inverted / model misordered" withdrawn.** Kept as an observation, plus the factual Conservative-target breach |
| 9 | The "4 low / 3 mid / 1 mixed" tally double-counts overlapping measures and compares only with chosen troughs | SHOULD-FIX | ✅ Correct | Tally removed; evidence grouped by mechanism; **every** sub-200-day episode tested (§8.2) |
| 10 | Portfolio check: wrong instrument and frequency (futures weekly vs GLD monthly); YTD crosses the year boundary; correlation change not significant | SHOULD-FIX | ✅ Correct | Rebuilt on **GLD vs SPY** to the 18-Nov close; Aug-4 window added; CIs and p ≈ 0.11 stated; rebalance claim softened |
| 11 | Untested alternatives: 2013 analog, currencies, China/SGE, GC=F roll/basis, 2008 TIPS liquidity | SHOULD-FIX | ✅ Correct | 2013 quantified (−28.2%, +147bp); EUR/CNY views added; GC vs GLD basis (~1.6pp) flagged (G6); SGE marked unknown; 2008 TIPS caveat added |
| 12 | Date clipping ≠ data vintages; COT not clipped to AS_OF; partial downloads accepted; WGC Q3 dated 3 Nov, not 28 Oct | SHOULD-FIX | ✅ Correct | COT clipped and the **script aborts on an incomplete download**; WGC date fixed; vintage limitation stated (G4) |
| 13 | "Long-term holders have not sold", "Haiyu is doing the damage" and "the Fed is extending, not causing" exceed the evidence | BLOCKING | ✅ Correct | **All three withdrawn**, including from the TL;DR |
| 14 | Scenario weights summed across overlapping scenarios (A + D) | SHOULD-FIX | ✅ Correct | Replaced with **mutually exclusive end-2028 price buckets** |

**Confirmation round (on the rewrite): "not safe as written"** (1 blocking, 6 should-fix, 2 minor), all upheld and fixed. (a) §10.4 framed future observations as *falsifying* a historical fitted share → reframed as weight shifts; causal wording about 2013 and the "demand-profile resemblance" removed. (b) The ≥ +5pp count relied on rounding (1989 = 4.96pp) → **5/5 above, 6 rose/5 fell below**, plus the zigzag-interval caveat. (c) "Magnitudes larger for all three" was wrong (only Kinross) → fixed. (d) The stretch wording overstated scope → "four peaks tested" and the threshold-crossing rule. (e) "Policy real rate rising" contradicted the inflation table → corrected. (f) "Positioning uninformative" went beyond the test (net short 4/8 at lows vs 7.6% of weeks) → reworded. (g) The Volcker banner overstated reproducibility and the 2–3-hike range → "observation dates pinned, vintages not frozen"; **4.375–4.625%**. (h) §8.4 official-demand timing narrowed. Minor: the monthly drawdown is −21.6%, and the §10.2 bucket boundaries are now explicit.

**Found by me during the rebuild:** the instrument check initially showed GLD falling ~4pp less than futures since 3 Sep. The cause was a **date mismatch** (GLD's daily series ended 18 Nov; futures included 19 Nov). All scorecards now run to the **18-Nov close**, the last session closed in every market.

---

## §12 — Reproduce it yourself

```bash
cd gold_fed
python run_gold_fed.py
```

| Output | Contents |
|---|---|
| `data/snapshot.csv` | peak / 3 Sep / 16 Sep / today |
| `data/inflation_2026.csv` | date-aligned CPI YoY and 3-month annualised (G1) |
| `data/factor_regression.csv`, `data/attribution.csv` | §6 (Newey-West CIs, fitted shares, drift) |
| `data/peak_stretch.csv`, `data/stretch_forward_returns.csv` | §8.2 |
| `data/drawdowns.csv`, `data/analog_troughs.csv`, `data/real_price_vs_1980.csv` | §8.1, §8.5 |
| `data/hiking_cycles.csv` | §7.1 (mechanical zigzag) |
| `data/cot_gold_mm.csv`, `data/cot_at_objective_lows.csv` | §8.3 |
| `data/portfolio_check.csv` | §9 (GLD vs SPY) |
| `data/miners_scorecard.csv`, `data/zijin_stakes_scorecard.csv` | §4 |
| `data/currency_and_instrument_check.csv` | §3.3, G6 |
| `charts/*.png` | four charts |

The companion fix to `volcker_warsh/run_volcker_warsh.py` (date-aligned YoY, pinned snapshot) reproduces the corrected [Volcker→Warsh](../volcker_warsh/report_en) figures. *Note (G6): the GC=F row for an unfinished session updates until the close, so a re-run on the same day can move the headline by a few dollars.*

---

## §13 — Sources

**Primary**
1. Federal Reserve, **FOMC statement, 28 Oct 2026** (10–2; Cook and Hammack dissent for +25bp). [federalreserve.gov](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261028a.htm)
2. **World Gold Council, *Gold Demand Trends Q3 2026*** (3 Nov 2026). [gold.org](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-q3-2026)
3. **WGC, *Gold ETF flows — October 2026***. [gold.org](https://www.gold.org/goldhub/research/gold-etfs-holdings-and-flows/2026/11)
4. **CFTC**, disaggregated futures-only Commitments of Traders, 2013–2026, COMEX gold (088691).
5. **FRED**: DFII10, T10YIE, DGS10, DFF, FEDFUNDS, CPIAUCSL, CPILFESL.
6. Company Q3-2026 releases: Newmont, Agnico Eagle, **Kinross** (by-product AISC US$1,917 vs US$1,588 in Q3-2025).

**Secondary / flagged (G2, G4)**
7. AP via Yahoo Finance, *"Fed minutes: higher interest rates needed in December"* (18 Nov 2026).
8. CNBC, *"Why gold prices are falling"* (19 Nov 2026); *"Gold falls 3%… 14-month low"* (17 Nov 2026).
9. CNBC / Yahoo Finance, 30 Jan 2026 (Warsh nomination; silver −31.4%).
10. Axis Intelligence, *Fed rate hike odds 2026* (September dot distribution; Warsh chair date).
11. Straits.live / Strategic Energy Map (Hormuz transits; Brent).
12. `datasets/gold-prices` monthly series; 1974–76 and 1980–82 London fixings, as widely cited.

---

*Analysis and education only. **Not investment advice.** Every computed number is reproducible from `run_gold_fed.py`. Every 2026 event is flagged as point-in-time. Every claim the adversarial review blocked has been withdrawn, not reworded.*
