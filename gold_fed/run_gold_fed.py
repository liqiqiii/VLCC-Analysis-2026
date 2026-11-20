"""
Gold x the Warsh Fed — where are we? (19 Nov 2026)

Re-reviews every gold claim made in this repo (portfolio Aug-4, gold_miners Sep-3,
volcker_warsh Sep-17, zijin_stakes Sep-18) against what happened, and places the
2026 gold drawdown against history.

Data (all free, no API key):
  yfinance : GC=F gold, SI=F silver, DX-Y.NYB, SPY, miners
  FRED     : DFII10 (10y TIPS real yield), T10YIE, DFF, FEDFUNDS, CPIAUCSL, CPILFESL
  datahub  : github.com/datasets/gold-prices monthly (1833-) for pre-2000 history
  CFTC     : disaggregated futures-only history, COMEX gold 088691, managed money

Rule 4 flags (see report):
  * Oct-2025 CPI was never published. YoY is computed DATE-ALIGNED (asfreq('MS')),
    never by row position.
  * Pre-2000 drawdowns use MONTHLY AVERAGES, which understate peak-to-trough.
  * Factor regressions use weekly CHANGES (levels are trending -> spurious).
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
os.makedirs(DATA, exist_ok=True)
os.makedirs(CHARTS, exist_ok=True)

AS_OF = "2026-11-19"
PEAK = "2026-01-29"        # gold's closing high; Warsh nominated 30 Jan
SEP3 = "2026-09-03"        # gold_miners report
SEP16 = "2026-09-16"       # Warsh's first hike
SEP18 = "2026-09-18"       # zijin_stakes Part II
SC_END = "2026-11-18"      # last session closed in ALL markets (Asia closes before the US 19-Nov session)


def fred(sid, start="1947-01-01"):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={start}"
    d = pd.read_csv(io.StringIO(urllib.request.urlopen(url, timeout=60).read().decode()))
    d.columns = ["date", sid]
    d["date"] = pd.to_datetime(d["date"])
    d[sid] = pd.to_numeric(d[sid], errors="coerce")
    return d.set_index("date")[sid].loc[:AS_OF]


def yh(sym, start="1999-01-01"):
    s = yf.Ticker(sym).history(start=start, auto_adjust=True)["Close"].dropna()
    s.index = s.index.tz_localize(None).normalize()
    return s.loc[:AS_OF]


def at(s, d):
    return s.loc[:d].iloc[-1]


def yoy(s):
    m = s.asfreq("MS")
    return (m / m.shift(12) - 1) * 100


def hdr(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


# ------------------------------------------------------------------ load
hdr("LOADING")
g = yh("GC=F")
si = yh("SI=F")
dx = yh("DX-Y.NYB")
spy = yh("SPY")
ry = fred("DFII10", "2003-01-01").dropna()
be = fred("T10YIE", "2003-01-01").dropna()
dgs10 = fred("DGS10", "2003-01-01").dropna()
dff = fred("DFF", "1990-01-01").dropna()
ff = fred("FEDFUNDS").dropna()
cpi = fred("CPIAUCSL")
core = fred("CPILFESL")
gm_hist = pd.read_csv("https://raw.githubusercontent.com/datasets/gold-prices/main/data/monthly.csv")
gm_hist["Date"] = pd.to_datetime(gm_hist["Date"])
gm_hist = gm_hist.set_index("Date")["Price"]
print(f"  gold daily {g.index[0].date()} -> {g.index[-1].date()}  last {g.iloc[-1]:,.1f}")
print(f"  gold monthly-avg (datahub) {gm_hist.index[0].date()} -> {gm_hist.index[-1].date()}")

# ------------------------------------------------------------------ 1. snapshot
hdr("1) SNAPSHOT — peak, our Sep reports, today")
cpi_y, core_y = yoy(cpi), yoy(core)
rows = []
for lab, d in [("Gold peak (29 Jan)", PEAK), ("gold_miners report (3 Sep)", SEP3),
               ("Warsh hike (16 Sep)", SEP16), ("Today", AS_OF)]:
    rows.append({
        "point": lab, "date": d,
        "gold": round(at(g, d), 1), "silver": round(at(si, d), 2),
        "gold_silver": round(at(g, d) / at(si, d), 1),
        "dxy": round(at(dx, d), 2), "real10y": at(ry, d), "breakeven10y": at(be, d),
        "nominal10y": at(dgs10, d), "eff_ff": at(dff, d), "spy": round(at(spy, d), 2)})
snap = pd.DataFrame(rows)
snap.to_csv(os.path.join(DATA, "snapshot.csv"), index=False)
print(snap.to_string(index=False))
gl = g.iloc[-1]
print(f"\n  gold: {100*(gl/at(g,PEAK)-1):+.1f}% from peak | {100*(gl/at(g,SEP3)-1):+.1f}% since 3 Sep"
      f" | {100*(gl/at(g,'2025-12-31')-1):+.1f}% YTD")
print(f"  silver: {100*(si.iloc[-1]/si.loc['2026'].max()-1):+.1f}% from its 2026 high {si.loc['2026'].max():.2f}")
r_prev = ry.loc[:"2025-12-31"]
print(f"  10y real yield {ry.iloc[-1]:.2f}% — last at/above this before 2026: "
      f"{r_prev[r_prev >= ry.iloc[-1]].index.max().date()}")

# ------------------------------------------------------------------ 2. inflation, corrected
hdr("2) INFLATION — date-aligned YoY (Oct-2025 never published)")
infl = pd.DataFrame({"headline_yoy": cpi_y, "core_yoy": core_y}).loc["2026-01":]
infl["headline_3m_ann"] = ((cpi.asfreq("MS") / cpi.asfreq("MS").shift(3)) ** 4 - 1).loc["2026-01":] * 100
infl["core_3m_ann"] = ((core.asfreq("MS") / core.asfreq("MS").shift(3)) ** 4 - 1).loc["2026-01":] * 100
infl = infl.round(2)
infl.to_csv(os.path.join(DATA, "inflation_2026.csv"))
print(infl.to_string())
oct25_h = np.sqrt(cpi["2025-09-01"] * cpi["2025-11-01"])
oct25_c = np.sqrt(core["2025-09-01"] * core["2025-11-01"])
oct_h = 100 * (cpi["2026-10-01"] / oct25_h - 1)
oct_c = 100 * (core["2026-10-01"] / oct25_c - 1)
print(f"  Oct-2026 YoY vs geometric-interpolated Oct-2025 (ESTIMATE): headline {oct_h:.2f}%, core {oct_c:.2f}%")
TARGET_MID = 3.875
print(f"  Real policy rate (target mid {TARGET_MID}) on Sep-26 CPI: headline {TARGET_MID-cpi_y['2026-09-01']:+.2f}pp,"
      f" core {TARGET_MID-core_y['2026-09-01']:+.2f}pp")
print(f"  After a 25bp Dec hike (4.125) on the Oct estimate: headline {4.125-oct_h:+.2f}pp, core {4.125-oct_c:+.2f}pp")

# ------------------------------------------------------------------ 3. attribution
hdr("3) FACTOR-ONLY FITTED CONTRIBUTIONS — weekly changes, Newey-West (4 lags)")


def nw_ols(y, X, lags=4):
    """OLS with Newey-West (Bartlett) HAC covariance."""
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    XtX_inv = np.linalg.inv(X.T @ X)
    b = XtX_inv @ X.T @ y
    u = y - X @ b
    Xu = X * u[:, None]
    S = Xu.T @ Xu
    for L in range(1, lags + 1):
        wgt = 1 - L / (lags + 1)
        G = Xu[L:].T @ Xu[:-L]
        S += wgt * (G + G.T)
    cov = XtX_inv @ S @ XtX_inv
    r2 = 1 - (u ** 2).sum() / ((y - y.mean()) ** 2).sum()
    return b, cov, r2


w = pd.concat([g.rename("g"), dx.rename("dx"), ry.rename("ry"), be.rename("be")], axis=1).ffill()
w = w.resample("W-FRI").last().dropna()
w = w[w.index <= pd.Timestamp(AS_OF)]          # drop the unfinished current week
X = pd.DataFrame({"lg": np.log(w.g).diff(), "dry": w.ry.diff(),
                  "ldx": np.log(w.dx).diff(), "dbe": w.be.diff()}).dropna()
fits, reg_rows = {}, []
for a, b in [("2006", "2021"), ("2022", "2025"), ("2026-01", "2026-11")]:
    s = X.loc[a:b]
    A = np.c_[np.ones(len(s)), s.dry, s.ldx, s.dbe]
    coef, cov, r2 = nw_ols(s.lg, A)
    se = np.sqrt(np.diag(cov))
    fits[a] = (coef, cov, len(s))
    reg_rows.append({"window": f"{a}..{b}", "n_weeks": len(s),
                     "real_beta_pct_per_100bp": round(coef[1] * 100, 1),
                     "real_beta_95ci": f"[{(coef[1]-1.96*se[1])*100:.1f}, {(coef[1]+1.96*se[1])*100:.1f}]",
                     "dxy_elasticity": round(coef[2], 2),
                     "dxy_95ci": f"[{coef[2]-1.96*se[2]:.2f}, {coef[2]+1.96*se[2]:.2f}]",
                     "breakeven_beta_pct_per_100bp": round(coef[3] * 100, 1),
                     "weekly_drift_pct": round(coef[0] * 100, 2), "r2": round(r2, 2)})
reg = pd.DataFrame(reg_rows)
c0, v0, _ = fits["2006"]
c1, v1, _ = fits["2026-01"]
z = (c1[1] - c0[1]) / np.sqrt(v0[1, 1] + v1[1, 1])
from math import erf, sqrt
p_diff = 2 * (1 - 0.5 * (1 + erf(abs(z) / sqrt(2))))
reg.to_csv(os.path.join(DATA, "factor_regression.csv"), index=False)
print(reg.to_string(index=False))
print(f"  2026 vs 2006-21 real-yield beta: difference z={z:.2f}, p={p_diff:.2f}  (NOT significant if p>0.05)")

rng = np.random.default_rng(7)
att_rows = []
for start in [PEAK, SEP3]:
    d = np.array([ry.iloc[-1] - at(ry, start), np.log(dx.iloc[-1] / at(dx, start)),
                  be.iloc[-1] - at(be, start)])
    lg = np.log(g.iloc[-1] / at(g, start))
    n_wk = len(X.loc[start:])
    for nm, key in [("2006-21 betas", "2006"), ("2026 betas", "2026-01")]:
        coef, cov, _ = fits[key]
        contrib = coef[1:] * d
        sims = rng.multivariate_normal(coef, cov, 20000)
        share = (sims[:, 1:] * d).sum(1) / lg
        att_rows.append({"since": start, "betas": nm, "gold_actual_logpct": round(lg * 100, 1),
                         "d_real_bp": round(d[0] * 100), "real_contrib": round(contrib[0] * 100, 1),
                         "dxy_pct": round(np.expm1(d[1]) * 100, 1), "dxy_contrib": round(contrib[1] * 100, 1),
                         "d_breakeven_bp": round(d[2] * 100), "be_contrib": round(contrib[2] * 100, 1),
                         "factor_fitted": round(contrib.sum() * 100, 1),
                         "factor_share": round(contrib.sum() / lg, 2),
                         "factor_share_95ci": f"[{np.percentile(share,2.5):.2f}, {np.percentile(share,97.5):.2f}]",
                         "excluded_drift_logpct": round(coef[0] * n_wk * 100, 1)})
att = pd.DataFrame(att_rows)
att.to_csv(os.path.join(DATA, "attribution.csv"), index=False)
print("\n  Factor-only fitted contributions (log-%, daily endpoints; intercept drift EXCLUDED and shown):")
print(att.to_string(index=False))

# ------------------------------------------------------------------ 4. stretch
hdr("4) STRETCH — peaks, and what happened after EVERY deep sub-200-day reading")
ma200 = g.rolling(200).mean()
gap = g / ma200 - 1
bo = []
for lab, a, b in [("2008 peak", "2008-03-01", "2008-03-31"), ("2011 peak", "2011-08-15", "2011-09-15"),
                  ("2020 peak", "2020-08-01", "2020-08-15"), ("2026 peak", "2026-01-20", "2026-02-05")]:
    t = g.loc[a:b].idxmax()
    bo.append({"peak": lab, "date": t.date(), "price": round(g[t], 1),
               "ret_12m_pct": round(100 * (g[t] / at(g, t - pd.Timedelta(days=365)) - 1)),
               "above_200dma_pct": round(100 * gap[t]), "gold_silver": round(g[t] / at(si, t), 1)})
bo = pd.DataFrame(bo)
bo.to_csv(os.path.join(DATA, "peak_stretch.csv"), index=False)
print(bo.to_string(index=False))
print(f"  today: {100*gap.iloc[-1]:.0f}% vs 200-day")

# Every episode where gold first closed >=15% below its 200-day (no hindsight selection).
TH = -0.15
hits = gap[gap <= TH].index
eps_, last = [], None
for t in hits:
    if last is None or (g.index.get_loc(t) - g.index.get_loc(last)) > 60:
        eps_.append(t)
    last = t
fw = []
for t in eps_:
    i = g.index.get_loc(t)
    r = {"first_close_below_-15pct": t.date(), "gold": round(g.iloc[i], 1), "gap_pct": round(100 * gap.iloc[i])}
    for h, lab in [(63, "fwd_3m_pct"), (126, "fwd_6m_pct"), (252, "fwd_12m_pct")]:
        r[lab] = round(100 * (g.iloc[i + h] / g.iloc[i] - 1), 1) if i + h < len(g) else None
    nxt = g.iloc[i:i + 253]
    r["max_further_fall_12m_pct"] = round(100 * (nxt.min() / g.iloc[i] - 1), 1)
    fw.append(r)
fw = pd.DataFrame(fw)
fw.to_csv(os.path.join(DATA, "stretch_forward_returns.csv"), index=False)
print(fw.to_string(index=False))

# ------------------------------------------------------------------ 5. drawdown history
hdr("5) UNDERWATER EPISODES >=20% FROM A PRIOR CUMULATIVE HIGH")


def episodes(s, thresh=-0.20):
    peak = s.cummax()
    dd = s / peak - 1
    out, inside, pk_d = [], False, None
    for t, v in dd.items():
        if not inside and v <= thresh:
            inside = True
            pk_d = s.loc[:t].idxmax()
        if inside and v >= 0:
            seg = dd.loc[pk_d:t]
            out.append((pk_d, s[pk_d], seg.idxmin(), seg.min(), t))
            inside = False
    if inside:
        seg = dd.loc[pk_d:]
        out.append((pk_d, s[pk_d], seg.idxmin(), seg.min(), None))
    return out


dd_rows = []
for pk, px, tr, depth, rec in episodes(gm_hist.loc["1971-08":"1999-12"]):
    dd_rows.append({"basis": "monthly avg", "peak": pk.strftime("%Y-%m"), "peak_px": px,
                    "trough": tr.strftime("%Y-%m"), "depth_pct": round(depth * 100, 1),
                    "months_to_trough": round((tr - pk).days / 30.44),
                    "months_to_recover": round((rec - pk).days / 30.44) if rec is not None else "not by 1999"})
for pk, px, tr, depth, rec in episodes(g.loc["2000":]):
    dd_rows.append({"basis": "daily close", "peak": pk.strftime("%Y-%m-%d"), "peak_px": round(px, 1),
                    "trough": tr.strftime("%Y-%m-%d"), "depth_pct": round(depth * 100, 1),
                    "months_to_trough": round((tr - pk).days / 30.44),
                    "months_to_recover": round((rec - pk).days / 30.44) if rec is not None else "ongoing"})
ddf = pd.DataFrame(dd_rows)
ddf.to_csv(os.path.join(DATA, "drawdowns.csv"), index=False)
print(ddf.to_string(index=False))
cur_m = g.loc["2026-11"].mean()
print(f"\n  Same-basis check: monthly-avg peak Feb-2026 {gm_hist['2026-02-01']:,.0f} -> Nov-2026 MTD avg "
      f"{cur_m:,.0f} = {100*(cur_m/gm_hist['2026-02-01']-1):.1f}% (monthly-avg basis)")
pk_px = at(g, PEAK)
an = []
for lab, depth, m_tr in [("2008 (daily)", -29.7, 8), ("1974-76 (fixings, secondary)", -47.0, 20),
                         ("2011-15 (daily)", -44.4, 52), ("1980-82 initial leg (fixings, secondary)", -65.1, 29)]:
    px = pk_px * (1 + depth / 100)
    an.append({"analog": lab, "depth_pct": depth, "conditional_level_usd": round(px),
               "vs_today_pct": round(100 * (px / gl - 1), 1),
               "if_same_timing": (pd.Timestamp(PEAK) + pd.DateOffset(months=m_tr)).strftime("%Y-%m")})
an = pd.DataFrame(an)
an.to_csv(os.path.join(DATA, "analog_troughs.csv"), index=False)
print(an.to_string(index=False))

cpi_m = cpi.asfreq("MS").interpolate()
cpi_now = cpi_m.dropna().iloc[-1]
jan80 = 850.0  # 21 Jan 1980 London fix — widely cited; secondary source
real80_now = jan80 * cpi_now / cpi_m["1980-01-01"]
real80_jan26 = jan80 * cpi_m["2026-01-01"] / cpi_m["1980-01-01"]
print(f"  $850 (Jan-1980) = ${real80_now:,.0f} in Oct-2026 $ (SA CPI-U); today = {gl/real80_now:.2f}x. "
      f"Jan-2026 peak vs $850 in Jan-2026 $ (${real80_jan26:,.0f}) = {pk_px/real80_jan26:.2f}x")
pd.DataFrame([{"jan1980_850_in_oct2026_usd": round(real80_now), "today_ratio": round(gl / real80_now, 2),
               "jan1980_850_in_jan2026_usd": round(real80_jan26),
               "peak2026_ratio_inflation_aligned": round(pk_px / real80_jan26, 2)}]
             ).to_csv(os.path.join(DATA, "real_price_vs_1980.csv"), index=False)

# ------------------------------------------------------------------ 6. tightening cycles (objective)
hdr("6) GOLD THROUGH EVERY FED TIGHTENING UPSWING SINCE 1971 (zigzag on monthly FEDFUNDS)")
# Rule: zigzag with a 0.75pp reversal threshold; keep upswings that rose >= 1.0pp trough-to-peak.
ffm = ff.loc["1971-01":]
infl_m = yoy(cpi_m)
REV, MINUP = 0.75, 1.0
piv, direction = [(ffm.index[0], ffm.iloc[0])], 0
ext_t, ext_v = ffm.index[0], ffm.iloc[0]
for t, v in ffm.items():
    if direction >= 0:
        if v > ext_v:
            ext_t, ext_v = t, v
        elif ext_v - v >= REV:
            piv.append((ext_t, ext_v)); direction = -1; ext_t, ext_v = t, v
    if direction < 0:
        if v < ext_v:
            ext_t, ext_v = t, v
        elif v - ext_v >= REV:
            piv.append((ext_t, ext_v)); direction = 1; ext_t, ext_v = t, v
piv.append((ext_t, ext_v))
up = []
for (t0, v0_), (t1, v1_) in zip(piv[:-1], piv[1:]):
    if v1_ - v0_ >= MINUP:
        seg_real = (ffm.loc[t0:t1] - infl_m.reindex(ffm.loc[t0:t1].index))
        ongoing = t1 == ffm.index[-1]
        up.append({"trough": t0.strftime("%Y-%m"), "peak": t1.strftime("%Y-%m") + (" (ongoing)" if ongoing else ""),
                   "ff_rise_pp": round(v1_ - v0_, 2),
                   "real_ff_start": round(at(ffm, t0) - at(infl_m, t0), 1),
                   "real_ff_end": round(at(ffm, t1) - at(infl_m, t1), 1),
                   "real_ff_max": round(seg_real.max(), 1),
                   "gold_trough_to_peak_pct_monthly_avg": round(100 * (at(gm_hist, t1) / at(gm_hist, t0) - 1), 1)})
hc = pd.DataFrame(up)
hc.to_csv(os.path.join(DATA, "hiking_cycles.csv"), index=False)
print(hc.to_string(index=False))

# ------------------------------------------------------------------ 7. CFTC positioning at OBJECTIVE lows
hdr("7) CFTC MANAGED MONEY AT OBJECTIVELY SELECTED GOLD LOWS")
cot_path = os.path.join(DATA, "cot_gold_mm.csv")
parts, failed = [], []
for y in range(2013, pd.Timestamp(AS_OF).year + 1):
    try:
        req = urllib.request.Request(f"https://www.cftc.gov/files/dea/history/fut_disagg_txt_{y}.zip",
                                     headers={"User-Agent": "Mozilla/5.0"})
        z_ = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=90).read()))
        d = pd.read_csv(z_.open(z_.namelist()[0]), low_memory=False)
        d = d[d["CFTC_Contract_Market_Code"].astype(str).str.strip() == "088691"]
        dc = [c for c in d.columns if "YYYY-MM-DD" in c][0]
        parts.append(pd.DataFrame({"position_date": pd.to_datetime(d[dc]),
                                   "mm_long": d["M_Money_Positions_Long_All"],
                                   "mm_short": d["M_Money_Positions_Short_All"],
                                   "open_interest": d["Open_Interest_All"]}))
    except Exception as exc:
        failed.append(y)
if failed and parts:
    raise SystemExit(f"CFTC download incomplete for {failed}; refusing to publish partial history")
if parts:
    cot = pd.concat(parts).sort_values("position_date").drop_duplicates("position_date")
    cot = cot[cot["position_date"] <= pd.Timestamp(AS_OF)]
    cot["mm_net"] = cot["mm_long"] - cot["mm_short"]
    cot["mm_net_pct_oi"] = (100 * cot["mm_net"] / cot["open_interest"]).round(1)
    cot.to_csv(cot_path, index=False)
else:
    cot = pd.read_csv(cot_path, parse_dates=["position_date"])
    print("  CFTC unreachable; using cached", cot_path)
# Objective lows: daily close that is the minimum of a +/-126 trading-day window.
W = 126
gg = g.loc["2013-01-01":]
lows = []
for i in range(W, len(gg) - W):
    if gg.iloc[i] == gg.iloc[i - W:i + W + 1].min():
        lows.append(gg.index[i])
lrows = []
for t in lows:
    prior = cot[cot["position_date"] <= t]
    r = prior.iloc[-1]
    lrows.append({"gold_low": t.date(), "gold": round(g[t], 1), "cot_position_date": r["position_date"].date(),
                  "mm_net": int(r["mm_net"]), "mm_net_pct_oi": r["mm_net_pct_oi"],
                  "net_short": bool(r["mm_net"] < 0)})
lrows = pd.DataFrame(lrows)
lrows.to_csv(os.path.join(DATA, "cot_at_objective_lows.csv"), index=False)
print(f"  {len(lrows)} objective lows (min of +/-{W} trading days), 2013-:")
print(lrows.to_string(index=False))
print(f"  net short at {lrows['net_short'].sum()} of {len(lrows)} lows")
latest = cot.iloc[-1]
pct = (cot["mm_net"] < latest["mm_net"]).mean() * 100
hi26 = cot[cot["position_date"] >= "2026-01-01"]
hi26 = hi26.loc[hi26["mm_net"].idxmax()]
print(f"  latest {latest['position_date'].date()} net {int(latest['mm_net']):,} ({latest['mm_net_pct_oi']}% OI), "
      f"{pct:.0f}th pct since 2013; 2026 high {int(hi26['mm_net']):,} on {hi26['position_date'].date()}; "
      f"gold since latest position date {100*(gl/at(g, latest['position_date'])-1):+.1f}%")

# ------------------------------------------------------------------ 8. portfolio check (GLD, as in the Aug-4 report)
hdr("8) THE 30/30/40 PORTFOLIO — GLD vs SPY, as in the Aug-4 report")
gld = yh("GLD", "2004-11-01")
END = pd.Timestamp(SC_END)
pf = []
for lab, d0 in [("YTD (from 31-Dec-2025)", "2025-12-31"), ("since Aug-4 report", "2026-08-04"), ("since gold peak", PEAK)]:
    rg = at(gld, END) / at(gld, d0) - 1
    rs = at(spy, END) / at(spy, d0) - 1
    pf.append({"window": lab, "end": END.date(), "GLD_pct": round(100 * rg, 1), "SPY_pct": round(100 * rs, 1),
               "contrib_30pct_GLD_pp": round(30 * rg, 2), "contrib_30pct_SPY_pp": round(30 * rs, 2)})
pf = pd.DataFrame(pf)
print(pf.to_string(index=False))
gw = pd.concat([gld.rename("gld"), spy.rename("spy")], axis=1).dropna().resample("W-FRI").last()
gw = gw[gw.index <= pd.Timestamp(AS_OF)].pct_change().dropna()
cr = []
for a, b in [("2005", "2025"), ("2026-01", "2026-11")]:
    s = gw.loc[a:b]
    rho = s.corr().iloc[0, 1]
    zf, se_ = np.arctanh(rho), 1 / np.sqrt(len(s) - 3)
    cr.append({"window": f"{a}..{b}", "weeks": len(s), "corr_weekly": round(rho, 2),
               "corr_95ci": f"[{np.tanh(zf-1.96*se_):.2f}, {np.tanh(zf+1.96*se_):.2f}]"})
cr = pd.DataFrame(cr)
pd.concat([pf, cr], axis=1).to_csv(os.path.join(DATA, "portfolio_check.csv"), index=False)
print(cr.to_string(index=False))

# ------------------------------------------------------------------ 9. miners and zijin scorecard
hdr("9) MINERS — realised moves vs the Sep-3 equity gold-torque ranking")
miners = {"Newmont": "NEM", "Agnico": "AEM", "Kinross": "KGC", "GDX": "GDX",
          "Zijin H": "2899.HK", "Zijin A": "601899.SS", "Shandong A": "600547.SS",
          "Zhaojin H": "1818.HK", "Chifeng H": "6693.HK", "Allied": "AAUC.TO"}
# Equity gold-torque as published on 3 Sep (gold_miners §9.0, elasticity x gold share of revenue)
torque_sep3 = {"Newmont": 1.37, "Agnico": 1.39, "Kinross": 1.48, "Zijin H": 0.49, "Zijin A": 0.49,
               "Shandong A": 1.32, "Zhaojin H": 1.27}
gold_sep3, gold_now = at(g, SEP3), at(g, SC_END)
mrows = []
for nm, t in miners.items():
    p = yh(t, "2025-12-01")
    pn = at(p, SC_END)
    r = {"name": nm, "ticker": t, "px_sep3": round(at(p, SEP3), 2), "px_18nov": round(pn, 2),
         "since_sep3_pct": round(100 * (pn / at(p, SEP3) - 1), 1),
         "since_peak_pct": round(100 * (pn / at(p, PEAK) - 1), 1),
         "realised_ratio_vs_gold": round((pn / at(p, SEP3) - 1) / (gold_now / gold_sep3 - 1), 2),
         "sep3_equity_gold_torque": torque_sep3.get(nm)}
    mrows.append(r)
mdf = pd.DataFrame(mrows)
mdf.to_csv(os.path.join(DATA, "miners_scorecard.csv"), index=False)
print(f"  to {SC_END} close: gold since 3 Sep {100*(gold_now/gold_sep3-1):+.1f}%; since 18 Sep {100*(gold_now/at(g,SEP18)-1):+.1f}%")
print(mdf.to_string(index=False))

zs = [("Chifeng A", "600988.SS", 44.26, 21.82, -51, -14), ("Zhaojin H", "1818.HK", 20.16, 15.88, -21, 40),
      ("Allied", "AAUC.TO", 32.30, 11.78, -64, 68)]
zrows = []
for nm, t, ref, cons_px, cons, base in zs:
    now_px = at(yh(t, "2026-09-01"), SC_END)
    zrows.append({"name": nm, "ref_px_18sep": ref, "px_18nov": round(now_px, 2),
                  "actual_pct": round(100 * (now_px / ref - 1), 1),
                  "conservative_target": cons_px, "below_conservative_target": bool(now_px < cons_px),
                  "conservative_pct": cons, "base_pct": base})
zdf = pd.DataFrame(zrows)
zdf.to_csv(os.path.join(DATA, "zijin_stakes_scorecard.csv"), index=False)
print(zdf.to_string(index=False))

# ------------------------------------------------------------------ 10. alternatives & data checks
hdr("10) ALTERNATIVES AND DATA CHECKS")
g13 = g.loc["2012-12-31":"2013-12-31"]
print(f"  2013 (no hikes): gold {100*(g13.iloc[-1]/g13.iloc[0]-1):.1f}% ; 10y real "
      f"{at(ry,'2012-12-31'):.2f}% -> {at(ry,'2013-12-31'):.2f}% "
      f"({100*(at(ry,'2013-12-31')-at(ry,'2012-12-31')):+.0f}bp); fed funds unchanged ~0.1%")
eur = yh("EURUSD=X", "2025-12-01")
cny = yh("CNY=X", "2025-12-01")
E2 = pd.Timestamp(SC_END)
alt = []
for lab, d0 in [("since peak", PEAK), ("since 3 Sep", SEP3)]:
    g1, g0 = at(g, E2), at(g, d0)
    alt.append({"window": lab, "end": E2.date(),
                "gold_usd_pct": round(100 * (g1 / g0 - 1), 1),
                "gold_eur_pct": round(100 * ((g1 / at(eur, E2)) / (g0 / at(eur, d0)) - 1), 1),
                "gold_cny_pct": round(100 * ((g1 * at(cny, E2)) / (g0 * at(cny, d0)) - 1), 1),
                "GLD_pct": round(100 * (at(gld, E2) / at(gld, d0) - 1), 1)})
alt = pd.DataFrame(alt)
alt.to_csv(os.path.join(DATA, "currency_and_instrument_check.csv"), index=False)
print(alt.to_string(index=False))

# ------------------------------------------------------------------ charts
hdr("CHARTS")
plt.rcParams["font.size"] = 9
fig, ax = plt.subplots(3, 1, figsize=(11, 10), sharex=True,
                       gridspec_kw={"height_ratios": [2.2, 1.4, 1]})
gg2 = g.loc["2005":]
ax[0].semilogy(gg2.index, gg2, color="#b8860b", lw=1.2)
ax[0].set_ylabel("Gold US\\$/oz (log)")
for d, lab, c in [(PEAK, "29 Jan 2026 peak\n(Warsh nominated 30 Jan)", "#c0392b"),
                  (SEP16, "16 Sep: first hike", "#2c3e50")]:
    for a_ in ax:
        a_.axvline(pd.Timestamp(d), color=c, ls="--", lw=0.9)
    ax[0].annotate(lab, (pd.Timestamp(d), at(g, d)), xytext=(-150, -10), textcoords="offset points",
                   fontsize=8, color=c, arrowprops=dict(arrowstyle="->", color=c))
ax[0].set_title(f"Gold vs the policy rate and the 10-year real yield, 2005 – {AS_OF}")
ax[1].plot(ry.loc["2005":].index, ry.loc["2005":], color="#2980b9", lw=1, label="10y TIPS real yield")
ax[1].plot(dff.loc["2005":].index, dff.loc["2005":], color="#7f8c8d", lw=1, label="Effective fed funds")
ax[1].axhline(0, color="k", lw=0.5)
ax[1].set_ylabel("%")
ax[1].legend(loc="upper left", fontsize=8)
ax[2].plot(dx.loc["2005":].index, dx.loc["2005":], color="#16a085", lw=1)
ax[2].set_ylabel("DXY")
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "gold_rates_dollar.png"), dpi=130)
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 5.5))
for lab, pk, col in [("2008", "2008-03-17", "#7f8c8d"), ("2011", "2011-08-22", "#2c3e50"),
                     ("2020", "2020-08-06", "#2980b9"), ("2026", PEAK, "#c0392b")]:
    t0 = g.loc[pd.Timestamp(pk) - pd.Timedelta(days=10):pd.Timestamp(pk) + pd.Timedelta(days=10)].idxmax()
    seg = g.loc[t0:].iloc[:1100]
    ax.plot(np.arange(len(seg)), 100 * (seg / seg.iloc[0] - 1), color=col, lw=1.6 if lab == "2026" else 1.1,
            label=f"{lab}: peak {t0:%b-%Y} \\${seg.iloc[0]:,.0f}")
ax.axhline(0, color="k", lw=0.5)
for y_, lab in [(-47, "1974–76: −47% (fixings, secondary)"), (-65.1, "1980–82 initial leg: −65% (fixings, secondary)")]:
    ax.axhline(y_, color="#8e44ad", ls=":", lw=0.9)
    ax.text(1090, y_ + 1, lab, ha="right", fontsize=8, color="#8e44ad")
ax.set_xlabel("Trading days after the peak")
ax.set_ylabel("% from peak")
ax.set_title("Gold drawdowns after major peaks — the 2026 episode against 2008, 2011–15 and 2020–22")
ax.legend(loc="lower left", fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "drawdown_paths.png"), dpi=130)
plt.close(fig)

fig, ax = plt.subplots(figsize=(11, 5))
ax.bar(cot["position_date"], cot["mm_net"] / 1000, width=6,
       color=np.where(cot["mm_net"] >= 0, "#27ae60", "#c0392b"))
ax.set_ylabel("Managed-money net long ('000 contracts)")
ax2 = ax.twinx()
gc = g.loc[cot["position_date"].min():]
ax2.semilogy(gc.index, gc, color="#b8860b", lw=1)
ax2.set_ylabel("Gold (log)")
for _, r in lrows.iterrows():
    ax2.plot(pd.Timestamp(r["gold_low"]), r["gold"], "v", color="k", ms=6)
    ax.annotate(f"{r['mm_net']/1000:+.0f}k", (pd.Timestamp(r["cot_position_date"]), r["mm_net"] / 1000),
                xytext=(0, 8 if r["mm_net"] >= 0 else -14), textcoords="offset points", ha="center", fontsize=7.5)
ax.set_title("CFTC managed money in COMEX gold, with positioning at every objective gold low (▼) since 2013")
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "cot_positioning.png"), dpi=130)
plt.close(fig)

fig, ax = plt.subplots(figsize=(10, 4.8))
order = mdf.sort_values("since_sep3_pct")
ax.barh(order["name"], order["since_sep3_pct"], color="#7f8c8d")
gpct = 100 * (gold_now / gold_sep3 - 1)
ax.axvline(gpct, color="#b8860b", lw=2, label=f"Gold {gpct:.1f}%")
ax.set_xlabel(f"% change, 3 Sep 2026 -> {SC_END} close")
ax.set_title("Miners vs gold since the 3 Sep gold_miners report")
ax.legend(loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "miners_since_sep3.png"), dpi=130)
plt.close(fig)
print("  wrote 4 charts")
