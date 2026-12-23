---
layout: default
title: Which S&P 500 / Nasdaq-100 Stocks Trade Far Below Their Own and Their Industry's P/E — and Why? (Dec 23, 2026)
---

# Which S&P 500 / Nasdaq-100 Stocks Trade Far Below Their Own and Their Industry's P/E — and Why?
## A low-valuation screen, a P/B lens for Lennar-type turnarounds, and a test of the "high rates" explanation
### December 23, 2026 — Cross-Market Valuation Screen (prices: 22-Dec-2026 close)

> **The user's ask:** *"Look at the S&P 500 and Nasdaq-100: which companies have a P/E significantly below their own average and their industry's average, and why? I think companies like Lennar are good examples of distressed turnarounds, or their valuations have been pressed down by high rates."*

> **TL;DR**
> - **Screen A (P/E ≤ 70% of the company's own 10-year median AND ≤ 70% of its peer median): 52 hits; 18 carry no data flag.** Seven pass under **every** variation (thresholds 0.6/0.7, 5-year and 10-year medians, filing-date pricing): **ADBE, INTU, ADSK, FICO, PYPL, ZTS, BMY**.
> - **Why (from one dated source per company; treat these as hypotheses, not proven causes):** three are **AI-disruption fears in software** (ADBE 11.5× vs own 46×, INTU 15.9× vs 52×, ADSK 25× vs 61×). **FICO** faces a **policy** change (FHFA let lenders use VantageScore), but no FICO revenue loss is shown yet. **PYPL** has execution and competition problems, **ZTS** weaker pet-health demand, and **BMY** a patent cliff plus a trial failure.
> - **High rates are not where the deep discounts are.** Comparing each company only with its own history, ex-real-estate, only **10.7%** of rate-sensitive companies trade at ≤ 70% of their own median P/E, against **25.5%** of other companies. On P/B it is **8.3% vs 22.6%**. The *median* rate-sensitive company is slightly below its own P/E history (0.95× vs 1.00×) but slightly above on P/B (1.08× vs 1.02×). This is descriptive, not a causal test, and the 10-year history already includes 2022–24 high rates.
> - **Lennar cannot be found with P/E, and that is the point.** At a cycle trough earnings collapse, so P/E rises: **11.9× on SEC data through Q3** and **18.2× on Yahoo's figure including Q4** (Q4 GAAP EPS was $0.06), against an own median of 10.0×. **On P/B it is cheap: 0.70× book = 0.51× its own history and 0.44× the other homebuilders**, while DHI (0.96× peers) and PHM (1.04×) are not. **But Lennar's earnings yield on book is only 3.8–5.9%, vs DHI 11.9% and PHM 13.2%**, so part of the discount is simply lower profitability.
> - **"Lennar-like" (P/B far below own history and peers, earnings positive but < 80% of normal, ex-real-estate): HRL, LYB, PFE, LEN.** WAT also passes mechanically but is excluded: its stock-funded combination with BD lifted book equity from $2.56bn to $15.2bn.
> - **gpt-6.3-astra reviewed this twice.** Round 1 found the first version unpublishable (missing SEC data for every ticker beginning with "M", Lennar's FY2025 missing, stale data inside peer medians, non-robust counts, overstated causal claims). Everything was rebuilt (§7).
> - **Education/analysis, NOT investment advice.** No backtest shows that "cheap vs own history" predicts returns.

---

## ⚠️ Protocol & data-hygiene notice

Two-Step Research Protocol: §2 is the Step-1 draft and §3 is the Step-2 review. Rule 4b: §7 records two gpt-6.3-astra rounds.

| # | Flag |
|---|---|
| **D1** | **Universe = current constituents** (S&P 500 + Nasdaq-100 = 518 tickers / 515 issuers), frozen on 22-Dec-2026. There is survivorship: past members that fell out are not included. |
| **D2** | **GICS** comes from the S&P list. The 15 Nasdaq-100-only names are **mapped via their Yahoo industry** to the most common GICS sub-industry (flagged). |
| **D3** | **SEC XBRL companyfacts drops class-dimensioned facts.** EPS falls back to net income ÷ diluted shares (labelled). **12 issuers have no usable annual EPS** (V, STZ, KKR, ARES, ERIE, CCEP, FER, TRI, plus new listings ANT, SPCX, HONA, VYLR); **8 are stale** (BKR, BRK.B, EXC, HSY, MNST, REG, SKYD, VRSN). XOM's history is merged from its pre-2026 CIK. |
| **D4** | **Freshness filter:** a P/E or P/B enters peer medians, screens and rate statistics only if its trailing EPS or book value is dated on or after **1 May 2026** (36 P/E and 43 P/B observations dropped). |
| **D5** | **TTM EPS** = latest FY + current YTD − prior YTD (approximate, because share counts change). Companies that have reported only by press release (e.g. Lennar's FY26 Q4) are **one quarter behind** in SEC data; the Yahoo figure is shown alongside. |
| **D6** | **Own history uses first-filed annual EPS** (what the market saw), split-adjusted, and the FY-end close. Sensitivity: close on the filing date. Yahoo's fractional spin-off "splits" are applied to both price and per-share data, so multiples are unaffected. |
| **D7** | **Book value** = parent stockholders' equity ÷ period-end shares (fallbacks: cover-page shares, weighted shares; basis recorded). Multi-class issuers such as Lennar use weighted diluted shares, so their P/B is **approximate**. |
| **D8** | Company "reasons" come from one dated source each, gathered by a research agent. They are **hypotheses about why the market de-rated**, not established causes. |

---

## §1 — Method

- **Screen A (P/E):** P/E ≤ 0.70 × the company's **own 10-year median P/E** (≥ 5 positive years) **and** ≤ 0.70 × the **peer median**. Peers exclude the issuer itself and are de-duplicated by CIK. ≥ 4 other sub-industry peers → "sub-industry"; 2–3 → "THIN sub-industry" (flagged); otherwise the GICS sector median ("SECTOR PROXY", flagged).
- **Flags (do not remove a name, they call for checking):** real estate (P/E is the wrong metric, use P/FFO); consensus forward EPS < 75% of trailing (one-off or falling earnings); trailing EPS > 3× the 10-year median (peak cycle, or a grown earnings base); SEC vs Yahoo trailing EPS differ > 25%; stale data; inferred GICS; derived EPS; thin or sector-proxy peers; manual corporate events (PTC: pending Schneider acquisition at $205/share; APTV: Versigent spin-off).
- **Screen C (P/B):** the same structure using P/B.
- **"Lennar-like":** in Screen C, non-real-estate, trailing EPS **positive but < 0.8×** its 10-year median.
- **Rates test:** the share of "rate-sensitive" companies (a predefined list: homebuilders, banks, consumer finance, insurers, autos, building products, utilities, asset managers…) among the cheap names vs the eligible universe, ex-real-estate, **plus an own-history-only comparison with no peer condition**, so that a whole industry de-rating together is not hidden.

---

## §2 — Step 1: Concise Research Draft

### Core conclusion
**The deepest P/E discounts relative to each company's own history and its peers sit in software (AI-disruption fears), health care and payments, not in rate-sensitive industries. A P/E screen structurally misses Lennar-type cyclical turnarounds, because trough earnings make P/E look high. On P/B, Lennar is cheap against both its history and its peers, but part of that discount is lower profitability.**

### Supporting points
1. **Seven names survive every robustness variation.** *Evidence:* sensitivity table (§4.1). **Obtained.**
2. **Rate-sensitive companies are under-represented among deep own-history discounts.** *Evidence:* 10.7% vs 25.5% (P/E), 8.3% vs 22.6% (P/B), no peer condition. **Obtained (descriptive).**
3. **Lennar's P/E is not low, but its P/B is.** *Evidence:* §5. **Obtained.**

### Opposing points
1. **"Below own history" may be correct pricing of structural decline** (AI substitution, cord-cutting, patent cliffs), not an opportunity. **Not refuted.**
2. **The signal has never been backtested here.** Whether low P/E vs own history predicts excess returns is **unknown**.

### Unknown
- Normalised earnings for each name.
- Whether the Q4 2026 results already filed by press release change the hits.
- Valuation on adjusted (non-GAAP) earnings.

---

## §3 — Step 2: Strict Peer Review (of §2, not a rewrite)

1. **Facts to verify:** the 8-K-only Q4 figures (D5); multi-class EPS and book values (D3, D7); the inferred GICS for Nasdaq-100-only names.
2. **Logical leaps:** "cheap vs history" ≠ "undervalued". A 10-year median of a company whose business changed (e.g. a former high-growth name now mature) is a weak anchor. The hypergeometric p-values treat stocks as independent draws, so they are illustrative only.
3. **Missing counterexamples:** industry-wide de-ratings are masked by the peer condition; the own-history-only test addresses part of this. Cheap stocks can stay cheap for years: the 2011–15 "value trap" pattern.
4. **Primary sources to add:** each company's latest 10-K/10-Q and Q4 releases; FHFA credit-score documentation (FICO); consensus normalised EPS.
5. **Speculation:** every "reason" in §4.2 is a hypothesis; any statement that a name *will* re-rate.

---

## §4 — Screen A: low P/E vs own history and peers

### 4.1 Robustness

| Threshold | Hits (10y) | Industry-qualified peers | Hits (5y median) | Hits (filing-date price) | **Unflagged** |
|---|---|---|---|---|---|
| 0.6 | 33 | 18 | 32 | 33 | **7** |
| **0.7** | **52** | 30 | 47 | 55 | **18** |
| 0.8 | 74 | 43 | 72 | 77 | 28 |

### 4.2 The 18 unflagged names (threshold 0.7)

| Ticker | P/E | Own 10y median | vs own | Peer median | vs peer | Robust core | Reason (hypothesis; source date) |
|---|---|---|---|---|---|---|---|
| **ADBE** | 11.5 | 46.2 | 0.25 | 42.2 | 0.27 | ✅ | AI-disruption fear; FY27 sales outlook below consensus (9-Dec-2026) |
| **PYPL** | 10.6 | 41.8 | 0.25 | 25.5 | 0.42 | ✅ | Branded-checkout growth slowed to 1%; CEO replaced (3-Feb-2026) |
| **INTU** | 15.9 | 52.3 | 0.30 | 42.2 | 0.38 | ✅ | AI tax/accounting competition; FY27 growth guide 9–10% vs 14% (26-Aug-2026) |
| BSX | 19.4 | 61.6 | 0.31 | 31.6 | 0.61 | | 2026 growth guide cut ~11% → ~4% (22-Dec-2026) |
| **FICO** | 17.3 | 48.9 | 0.35 | 42.2 | 0.41 | ✅ | FHFA allowed VantageScore 4.0 (> 9% of GSE loans since May); **no FICO revenue loss shown, mortgage revenue +72%** (Sept/Nov-2026) |
| **ZTS** | 14.0 | 35.8 | 0.39 | 38.7 | 0.36 | ✅ | US companion-animal revenue −8% in Q3 (5-Nov-2026) |
| **ADSK** | 25.0 | 60.6 | 0.41 | 42.2 | 0.59 | ✅ | AI-disruption fear; profit guide below estimates (27-Aug-2026) |
| RMD | 21.8 | 37.7 | 0.58 | 31.6 | 0.69 | | GLP-1 demand fear, not yet in results (Jul-2026) |
| **BMY** | 12.4 | 21.0 | 0.59 | 38.7 | 0.32 | ✅ | Eliquis patent loss; milvexian trial failed (15-Dec-2026) |
| PCG | 10.6 | 17.4 | 0.61 | 18.9 | 0.56 | | California wildfire law lacked liability protections (31-Aug-2026) |
| PPG | 16.5 | 26.8 | 0.62 | 31.4 | 0.53 | | Auto-refinish volumes down double digits (28-Jul-2026) |
| CVS | 9.2 | 14.6 | 0.63 | 19.4 | 0.47 | | Medical-cost pressure; outlook underwhelmed (5-Aug-2026) |
| MDT | 17.9 | 28.4 | 0.63 | 31.6 | 0.57 | | Revenue miss tied to MiniMed spin-off timing (24-Nov-2026) |
| ORCL | 20.2 | 30.7 | 0.66 | 42.2 | 0.48 | | ~$70bn FY27 capex and debt concerns (11-Jun-2026) |
| TROW | 9.5 | 14.5 | 0.66 | 15.7 | 0.61 | | Persistent active-equity outflows, −$6.5bn in Q2 (31-Jul-2026) |
| NCLH | 10.1 | 15.3 | 0.66 | 18.3 | 0.55 | | Weaker bookings and fuel; EPS guide cut (4-May-2026) |
| QCOM | 12.7 | 19.0 | 0.67 | 40.8 | 0.31 | | Apple modem transition; handset revenue −26% (4-Nov-2026) |
| MSFT | 24.0 | 34.4 | 0.70 | 60.5 | 0.40 | | Return on AI capex questioned; capex +66% (28-Jan-2026) |

*Full list with flags: `data/screen_A.csv`. Flagged names include peak-cycle or grown-base earnings (NVDA, MU, CRM, FSLR, VLO, MPC, PSX, CF, ALL), one-off or about-to-fall trailing earnings (FIS, EIX, YUM, MKC, HON, KMB, FDX), REITs, and thin or sector-proxy peers (CMCSA, LDOS, ROP, ACN, CTSH, UHS, ALGN, COO, DECK, …).*

**Read:** by count, the robust core is **mostly technology/software (4 of 7) and health care (2 of 7)**. Not one is a rate-sensitive business.

---

## §5 — Lennar and the P/B lens

| | Lennar | DHI | PHM | NVR |
|---|---|---|---|---|
| Trailing EPS (SEC, through last 10-Q) | 5.28 (to 31-Aug) | 10.11 | 9.36 | 361.76 |
| Trailing EPS (Yahoo, incl. Q4 8-K) | **3.44** | 9.84 | 8.99 | 361.76 |
| P/E (SEC) / own 10y median | 11.9 / 10.0 → **1.19×** | 1.07× | 1.41× | 0.81× |
| **P/B** | **0.70** | 1.53 | 1.59 | 3.70 |
| P/B vs own 10y median | **0.51×** | 0.79× | 0.89× | 0.71× |
| P/B vs other homebuilders (n=3) | **0.44×** | 0.96× | 1.04× | 2.42× |
| Earnings / book (SEC · Yahoo) | **5.9% · 3.8%** | 11.9% · 11.6% | 13.2% · 12.6% | 27.9% |

*Lennar's FY26 Q4 (16-Dec-2026): orders −20%, GAAP EPS $0.06, home-sales gross margin 12.2% (14.4% ex-impairments).*

**Two readings that the data cannot separate:**
1. **A trough-cycle discount**: rates hit demand and margins, which is the turnaround thesis.
2. **A rational discount for lower profitability:** Lennar earns half of DHI's return on book. A lower P/B is what a lower ROE should produce.

### "Lennar-like": Screen C, positive but depressed earnings, ex-real-estate

| Ticker | P/B | Own 10y P/B | vs own | vs peers | EPS vs 10y median | Note |
|---|---|---|---|---|---|---|
| HRL | 1.27 | 3.32 | 0.38 | 0.69 | 0.57 | Retail volume −8%; FY27 guide below FY26 (3-Dec-2026); SEC vs Yahoo EPS differ |
| LYB | 1.36 | 2.80 | 0.48 | 0.45 | 0.42 | Chemicals downturn; China capacity |
| LEN | 0.70 | 1.38 | 0.51 | 0.44 | 0.68 | See above; thin peer group |
| PFE | 1.68 | 3.14 | 0.54 | 0.22 | 0.40 | Post-COVID earnings base |
| ~~WAT~~ | 3.10 | 8.83 | 0.35 | 0.46 | 0.25 | **Excluded:** stock-funded BD combination raised book equity $2.56bn → $15.2bn |

*Loss-makers in Screen C, listed separately: MSTR, COIN, FISV, BAX, IP, DOW, GPN. Full list: `data/screen_C.csv`.*

---

## §6 — Did high rates press valuations? (descriptive)

| Measure (ex-real-estate) | Rate-sensitive | Others |
|---|---|---|
| Median P/E vs own 10y median | **0.95×** | 1.00× |
| Share with P/E ≤ 0.7× own | **10.7%** | 25.5% |
| Median P/B vs own 10y median | 1.08× | 1.02× |
| Share with P/B ≤ 0.7× own | **8.3%** | 22.6% |
| Share of Screen A (with the peer condition) | 5/49 (10.2%) vs 19.5% of the eligible universe (hypergeometric P≤ 0.053, illustrative) | |
| Share of Screen C | 2/40 (5.0%) vs 19.1% (P≤ 0.008, illustrative) | |

**What this supports:** under our predefined grouping, rate-sensitive companies are only slightly below their own P/E history on average, and **have fewer deep discounts** than other companies. Homebuilding as a group sits at 0.75× its own P/B history and 1.13× its own P/E (`data/rate_subindustry_medians.csv`).
**What it does not support:** "rates are not a cause." It is not a causal test; a 10-year history already contains the 2022–24 high-rate years; banks and insurers *earn more* at higher rates; and loss-makers (no P/E) are excluded.

---

## §7 — GPT-6.3-Astra adversarial review (Rule 4b)

**Round 1 on v1: "BLOCKING — not safe to publish as drafted."**

| Finding | Action |
|---|---|
| **All 34 tickers beginning with "M" (MSFT, META, MA, MRK…) had null SEC EPS**: a silent download failure | Rebuilt on companyfacts with retries and logged status (516/516 OK) |
| Lennar's FY2025 missing (tagged only as basic EPS); stale histories (KIM 2018, EXC/FCX 2021); XOM's new CIK | Concepts merged per fiscal year; NI/shares fallback; predecessor CIK for XOM; coverage published (D3) |
| Yahoo trailing EPS not reconcilable to filings (HRL, BDX) | SEC-based TTM EPS; differences > 25% flagged |
| 12/40 hits used sector-proxy peers; VLO/PSX not cheap vs refiners; GOOG/GOOGL counted as peers of each other | Self-excluded, CIK-de-duplicated peers; thin/proxy flags |
| "21 genuine de-ratings" not robust (11/22/34 across thresholds) | Replaced with flags and a sensitivity table; robust core of 7 |
| "Rates not the main driver" was causal and overstated | **Withdrawn**; replaced by the descriptive §6 |
| Only 4 of 8 "Lennar-like" names actually had depressed earnings | **Withdrawn**; redefined (§5) |
| FY-end price ÷ later-reported EPS is ex-post | Filing-date-price sensitivity added |

**Round 2 on v2: not yet safe verbatim.** The seven-name core survived independent checks. Remaining issues and fixes:

| Finding | Action |
|---|---|
| Stale fundamentals still fed peer medians and rate stats (BRK.B 2015 EPS, MNST 2011, AVGO 2019 book, BIIB 2023) | **Freshness filter applied before peers and screens** (D4) |
| "First-filed" EPS was sorted by concept before filing date (SPG case) | Earliest filing first, then concept priority |
| "Lennar-like" definition incomplete (CSGP, WY qualify; BIIB stale) | Explicitly ex-real-estate; stale data excluded |
| Cover-page shares could come from a later quarter; GOOG/GOOGL peer double-count | Nearest cover date; CIK de-duplication |
| Rates wording ("no evidence") too strong; p-values not inferential | Reworded (§6) |
| Forward/TTM warning misleading for loss-makers | Suppressed when TTM EPS ≤ 0 |

*After round 2 the screen was re-run. The seven-name core is unchanged; the reviewer's own freshness-filtered sensitivity matched it.*

---

## §8 — Reproduce it yourself

```bash
cd low_pe_screen
python run_screen.py      # uses the cached inputs in data/raw/; delete them to re-download
```

| Output | Contents |
|---|---|
| `data/screen_A.csv`, `data/screen_A_sensitivity.csv` | §4 |
| `data/screen_C.csv` | §5 |
| `data/rate_sensitive_share.csv`, `data/rate_group_test.csv`, `data/rate_subindustry_medians.csv` | §6 |
| `data/coverage.csv`, `data/universe_metrics.csv` | coverage; every metric for all 518 tickers |
| `data/raw/` | frozen constituents, prices, splits, Yahoo info, SEC companyfacts (needed concepts, gzipped) |

## §9 — Sources

1. SEC EDGAR XBRL **companyfacts** API (EPS, net income, equity, shares).
2. Wikipedia: *List of S&P 500 companies*; *List of NASDAQ-100 companies* (snapshot 22-Dec-2026).
3. yfinance: prices, splits, Yahoo trailing/forward EPS, industry.
4. Company reasons: Lennar Q4 release (16-Dec-2026); FHFA credit-score page and VantageScore release (4-Sep-2026); FICO Q4 call (5-Nov-2026); Waters 10-Q (11-Aug-2026); Hormel Q4 release (3-Dec-2026); Reuters, CNBC and company releases as dated in §4.2.

---

*Analysis and education only. **Not investment advice.** Every number is reproducible from `run_screen.py` and the cached inputs.*
