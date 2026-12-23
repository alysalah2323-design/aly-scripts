# s9418 - S9418-InsideBar-JP225-H1: S19-InsideBar FIXED (Aly 23 Dec: fix the losing scripts from the "Loss reasons" sheet and let BIG try them).
# S19's idea unchanged: candle 2 sits inside candle 1 (the mother, >= 0.5 ATR tall), candle 3 closes beyond the mother -> trade that way.
# What was wrong (2-year test, JP225): on 5-min candles at 18:00-02:00 Cairo with target 1R it lost -0.19R a trade (-90R / -75R).
# The sheet's reason (atr_pct > 0.2) did NOT fix it on 2 years. What fixed it: 1-HOUR candles, trades starting 02:00-08:00 Cairo
# (Tokyo session), target 2R. 2-year (Exness): +9.4R / +6.8R, avg +0.23R, ~1 trade a week, positive without its 5 best trades,
# + with +0.05R cost; neighbours (02-09, 03-08, target 1.5R / 2.5R) all positive. 5 years (2021-2026): +39R, 4 of 6 years positive.
# Typical trade ~4 h. Listed for JP225m (BIG bot first; SMALL only after BIG proves it).
import numpy as np

NAME = "S9418-InsideBar-JP225-H1"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 2.0
MAX_HOLD_MIN = 480
MIN_MOTHER_ATR = 0.5
H0, H1 = 2, 8            # Cairo hours (fixed UTC+2, same as the test): the 3rd candle's OPEN hour


def _atr(h, l, c, n=14):
    tr = np.empty(len(c)); tr[0] = h[0] - l[0]
    tr[1:] = np.maximum(h[1:] - l[1:], np.maximum(np.abs(h[1:] - c[:-1]), np.abs(l[1:] - c[:-1])))
    out = np.full(len(c), np.nan)
    if len(c) < n:
        return out
    out[n - 1] = tr[:n].mean()
    for i in range(n, len(c)):
        out[i] = (out[i - 1] * (n - 1) + tr[i]) / n
    return out


def _calc(d):
    o = np.asarray(d["open"], float); h = np.asarray(d["high"], float)
    l = np.asarray(d["low"], float); c = np.asarray(d["close"], float)
    n = len(c); s = np.zeros(n, np.int8)
    sym = str(d.get("symbol", "") or "").upper()
    if n < 20 or (sym and not sym.startswith("JP225")):
        return s, np.full(n, np.nan)
    a = _atr(h, l, c, 14)
    hm, lm = h[:-2], l[:-2]                 # mother = i-2
    hi, li = h[1:-1], l[1:-1]               # inside = i-1
    hb, lb, cb, ob = h[2:], l[2:], c[2:], o[2:]
    ok = (hi <= hm) & (li >= lm) & ((hm - lm) >= MIN_MOTHER_ATR * a[2:]) & np.isfinite(a[2:])
    buy = ok & (cb > hm) & (cb > ob)
    sell = ok & (cb < lm) & (cb < ob) & ~buy
    s[2:][buy] = 1; s[2:][sell] = -1
    t = d.get("time")
    if t is not None:
        hr = ((np.asarray(t, dtype="int64") + 7200) // 3600) % 24
        s[(hr < H0) | (hr >= H1)] = 0
    return s, a * SL_ATR


def signals_series(d):
    return _calc(d)[0]


def sl_series(d):
    return _calc(d)[1]
