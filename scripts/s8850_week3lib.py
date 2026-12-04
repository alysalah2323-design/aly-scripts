# s8850_week3lib.py - helpers for the 4 Dec 2026 weekly batch: "children" of the scripts that win for real in the bots
# (S51 Keltner, S136 KST, S310 IBS, S152 RVI, S97 MavilimW), rebuilt in plain numpy so BOT_PAPER can run them,
# with slower versions (periods x m on 15-minute candles = the same idea on 30m / 1h / 2h) and an optional
# "with today's move" filter. Only numpy + salylib + s8801_weeklib. Every helper uses ONLY past/current candles.
import numpy as np
import salylib as L
import s8801_weeklib as W


def sma(x, n):
    x = np.asarray(x, float); out = np.full(len(x), np.nan)
    if n < 1 or len(x) < n:
        return out
    ok = np.isfinite(x); xz = np.where(ok, x, 0.0)
    cs = np.r_[0.0, np.cumsum(xz)]; cn = np.r_[0, np.cumsum(ok)]
    s = cs[n:] - cs[:-n]; k = cn[n:] - cn[:-n]
    with np.errstate(invalid="ignore", divide="ignore"):
        out[n - 1:] = np.where(k == n, s / n, np.nan)
    return out


def wma(x, n):
    x = np.asarray(x, float); out = np.full(len(x), np.nan)
    if len(x) < n:
        return out
    w = np.arange(1, n + 1, dtype=float); w /= w.sum()
    v = np.convolve(np.where(np.isfinite(x), x, np.nan), w[::-1], "valid")
    out[n - 1:] = v
    return out


def stdev(x, n):
    m = sma(x, n); m2 = sma(np.asarray(x, float) ** 2, n)
    with np.errstate(invalid="ignore"):
        return np.sqrt(np.maximum(m2 - m * m, 0.0))


def prev(x, k=1):
    x = np.asarray(x, float)
    return np.r_[np.full(k, np.nan), x[:-k]] if k > 0 else x


def day_move(d):
    """+1 when price is above today's UTC-day open by more than 1/10 of a normal day (8 x ATR15), -1 below, else 0."""
    o, h, l, c, t, v, a = W.base(d)
    day = np.asarray(t, "int64") // 86400
    first = np.r_[True, day[1:] != day[:-1]]
    dop = o[np.maximum.accumulate(np.where(first, np.arange(len(o)), 0))]
    with np.errstate(invalid="ignore"):
        x = (c - dop) / (8 * a)
    return np.where(x > 0.1, 1, np.where(x < -0.1, -1, 0))


def _out(buy, sell, d, slm, dayf, m):
    o, h, l, c, t, v, a = W.base(d)
    with np.errstate(invalid="ignore"):
        sig = np.where(buy, 1, np.where(sell, -1, 0)).astype(np.int8)
    if dayf:
        dm = day_move(d)
        sig = np.where(sig == dm, sig, 0).astype(np.int8)
    sig = W.one_per_setup(sig)
    am = sma(L._true_range(h, l, c), 14 * m) if m > 1 else a
    sig[~np.isfinite(am)] = 0
    return sig, slm * am


def keltner_break(d, mult=1.5, m=1, slm=1.5, dayf=0):
    """S51 idea: close breaks out of EMA(20m) +- mult x ATR(14m) (the candle before was inside)."""
    o, h, l, c, t, v, a = W.base(d)
    e = W.ema(c, 20 * m); am = sma(L._true_range(h, l, c), 14 * m)
    up = e + mult * am; dn = e - mult * am
    with np.errstate(invalid="ignore"):
        buy = (c > up) & (prev(c) <= prev(up)); sell = (c < dn) & (prev(c) >= prev(dn))
    return _out(buy, sell, d, slm, dayf, m)


def kst_cross(d, m=1, slm=1.5, dayf=0):
    """S136 idea: Know Sure Thing crosses its signal line."""
    o, h, l, c, t, v, a = W.base(d)
    with np.errstate(invalid="ignore", divide="ignore"):
        roc = lambda n: 100 * (c - prev(c, n * m)) / prev(c, n * m)
        k = sma(roc(10), 10 * m) + 2 * sma(roc(15), 10 * m) + 3 * sma(roc(20), 10 * m) + 4 * sma(roc(30), 15 * m)
        s = sma(k, 9 * m)
        buy = (k > s) & (prev(k) <= prev(s)); sell = (k < s) & (prev(k) >= prev(s))
    return _out(buy, sell, d, slm, dayf, m)


def ibs_rev(d, lo=0.15, m=1, slm=1.5, dayf=0):
    """S310 idea: internal bar strength of the last m candles very low above EMA(200m) -> buy (high below -> sell)."""
    o, h, l, c, t, v, a = W.base(d)
    if m > 1:
        sw = np.lib.stride_tricks.sliding_window_view
        hh = np.r_[np.full(m - 1, np.nan), sw(h, m).max(axis=1)] if len(h) >= m else np.full(len(h), np.nan)
        ll = np.r_[np.full(m - 1, np.nan), sw(l, m).min(axis=1)] if len(l) >= m else np.full(len(l), np.nan)
    else:
        hh, ll = h, l
    with np.errstate(invalid="ignore", divide="ignore"):
        rng = np.where(hh - ll > 0, hh - ll, np.nan); ibs = (c - ll) / rng
        e = W.ema(c, 200 * m)
        buy = (ibs < lo) & (c > e); sell = (ibs > 1 - lo) & (c < e)
    return _out(buy, sell, d, slm, dayf, m)


def rvi_break(d, m=1, slm=1.5, dayf=0, ob=60, os_=40):
    """S152 idea: Relative Volatility Index breaks above 60 (buy) / below 40 (sell)."""
    o, h, l, c, t, v, a = W.base(d)
    sd = stdev(c, 10 * m)

    def rvi(x):
        upm = np.r_[False, np.diff(x) >= 0]
        us = W.ema(np.where(upm, sd, 0.0), 14 * m); ds = W.ema(np.where(upm, 0.0, sd), 14 * m)
        with np.errstate(divide="ignore", invalid="ignore"):
            return 100 * us / (us + ds)
    r = (rvi(h) + rvi(l)) / 2
    with np.errstate(invalid="ignore"):
        buy = (r > ob) & (prev(r) <= ob); sell = (r < os_) & (prev(r) >= os_)
    return _out(buy, sell, d, slm, dayf, m)


def mavw_turn(d, m=1, slm=1.5, dayf=0):
    """S97 idea: MavilimW (chained WMAs 3-5-8-13-21-34, x m) turns up (buy) / down (sell)."""
    o, h, l, c, t, v, a = W.base(d)
    x = c
    for n in (3, 5, 8, 13, 21, 34):
        x = wma(x, n * m)
    with np.errstate(invalid="ignore"):
        buy = (x > prev(x)) & (prev(x) <= prev(x, 2)); sell = (x < prev(x)) & (prev(x) >= prev(x, 2))
    return _out(buy, sell, d, slm, dayf, m)
