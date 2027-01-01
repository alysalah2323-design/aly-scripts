# s9452 - S9452-MomClose-BTC-Morning: SLOW script (1 Jan 2027, replacement round after the Exness 6-year audit).
# Idea: the 1h candle CLOSES at a new 15-candle closing high while the EMA50 is rising (sell: new 15-candle closing low while the
# EMA50 is falling) - momentum continuation. One signal per setup, 10-candle cooldown. Only trades that start 08:00-12:00 Cairo
# (UTC+2, inside SMALL open hours). Stop = 0.75 x the 1.5 ATR stop. Target 3.0R, closed after 480 min at the latest.
# 2y (cache_live) n176 (2.7/wk) +30.9R (+22.1R after +0.05R cost), avg trade ~4.7h; Exness 6y n444 +62.2R (+40.0R after cost).
# Luck checks: both halves + (2y +14.0/+17.0, 6y +26.0/+36.2), + without the best 5 (2y +16.2, 6y +47.4); neighbour LOOK 20 also passes
# (2y +25.6R, 6y +36.0R). Overlap ~13% with S9442 (BTC morning).
import numpy as np
import s9700_slowlib as X
import s8801_weeklib as W

NAME = "S9452-MomClose-BTC-Morning"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 1.125   # the bots' adapter reads SL_ATR before sl_series; the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 8, 12
K = 0.75
LOOK, TREND = 15, 50


def _raw(d):
    o, h, l, c, t, v, a = W.base(d)
    e = W.ema(c, TREND)
    n = len(c)
    ch = np.full(n, np.inf)
    cl = np.full(n, -np.inf)
    for i in range(1, n):
        lo = max(0, i - LOOK)
        ch[i] = c[lo:i].max()
        cl[i] = c[lo:i].min()
    e5 = np.r_[np.full(5, np.nan), e[:-5]] if n > 5 else np.full(n, np.nan)
    with np.errstate(invalid="ignore"):
        buy = (c > ch) & (e > e5)
        sell = (c < cl) & (e < e5)
    buy[:LOOK + 5] = False
    sell[:LOOK + 5] = False
    return X.out(buy, sell, d, slm=1.5, cool=10)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("BTC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        hr = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(hr < H0) | (hr >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(_raw(d)[1], float)
