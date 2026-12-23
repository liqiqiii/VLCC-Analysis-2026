"""
Low-valuation screen v2 (rebuilt after gpt-6.3-astra review, 23 Dec 2026).

Universe : S&P 500 + Nasdaq-100 constituents, frozen to data/raw/constituents_<AS_OF>.csv.
Prices   : yfinance daily close (split-adjusted; Yahoo also applies fractional "split" factors for some spin-offs —
           the SAME factors are applied to per-share fundamentals, so historical multiples are unaffected).
SEC      : companyfacts (one request per company, retried, status logged); only the needed concepts are cached.
           EPS (annual):  per fiscal year, first available of EarningsPerShareDiluted > BasicAndDiluted > Basic,
                          FIRST-FILED value (what the market saw), split-adjusted for splits after that filing.
           EPS (TTM):     latest FY + current YTD - prior-year YTD (latest-filed values), else latest FY.
           Book/share:    StockholdersEquity (parent) / period-end shares (CommonStockSharesOutstanding > dei cover
                          shares within 120 days > weighted diluted > weighted basic), split-adjusted.
Multiples: own history = FY-end close / FY value (sensitivity: close on the first-filing date); current = AS_OF close /
           SEC TTM EPS or latest BVPS. Peer median excludes the company itself; needs >= 4 OTHER sub-industry names,
           otherwise sector median and the result is labelled "sector proxy".
Outputs are SCREENS + FLAGS, not verdicts. Nothing here is a backtested signal.
"""

import io
import json
import math
import os
import sys
import time
import warnings

import numpy as np
import pandas as pd
import requests
import yfinance as yf

warnings.filterwarnings("ignore")
if hasattr(sys.stdout, "buffer"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
RAW = os.path.join(DATA, "raw")
os.makedirs(RAW, exist_ok=True)
AS_OF = "2026-12-22"
SEC_H = {"User-Agent": "VLCC Analysis Research admin@vlccanalysis.org", "Accept-Encoding": "gzip, deflate"}
WIKI_H = {"User-Agent": "Mozilla/5.0"}
THR = 0.70
FRESH = pd.Timestamp("2026-05-01")   # fundamentals must be dated on/after this to enter peers, screens and rate stats
PREDECESSOR = {"XOM": 34088}   # ExxonMobil Holdings Corp (2026 reorganisation) — history sits under the old CIK
MANUAL_FLAGS = {  # corporate events that make the multiple non-comparable (sources in the report)
    "PTC": "pending acquisition (Schneider, $205/sh cash, Oct-2026)",
    "APTV": "Versigent spin-off (2026) — pre/post comparability",
}


def hdr(t):
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78)


# ------------------------------------------------------------------ universe (frozen)
hdr("UNIVERSE")
cpath = os.path.join(RAW, f"constituents_{AS_OF}.csv")
if os.path.exists(cpath):
    u = pd.read_csv(cpath)
else:
    sp = pd.read_html(io.StringIO(requests.get("https://en.wikipedia.org/wiki/List_of_S%26P_500_companies",
                                               headers=WIKI_H, timeout=30).text))[0]
    sp = sp.rename(columns={"Symbol": "ticker", "Security": "name", "GICS Sector": "gics_sector",
                            "GICS Sub-Industry": "sub_industry", "CIK": "cik"})[["ticker", "name", "gics_sector", "sub_industry", "cik"]]
    sp["in_spx"] = True
    nd = pd.read_html(io.StringIO(requests.get("https://en.wikipedia.org/wiki/List_of_NASDAQ-100_companies",
                                               headers=WIKI_H, timeout=30).text))[0]
    nd = nd.rename(columns={"Ticker": "ticker", "Company": "name_ndx", "ICB Subsector[2]": "icb_subsector"})[["ticker", "name_ndx", "icb_subsector"]]
    nd["in_ndx"] = True
    u = sp.merge(nd, on="ticker", how="outer")
    u["name"] = u["name"].fillna(u["name_ndx"])
    u["in_spx"] = u["in_spx"].fillna(False).astype(bool)
    u["in_ndx"] = u["in_ndx"].fillna(False).astype(bool)
    u = u.drop(columns=["name_ndx"])
    tm = requests.get("https://www.sec.gov/files/company_tickers.json", headers=SEC_H, timeout=30).json()
    sec_cik = {v["ticker"].upper(): int(v["cik_str"]) for v in tm.values()}
    u["cik"] = [c if pd.notna(c) else sec_cik.get(t.upper().replace(".", "-"), sec_cik.get(t.upper()))
                for t, c in zip(u.ticker, u.cik)]
    u.to_csv(cpath, index=False)
u["yf"] = u["ticker"].str.replace(".", "-", regex=False)
print(f"  frozen list {cpath}: S&P {int(u.in_spx.sum())}, NDX {int(u.in_ndx.sum())}, union {len(u)}, "
      f"CIKs {u.cik.nunique()}, missing CIK {int(u.cik.isna().sum())}")

# ------------------------------------------------------------------ yfinance info (cached) — industry, forward EPS
info_path = os.path.join(RAW, f"yf_info_{AS_OF}.json")
info = json.load(open(info_path)) if os.path.exists(info_path) else {}
keys = ["trailingEps", "forwardEps", "industry", "fiftyTwoWeekHigh", "financialCurrency", "priceToBook", "marketCap"]
for t in [t for t in u.yf if t not in info or "error" in info.get(t, {})]:
    try:
        d = yf.Ticker(t).info
        info[t] = {k: d.get(k) for k in keys}
    except Exception as exc:
        info[t] = {"error": str(exc)[:80]}
json.dump(info, open(info_path, "w"))
inf = pd.DataFrame.from_dict(info, orient="index")[[k for k in keys if k in pd.DataFrame.from_dict(info, orient="index").columns]]
u = u.merge(inf, left_on="yf", right_index=True, how="left")
# GICS for NDX-only names via Yahoo industry -> modal S&P GICS (labelled)
yind = u[u.in_spx & u.industry.notna()].groupby("industry")["sub_industry"].agg(lambda s: s.mode().iloc[0])
ysec = u[u.in_spx & u.industry.notna()].groupby("industry")["gics_sector"].agg(lambda s: s.mode().iloc[0])
m = ~u.in_spx
u.loc[m, "sub_industry"] = u.loc[m, "industry"].map(yind)
u.loc[m, "gics_sector"] = u.loc[m, "industry"].map(ysec)
u["gics_inferred"] = m

# ------------------------------------------------------------------ prices and splits
hdr("PRICES")
px_path = os.path.join(RAW, f"prices_{AS_OF}.csv.gz")
px = pd.read_csv(px_path, index_col=0, parse_dates=True) if os.path.exists(px_path) else pd.DataFrame()
miss = [t for t in u.yf if t not in px.columns]
if miss:
    add = yf.download(miss, start="2013-06-01", end=pd.Timestamp(AS_OF) + pd.Timedelta(days=1), auto_adjust=False,
                      progress=False, threads=True)["Close"]
    if isinstance(add, pd.Series):
        add = add.to_frame(miss[0])
    add.index = add.index.tz_localize(None) if add.index.tz is not None else add.index
    px = pd.concat([px, add], axis=1) if len(px) else add
    px.to_csv(px_path)
px = px.loc[:AS_OF]
print(f"  price panel {px.shape}; added {len(miss)} tickers: {miss}")
spl_path = os.path.join(RAW, f"splits_{AS_OF}.json")
splits = json.load(open(spl_path)) if os.path.exists(spl_path) else {}
for t in u.yf:
    if t not in splits:
        try:
            s = yf.Ticker(t).splits
            s.index = s.index.tz_localize(None)
            splits[t] = {d.strftime("%Y-%m-%d"): float(v) for d, v in s.items()}
        except Exception:
            splits[t] = {}
json.dump(splits, open(spl_path, "w"))


def split_factor(t, after):
    return float(np.prod([v for d, v in splits.get(t, {}).items() if pd.Timestamp(d) > after and v > 0] or [1.0]))


# ------------------------------------------------------------------ SEC companyfacts (retried, logged)
hdr("SEC COMPANYFACTS")
CONCEPTS = {"us-gaap": ["EarningsPerShareDiluted", "EarningsPerShareBasicAndDiluted", "EarningsPerShareBasic",
                        "StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest",
                        "CommonStockSharesOutstanding", "WeightedAverageNumberOfDilutedSharesOutstanding",
                        "WeightedAverageNumberOfSharesOutstandingBasic",
                        "NetIncomeLossAvailableToCommonStockholdersDiluted", "NetIncomeLoss"],
            "dei": ["EntityCommonStockSharesOutstanding"]}
FORMS = {"10-K", "10-K/A", "10-Q", "10-Q/A", "20-F", "40-F"}
import gzip
fpath = os.path.join(RAW, "sec_facts.json.gz")
facts = json.load(gzip.open(fpath, "rt", encoding="utf-8")) if os.path.exists(fpath) else {}
status = {}
for cik in sorted({int(c) for c in u.cik.dropna()} | set(PREDECESSOR.values())):
    k = str(cik)
    if k in facts and facts[k].get("status") == 200 and "ni_checked" in facts[k]:
        status[k] = 200
        continue
    rec = {"status": None}
    for attempt in range(4):
        try:
            r = requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json", headers=SEC_H, timeout=60)
            rec["status"] = r.status_code
            if r.status_code == 200:
                rec["ni_checked"] = True
                fj = r.json()["facts"]
                for tax, cs in CONCEPTS.items():
                    for c in cs:
                        if c in fj.get(tax, {}):
                            rec[c] = {un: [{kk: x.get(kk) for kk in ("start", "end", "val", "form", "filed", "fp")}
                                          for x in rows if x.get("form") in FORMS and x.get("filed", "9999") <= AS_OF]
                                      for un, rows in fj[tax][c]["units"].items()}
                break
            if r.status_code == 404:
                break
        except Exception as exc:
            rec["status"] = f"error {str(exc)[:40]}"
        time.sleep(2 + 4 * attempt)
    facts[k] = rec
    status[k] = rec["status"]
    time.sleep(0.15)
json.dump(facts, gzip.open(fpath, "wt", encoding="utf-8", compresslevel=9))
st = pd.Series(status).value_counts()
print("  companyfacts status:", st.to_dict())


CIK2PRED = {}


def rows_of(cik, concept, unit_suffix):
    out = []
    for ck in [int(cik)] + ([CIK2PRED[int(cik)]] if int(cik) in CIK2PRED else []):
        rec = facts.get(str(ck), {})
        for un, rows in (rec.get(concept) or {}).items():
            if un.endswith(unit_suffix):
                out += rows
    if not out:
        return pd.DataFrame(columns=["start", "end", "val", "form", "filed", "fp"])
    df = pd.DataFrame(out)
    for c in ("start", "end", "filed"):
        df[c] = pd.to_datetime(df[c]) if c in df else pd.NaT
    return df


def dur(df, lo, hi):
    if df.empty or "start" not in df:
        return df.iloc[0:0]
    d = df[df.start.notna()]
    return d[(d.end - d.start).dt.days.between(lo, hi)]


EPS_C = ["EarningsPerShareDiluted", "EarningsPerShareBasicAndDiluted", "EarningsPerShareBasic"]
for tk, pc in PREDECESSOR.items():
    cc = u.loc[u.ticker == tk, "cik"]
    if len(cc):
        CIK2PRED[int(cc.iloc[0])] = pc


def ni_eps_rows(cik):
    """Fallback EPS = net income to common / weighted diluted shares, per duration period (labelled)."""
    ni = pd.DataFrame()
    for c in ["NetIncomeLossAvailableToCommonStockholdersDiluted", "NetIncomeLoss"]:
        ni = dur(rows_of(cik, c, "USD"), 80, 380)
        if len(ni):
            break
    sh = pd.DataFrame()
    for c in ["WeightedAverageNumberOfDilutedSharesOutstanding", "WeightedAverageNumberOfSharesOutstandingBasic"]:
        sh = dur(rows_of(cik, c, "shares"), 80, 380)
        if len(sh):
            break
    if ni.empty or sh.empty:
        return pd.DataFrame()
    ni = ni.sort_values("filed").groupby(["start", "end"]).agg(val=("val", "first"), filed=("filed", "first"))
    sh = sh.sort_values("filed").groupby(["start", "end"]).agg(sh=("val", "first"), shfiled=("filed", "first"))
    j = ni.join(sh, how="inner").reset_index()
    j = j[j.sh > 0]
    j["val"] = j.val / j.sh
    j["filed"] = j[["filed", "shfiled"]].max(axis=1)
    j["form"], j["fp"], j["pri"] = "derived", None, 9
    return j[["start", "end", "val", "form", "filed", "fp", "pri"]]


def eps_tables(cik):
    """annual (first-filed, by priority) and a merged frame for TTM (latest-filed)."""
    frames = []
    for pri, c in enumerate(EPS_C):
        d = rows_of(cik, c, "/shares")
        if len(d):
            d["pri"] = pri
            frames.append(d)
    fb = ni_eps_rows(cik)
    if len(fb):
        frames.append(fb)
    if not frames:
        return None, None
    allr = pd.concat(frames)
    ann = dur(allr, 350, 380)
    if ann.empty:
        return None, allr
    best = ann.sort_values(["filed", "pri"]).groupby("end").first().reset_index()   # earliest filing, then concept priority
    return best, allr


def ttm_eps(t, cik, ann, allr):
    if ann is None or ann.empty:
        return np.nan, None
    last = ann.sort_values("end").iloc[-1]
    fy_end = last.end
    a = allr[allr.pri == last.pri] if (allr.pri == last.pri).any() else allr
    a = a[a.start.notna()]
    ytd = a[(a.start > fy_end) & (a.start <= fy_end + pd.Timedelta(days=7)) & ((a.end - a.start).dt.days < 340)]
    if ytd.empty:
        return last.val / split_factor(t, last.filed), fy_end
    cur = ytd.sort_values(["end", "filed"]).iloc[-1]
    prior_start = fy_end - pd.Timedelta(days=366)
    pr = a[(abs((a.start - (cur.start - pd.Timedelta(days=364))).dt.days) <= 8) &
           (abs((a.end - (cur.end - pd.Timedelta(days=364))).dt.days) <= 8)]
    if pr.empty:
        return last.val / split_factor(t, last.filed), fy_end
    pr = pr.sort_values("filed").iloc[-1]
    # latest-filed value of the latest FY for TTM arithmetic
    fyv = a[(a.end == fy_end) & ((a.end - a.start).dt.days.between(350, 380))].sort_values("filed").iloc[-1]
    v = fyv.val / split_factor(t, fyv.filed) + cur.val / split_factor(t, cur.filed) - pr.val / split_factor(t, pr.filed)
    return v, cur.end


def shares_at(cik, date, t):
    """period-end shares with basis label, split-adjusted to today."""
    for c, kind in [("CommonStockSharesOutstanding", "instant"), ("EntityCommonStockSharesOutstanding", "cover"),
                    ("WeightedAverageNumberOfDilutedSharesOutstanding", "wavg"),
                    ("WeightedAverageNumberOfSharesOutstandingBasic", "wavg")]:
        d = rows_of(cik, c, "shares")
        if d.empty:
            continue
        if kind == "instant":
            d = d[d.start.isna() & (d.end == date)] if "start" in d else d[d.end == date]
        elif kind == "cover":
            d = d[(d.end >= date) & (d.end <= date + pd.Timedelta(days=120))].sort_values("end").head(1)
        else:
            d = d[d.start.notna() & (d.end == date)]
            d = d.assign(L=(d.end - d.start).dt.days).sort_values("L", ascending=False)
        if len(d):
            x = d.sort_values("filed").iloc[-1] if kind == "instant" else d.iloc[0]
            if x.val > 0:
                return x.val * split_factor(t, x.filed), c
    return np.nan, None


def equity_series(cik):
    for c in ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"]:
        d = rows_of(cik, c, "USD")
        if len(d):
            d = d[d.start.isna()] if "start" in d else d
            if len(d):
                return d.sort_values("filed").groupby("end").first().reset_index(), c
    return None, None


def close_on(t, date, tol=10):
    if t not in px.columns:
        return np.nan
    p = px[t].dropna().loc[:date]
    return p.iloc[-1] if len(p) and (date - p.index[-1]).days <= tol else np.nan


# ------------------------------------------------------------------ per-company metrics
hdr("METRICS")
out = []
for _, r in u.iterrows():
    t, cik = r.yf, r.cik
    o = {"yf": t}
    if pd.isna(cik):
        out.append(o)
        continue
    ann, allr = eps_tables(cik)
    o["sec_status"] = status.get(str(int(cik)))
    price = close_on(t, pd.Timestamp(AS_OF), tol=5)
    o["price"] = price
    if ann is not None and not ann.empty:
        ann = ann[ann.end <= pd.Timestamp(AS_OF)].sort_values("end")
        o["eps_last_fy_end"] = ann.end.max()
        o["eps_source"] = "derived NI/shares" if (ann.sort_values("end").tail(1).pri == 9).all() else "reported EPS"
        h = ann.tail(10).copy()
        h["eps_adj"] = [v / split_factor(t, f) for v, f in zip(h.val, h.filed)]
        h["px_fy"] = [close_on(t, e) for e in h.end]
        h["px_filed"] = [close_on(t, f, tol=7) for f in h.filed]
        pos = h[h.eps_adj > 0]
        pe10 = (pos.px_fy / pos.eps_adj).dropna()
        pe5 = (pos[pos.end >= h.end.max() - pd.Timedelta(days=5 * 365 - 30)].px_fy / pos.eps_adj).dropna()
        pef = (pos.px_filed / pos.eps_adj).dropna()
        o.update({"fy_n": len(h), "fy_pos": len(pos),
                  "own_pe10": pe10.median() if len(pe10) >= 5 else np.nan,
                  "own_pe5": pe5.median() if len(pe5) >= 3 else np.nan,
                  "own_pe10_filed": pef.median() if len(pef) >= 5 else np.nan,
                  "own_eps_med10": h.eps_adj.median() if len(h) >= 5 else np.nan,
                  "eps_last_fy": h.eps_adj.iloc[-1]})
        v, ttm_end = ttm_eps(t, cik, ann, allr)
        o["eps_ttm_sec"], o["ttm_through"] = v, ttm_end
    eq, eqc = equity_series(cik)
    if eq is not None:
        eq = eq[eq.end <= pd.Timestamp(AS_OF)]
        fy_ends = set(ann.end) if ann is not None and not ann.empty else set()
        pbs = []
        for _, x in eq[eq.end.isin(fy_ends)].sort_values("end").tail(10).iterrows():
            sh, shc = shares_at(cik, x.end, t)
            pxe = close_on(t, x.end)
            if sh and sh == sh and x.val > 0 and pxe == pxe:
                pbs.append(pxe / (x.val / sh))
        o["own_pb10"] = np.median(pbs) if len(pbs) >= 5 else np.nan
        o["pb_years"] = len(pbs)
        latest = eq.sort_values(["end", "filed"]).iloc[-1]
        sh, shc = shares_at(cik, latest.end, t)
        o["bvps_now"] = latest.val / sh if sh and sh == sh else np.nan
        o["bvps_date"], o["shares_basis"], o["equity_concept"] = latest.end, shc, eqc
    out.append(o)
mt = pd.DataFrame(out)
u = u.merge(mt, on="yf", how="left")
usd = u.financialCurrency.fillna("USD").eq("USD")
u["ttm_fresh"] = pd.to_datetime(u.ttm_through) >= FRESH
u["book_fresh"] = pd.to_datetime(u.bvps_date) >= FRESH
u["pe_ttm"] = np.where((u.eps_ttm_sec > 0) & usd & u.ttm_fresh, u.price / u.eps_ttm_sec, np.nan)
u["pe_yahoo"] = np.where((u.trailingEps > 0) & usd, u.price / u.trailingEps, np.nan)
u["ttm_sec_vs_yahoo"] = u.eps_ttm_sec / u.trailingEps
u["pb_now"] = np.where((u.bvps_now > 0) & usd & u.book_fresh, u.price / u.bvps_now, np.nan)
u["eps_vs_norm"] = u.eps_ttm_sec / u.own_eps_med10
u["fwd_vs_ttm"] = np.where(u.eps_ttm_sec > 0, u.forwardEps / u.eps_ttm_sec, np.nan)
u["off_52w_high"] = u.price / u.fiftyTwoWeekHigh - 1
u["stale_eps"] = u.eps_last_fy_end < pd.Timestamp("2025-06-01")

# coverage
hdr("COVERAGE")
cov = {"universe": len(u), "sec_ok": int((u.sec_status == 200).sum()), "annual_eps": int(u.eps_last_fy_end.notna().sum()),
       "stale_eps(<2025-06)": int(u.stale_eps.fillna(False).sum()), "own_pe10": int(u.own_pe10.notna().sum()),
       "pe_ttm": int(u.pe_ttm.notna().sum()), "own_pb10": int(u.own_pb10.notna().sum()), "pb_now": int(u.pb_now.notna().sum()),
       "non_usd": int((~usd).sum()), "pe_dropped_stale_ttm": int(((u.eps_ttm_sec > 0) & ~u.ttm_fresh).sum()),
       "pb_dropped_stale_book": int(((u.bvps_now > 0) & ~u.book_fresh).sum())}
print(cov)
print("  stale:", ", ".join(u[u.stale_eps.fillna(False)].ticker))
print("  no annual EPS:", ", ".join(u[u.eps_last_fy_end.isna()].ticker))
pd.Series(cov).to_csv(os.path.join(DATA, "coverage.csv"))


# ------------------------------------------------------------------ peers (exclude self)
def peer(col):
    vals = u[[col, "sub_industry", "gics_sector", "cik"]].copy()
    med, basis, n = [], [], []
    for i, r in vals.iterrows():
        pool = vals[vals[col].notna() & (vals[col] > 0) & (vals.cik != r.cik)].drop_duplicates("cik")
        sub = pool[pool.sub_industry == r.sub_industry][col]
        if len(sub) >= 4:
            med.append(sub.median()); basis.append("sub-industry"); n.append(len(sub))
        elif len(sub) >= 2:
            med.append(sub.median()); basis.append("THIN sub-industry"); n.append(len(sub))
        else:
            sec = pool[pool.gics_sector == r.gics_sector][col]
            med.append(sec.median() if len(sec) else np.nan); basis.append("SECTOR PROXY"); n.append(len(sec))
    return med, basis, n


u["peer_pe"], u["peer_pe_basis"], u["peer_pe_n"] = peer("pe_ttm")
u["peer_pb"], u["peer_pb_basis"], u["peer_pb_n"] = peer("pb_now")
u["pe_vs_own"] = u.pe_ttm / u.own_pe10
u["pe_vs_own5"] = u.pe_ttm / u.own_pe5
u["pe_vs_own_filed"] = u.pe_ttm / u.own_pe10_filed
u["pe_vs_peer"] = u.pe_ttm / u.peer_pe
u["pb_vs_own"] = u.pb_now / u.own_pb10
u["pb_vs_peer"] = u.pb_now / u.peer_pb

RATE_SUBS = ["Homebuilding", "Regional Banks", "Diversified Banks", "Consumer Finance", "Automobile Manufacturers",
             "Building Products", "Construction Materials", "Multi-line Insurance", "Life & Health Insurance",
             "Property & Casualty Insurance", "Electric Utilities", "Multi-Utilities", "Home Improvement Retail",
             "Automotive Retail", "Investment Banking & Brokerage", "Asset Management & Custody Banks"]
u["rate_sens"] = u.sub_industry.isin(RATE_SUBS) | u.gics_sector.isin(["Real Estate", "Utilities"])


def flags(r, lens):
    f = []
    if r.gics_sector == "Real Estate":
        f.append("REIT/real estate: P/E not the right metric")
    if r.ticker in MANUAL_FLAGS:
        f.append(MANUAL_FLAGS[r.ticker])
    pb_ = r.peer_pe_basis if lens == "pe" else r.peer_pb_basis
    pn_ = r.peer_pe_n if lens == "pe" else r.peer_pb_n
    if pb_ == "SECTOR PROXY":
        f.append("peer = sector proxy")
    if pb_ == "THIN sub-industry":
        f.append(f"thin peer group (n={int(pn_)})")
    if lens == "pb" and pd.notna(r.bvps_date) and pd.Timestamp(r.bvps_date) < pd.Timestamp("2025-06-01"):
        f.append("stale book value")
    if r.fwd_vs_ttm < 0.75:
        f.append(f"consensus EPS {100*(r.fwd_vs_ttm-1):.0f}% vs TTM (one-off or falling earnings?)")
    if r.eps_vs_norm > 3:
        f.append(f"TTM EPS {r.eps_vs_norm:.1f}x 10y median (peak-cycle or grown base: check)")
    if abs(r.ttm_sec_vs_yahoo - 1) > 0.25:
        f.append(f"SEC vs Yahoo TTM EPS differ {100*(r.ttm_sec_vs_yahoo-1):+.0f}%")
    if r.stale_eps:
        f.append("stale SEC EPS")
    if r.gics_inferred:
        f.append("GICS inferred (NDX-only)")
    if r.eps_source == "derived NI/shares":
        f.append("EPS derived from NI/shares (multi-class or untagged EPS)")
    return f


# ------------------------------------------------------------------ Screen A (P/E)
hdr("SCREEN A — P/E vs own 10y median AND vs peers (excluding self)")
sens = []
for thr in [0.6, 0.7, 0.8]:
    a = u[(u.pe_vs_own <= thr) & (u.pe_vs_peer <= thr)]
    a_ind = a[a.peer_pe_basis == "sub-industry"]
    a5 = u[(u.pe_vs_own5 <= thr) & (u.pe_vs_peer <= thr)]
    af = u[(u.pe_vs_own_filed <= thr) & (u.pe_vs_peer <= thr)]
    unfl = [x for _, x in a.iterrows() if not flags(x, "pe")]
    sens.append({"threshold": thr, "hits_10y": len(a), "hits_industry_qualified": len(a_ind), "hits_5y": len(a5),
                 "hits_filing_date_price": len(af), "unflagged": len(unfl)})
sens = pd.DataFrame(sens)
sens.to_csv(os.path.join(DATA, "screen_A_sensitivity.csv"), index=False)
print(sens.to_string(index=False))
A = u[(u.pe_vs_own <= THR) & (u.pe_vs_peer <= THR)].copy()
A["flag_text"] = A.apply(lambda r: "; ".join(flags(r, "pe")) or "—", axis=1)
A["unflagged"] = A["flag_text"].eq("—")
A["also_5y"] = A.pe_vs_own5 <= THR
A["also_filed"] = A.pe_vs_own_filed <= THR
A["also_0.6"] = (A.pe_vs_own <= 0.6) & (A.pe_vs_peer <= 0.6)
colsA = ["ticker", "name", "sub_industry", "price", "pe_ttm", "pe_yahoo", "own_pe10", "own_pe5", "pe_vs_own", "peer_pe",
         "peer_pe_basis", "peer_pe_n", "pe_vs_peer", "eps_vs_norm", "fwd_vs_ttm", "off_52w_high", "ttm_through",
         "also_5y", "also_filed", "also_0.6", "unflagged", "eps_source", "flag_text"]
A = A.sort_values(["unflagged", "pe_vs_own"], ascending=[False, True])
A[colsA].round(3).to_csv(os.path.join(DATA, "screen_A.csv"), index=False)
pd.set_option("display.width", 300)
pd.set_option("display.max_colwidth", 90)
print(A[colsA].round(2).to_string(index=False))

# ------------------------------------------------------------------ Screen C (P/B) and Lennar-like
hdr("SCREEN C — P/B vs own 10y median AND vs peers (excluding self)")
C = u[(u.pb_vs_own <= THR) & (u.pb_vs_peer <= THR)].copy()
C["flag_text"] = C.apply(lambda r: "; ".join(f for f in flags(r, "pb") if not f.startswith("REIT")) or "—", axis=1)
C["depressed_eps"] = (C.eps_vs_norm > 0) & (C.eps_vs_norm < 0.8)
C["loss_making"] = C.eps_ttm_sec <= 0
C["lennar_like"] = C.depressed_eps & ~C.gics_sector.eq("Real Estate")
colsC = ["ticker", "name", "sub_industry", "price", "pb_now", "own_pb10", "pb_vs_own", "peer_pb", "peer_pb_basis",
         "pb_vs_peer", "pe_ttm", "eps_vs_norm", "shares_basis", "bvps_date", "off_52w_high", "lennar_like", "flag_text"]
C = C.sort_values(["lennar_like", "pb_vs_own"], ascending=[False, True])
C[colsC].round(3).to_csv(os.path.join(DATA, "screen_C.csv"), index=False)
print(C[colsC].round(2).to_string(index=False))
print("\n  Lennar-like (in Screen C AND 0 < TTM EPS < 0.8x 10y median):", ", ".join(C[C.lennar_like].ticker))
print("  Screen C loss-makers (TTM EPS <= 0):", ", ".join(C[C.loss_making].ticker))
print(u[u.ticker.isin(["LEN", "DHI", "PHM", "NVR", "TOL"])][["ticker", "price", "eps_ttm_sec", "trailingEps", "pe_ttm", "own_pe10",
      "pe_vs_own", "own_eps_med10", "eps_vs_norm", "bvps_now", "pb_now", "own_pb10", "pb_vs_own", "peer_pb", "pb_vs_peer",
      "shares_basis", "eps_last_fy_end"]].round(3).to_string(index=False))

# ------------------------------------------------------------------ rates: descriptive only
hdr("RATE-SENSITIVE SHARE (descriptive; NOT a causal test)")


def hyper_p(N, K, n, k):  # P(X <= k)
    return sum(math.comb(K, i) * math.comb(N - K, n - i) for i in range(0, k + 1)) / math.comb(N, n)


base = u[u.pe_vs_own.notna() & u.pe_vs_peer.notna() & ~u.gics_sector.eq("Real Estate")]
a_nr = A[~A.gics_sector.eq("Real Estate")]
baseC = u[u.pb_vs_own.notna() & u.pb_vs_peer.notna() & ~u.gics_sector.eq("Real Estate")]
c_nr = C[~C.gics_sector.eq("Real Estate")]
rs = pd.DataFrame([
    {"set": "P/E-eligible universe ex-RE", "n": len(base), "rate_sens": int(base.rate_sens.sum())},
    {"set": "Screen A ex-RE", "n": len(a_nr), "rate_sens": int(a_nr.rate_sens.sum()),
     "p_le": hyper_p(len(base), int(base.rate_sens.sum()), len(a_nr), int(a_nr.rate_sens.sum()))},
    {"set": "P/B-eligible universe ex-RE", "n": len(baseC), "rate_sens": int(baseC.rate_sens.sum())},
    {"set": "Screen C ex-RE", "n": len(c_nr), "rate_sens": int(c_nr.rate_sens.sum()),
     "p_le": hyper_p(len(baseC), int(baseC.rate_sens.sum()), len(c_nr), int(c_nr.rate_sens.sum()))}])
rs["share"] = (rs.rate_sens / rs.n).round(3)
rs.to_csv(os.path.join(DATA, "rate_sensitive_share.csv"), index=False)
print(rs.round(3).to_string(index=False))
# whole-group test: is the TYPICAL rate-sensitive company below its own history? (no peer condition)
grp = u[~u.gics_sector.eq("Real Estate")].copy()
gt = pd.DataFrame({
    "median_pe_vs_own": grp.groupby("rate_sens").pe_vs_own.median(),
    "share_pe_vs_own_le_0.7": grp.groupby("rate_sens").apply(lambda d: (d.pe_vs_own <= 0.7).sum() / d.pe_vs_own.notna().sum()),
    "median_pb_vs_own": grp.groupby("rate_sens").pb_vs_own.median(),
    "share_pb_vs_own_le_0.7": grp.groupby("rate_sens").apply(lambda d: (d.pb_vs_own <= 0.7).sum() / d.pb_vs_own.notna().sum()),
    "n_pe": grp.groupby("rate_sens").pe_vs_own.count()}).round(3)
gt.to_csv(os.path.join(DATA, "rate_group_test.csv"))
print("\n  Own-history only (no peer condition), ex-Real Estate, by rate_sens:")
print(gt.to_string())
sub = u[u.rate_sens].groupby("sub_industry").agg(n_pe=("pe_vs_own", "count"), med_pe_vs_own=("pe_vs_own", "median"),
                                                  n_pb=("pb_vs_own", "count"), med_pb_vs_own=("pb_vs_own", "median")).round(2)
sub.to_csv(os.path.join(DATA, "rate_subindustry_medians.csv"))
print(sub.sort_values("med_pb_vs_own").to_string())
print("  loss-makers (no P/E) in universe:", int((u.eps_ttm_sec <= 0).sum()), "of which rate-sensitive:",
      int(((u.eps_ttm_sec <= 0) & u.rate_sens).sum()))
u.to_csv(os.path.join(DATA, "universe_metrics.csv"), index=False)
