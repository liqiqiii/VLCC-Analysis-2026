"""
Gold x the Warsh Fed — one-month review of the 19-Nov-2026 hypotheses (as of 22 Dec 2026).

Scores the gold_fed page's signposts, factor model and analogs against what happened
after 18 Nov. Kept separate from run_gold_fed.py so the 19-Nov page stays reproducible.

Rule 4: Oct-2025 CPI was never published -> date-aligned YoY only. Signposts are compared
on the 18-Nov close (the page's scorecard date) unless stated.
"""

import io
import os
import sys
import urllib.request
import warnings
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf

warnings.filterwarnings("ignore")
if hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
CHARTS = os.path.join(HERE, "charts")
AS_OF = "2026-12-21"     # last close available in every US series used
BASE = "2026-11-18"      # 19-Nov page scorecard date
FOMC = "2026-12-09"
LOW_DAY = "2026-11-20"   # gold futures low; common start date for the rebound comparison


def fred(sid, start="2003-01-01"):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={start}"
    d = pd.read_csv(io.StringIO(urllib.request.urlopen(url, timeout=60).read().decode()))
    d.columns = ["date", sid]
    d["date"] = pd.to_datetime(d["date"])
    d[sid] = pd.to_numeric(d[sid], errors="coerce")
    return d.set_index("date")[sid].dropna().loc[:AS_OF]


def yh(sym, start="2000-01-01"):
    s = yf.Ticker(sym).history(start=start, auto_adjust=True)["Close"].dropna()
    s.index = s.index.tz_localize(None).normalize()
    return s.loc[:AS_OF]


def at(s, d):
    return s.loc[:d].iloc[-1]


def hdr(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


g, si, dx, gld, spy = yh("GC=F"), yh("SI=F"), yh("DX-Y.NYB"), yh("GLD", "2004-11-01"), yh("SPY")
ry, be, dgs10, tgt = fred("DFII10"), fred("T10YIE"), fred("DGS10"), fred("DFEDTARU", "2026-01-01")
cpi, core = fred("CPIAUCSL", "1990-01-01"), fred("CPILFESL", "1990-01-01")

# ------------------------------------------------------------------ 1. what happened
hdr("1) WHAT HAPPENED SINCE 18 NOV")
end = g.index[-1]
low_t = g.loc[BASE:].idxmin()
print(f"  gold 18-Nov {at(g, BASE):,.1f} -> low {g[low_t]:,.1f} on {low_t.date()} -> {end.date()} {g.iloc[-1]:,.1f}"
      f"  ({100*(g.iloc[-1]/at(g, BASE)-1):+.1f}% vs 18 Nov; {100*(g.iloc[-1]/g.loc[:'2026-01-29'].max()-1):+.1f}% vs Jan peak)")
for nm, s_ in [("DXY", dx), ("10y breakeven", be), ("10y real", ry)]:
    print(f"  {nm}: 18-Nov {at(s_, BASE):.3f} -> {s_.index[-1].date()} {s_.iloc[-1]:.3f}"
          + (f" ({100*(s_.iloc[-1]/at(s_, BASE)-1):+.2f}%)" if nm == "DXY" else f" ({100*(s_.iloc[-1]-at(s_, BASE)):+.0f}bp)"))
print(f"  fed funds upper bound {at(tgt, BASE):.2f}% -> {tgt.iloc[-1]:.2f}%")
cm, km = cpi.asfreq("MS"), core.asfreq("MS")
yo = pd.DataFrame({"headline_yoy": (cm / cm.shift(12) - 1) * 100, "core_yoy": (km / km.shift(12) - 1) * 100,
                   "headline_3m_ann": ((cm / cm.shift(3)) ** 4 - 1) * 100,
                   "core_3m_ann": ((km / km.shift(3)) ** 4 - 1) * 100}).loc["2026-08":].round(2)
print(yo.to_string())
mid_now = tgt.iloc[-1] - 0.125
nov = yo.loc["2026-11-01"]
print(f"  real policy rate (mid {mid_now:.3f}) on Nov CPI: headline {mid_now-nov.headline_yoy:+.2f}pp, core {mid_now-nov.core_yoy:+.2f}pp")

# ------------------------------------------------------------------ 2. signposts
hdr("2) THE 19-NOV SIGNPOSTS, SCORED")
cot_rows, failed = [], []
for y in (2026,):
    try:
        req = urllib.request.Request(f"https://www.cftc.gov/files/dea/history/fut_disagg_txt_{y}.zip",
                                     headers={"User-Agent": "Mozilla/5.0"})
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=90).read()))
        d = pd.read_csv(z.open(z.namelist()[0]), low_memory=False)
        d = d[d["CFTC_Contract_Market_Code"].astype(str).str.strip() == "088691"]
        dc = [c for c in d.columns if "YYYY-MM-DD" in c][0]
        cot_rows.append(pd.DataFrame({"position_date": pd.to_datetime(d[dc]),
                                      "mm_net": d["M_Money_Positions_Long_All"] - d["M_Money_Positions_Short_All"]}))
    except Exception as exc:
        failed.append(str(exc)[:60])
cot = pd.concat(cot_rows).sort_values("position_date") if cot_rows else None
if cot is not None:
    cot = cot[cot["position_date"] <= pd.Timestamp(AS_OF)]
    print(cot.tail(7).to_string(index=False))
sp = [
    ("10y real yield (%)", at(ry, BASE), ry.iloc[-1], "< 2.50", "> 3.25 sustained",
     "neither" if 2.5 <= ry.iloc[-1] <= 3.25 else ("upper" if ry.iloc[-1] < 2.5 else "lower")),
    ("DXY", at(dx, BASE), dx.iloc[-1], "< 100", "> 108",
     "neither" if 100 <= dx.iloc[-1] <= 108 else ("upper" if dx.iloc[-1] < 100 else "lower")),
    ("Core CPI 3m annualised (%)", yo.loc["2026-10-01", "core_3m_ann"], nov.core_3m_ann, "< 3", "> 4",
     "neither" if 3 <= nov.core_3m_ann <= 4 else ("upper" if nov.core_3m_ann < 3 else "lower")),
    ("Dec hike / terminal (median, end-2027)", 4.125, 4.6, "terminal <= 4.50", "terminal >= 5.00 or 50bp",
     "neither (25bp; median 4.6%)"),
    ("Gold-ETF holdings (t)", 4275, 4254, "flat or rising", "outflow > 5% from high",
     f"neither ({100*(4254/4275-1):.1f}% from high)"),
    ("Central-bank buying, reported (t)", 120 / 3, 40, ">= Q3 pace", "< 150t/qtr (estimated total)",
     "neither yet (Oct reported 40t = Q3 reported pace; Q4 total due Feb)"),
]
if cot is not None:
    sp.append(("CFTC managed money net (context)", 112341, int(cot["mm_net"].iloc[-1]), "-", "-", "context only"))
spd = pd.DataFrame(sp, columns=["signpost", "at_19nov_page", "now", "upper_bucket_trigger",
                                "lower_bucket_trigger", "status"])
spd.to_csv(os.path.join(DATA, "review_2026_12_signposts.csv"), index=False)
print(spd.to_string(index=False))

# ------------------------------------------------------------------ 3. out-of-sample factor check
hdr("3) OUT-OF-SAMPLE: did the 2006-21 factor model fit the last month?")
w = pd.concat([g.rename("g"), dx.rename("dx"), ry.rename("ry"), be.rename("be")], axis=1).ffill()
w = w.resample("W-FRI").last().dropna()
X = pd.DataFrame({"lg": np.log(w.g).diff(), "dry": w.ry.diff(),
                  "ldx": np.log(w.dx).diff(), "dbe": w.be.diff()}).dropna()
s = X.loc["2006":"2021"]
A = np.c_[np.ones(len(s)), s.dry, s.ldx, s.dbe]
coef = np.linalg.lstsq(A, s.lg, rcond=None)[0]
E = min(ry.index[-1], g.index[-1], dx.index[-1], be.index[-1])
d = np.array([at(ry, E) - at(ry, BASE), np.log(at(dx, E) / at(dx, BASE)), at(be, E) - at(be, BASE)])
lg = np.log(at(g, E) / at(g, BASE))
fit = (coef[1:] * d).sum()
oos = pd.DataFrame([{"window": f"{BASE}..{E.date()}", "gold_logpct": round(lg * 100, 1),
                     "d_real_bp": round(d[0] * 100), "dxy_pct": round(np.expm1(d[1]) * 100, 1),
                     "d_breakeven_bp": round(d[2] * 100), "factor_fitted_logpct": round(fit * 100, 1),
                     "residual_logpct": round((lg - fit) * 100, 1)}])
oos.to_csv(os.path.join(DATA, "review_2026_12_factor_oos.csv"), index=False)
print(oos.to_string(index=False))

# ------------------------------------------------------------------ 4. FOMC event
hdr("4) THE DECEMBER HIKE AS AN EVENT (futures settlements)")
ev = []
# COMEX settles 13:30 ET, BEFORE the 14:00 decision: the reaction is in the 10-Dec settlement.
for lab, a, b in [("9-Dec settle (pre-decision) -> 10-Dec settle", "2026-12-09", "2026-12-10"),
                  ("FOMC week (4-Dec -> 11-Dec)", "2026-12-04", "2026-12-11"),
                  ("ECB/BoJ week (11-Dec -> 18-Dec)", "2026-12-11", "2026-12-18"),
                  ("10-Dec -> now", "2026-12-10", str(end.date()))]:
    ev.append({"window": lab, "gold_pct": round(100 * (at(g, b) / at(g, a) - 1), 1),
               "d_real10y_bp": round(100 * (at(ry, b) - at(ry, a))),
               "dxy_pct": round(100 * (at(dx, b) / at(dx, a) - 1), 1)})
# GLD closes at 16:00 ET, after the 14:00 decision and the 14:30 press conference.
for lab, a, b in [("GLD: 8-Dec close -> 9-Dec close (decision + presser)", "2026-12-08", "2026-12-09"),
                  ("GLD: 9-Dec close -> 10-Dec close (Nov CPI 08:30)", "2026-12-09", "2026-12-10"),
                  ("GLD: 8-Dec close -> 10-Dec close (net)", "2026-12-08", "2026-12-10")]:
    ev.append({"window": lab, "gold_pct": round(100 * (at(gld, b) / at(gld, a) - 1), 1),
               "d_real10y_bp": round(100 * (at(ry, b) - at(ry, a))),
               "dxy_pct": round(100 * (at(dx, b) / at(dx, a) - 1), 1)})
ev = pd.DataFrame(ev)
ev.to_csv(os.path.join(DATA, "review_2026_12_events.csv"), index=False)
print(ev.to_string(index=False))
print(f"  10y real yield since 18 Nov: max {ry.loc[BASE:].max():.2f}% on {ry.loc[BASE:].idxmax().date()}, "
      f"min {ry.loc[BASE:].min():.2f}% on {ry.loc[BASE:].idxmin().date()}")
eur, jpy = yh("EURUSD=X", "2026-11-01"), yh("JPY=X", "2026-11-01")
E2 = min(g.index[-1], eur.index[-1], jpy.index[-1])
cur = {"USD": 100 * (at(g, E2) / at(g, BASE) - 1),
       "EUR": 100 * ((at(g, E2) / at(eur, E2)) / (at(g, BASE) / at(eur, BASE)) - 1),
       "JPY": 100 * ((at(g, E2) * at(jpy, E2)) / (at(g, BASE) * at(jpy, BASE)) - 1)}
print(f"  gold since 18 Nov to {E2.date()}: " + ", ".join(f"{k} {v:+.1f}%" for k, v in cur.items()))
cur["silver_USD"] = 100 * (at(si, E2) / at(si, BASE) - 1)
print(f"  silver 18-Nov {at(si, BASE):.2f} -> {E2.date()} {at(si, E2):.2f} ({cur['silver_USD']:+.1f}%)")
pd.DataFrame([cur]).round(1).to_csv(os.path.join(DATA, "review_2026_12_currencies.csv"), index=False)

# ------------------------------------------------------------------ 5. analog paths after the -15% crossing
hdr("5) THE TWO SUB-200-DAY ANALOGS: what has 2026 done since its crossing?")
ma = g.rolling(200).mean()
gap = g / ma - 1
paths, rows = {}, []
for lab, t0 in [("2008", "2008-09-11"), ("2013", "2013-04-15"), ("2026", "2026-11-18")]:
    i = g.index.get_loc(pd.Timestamp(t0))
    seg = g.iloc[i:i + 253]
    paths[lab] = 100 * (seg / seg.iloc[0] - 1)
n26 = len(paths["2026"]) - 1
for lab, p in paths.items():
    rows.append({"analog": lab, "days": n26, "ret_same_horizon_pct": round(p.iloc[min(n26, len(p) - 1)], 1),
                 "min_within_pct": round(p.iloc[:n26 + 1].min(), 1),
                 "ret_12m_pct": round(p.iloc[-1], 1) if lab != "2026" else None})
an = pd.DataFrame(rows)
an.to_csv(os.path.join(DATA, "review_2026_12_analogs.csv"), index=False)
print(an.to_string(index=False))
print(f"  gap to 200-day now {100*gap.iloc[-1]:.0f}% (min since 18 Nov {100*gap.loc[BASE:].min():.0f}% on {gap.loc[BASE:].idxmin().date()})")

# ------------------------------------------------------------------ 6. miners since 18 Nov
hdr("6) MINERS SINCE 18 NOV")
mn = {"Newmont": "NEM", "Agnico": "AEM", "Kinross": "KGC", "GDX": "GDX", "Zijin H": "2899.HK",
      "Zhaojin H": "1818.HK", "Chifeng A": "600988.SS", "Allied": "AAUC.TO"}
mr = []
for k, t in mn.items():
    p = yh(t, "2026-11-01")
    mr.append({"name": k, "since_18nov_pct": round(100 * (p.iloc[-1] / at(p, BASE) - 1), 1),
               "from_20nov_close_pct": round(100 * (p.iloc[-1] / at(p, LOW_DAY) - 1), 1), "last": p.index[-1].date()})
mr = pd.DataFrame(mr)
mr.to_csv(os.path.join(DATA, "review_2026_12_miners.csv"), index=False)
print(f"  gold since 18 Nov {100*(g.iloc[-1]/at(g, BASE)-1):+.1f}%, from 20-Nov close {100*(g.iloc[-1]/at(g, LOW_DAY)-1):+.1f}%;"
      f" GLD from 20-Nov close {100*(gld.iloc[-1]/at(gld, LOW_DAY)-1):+.1f}%")
print(mr.to_string(index=False))

# ------------------------------------------------------------------ chart
fig, ax = plt.subplots(figsize=(10, 4.8))
for lab, col in [("2008", "#7f8c8d"), ("2013", "#2c3e50"), ("2026", "#c0392b")]:
    p = paths[lab]
    ax.plot(np.arange(len(p)), p, color=col, lw=2 if lab == "2026" else 1.2, label=lab)
ax.axhline(0, color="k", lw=0.5)
ax.set_xlabel("Trading days after gold first closed 15% below its 200-day average")
ax.set_ylabel("% change")
ax.set_title("The two prior analogs vs 2026 (first −15% crossing = day 0)")
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "review_2026_12_analogs.png"), dpi=130)
print("  wrote chart")
