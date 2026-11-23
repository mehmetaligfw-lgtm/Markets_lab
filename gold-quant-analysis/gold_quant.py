"""
Altın (XAU/USD) 10 yıllık quant analizi
Kullanım:   pip install yfinance pandas numpy matplotlib scipy
            python gold_quant.py            (gerçek veri, yfinance)
            python gold_quant.py --synthetic (internetsiz test)
Çıktı: ./gold_out/ altında PNG grafikler + summary.csv
"""
import sys, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

warnings.filterwarnings("ignore")
OUT = Path("gold_out"); OUT.mkdir(exist_ok=True)
TD = 252
RF = 0.02  # yıllık risksiz oran varsayımı (USD)


# ---------- 1. VERİ ----------
def load(synthetic=False):
    if synthetic:
        rng = np.random.default_rng(42)
        idx = pd.bdate_range(end=pd.Timestamp.today().normalize(), periods=TD * 10)
        r = rng.standard_t(5, len(idx)) * 0.009 + 0.0003
        px = pd.Series(1200 * np.exp(np.cumsum(r)), idx, name="gold")
        fx = pd.Series(3 * np.exp(np.cumsum(rng.normal(0.0004, 0.006, len(idx)))), idx, name="usdtry")
        return px, fx
    import yfinance as yf
    d = yf.download(["GC=F", "TRY=X"], period="10y", auto_adjust=True, progress=False)["Close"]
    d = d.dropna(subset=["GC=F"])
    return d["GC=F"].rename("gold"), d["TRY=X"].ffill().rename("usdtry")


# ---------- 2. METRİKLER ----------
def perf(ret, name):
    ret = ret.dropna()
    ann_r = (1 + ret).prod() ** (TD / len(ret)) - 1
    vol = ret.std() * np.sqrt(TD)
    dn = ret[ret < 0].std() * np.sqrt(TD)
    eq = (1 + ret).cumprod()
    dd = eq / eq.cummax() - 1
    var95 = ret.quantile(0.05)
    return pd.Series({
        "Yıllık getiri": ann_r, "Yıllık vol": vol,
        "Sharpe": (ann_r - RF) / vol, "Sortino": (ann_r - RF) / dn,
        "Max DD": dd.min(), "Calmar": ann_r / abs(dd.min()),
        "VaR95 (günlük)": var95, "CVaR95 (günlük)": ret[ret <= var95].mean(),
        "Skew": stats.skew(ret), "Ex.Kurtosis": stats.kurtosis(ret),
        "Toplam getiri": eq.iloc[-1] - 1,
    }, name=name)


def hurst(x, lags=range(2, 100)):
    x = np.asarray(x)
    tau = [np.std(x[l:] - x[:-l]) for l in lags]
    return np.polyfit(np.log(list(lags)), np.log(tau), 1)[0]


# ---------- 3. STRATEJİLER ----------
def backtest(px, signal, cost_bps=5):
    ret = px.pct_change()
    pos = signal.shift(1).fillna(0)           # look-ahead yok
    turn = pos.diff().abs().fillna(0)
    return pos * ret - turn * cost_bps / 1e4, pos


def main():
    synthetic = "--synthetic" in sys.argv
    px, fx = load(synthetic)
    ret = px.pct_change().dropna()
    lr = np.log(px).diff().dropna()
    print(f"Veri: {px.index[0].date()} → {px.index[-1].date()}  ({len(px)} gün)")

    # --- Temel istatistikler
    res = {"Altın (buy&hold)": perf(ret, "Altın (buy&hold)")}

    # --- Rejim: vol ve trend
    vol20 = lr.rolling(20).std() * np.sqrt(TD)
    ma50, ma200 = px.rolling(50).mean(), px.rolling(200).mean()

    # Strateji 1: 50/200 trend
    s1, p1 = backtest(px, (ma50 > ma200).astype(float))
    # Strateji 2: 12-1 momentum (zaman serisi)
    mom = px.pct_change(252).shift(21)
    s2, p2 = backtest(px, (mom > 0).astype(float))
    # Strateji 3: vol hedefleme (%10)
    lev = (0.10 / vol20.shift(1)).clip(upper=2.0)
    s3 = (lev * ret).dropna() - (lev.diff().abs() * 5e-4).fillna(0)
    # Strateji 4: trend + vol hedefleme
    s4 = (lev * s1).dropna()

    for n, s in [("50/200 MA trend", s1), ("12-1 momentum", s2),
                 ("Vol hedef %10", s3), ("Trend + vol hedef", s4)]:
        res[n] = perf(s, n)
    summ = pd.DataFrame(res).T
    summ.to_csv(OUT / "summary.csv")
    pd.set_option("display.float_format", "{:.3f}".format, "display.width", 200)
    print("\n=== PERFORMANS ===\n", summ)

    # --- Dağılım / otokorelasyon
    jb = stats.jarque_bera(lr)
    print(f"\nJarque-Bera p={jb.pvalue:.2e} (normal değil ise <0.05)")
    print(f"Hurst (fiyat, ~0.5=random walk): {hurst(np.log(px).values):.3f}")
    print(f"Getiri ACF lag1={lr.autocorr(1):.3f}, |getiri| ACF lag1={lr.abs().autocorr(1):.3f} (vol kümelenmesi)")

    # --- Takvim
    yearly = ret.groupby(ret.index.year).apply(lambda x: (1 + x).prod() - 1)
    monthly = ret.groupby(ret.index.month).apply(lambda x: x.mean() * 21)
    print("\nYıllık getiri:\n", yearly.round(3).to_string())
    print("\nAy ortalaması (aylık):\n", monthly.round(4).to_string())

    # --- Gram altın TL (USD/ons → TL/gram)
    gram_try = (px * fx.reindex(px.index).ffill() / 31.1035).dropna()
    print(f"\nGram altın TL: {gram_try.iloc[0]:.0f} → {gram_try.iloc[-1]:.0f}  "
          f"(yıllık {((gram_try.iloc[-1]/gram_try.iloc[0])**(TD/len(gram_try))-1):.1%})")

    # --- Opsiyonel GARCH
    try:
        from arch import arch_model
        g = arch_model(lr * 100, vol="GARCH", p=1, q=1, dist="t").fit(disp="off")
        print("\nGARCH(1,1)-t:\n", g.params.round(4).to_string())
        garch_vol = g.conditional_volatility * np.sqrt(TD) / 100
    except Exception:
        garch_vol = None
        print("\n(arch kurulu değil: pip install arch → GARCH eklenir)")

    # ---------- GRAFİKLER ----------
    plt.style.use("dark_background")
    fig, ax = plt.subplots(4, 2, figsize=(16, 18))
    ax = ax.ravel()

    ax[0].plot(px, lw=1); ax[0].plot(ma50, lw=.8); ax[0].plot(ma200, lw=.8)
    ax[0].set_title("Altın + MA50/MA200"); ax[0].set_yscale("log")

    eqs = pd.DataFrame({"B&H": (1 + ret).cumprod(), "Trend": (1 + s1.dropna()).cumprod(),
                        "Mom": (1 + s2.dropna()).cumprod(), "VolTgt": (1 + s3).cumprod(),
                        "Trend+Vol": (1 + s4).cumprod()}).dropna()
    eqs.plot(ax=ax[1], lw=1); ax[1].set_title("Equity curve (log)"); ax[1].set_yscale("log")

    dd = eqs / eqs.cummax() - 1
    dd.plot(ax=ax[2], lw=.8); ax[2].set_title("Drawdown")

    vol20.plot(ax=ax[3], lw=.8, label="20g realized")
    if garch_vol is not None: garch_vol.plot(ax=ax[3], lw=.8, label="GARCH")
    ax[3].legend(); ax[3].set_title("Volatilite (yıllık)")

    ax[4].hist(lr, bins=100, density=True, alpha=.7)
    xs = np.linspace(lr.min(), lr.max(), 300)
    ax[4].plot(xs, stats.norm.pdf(xs, lr.mean(), lr.std()), "r")
    ax[4].set_title("Getiri dağılımı vs normal (fat tail)")

    stats.probplot(lr, dist="norm", plot=ax[5]); ax[5].set_title("QQ-plot")

    rv = ret.rolling(252).apply(lambda x: (1 + x).prod() - 1)
    rv.plot(ax=ax[6], lw=.8); ax[6].axhline(0, color="w", lw=.5); ax[6].set_title("Rolling 1Y getiri")

    yearly.plot.bar(ax=ax[7], color=np.where(yearly > 0, "g", "r")); ax[7].set_title("Yıllık getiri")

    plt.tight_layout(); plt.savefig(OUT / "gold_quant.png", dpi=110)
    print(f"\nGrafik: {OUT/'gold_quant.png'}  |  Tablo: {OUT/'summary.csv'}")


if __name__ == "__main__":
    main()
