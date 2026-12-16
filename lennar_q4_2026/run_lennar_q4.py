"""Session 93. Offline by default. --refresh replaces the monthly data vintage.
USD millions, shares in millions. Source keys and conventions in report_en.md.
"""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
A, B = 207.876222, 30.024017  # Aug 10-Q cover, not weighted EPS shares
SHARES = A + B
BOOK = 21437.733 / SHARES
CLOSE, POST = 69.93, 63.72


def refresh():
    import yfinance as yf

    prices = yf.Ticker("LEN").history(start="2017-12-01", end="2026-12-17", auto_adjust=False)
    close = prices.Close.copy()
    close.index = close.index.tz_localize(None)
    assert round(close.loc["2026-12-16"], 2) == CLOSE
    assert prices["Stock Splits"].loc["2025-01-21"] == 1.033
    close.loc[:"2025-01-20"] *= 1.033  # same Millrose convention as #55
    panel = close.groupby(close.index.to_period("M")).last().rename("LEN").to_frame()
    for code in ["HOUST1F", "CPIAUCNS"]:
        series = pd.read_csv(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={code}",
                             index_col=0, parse_dates=True)[code]
        series.index = series.index.to_period("M")
        panel[code] = series
    panel.loc["2026-11":, "HOUST1F"] = np.nan
    panel.loc["2026-12", "CPIAUCNS"] = np.nan
    panel.to_csv(DATA / "monthly.csv", index_label="month", float_format="%.5f")


def cycles():
    df = pd.read_csv(DATA / "monthly.csv", index_col="month")
    assert df.index.tolist() == list(pd.period_range("2017-12", "2026-12", freq="M").astype(str))
    assert df.loc[:"2026-10", ["LEN", "HOUST1F"]].notna().all().all()
    # October 2025 CPI was not published. Keep the month for the 12-month changes.
    assert df.index[df.CPIAUCNS.isna()].tolist() == ["2025-10", "2026-12"]
    df["real"] = df.LEN * df.at["2026-11", "CPIAUCNS"] / df.CPIAUCNS
    growth = np.log(df[["LEN", "HOUST1F"]]).diff(12)
    for start, end in [("2018-12", "2020-04"), ("2020-04", "2022-11"), ("2022-11", "2026-10")]:
        w = df.loc[start:end]
        print(w.loc[[start, w.HOUST1F.idxmax(), w.LEN.idxmax(), end]].round(2))
        print("Max monthly drawdown", round((w.LEN / w.LEN.cummax() - 1).min(), 4))
        g = growth.loc[start:end]
        for lead in [-3, 0, 3, 6]:
            r = g.LEN.corr(g.HOUST1F.shift(-lead))
            print(lead, "months, r, R2", round(r, 3), round(r*r, 3))
    print(df.loc[["2018-12", "2019-11", "2020-04", "2020-11", "2021-11", "2022-11", "2024-09", "2026-11"]])
    fig, axes = plt.subplots(2, 1, figsize=(9, 5), sharex=True, layout="constrained")
    for ax, key, label in zip(axes, ["LEN", "HOUST1F"], ["LEN (USD, price only)", "US single-family starts (000s SAAR)"]):
        ax.plot(pd.to_datetime(df.index), df[key], color="#125676", lw=2)
        for month in ["2018-12", "2020-04", "2022-11"]:
            ax.axvline(pd.Timestamp(month), ls=":", color="#ae5622")
        ax.set_title(label, loc="left")
        ax.grid(axis="y", alpha=0.25)
    fig.suptitle("Selected starts troughs | LEN through 16 Dec 2026, starts through Oct")
    fig.savefig(ROOT / "cycles.png", dpi=150)
    plt.close(fig)


def quarter():
    # Q4 release: 2025, 2026. Operating profit includes the land/JV residual.
    pretax = np.array([[717.960, 133.831, -44.207, 60.581, -162.090, -23.034],
                       [177.407, 65.973, -5.850, -85.249, -120.083, -19.448]])
    np.testing.assert_allclose(pretax.sum(axis=1), [683.041, 12.750])
    sales = np.array([8854.844, 7339.545])
    gp = sales - [7353.366, 6447.308]
    spread = gp - [697.260, 742.835]
    print("Gross profit, after SG&A, HB residual", gp, spread, pretax[:, 0] - spread)
    guide_sales = 22.5 * 375
    bridge = [guide_sales * .069, (sales[1] - guide_sales) * .069,
              gp[1] + 163 - sales[1] * .1575, sales[1] * .0885 - 742.835, -163]
    np.testing.assert_allclose(sum(bridge), spread[1])
    print("Guide, sales, underlying GM, SG&A, impairment", np.round(bridge, 2))
    regions = pd.DataFrame([[5353, 3615, 391, 339], [4930, 4340, 458, 519],
                            [5073, 4470, 417, 485], [4660, 3528, 441, 434], [2, 1, 1, 1]],
                           index=["East", "Central", "South Central", "West", "Other"],
                           columns=["orders25", "orders26", "sites25", "sites26"])
    regions.loc["Total"] = regions.sum()
    assert regions.loc["Total"].tolist() == [20018, 15954, 1708, 1778]
    assert 16857 + 15954 - 19448 == 13363
    regions["change"] = regions.orders26 - regions.orders25
    regions["pace_yoy"] = (regions.orders26 / regions.sites26) / (regions.orders25 / regions.sites25) - 1
    print(regions.round(4))
    cap = A*CLOSE + B*66.76
    print("Market cap, 9m FCF/cap, Aug book, Nov book, ex-HB goodwill", cap, (-822.184-40.829)/cap,
          21558.959/SHARES, BOOK, BOOK - 3442.359/SHARES)
    for px in [CLOSE, POST]:
        print("Price, P/B, ex-goodwill, P/E, adj P/E", px, px/BOOK, px/(BOOK-3442.359/SHARES), px/3.44, px/4.53)


def model():
    cases = pd.read_csv(DATA / "scenarios.csv")
    assert cases.groupby("case").fy.apply(list).tolist() == [[2027, 2028]] * 3
    sweep = pd.concat([cases.query("case == 'Base' and fy == 2027")] * 6, ignore_index=True)
    sweep["gm_pct"] = [10, 11, 12.2, 13, 14.4, 16]
    for frame in [cases, sweep]:
        frame["sales"] = frame.homes * frame.asp_k / 1000
        frame["hb"] = frame.sales * (frame.gm_pct - frame.sga_pct) / 100 + frame.hb_other
        frame["ebt"] = (frame.hb + frame.finance + frame.multifamily + frame.other
                        - frame.corporate - frame.homes / 1000)
        frame["net"] = frame.ebt - 0.25 * frame.ebt.clip(lower=0)
        frame["eps"] = frame.net / SHARES
        frame["pe"] = CLOSE / frame.eps.where(frame.eps > 0)
        frame["retained"] = frame.eps - frame.dividend
        change = frame.groupby("case").retained.cumsum() if frame is cases else frame.retained
        frame["bps"] = BOOK + change
        frame["target"] = frame.bps * frame.pb
        frame["vs_close"] = frame.target / CLOSE - 1
        frame["vs_post"] = frame.target / POST - 1
        print(frame[["case", "fy", "gm_pct", "hb", "ebt", "net", "eps", "pe", "bps",
                     "target", "vs_close", "vs_post"]].round(4).to_string(index=False))
    base, recovery = cases.loc[cases.case == "Base"].itertuples(index=False)
    drag = base.hb - base.hb_other - base.ebt
    spread = 100 * (drag + np.array([0, 2, 4, 5.5, 7.5]) * SHARES / .75) / base.sales
    print("Base GM needed for EPS of 0, 2, 4, 5.5, 7.5:", base.sga_pct + spread)
    print("Re-rating share of base appreciation:",
          recovery.bps * (recovery.pb - base.pb) / (recovery.target - base.target))
    print("Implied Q2-Q4 margins", ((cases.iloc[::2].sales * cases.iloc[::2].gm_pct - 5425*11)
                                      / (cases.iloc[::2].sales - 5425)).round(2).tolist())
    incremental = base.asp_k * (base.gm_pct - base.sga_pct) / 100 - 1
    print("Base EPS at +/- 1,000 deliveries (unchanged cost ratios):",
          (base.ebt + np.array([-1, 1]) * incremental) * .75 / SHARES)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true")
    if parser.parse_args().refresh:
        refresh()
    quarter()
    model()
    cycles()
