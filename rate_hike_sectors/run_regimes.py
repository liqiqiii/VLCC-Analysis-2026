"""
Which industries work in rate-hike regimes, in crises, and in both? (22 Dec 2026)

Data (free, no key):
  Ken French Data Library : 12 and 49 value-weighted industry portfolios, monthly, 1926-07 -> 2026-10;
                            Fama-French factors (Mkt-RF, RF) for the market return.
  FRED                    : FEDFUNDS (1954-07 ->), USREC (NBER recessions), CPIAUCSL.
  yfinance                : SPDR sector ETFs for the live 2026 check.

Regimes (all monthly, 1955-01 -> 2026-10):
  HIKE_HAND : hand-dated Fed tightening cycles, first hike -> last hike (pre-1983 dates are approximate).
  HIKE_MECH : mechanical rule, 12-month change in effective fed funds >= +1.0pp.
  RECESSION : NBER recession months (USREC = 1).
  BEAR      : market peak -> trough months of every >= 20% drawdown in the CRSP value-weighted market.
  STAGHIKE  : HIKE_HAND months with headline CPI YoY >= 4% (the closest analog to 2026).

Unit of evidence: EPISODES, not months. Within-episode months are strongly dependent, so the headline statistic is
the share of episodes in which an industry beat the market over the whole episode (hit rate), with its median
episode excess. Monthly annualised excess is shown for scale only.

Rule-4 flags: industry composition changes over a century (BusEq in 1970 != 2026); value-weighted returns are
dominated by a few names in some industries; hand-dated cycles before 1983 are approximate.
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

warnings.filterwarnings("ignore")
if hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
CHARTS = os.path.join(HERE, "charts")
os.makedirs(DATA, exist_ok=True)
os.makedirs(CHARTS, exist_ok=True)
START, END = "1955-01-01", "2026-10-01"
KF = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"


def hdr(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


def kf_monthly(name):
    b = urllib.request.urlopen(urllib.request.Request(KF + name, headers={"User-Agent": "Mozilla/5.0"}),
                               timeout=90).read()
    z = zipfile.ZipFile(io.BytesIO(b))
    lines = z.read(z.namelist()[0]).decode("latin1").splitlines()
    i = next(k for k, l in enumerate(lines) if l.startswith(",")) if "Factors" in name else \
        next(k for k, l in enumerate(lines) if "Average Value Weighted Returns -- Monthly" in l) + 1
    cols = [c.strip() for c in lines[i].split(",")][1:]
    rows = []
    for l in lines[i + 1:]:
        p = l.split(",")
        k = p[0].strip()
        if not (k.isdigit() and len(k) == 6):
            break
        rows.append([k] + [float(x) for x in p[1:]])
    df = pd.DataFrame(rows, columns=["ym"] + cols)
    df.index = pd.to_datetime(df.pop("ym"), format="%Y%m")
    return df.replace([-99.99, -999], np.nan) / 100


def fred(sid, start="1920-01-01"):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd={start}"
    d = pd.read_csv(io.StringIO(urllib.request.urlopen(url, timeout=60).read().decode()))
    d.columns = ["date", sid]
    d["date"] = pd.to_datetime(d["date"])
    d[sid] = pd.to_numeric(d[sid], errors="coerce")
    return d.set_index("date")[sid].dropna()


hdr("LOADING")
ind12 = kf_monthly("12_Industry_Portfolios_CSV.zip")
ind49 = kf_monthly("49_Industry_Portfolios_CSV.zip")
ff = kf_monthly("F-F_Research_Data_Factors_CSV.zip")
mkt = (ff["Mkt-RF"] + ff["RF"]).rename("Mkt")
ffr = fred("FEDFUNDS")
rec = fred("USREC")
cpi = fred("CPIAUCSL", "1947-01-01").asfreq("MS")
infl = (cpi / cpi.shift(12) - 1) * 100
idx = pd.date_range(START, END, freq="MS")
print(f"  industries {ind12.index[0]:%Y-%m}..{ind12.index[-1]:%Y-%m}; market {mkt.index[-1]:%Y-%m}; "
      f"FEDFUNDS {ffr.index[0]:%Y-%m}..{ffr.index[-1]:%Y-%m}")

# ------------------------------------------------------------------ regimes
# Hand-dated tightening cycles (first tightening month -> last tightening month).
# Post-1982: FOMC target changes (FRED DFEDTAR/DFEDTARU). Pre-1983: APPROXIMATE, from discount-rate increases
# and the start/peak of sustained effective-rate rises (R2). Rules: cycles need >= 2 tightening actions
# (the single Mar-1997 hike is excluded). 1987 Apr-Sep is its own cycle: DFEDTAR shows target increases on
# 30-Apr, 22-May, 27-Aug, 3/4-Sep and 24-Sep-1987, separated from 1988-89 by the post-crash easing.
HAND = [("1955-04", "1957-08"), ("1958-08", "1959-09"), ("1963-07", "1966-11"), ("1967-11", "1969-08"),
        ("1972-03", "1974-07"), ("1977-01", "1980-04"), ("1980-08", "1981-05"), ("1983-03", "1984-08"),
        ("1987-04", "1987-09"), ("1988-03", "1989-05"), ("1994-02", "1995-02"), ("1999-06", "2000-05"),
        ("2004-06", "2006-06"), ("2015-12", "2018-12"), ("2022-03", "2023-07")]
# The first draft's list, kept as a sensitivity check (Astra: 1958-09 late, 1963-65 missing, 1987-01 was easing).
HAND_DRAFT = [("1955-04", "1957-08"), ("1958-09", "1959-11"), ("1965-12", "1966-11"), ("1967-11", "1969-08"),
              ("1972-03", "1974-07"), ("1977-01", "1980-04"), ("1980-08", "1981-05"), ("1983-03", "1984-08"),
              ("1987-01", "1989-05"), ("1994-02", "1995-02"), ("1999-06", "2000-05"), ("2004-06", "2006-06"),
              ("2015-12", "2018-12"), ("2022-03", "2023-07")]


def mask_from_episodes(eps):
    m = pd.Series(False, index=idx)
    for a, b in eps:
        m.loc[a:b] = True
    return m


def episodes_from_mask(m, min_len=3):
    eps, start = [], None
    for t, v in m.items():
        if v and start is None:
            start = t
        if not v and start is not None:
            eps.append((start, prev))
            start = None
        prev = t
    if start is not None:
        eps.append((start, prev))
    return [(a, b) for a, b in eps if (b.year - a.year) * 12 + b.month - a.month + 1 >= min_len]


regimes = {}
regimes["HIKE_HAND"] = [(pd.Timestamp(a), pd.Timestamp(b)) for a, b in HAND]
ffm = ffr.asfreq("MS")
regimes["HIKE_MECH"] = episodes_from_mask(((ffm - ffm.shift(12)) >= 1.0).reindex(idx).fillna(False))
regimes["RECESSION"] = episodes_from_mask(rec.reindex(idx).fillna(0).astype(bool), min_len=2)
# bear markets on the CRSP VW market, from cumulative highs
lvl = (1 + mkt).cumprod().loc[:END]
bears, peak_t, peak_v, inside = [], lvl.index[0], lvl.iloc[0], False
for t, v in lvl.items():
    if v > peak_v and not inside:
        peak_t, peak_v = t, v
    if not inside and v / peak_v - 1 <= -0.20:
        inside = True
    if inside and v >= peak_v:
        seg = lvl.loc[peak_t:t]
        bears.append((peak_t + pd.offsets.MonthBegin(1), seg.idxmin()))
        inside, peak_t, peak_v = False, t, v
if inside:
    seg = lvl.loc[peak_t:]
    bears.append((peak_t + pd.offsets.MonthBegin(1), seg.idxmin()))
regimes["BEAR"] = [(a, b) for a, b in bears if b >= pd.Timestamp(START)]
hand_mask = mask_from_episodes(HAND)
regimes["STAGHIKE"] = episodes_from_mask(hand_mask & (infl.reindex(idx) >= 4.0).fillna(False))  # = HIGH-INFLATION hikes (CPI>=4%), not stagnation
masks = {k: mask_from_episodes([(a, b) for a, b in v]) for k, v in regimes.items()}
for k, v in regimes.items():
    print(f"  {k:<10} {len(v):>2} episodes, {int(masks[k].sum()):>3} months: "
          + "; ".join(f"{a:%Y-%m}..{b:%Y-%m}" for a, b in v))
pd.DataFrame([{"regime": k, "start": a.strftime("%Y-%m"), "end": b.strftime("%Y-%m")}
              for k, v in regimes.items() for a, b in v]).to_csv(os.path.join(DATA, "regime_episodes.csv"), index=False)


# ------------------------------------------------------------------ scoring
def score(ind, label):
    rows = []
    r = ind.loc[START:END]
    m = mkt.loc[START:END]
    for reg, eps in regimes.items():
        mk = masks[reg].reindex(r.index).fillna(False)
        for col in r.columns:
            x = r[col]
            ex_m = (x - m)[mk].dropna()
            ep_ex = []
            for a, b in eps:
                xs, ms = x.loc[a:b], m.loc[a:b]
                if xs.notna().sum() < len(xs) or len(xs) == 0:
                    continue
                ep_ex.append((1 + xs).prod() - (1 + ms).prod())
            if len(ep_ex) < 3:
                continue
            ep_ex = np.array(ep_ex)
            rows.append({"set": label, "regime": reg, "industry": col, "episodes": len(ep_ex),
                         "hit_rate": round((ep_ex > 0).mean(), 2),
                         "median_episode_excess_pct": round(100 * np.median(ep_ex), 1),
                         "ann_monthly_excess_pct": round(1200 * ex_m.mean(), 1)})
    # all-months baseline
    for col in r.columns:
        ex = (r[col] - m).dropna()
        rows.append({"set": label, "regime": "ALL", "industry": col, "episodes": np.nan, "hit_rate": np.nan,
                     "median_episode_excess_pct": np.nan, "ann_monthly_excess_pct": round(1200 * ex.mean(), 1)})
    return pd.DataFrame(rows)


hdr("SCORING")
s12 = score(ind12, "12")
s49 = score(ind49, "49")
allsc = pd.concat([s12, s49])
allsc.to_csv(os.path.join(DATA, "industry_regime_scores.csv"), index=False)


def pivot(s, val):
    return s[s.regime != "ALL"].pivot(index="industry", columns="regime", values=val)


p12h, p12m = pivot(s12, "hit_rate"), pivot(s12, "median_episode_excess_pct")
order = ["HIKE_HAND", "HIKE_MECH", "STAGHIKE", "RECESSION", "BEAR"]
base12 = s12[s12.regime == "ALL"].set_index("industry")["ann_monthly_excess_pct"]
out12 = p12h[order].join(p12m[order], lsuffix="_hit", rsuffix="_medex").join(base12.rename("ALL_ann_excess"))
print("12 industries — hit rate (share of episodes beating the market) and median episode excess (%):")
print(out12.sort_values("HIKE_HAND_hit", ascending=False).to_string())
n_eps = {k: len(v) for k, v in regimes.items()}

# ------------------------------------------------------------------ overlap
hdr("OVERLAP — beat the market in >= 2/3 of episodes in BOTH hiking AND crisis regimes")


def overlap(s, label, thr=0.667):
    h, me = pivot(s, "hit_rate"), pivot(s, "median_episode_excess_pct")
    d = pd.DataFrame({
        "hike_hit": h["HIKE_HAND"], "hike_mech_hit": h["HIKE_MECH"], "stag_hit": h["STAGHIKE"],
        "rec_hit": h["RECESSION"], "bear_hit": h["BEAR"],
        "hike_medex": me["HIKE_HAND"], "rec_medex": me["RECESSION"], "bear_medex": me["BEAR"]})
    d["hike_ok"] = (d.hike_hit >= thr) & (d.hike_mech_hit >= 0.6)
    d["crisis_ok"] = (d.rec_hit >= thr) & (d.bear_hit >= thr)
    d["both"] = d.hike_ok & d.crisis_ok
    d["set"] = label
    return d.sort_values(["both", "hike_hit", "bear_hit"], ascending=False)


ov = pd.concat([overlap(s12, "12"), overlap(s49, "49")])
ov.to_csv(os.path.join(DATA, "overlap.csv"))
print(ov[ov["both"]].round(2).to_string())
print("\n  hike-only winners (49):", ", ".join(ov[(ov.set == "49") & ov.hike_ok & ~ov.crisis_ok].index))
print("  crisis-only winners (49):", ", ".join(ov[(ov.set == "49") & ~ov.hike_ok & ov.crisis_ok].index))

# ------------------------------------------------------------------ beta-adjusted + significance
hdr("BETA-ADJUSTED (CAPM residual per episode, full-sample beta) + binomial p-values")
from math import comb


def binom_p(k, n):
    return sum(comb(n, j) for j in range(k, n + 1)) / 2 ** n


rf = ff["RF"]


def beta_scores(ind, label):
    rows = []
    r = ind.loc[START:END]
    mex = (mkt - rf).loc[START:END]
    for col in r.columns:
        y = (r[col] - rf.loc[START:END]).dropna()
        x = mex.reindex(y.index)
        if len(y) < 240:
            continue
        beta = np.cov(y, x)[0, 1] / np.var(x, ddof=1)
        resid = y - beta * x
        for reg, eps in regimes.items():
            vals = []
            for a, b_ in eps:
                seg = resid.loc[a:b_]
                if len(seg) == 0 or r[col].loc[a:b_].isna().any():
                    continue
                vals.append(seg.sum())
            raw = []
            for a, b_ in eps:
                xs, ms = r[col].loc[a:b_], mkt.loc[a:b_]
                if xs.isna().any():
                    continue
                raw.append((1 + xs).prod() - (1 + ms).prod())
            if len(vals) < 3:
                continue
            k_raw = int((np.array(raw) > 0).sum())
            rows.append({"set": label, "industry": col, "beta": round(beta, 2), "regime": reg, "episodes": len(vals),
                         "raw_wins": k_raw, "raw_p": round(binom_p(k_raw, len(raw)), 3),
                         "alpha_hit": round(np.mean(np.array(vals) > 0), 2),
                         "alpha_wins": int((np.array(vals) > 0).sum()),
                         "alpha_p": round(binom_p(int((np.array(vals) > 0).sum()), len(vals)), 3),
                         "median_episode_alpha_pct": round(100 * np.median(vals), 1)})
    return pd.DataFrame(rows)


bs = pd.concat([beta_scores(ind12, "12"), beta_scores(ind49, "49")])
bs.to_csv(os.path.join(DATA, "beta_adjusted_scores.csv"), index=False)
for lab in ["12", "49"]:
    b12 = bs[bs.set == lab]
    hp = b12.pivot(index="industry", columns="regime", values="alpha_hit")[order]
    bt = b12.groupby("industry")["beta"].first()
    hp["beta"] = bt
    hp["hike_avg"] = hp[["HIKE_HAND", "HIKE_MECH"]].mean(axis=1)
    hp["crisis_avg"] = hp[["RECESSION", "BEAR"]].mean(axis=1)
    hp = hp.sort_values("hike_avg", ascending=False)
    print(f"\n  [{lab}] beta-adjusted alpha hit rates:")
    print((hp if lab == "12" else hp.head(15)).round(2).to_string())
    if lab == "49":
        print("  [49] top crisis_avg:")
        print(hp.sort_values("crisis_avg", ascending=False).head(12).round(2).to_string())
def null_reject(n):  # P(one-sided binomial p <= 0.05 | fair coin), discreteness-aware
    return sum(comb(n, k) for k in range(n + 1) if binom_p(k, n) <= 0.05) / 2 ** n


n_raw, n_alpha = int((bs.raw_p <= 0.05).sum()), int((bs.alpha_p <= 0.05).sum())
exp_each = bs.episodes.map(null_reject).sum()
sigtab = pd.DataFrame([{"rows": len(bs), "raw_sig": n_raw, "alpha_sig": n_alpha, "individual_sig": n_raw + n_alpha,
                        "individual_tests": 2 * len(bs), "expected_individual_sig_under_null": round(2 * exp_each, 1),
                        "rows_sig_either": int(((bs.raw_p <= 0.05) | (bs.alpha_p <= 0.05)).sum()),
                        "rows_sig_both": int(((bs.raw_p <= 0.05) & (bs.alpha_p <= 0.05)).sum())}])
sigtab.to_csv(os.path.join(DATA, "significance_counts.csv"), index=False)
print("\n" + sigtab.to_string(index=False))
# Benjamini-Hochberg across all individual tests
pv = np.sort(np.r_[bs.raw_p.values, bs.alpha_p.values])
m_ = len(pv)
bh = (pv <= 0.05 * np.arange(1, m_ + 1) / m_)
print(f"  Benjamini-Hochberg (q=0.05) survivors across {m_} tests: {int(bh.nonzero()[0].max() + 1) if bh.any() else 0}")
sig = bs[(bs.raw_p <= 0.05) | (bs.alpha_p <= 0.05)]
print(sig[sig.set == "12"][["industry", "regime", "episodes", "raw_wins", "raw_p", "alpha_wins", "alpha_p"]].to_string(index=False))

# ------------------------------------------------------------------ sensitivity: shared months, draft dates, absolute
hdr("SENSITIVITY — (a) shared hike/crisis months removed, (b) draft hike dates, (c) 1987 as its own cycle, (d) vs T-bills")
try:
    tg = fred("DFEDTAR", "1987-01-01").loc["1987-01-01":"1987-12-31"]
    ch = tg.diff()
    print("  DFEDTAR 1987 target changes:", "; ".join(f"{d.date()} {v:+.3f} -> {tg[d]:.3f}" for d, v in ch[ch != 0].dropna().items()))
except Exception as exc:
    print("  DFEDTAR check failed:", exc)
crisis_mask = masks["RECESSION"] | masks["BEAR"]
KEY = ["Hlth", "NoDur", "Enrgy", "Utils", "Shops", "Money", "Telcm", "BusEq", "Durbl"]


def hits(col, eps, excl=None, bench="mkt"):
    w, n = 0, 0
    for a, b_ in eps:
        xs = ind12[col].loc[a:b_]
        bs_ = (mkt if bench == "mkt" else ff["RF"]).loc[a:b_]
        if excl is not None:
            keep = ~excl.reindex(xs.index).fillna(False)
            xs, bs_ = xs[keep], bs_[keep]
        if len(xs) == 0:
            continue
        n += 1
        w += int((1 + xs).prod() > (1 + bs_).prod())
    return f"{w}/{n}"


sens = []
for col in KEY:
    sens.append({"industry": col,
                 "hike_hand": hits(col, regimes["HIKE_HAND"]),
                 "hike_hand_excl_crisis_months": hits(col, regimes["HIKE_HAND"], crisis_mask),
                 "hike_draft_dates": hits(col, [(pd.Timestamp(a), pd.Timestamp(b)) for a, b in HAND_DRAFT]),
                 "hike_without_1987": hits(col, [e for e in regimes["HIKE_HAND"] if e[0] != pd.Timestamp("1987-04")]),
                 "recession": hits(col, regimes["RECESSION"]),
                 "recession_excl_hike_months": hits(col, regimes["RECESSION"], masks["HIKE_HAND"]),
                 "bear": hits(col, regimes["BEAR"]),
                 "bear_excl_hike_months": hits(col, regimes["BEAR"], masks["HIKE_HAND"]),
                 "hike_beat_tbills": hits(col, regimes["HIKE_HAND"], bench="rf"),
                 "recession_beat_tbills": hits(col, regimes["RECESSION"], bench="rf"),
                 "bear_beat_tbills": hits(col, regimes["BEAR"], bench="rf")})
sens.append({"industry": "MARKET", "hike_beat_tbills": f"{sum(int((1+mkt.loc[a:b]).prod() > (1+ff['RF'].loc[a:b]).prod()) for a,b in regimes['HIKE_HAND'])}/{len(regimes['HIKE_HAND'])}",
             "recession_beat_tbills": f"{sum(int((1+mkt.loc[a:b]).prod() > (1+ff['RF'].loc[a:b]).prod()) for a,b in regimes['RECESSION'])}/{len(regimes['RECESSION'])}",
             "bear_beat_tbills": f"{sum(int((1+mkt.loc[a:b]).prod() > (1+ff['RF'].loc[a:b]).prod()) for a,b in regimes['BEAR'])}/{len(regimes['BEAR'])}"})
sens = pd.DataFrame(sens)
sens.to_csv(os.path.join(DATA, "sensitivity.csv"), index=False)
print(sens.to_string(index=False))

# ------------------------------------------------------------------ robustness: halves
hdr("ROBUSTNESS — the overlap names, pre-1983 vs post-1983 hiking & bear episodes (12 industries)")
rb = []
for col in ind12.columns:
    for reg in ["HIKE_HAND", "BEAR", "RECESSION"]:
        for lab, cut in [("pre-1983", lambda a: a < pd.Timestamp("1983-01-01")),
                         ("post-1983", lambda a: a >= pd.Timestamp("1983-01-01"))]:
            ex = []
            for a, b in regimes[reg]:
                if not cut(a):
                    continue
                xs, ms = ind12[col].loc[a:b], mkt.loc[a:b]
                ex.append((1 + xs).prod() - (1 + ms).prod())
            if ex:
                rb.append({"industry": col, "regime": reg, "half": lab, "episodes": len(ex),
                           "hit_rate": round(np.mean(np.array(ex) > 0), 2)})
rb = pd.DataFrame(rb).pivot_table(index="industry", columns=["regime", "half"], values="hit_rate")
rb.to_csv(os.path.join(DATA, "robustness_halves.csv"))
print(rb.to_string())

# ------------------------------------------------------------------ episode detail for key industries
hdr("EPISODE DETAIL — excess vs market (%), selected 12-industry portfolios")
keys = ["Enrgy", "Utils", "NoDur", "Hlth", "Money", "BusEq", "Durbl"]
det = []
for reg in ["HIKE_HAND", "BEAR"]:
    for a, b in regimes[reg]:
        mret = (1 + mkt.loc[a:b]).prod() - 1
        r_ = {"regime": reg, "episode": f"{a:%Y-%m}..{b:%Y-%m}", "mkt_pct": round(100 * mret, 1)}
        for k in keys:
            r_[k] = round(100 * ((1 + ind12[k].loc[a:b]).prod() - 1 - mret), 1)
        det.append(r_)
det = pd.DataFrame(det)
det.to_csv(os.path.join(DATA, "episode_detail.csv"), index=False)
print(det.to_string(index=False))

# ------------------------------------------------------------------ live check: the 2026 cycle (out of sample)
hdr("LIVE CHECK — SPDR sectors, 16-Sep-2026 close -> 21-Dec-2026 close (not pre-registered)")
try:
    import yfinance as yf
    etf = {"XLE": "Energy", "XLU": "Utilities", "XLP": "Staples", "XLV": "Health", "XLF": "Financials",
           "XLK": "Tech", "XLY": "Discretionary", "XLI": "Industrials", "XLB": "Materials", "XLRE": "Real estate",
           "XLC": "Comm.", "GDX": "Gold miners", "SPY": "S&P 500"}
    live = []
    for t, nm in etf.items():
        h = yf.Ticker(t).history(start="2026-09-01", auto_adjust=True)["Close"].dropna()
        h.index = h.index.tz_localize(None).normalize()
        h = h.loc[:"2026-12-21"]   # last COMPLETED session at analysis time
        live.append({"etf": t, "sector": nm, "ret_since_16sep_pct": round(100 * (h.iloc[-1] / h.loc[:"2026-09-16"].iloc[-1] - 1), 1),
                     "last": h.index[-1].date()})
    live = pd.DataFrame(live)
    spy = live.loc[live.etf == "SPY", "ret_since_16sep_pct"].iloc[0]
    live["excess_vs_spy_pp"] = (live.ret_since_16sep_pct - spy).round(1)
    live = live.sort_values("excess_vs_spy_pp", ascending=False)
    live.to_csv(os.path.join(DATA, "live_2026_sectors.csv"), index=False)
    print(live.to_string(index=False))
except Exception as exc:
    print("  live check failed:", exc)

# ------------------------------------------------------------------ chart
fig, ax = plt.subplots(figsize=(9.5, 7))
o = ov[ov.set == "12"]
x = (o.hike_hit + o.hike_mech_hit) / 2
y = (o.rec_hit + o.bear_hit) / 2
ax.scatter(x, y, s=60, color=np.where(o["both"], "#c0392b", "#7f8c8d"))
for nm, xi, yi in zip(o.index, x, y):
    ax.annotate(nm, (xi, yi), xytext=(5, 3), textcoords="offset points", fontsize=9)
ax.axvline(0.5, color="k", lw=0.5)
ax.axhline(0.5, color="k", lw=0.5)
ax.set_xlabel(f"Hiking regimes: share of episodes beating the market (avg of hand-dated n={n_eps['HIKE_HAND']} & mechanical n={n_eps['HIKE_MECH']})")
ax.set_ylabel(f"Crisis regimes: share beating the market (avg of recessions n={n_eps['RECESSION']} & bear markets n={n_eps['BEAR']})")
ax.set_title("US industries, 1955–2026: who beats the market in hikes, in crises, and in both")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
fig.tight_layout()
fig.savefig(os.path.join(CHARTS, "hike_vs_crisis_scatter.png"), dpi=130)
print("\n  wrote chart")
