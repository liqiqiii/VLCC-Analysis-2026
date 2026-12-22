---
layout: default
title: Which Industries Work in Rate Hikes, in Crises, and in Both? (Dec 22, 2026)
---

# Which Industries Work in Rate Hikes, in Crises, and in Both?
## 70 years of US industry returns: 15 Fed tightening cycles, 10 recessions, 8 bear markets
### December 22, 2026 — Cross-Sector Regime Analysis

> **The user's ask:** *"Any potential domains in this interest-rate-increase scene? Check the history: what works well in an economic crisis and in a rate-hike scene, and what's the overlap?"*

> **TL;DR**
> - **There is no robust overlap.** **Healthcare (and pharma) comes closest but is fragile.** On raw relative returns, healthcare beat the market in **10 of 15** tightening cycles (exactly the two-thirds screen), **8 of 10** recessions and **6 of 8** bear markets, the only one of 12 broad industries to clear every screen. Pharma does the same in the 49-industry set (10/15, 7/10, 7/8). **The overlap fails after beta adjustment** (bears 5/8) **and after removing months that are both tightening and crisis** (tightening 8/15). **Since 1983, healthcare beat the market in only 3 of 8 tightening cycles.**
> - **The most consistent single-regime finding: staples and retail beat the market in recessions (9 of 10 each).** This survives beta adjustment and the removal of tightening months. **Food (49-industry): 9/10 raw, 10/10 beta-adjusted.**
> - **Energy: a tightening-cycle candidate that underperformed in most recessions.** It beat the market in **10 of 15** cycles and **5 of 7** high-inflation cycles (CPI ≥ 4%; median **+14.4pp**), but in only **3 of 10 recessions** (**0 of 4 since 1983**). It is not a rule: energy lost 15.1pp in the inflationary 1980–81 cycle. **Insurers** in high-inflation cycles: 5/7 raw, 6/7 beta-adjusted.
> - **Utilities:** **8/10** recessions and **7/8** bears on raw returns, but **the bear-market advantage disappears under beta adjustment (3/8)**; their recession record stays positive (7/10). **Gold miners:** **6 of 8** recessions but only **2 of 12** mechanical tightening episodes, consistent with our [gold page](../gold_fed/report_en).
> - **Weak in both:** durables/autos, real estate (*not* homebuilders) and "Other". **Banks beat the market in only 4 of 15 tightening cycles**, against the popular story.
> - **Beating the market ≠ beating cash:** in the eight bear markets, **the nine broad industries tested beat T-bills in only 0–1 of 8 episodes** (healthcare 0/8, staples 1/8, energy 1/8, the market 0/8). "Defensive" meant losing less in relative terms; it did not mean beating cash. *(These bear windows are dated with hindsight.)*
> - **Statistics:** **21** of 610 one-sided tests reach nominal p ≤ 0.05, against ~**12** expected by chance (discreteness-adjusted). **None survives a Benjamini-Hochberg correction.** Everything here is exploratory.
> - **Live 2026 (16 Sep → 21 Dec close; not pre-registered):** health **+9.4pp**, staples **+8.9pp** and utilities **+7.7pp** vs the S&P 500 (−2.4%). But discretionary is **+9.6pp** and real estate **+6.9pp**, against the historical record. Tech **−5.7pp**, gold miners **−14.3pp**, energy **−1.8pp**. A rotation out of tech fits this table as well as any rate story.
> - **Education/analysis, NOT investment advice.**

---

## ⚠️ Protocol & data-hygiene notice

Two-Step Research Protocol: §2 is the Step-1 draft and §3 is the Step-2 peer review. Rule 4b: §9 records two gpt-6-astra rounds; the first judged the draft **"not safe to publish unchanged"**, and the withdrawn claims are listed there.

| # | Rule-4 flag |
|---|---|
| **R1** | **Industry composition changes over 70 years.** Value-weighted portfolios are dominated by a few names. **Labels are Ken French's SIC groupings:** "Ships" = ship and railroad *equipment* (not tanker operators); "RlEst" ≠ homebuilders; "Gold" = mining equities (not bullion); 49-industry "Hlth" = healthcare *services*. |
| **R2** | **Hand-dated tightening cycles.** Post-1982 dates follow FOMC target changes (FRED DFEDTAR); **1987 is its own cycle** (target increases on 30 Apr, 22 May, 27 Aug, 3–4 Sep and 24 Sep 1987, separated from 1988–89 by the post-crash easing). **Pre-1983 dates are approximate** (discount-rate increases and the start or peak of sustained effective-rate rises). Rules: ≥ 2 tightening actions (the single March 1997 hike is excluded). A mechanical rule and the draft's dates are run as sensitivities. |
| **R3** | **Episodes overlap across regimes** (1973–74, 1987 and 2022 are tightening *and* bear episodes); a shared-month-removed sensitivity is shown. |
| **R4** | **The evidence unit is the episode** (n = 6–15). One-sided binomial **nominal** p-values; Benjamini-Hochberg checked separately. |
| **R5** | **Beta adjustment** = the sum of monthly CAPM residuals per episode, using the full-sample beta (not compounded; betas drift). Astra's alternatives (compounded benchmark, rolling beta) move healthcare's bear count between 5/8 and 6/8 and utilities' between 2/8 and 3/8. |
| **R6** | **Bears** = high-water-mark drawdowns ≥ 20% in **monthly CRSP total returns** (1966 −15.5%, 1980–82 −16.3% and 1990 −16.9% do not qualify). |
| **R7** | **All regimes are dated with hindsight.** Nothing here is a tested real-time timing rule. |
| **R8** | **Data end 2026-10** (CRSP). The 2026 check uses SPDR ETFs to the **21-Dec close**; beta estimates include Sep–Oct 2026, so it is **not out of sample in the strict sense**. |

---

## §1 — Method

- **Returns:** Ken French Data Library, **12 and 49 value-weighted US industry portfolios**, monthly, **1955-01 → 2026-10**. The market is CRSP value-weighted; T-bills = RF.
- **Regimes** (`data/regime_episodes.csv`):

| Regime | Definition | Episodes |
|---|---|---|
| **TIGHTENING (hand)** | First → last tightening month (R2) | **15**: 1955–57, 1958–59, 1963–66, 1967–69, 1972–74, 1977–80, 1980–81, 1983–84, 1987, 1988–89, 1994–95, 1999–2000, 2004–06, 2015–18, 2022–23 |
| **TIGHTENING (mechanical)** | 12-month change in effective fed funds ≥ +1.0pp (≥ 3 months) | **14** |
| **HIGH-INFLATION TIGHTENING** | Hand-dated tightening months with headline CPI YoY ≥ 4% (*high inflation, not "stagnation"*) | **7** |
| **RECESSION** | NBER recession months | **10** |
| **BEAR** | CRSP-market drawdowns ≥ 20%, peak+1 → trough (R6) | **8** |

- **Scores:** **wins/episodes** = the number of episodes in which the industry's compounded return beat the market's (or T-bills'); the median episode excess in **percentage points**; the beta-adjusted version; one-sided binomial p.
- **Classification:** **Lead** = won ≥ 2/3 of episodes; **Lag** = won ≤ 1/3; otherwise **Mixed**. **"Overlap" screen:** ≥ 2/3 of hand-dated cycles, ≥ 60% of mechanical, ≥ 2/3 of recessions **and** ≥ 2/3 of bears.

---

## §2 — Step 1: Concise Research Draft

### Core conclusion
**History does not identify a robust "works in both" industry. Healthcare and pharma come closest on raw relative returns but lose the overlap after beta adjustment or after removing shared months, and healthcare's tightening record is weak since 1983. The steadier findings are single-regime: staples, retail and food outperformed in recessions; energy underperformed in most recessions; utilities' bear-market advantage disappears under beta adjustment. In the bear markets, the broad industries tested almost never beat T-bills.**

### Supporting point 1
**Claim → staples' recession record is the most consistent finding.** *Evidence:* 9/10 raw, 9/10 beta-adjusted, 9/10 with tightening months removed; nominal p = 0.011. **Obtained (§4, §6).**

### Supporting point 2
**Claim → energy is historically associated with tightening cycles but underperformed in most recessions.** *Evidence:* 10/15 cycles, 5/7 high-inflation cycles; recessions 3/10 (0/4 since 1983). Counterexamples: 1980–81 (−15.1pp), 1958–59 (−29.4pp). **Obtained.**

### Supporting point 3
**Claim → healthcare/pharma are the best but fragile two-regime candidates.** *Evidence:* healthcare raw 10/15, 10/14, 8/10, 6/8 (passes); beta-adjusted bears 5/8 (fails); tightening with crisis months removed 8/15 (fails); post-1983 tightening 3/8. **Obtained.**

### Opposing point 1 (against my own conclusion)
**Claim → nearly all of this is noise.** 21/610 nominal hits vs ~12.3 expected; zero BH survivors; n ≤ 15. **Not refuted.**

### Opposing point 2 (against my own conclusion)
**Claim → relative outperformance is the wrong target in a crisis.** The nine broad industries tested beat T-bills in 0–1 of 8 bear episodes. **Obtained** for these industries and these (hindsight-dated) windows. Other assets were not tested.

### Explicitly marked **unknown**
- Current **valuations** of these sectors — **not measured**.
- **Factor exposure** (quality, low-volatility, value) — **not tested**.
- **Non-US** evidence; **bonds, TIPS, commodities, bullion** — **not tested**.
- Whether 2026 produces a **recession or bear market** at all — **unknown**.

---

## §3 — Step 2: Strict Peer Review (of §2, not a rewrite)

1. **Facts that need verification:** pre-1983 cycle dates (R2); French SIC mappings; whether the early-sample healthcare portfolio had enough constituents; the SPDR closes.
2. **Logical leaps / equivocation:** "beat the market" ≠ "made money" (§6.3). Hit rates ignore magnitude. "Overlap" is partly mechanical where regimes share months (R3). The beta-adjustment conclusions depend on the method (R5).
3. **Missing counterexamples / competing explanations:** in **2022** (tightening + oil shock + bear), **energy +62.7pp** dominated and healthcare managed only +8.6pp: the closest modern analog favours energy. Quality and low-volatility factors may explain the defensive results. **49-industry "Hlth" (healthcare services) is weak** (5/11 cycles, 2/6 bears); the strength sits in pharma.
4. **Most important primary sources to add:** Fed historical policy-action records (pre-1983); [French industry definitions](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_49_ind_port.html); sector valuation history; quality and low-vol factor returns; non-US data.
5. **Speculation, not fact:** that any sector *will* outperform in 2026–27; that the 2026 leadership is *caused* by the hikes; any timing rule.

---

## §4 — The results

![Hike vs crisis scatter](charts/hike_vs_crisis_scatter.png)

*Red = passes the raw overlap screen (healthcare only, on the threshold). It does not survive the robustness checks in §6.*

### 4.1 Twelve industries: wins / episodes vs the market

| Industry | Tightening (hand) | Tightening (mech) | High-infl. tightening | Recessions | Bears | Median excess, tightening / recessions / bears (pp) | Beta |
|---|---|---|---|---|---|---|---|
| **Hlth** (healthcare) | **10/15** | **10/14** | **6/7** | **8/10** | **6/8** | +6.1 / +9.1 / +9.3 | 0.83 |
| **NoDur** (staples) | 8/15 | 9/14 | 4/7 | **9/10** | **6/8** | +0.2 / +9.7 / +3.7 | 0.76 |
| **Shops** (retail) | 6/15 | 7/14 | 4/7 | **9/10** | 5/8 | −3.1 / +6.2 / +1.7 | 0.99 |
| **Utils** | 4/15 | 6/14 | 2/7 | **8/10** | **7/8** | −6.7 / +5.0 / +10.0 | 0.53 |
| Telcm | 7/15 | 9/14 | 5/7 | 6/10 | 5/8 | −0.5 / +2.4 / +1.5 | 0.77 |
| **Enrgy** | **10/15** | 8/14 | **5/7** | **3/10** | 5/8 | +4.6 / −6.7 / +11.2 | 0.85 |
| Manuf | **11/15** | 6/14 | 2/7 | **0/10** | 2/8 | +4.0 / −6.2 / −1.8 | 1.12 |
| Money (finance) | 8/15 | 8/14 | 4/7 | 5/10 | 3/8 | +1.1 / +0.2 / −4.5 | 1.05 |
| BusEq (tech) | 9/15 | 5/14 | 2/7 | 5/10 | **2/8** | +3.0 / +0.6 / −5.3 | 1.24 |
| Chems | 5/15 | 4/14 | 1/7 | 6/10 | 5/8 | −5.1 / +2.2 / +4.8 | 0.88 |
| Other | 7/15 | 4/14 | 4/7 | 2/10 | 2/8 | 0.0 / −6.0 / −3.9 | 1.12 |
| **Durbl** (durables, autos) | **5/15** | **3/14** | **1/7** | **2/10** | 3/8 | **−12.3** / −6.0 / −4.3 | 1.23 |

### 4.2 After removing beta (wins / episodes, CAPM residuals)

| Industry | Tightening (hand) | Tightening (mech) | High-infl. | Recessions | Bears | Read |
|---|---|---|---|---|---|---|
| Hlth | 12/15 | 9/14 | 5/7 | 8/10 | **5/8** | Bear record falls below 2/3 → **fails the screen** |
| NoDur | 8/15 | 9/14 | 4/7 | **9/10** | **3/8** | Recession record holds; bear advantage disappears |
| Shops | 6/15 | 6/14 | 4/7 | **9/10** | 5/8 | Recession record holds |
| Utils | 6/15 | 7/14 | 3/7 | 7/10 | **3/8** | Bear advantage (7/8) disappears; recessions still positive |
| Enrgy | 11/15 | 8/14 | 5/7 | **3/10** | 5/8 | Tightening record and recession weakness both hold |

### 4.3 Forty-nine industries (selected): wins / episodes, raw \| beta-adjusted

| Industry (49) | Tightening (hand) | Tightening (mech) | High-infl. | Recessions | Bears |
|---|---|---|---|---|---|
| **Drugs** (pharma) | 10/15 \| 10/15 | 10/14 \| 9/14 | 5/7 \| 4/7 | 7/10 \| 8/10 | **7/8** \| 5/8 |
| **Smoke** (tobacco) | 9/15 \| 10/15 | 10/14 \| 10/14 | 5/7 \| 5/7 | **9/10** \| **9/10** | **7/8** \| 5/8 |
| **Food** | 6/15 \| 6/15 | 9/14 \| 8/14 | 5/7 \| 4/7 | **9/10** \| **10/10** | 7/8 \| 4/8 |
| **Guns** (defense) | 8/13 \| 9/13 | 6/12 \| 7/12 | 5/7 \| 5/7 | 6/8 \| 6/8 | 5/7 \| 4/7 |
| **Insur** | 8/15 \| 8/15 | 9/14 \| 9/14 | 5/7 \| **6/7** | 5/10 \| 5/10 | 4/8 \| 4/8 |
| **Oil** | 10/15 \| 11/15 | 8/14 \| 8/14 | 5/7 \| 6/7 | **3/10** \| **3/10** | 5/8 \| 5/8 |
| **Gold** (miners) | 7/13 \| 8/13 | **2/12** \| **2/12** | 2/7 \| 2/7 | **6/8** \| **6/8** | 5/7 \| 5/7 |
| **Util** | 4/15 \| 6/15 | 6/14 \| 7/14 | 2/7 \| 3/7 | 8/10 \| 7/10 | 7/8 \| **3/8** |
| **Banks** | **4/15** \| 6/15 | 6/14 \| 6/14 | 3/7 \| 3/7 | 6/10 \| 6/10 | 3/8 \| 3/8 |
| **RlEst** | 4/15 \| 4/15 | 4/14 \| 5/14 | 3/7 \| 3/7 | 4/10 \| 3/10 | **2/8** \| 2/8 |
| **Chips** | 10/15 \| 9/15 | 6/14 \| 7/14 | 3/7 \| 4/7 | 5/10 \| 6/10 | **1/8** \| 5/8 |
| **Softw** | 7/12 \| 7/12 | 4/12 \| 5/12 | 3/7 \| 3/7 | 7/8 \| 7/8 | 2/7 \| 3/7 |
| Hlth (*services*) | 5/11 \| 5/11 | 6/10 \| 6/10 | 4/6 \| 4/6 | 6/8 \| 6/8 | 2/6 \| 3/6 |

*(Complete tables: `data/industry_regime_scores.csv`, `data/beta_adjusted_scores.csv`. Gold, Guns, Softw and Hlth-services have shorter histories, hence the different denominators.)*

### 4.4 Classification (raw; Lead ≥ 2/3, Lag ≤ 1/3, else Mixed)

| Industry | Tightening (hand / mech) | Recessions | Bears | Note |
|---|---|---|---|---|
| **Healthcare** | **Lead / Lead** | **Lead** | **Lead** | Only full pass; fragile (§6) |
| **Pharma (49)** | **Lead / Lead** | **Lead** | **Lead** | Same; beta-adjusted bears 5/8 |
| **Staples** | Mixed / Mixed | **Lead** | **Lead** | Bear lead disappears after beta |
| **Tobacco (49)** | Mixed / Lead | **Lead** | **Lead** | Bear lead weakens after beta (5/8) |
| **Food (49)** | Mixed / Mixed | **Lead** | **Lead** | Recessions 10/10 after beta |
| **Retail** | Mixed / Mixed | **Lead** | Mixed | |
| **Utilities** | **Lag** / Mixed | **Lead** | **Lead** | Bear lead disappears after beta |
| **Gold miners (49)** | Mixed / **Lag** | **Lead** | **Lead** | Tightening is the weak leg |
| **Energy** | **Lead** / Mixed | **Lag** | Mixed | High-inflation tightening 5/7 |
| **Insurers (49)** | Mixed / Mixed | Mixed | Mixed | High-inflation tightening 6/7 after beta |
| **Manufacturing** | **Lead** / Mixed | **Lag** | **Lag** | |
| **Banks (49)** | **Lag** / Mixed | Mixed | Mixed | |
| **Tech (BusEq)** | Mixed / Mixed | Mixed | **Lag** | Chips 1/8 in bears |
| **Durables** | **Lag** / **Lag** | **Lag** | Mixed | |
| **Real estate (49)** | **Lag** / **Lag** | Mixed | **Lag** | |

---

## §5 — Episode by episode: excess vs the market in each tightening cycle (pp)

| Cycle | Market | Energy | Utilities | Staples | Health | Finance | Tech | Durables |
|---|---|---|---|---|---|---|---|---|
| 1955–57 | +31.7% | +26.8 | −15.1 | −20.5 | +31.4 | −21.3 | +10.9 | +12.5 |
| 1958–59 | +26.5% | −29.4 | −9.7 | +7.3 | +32.3 | −15.1 | +20.8 | +11.4 |
| 1963–66 | +30.6% | +4.0 | −16.6 | −4.0 | +29.7 | −30.4 | +41.9 | −9.4 |
| 1967–69 | +8.2% | +8.1 | −3.7 | +2.7 | +11.5 | +32.9 | −5.3 | −11.1 |
| **1972–74** | **−27.3%** | **+25.8** | +0.6 | −9.0 | +7.9 | −11.0 | −6.5 | −12.6 |
| **1977–80** | +27.4% | **+64.7** | −7.0 | −8.2 | +0.6 | +4.1 | −7.9 | −33.4 |
| 1980–81 | +18.0% | **−15.1** | −13.7 | +2.6 | +14.1 | +7.3 | +3.0 | +4.0 |
| 1983–84 | +16.3% | +28.1 | +0.9 | +12.8 | −15.7 | +1.1 | −13.5 | +3.3 |
| 1987 | +9.5% | +0.9 | −12.8 | +3.0 | −0.5 | −5.2 | +0.8 | +5.3 |
| 1988–89 | +25.8% | −2.1 | −4.9 | +21.9 | −3.0 | +1.2 | −24.8 | −12.9 |
| 1994–95 | +3.0% | −0.4 | −6.7 | +4.8 | +11.6 | +1.6 | +16.9 | −24.2 |
| 1999–2000 | +10.7% | +4.6 | −12.7 | −20.8 | +6.1 | −13.5 | **+40.0** | −23.3 |
| 2004–06 | +20.2% | **+60.9** | +30.2 | −5.9 | −20.4 | +2.6 | −16.8 | −23.3 |
| 2015–18 | +29.1% | −34.3 | +4.3 | −23.6 | −3.4 | +1.9 | +20.0 | −31.8 |
| **2022–23** | +5.8% | **+25.1** | −0.5 | +0.2 | +0.5 | −9.6 | +6.7 | −12.3 |

**Energy's large wins (1972–74, 1977–80, 2004–06, 2022–23) came in cycles with a commodity or inflation shock, but the inflationary 1980–81 cycle was a −15.1pp loss.** That is a historical association, not a rule. The 2026 cycle is an oil-shock cycle (Hormuz), yet Brent has *fallen* since the first hike (~US$106 → ~US$88), and XLE has lagged (§7).

---

## §6 — Robustness and the absolute-return check

### 6.1 Sensitivity (wins / episodes)

| Industry | Tightening | Crisis months removed | Draft dates (n=14) | Without 1987 | Recessions | Tightening months removed | Bears | Tightening months removed |
|---|---|---|---|---|---|---|---|---|
| **Hlth** | 10/15 | **8/15** | 11/14 | 10/14 | 8/10 | 8/10 | 6/8 | **5/8** |
| **NoDur** | 8/15 | 7/15 | 7/14 | 7/14 | **9/10** | **9/10** | 6/8 | 6/8 |
| **Enrgy** | 10/15 | 9/15 | 10/14 | 9/14 | **3/10** | **2/10** | 5/8 | 6/8 |
| Utils | 4/15 | 4/15 | 5/14 | 4/14 | 8/10 | 7/10 | 7/8 | 7/8 |
| Shops | 6/15 | 7/15 | 6/14 | 6/14 | **9/10** | **9/10** | 5/8 | 3/8 |
| Money | 8/15 | 9/15 | 8/14 | 8/14 | 5/10 | 6/10 | 3/8 | 5/8 |
| BusEq | 9/15 | 10/15 | 8/14 | 8/14 | 5/10 | 6/10 | 2/8 | 2/8 |
| Durbl | 5/15 | 5/15 | 4/14 | 4/14 | 2/10 | 3/10 | 3/8 | 3/8 |

### 6.2 Pre-1983 vs post-1983 hit rates (vs the market)

| Industry | Tightening pre / post | Recessions pre / post | Bears pre / post |
|---|---|---|---|
| Hlth | **7/7** / **3/8** | 0.67 / 1.00 | 0.33 / 1.00 |
| NoDur | 3/7 / 5/8 | 1.00 / 0.75 | 0.33 / 1.00 |
| Enrgy | 5/7 / 5/8 | 0.50 / **0.00** | 0.67 / 0.60 |
| Utils | 1/7 / 3/8 | 1.00 / 0.50 | 1.00 / 0.80 |
| Money | 3/7 / 5/8 | 0.50 / 0.50 | 0.00 / 0.60 |

**Healthcare's tightening record is a pre-1983 phenomenon** (7/7 → 3/8). Since 1983 its crisis record is strong but its tightening record is not.

### 6.3 Did they beat **T-bills**? (wins / episodes, absolute)

| | Tightening (hand) | Recessions | **Bear markets** |
|---|---|---|---|
| Market | 11/15 | 3/10 | **0/8** |
| Hlth | 11/15 | 7/10 | **0/8** |
| NoDur | 12/15 | 6/10 | **1/8** |
| Enrgy | 10/15 | 3/10 | **1/8** |
| Utils | 7/15 | 6/10 | **0/8** |
| Shops | 10/15 | 7/10 | **0/8** |
| Money | 11/15 | 5/10 | **0/8** |
| Telcm / BusEq / Durbl | 8/15 · 9/15 · 7/15 | 5/10 · 5/10 · 3/10 | **0/8** each |

**In the eight bear markets, the nine broad industries tested beat T-bills in only 0–1 episodes each.** Underperforming T-bills does not by itself prove a nominal loss, and these windows are trough-dated with hindsight. In tightening cycles themselves, equities usually *did* beat T-bills (market 11/15).

### 6.4 Significance

| Measure | Value |
|---|---|
| Industry × regime rows | 305 |
| Nominal p ≤ 0.05, raw / beta-adjusted | **13 / 8** (21 of 610 individual tests) |
| Expected under a fair coin (discreteness-adjusted) | **~12.3** |
| Rows significant on both measures | 6 |
| **Benjamini-Hochberg survivors (q = 0.05)** | **0** |

Among the 12-industry rows: staples and retail in recessions (9/10, nominal p = 0.011 on both measures); healthcare in tightening (beta-adjusted 12/15, p = 0.018; **raw 10/15, p = 0.151**). **Exploratory only.**

---

## §7 — Live 2026: SPDR sectors, 16-Sep close → 21-Dec close (not pre-registered)

| ETF | Sector | Return | vs S&P 500 | Historical classification |
|---|---|---|---|---|
| XLY | Discretionary | +7.2% | **+9.6pp** | Durables lag in tightening ❌ |
| XLV | Health | +7.0% | **+9.4pp** | Best (fragile) two-regime candidate ✅ |
| XLP | Staples | +6.5% | **+8.9pp** | Recession lead ✅ |
| XLU | Utilities | +5.3% | +7.7pp | Tightening lag ⚠️ |
| XLRE | Real estate | +4.5% | +6.9pp | Lag ❌ |
| XLC | Communications | +2.6% | +5.0pp | — |
| XLI | Industrials | −0.6% | +1.8pp | — |
| XLF | Financials | −1.0% | +1.4pp | — |
| XLB | Materials | −1.7% | +0.7pp | — |
| SPY | S&P 500 | −2.4% | — | |
| XLE | Energy | −4.2% | −1.8pp | Tightening lead, but oil falling ⚠️ |
| XLK | Tech | −8.1% | −5.7pp | Competing explanation: AI-valuation de-rating |
| GDX | Gold miners | −16.7% | −14.3pp | Mechanical-tightening lag ✅ |

**Read:** healthcare and staples leading fits the record; **discretionary and real estate leading does not.** A plain rotation *out of tech* fits the whole table. **Three months; no inference.**

---

## §8 — What this means for the domains this repo follows (position-only, not advice)

| Domain | What this study can and cannot say |
|---|---|
| **Gold / miners** ([gold_fed](../gold_fed/report_en)) | French "Gold" (miners): 2/12 mechanical tightening episodes, 6/8 recessions, 5/7 bears. Consistent with the 2026 drawdown. Whether a recession would help is a **historical association**, not a tested timing rule (R7) |
| **Banks** ([tail_hedge sectors](../tail_hedge/report_sectors_en)) | "Banks" won 4/15 tightening cycles. The industry-level record does **not** support "higher rates help banks" |
| **Energy** | 10/15 tightening, 5/7 high-inflation cycles; **underperformed in 7 of 10 recessions** (all 4 since 1983) |
| **VLCC tankers** ([vlcc_cycles](../vlcc_cycles/report_en)) | **Not testable here.** "Ships" is ship and railroad equipment, not tanker operators |
| **Homebuilders** ([Lennar](../55_Lennar_vs_Mitsui_Cycle_EN)) | **Not testable here.** "RlEst" is not homebuilders |
| **AI / tech** ([ai_bubble](../ai_bubble/report_en)) | BusEq beat the market in 2/8 bears and Chips in 1/8 (raw); both high-beta |

### Regime positioning summary (CRule 1 format)

```
Current regime:     TIGHTENING (Fed 2 hikes; ECB and BoJ also hiking). Headline CPI ~3.7%
                    (just under the 4% high-inflation line), core ~2.9%. No recession, no bear
                    market yet (S&P ≈ −6% from its 6-Oct high).
Historical analog:  2022–23 (tightening + oil shock); 1972–74 / 1977–80 (oil-shock tightening).
Historical associations (exploratory; none BH-significant):
  - tightening only:           energy 10/15, healthcare 10/15 (3/8 since 1983), insurers in
                               high-inflation cycles
  - recessions:                staples, retail, food 9/10; energy 3/10
  - bear markets:              low-beta sectors lost less vs the market; the broad industries
                               tested beat T-bills in 0–1 of 8
Overlap (both legs):  no robust candidate; healthcare/pharma are the best fragile ones.
Key risk:             statistically weak patterns; valuations not checked; 2026 sector
                      composition differs from history.
```

---

## §9 — GPT-6-Astra adversarial review (Rule 4b)

**Round 1: "Not safe to publish unchanged."** No transcription errors in 416 cells, but several headline interpretations failed.

| # | Finding | Severity | Action |
|---|---|---|---|
| 1 | Cycle dates wrong in places: 1958 late; **1963–65 missing**; **"1987-01" was an easing month**; 1997 unaddressed | BLOCKING | **Rebuilt** with stated rules (R2); the draft dates kept as a sensitivity |
| 2 | "17/610, fewer than ~30 by chance" mixed denominators and ignored discreteness | BLOCKING | **Withdrawn.** 21/610 vs ~12.3; 0 BH survivors |
| 3 | Healthcare does not keep the overlap after beta adjustment | BLOCKING | **Withdrawn** "survives beta"; now "fragile" |
| 4 | Shared tightening/crisis months inflate the overlap | BLOCKING | Sensitivity added; **"no robust overlap"** |
| 5 | **"Ships" ≠ tankers; "RlEst" ≠ homebuilders**; miners ≠ bullion | BLOCKING | **VLCC and Lennar inferences withdrawn**; labels clarified (R1) |
| 6 | Mechanical rule truncated FEDFUNDS before differencing | SHOULD-FIX | Fixed |
| 7 | Narrative mismatches across classifications | SHOULD-FIX | Explicit wins/episodes and the Lead/Mixed/Lag table (§4.4) |
| 8 | Relative ≠ absolute | SHOULD-FIX | T-bill test added (§6.3); other assets marked untested |
| 9 | "Energy wins whenever the Fed fights inflation"; "stagflationary"; timing claims; "out of sample" | SHOULD-FIX | Qualified; "high-inflation tightening"; R7; "not pre-registered" |
| 10 | Unfinished 22-Dec session | SHOULD-FIX | 21-Dec close |

**Round 2 (confirmation): still "not publish-ready unchanged".** All numbers reconciled, but categorical wording remained.

| # | Finding | Action |
|---|---|---|
| 11 | "Utilities are a crisis winner only because of low beta" contradicts their 7/10 beta-adjusted recession record | Restated: **the bear advantage disappears under this beta adjustment; the recession record stays positive** |
| 12 | Cash claims generalised beyond the 9 tested industries and the hindsight-dated windows | Restated as **"the nine broad industries tested beat T-bills in 0–1 of 8"** |
| 13 | **The 1987 exclusion ("< 2 FOMC target actions") was unsupported** | **Checked DFEDTAR: it was false.** 1987 had target increases on 30 Apr, 22 May, 27 Aug, 3–4 Sep and 24 Sep. **1987 is now a 15th cycle** in the main set. Healthcare 10/14 → **10/15 (raw p 0.090 → 0.151)** |
| 14 | §4.4 quadrants contradicted the scores (energy 5/8 bears; insurers neutral; staples 7/14 neutral; pharma's screen status) | Replaced with the **Lead/Mixed/Lag** classification (§4.4) |
| 15 | "Single most important variable", "worst placed", "reliable recession loser" | Replaced with observed hit rates and "historical association" |
| 16 | n = 6–15, nominal p wording; hard-coded market T-bill count; "all findings upheld" | Fixed; the market count is now computed |

---

## §10 — Reproduce it yourself

```bash
cd rate_hike_sectors
python run_regimes.py
```

| Output | Contents |
|---|---|
| `data/regime_episodes.csv` | all regime episodes |
| `data/industry_regime_scores.csv` | raw hit rates and median episode excess (12 and 49 industries) |
| `data/beta_adjusted_scores.csv` | CAPM-residual wins, binomial p |
| `data/significance_counts.csv` | §6.4 |
| `data/sensitivity.csv` | §6.1 and §6.3 |
| `data/robustness_halves.csv` | §6.2 |
| `data/overlap.csv`, `data/episode_detail.csv` | §4, §5 |
| `data/live_2026_sectors.csv` | §7 |
| `charts/hike_vs_crisis_scatter.png` | §4 |

## §11 — Sources

1. **Kenneth R. French Data Library**: 12 and 49 Industry Portfolios; Fama/French factors (CRSP, to 2026-10); [49-industry definitions](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_49_ind_port.html).
2. **FRED**: FEDFUNDS, USREC (NBER), CPIAUCSL, DFEDTAR (1987 target changes).
3. **yfinance**: SPDR sector ETFs and GDX (16 Sep → 21 Dec 2026 closes).

---

*Analysis and education only. **Not investment advice.** Every number is reproducible from `run_regimes.py`. Claims the adversarial reviews blocked have been withdrawn, as recorded in §9.*
