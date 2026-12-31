# s9450 - S9450-DIPOC-USTEC-Evening: SLOW script (daily batch 31 Dec 2026, evening run - non-gold, 2+ trades/week rule).
# Idea = two factory signals in ONE script (either one fires): +DI/-DI cross with ADX >= 20 (factory S9712) OR trend pullback to the
# rolling 96-candle volume POC (factory S9735), both on 30-minute candles. Only trades that start 16:00-20:00 Cairo (UTC+2, inside SMALL
# open hours). Stop = 0.75x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2y n161 (2.6/wk) avg +0.179R +28.8R, median trade ~5h; Exness 6y n854 +91.1R avg +0.107R, EVERY year positive (21:+17 22:+5 23:+13
# 24:+21 25:+11 26:+23); neighbours 100% +. Luck checks: both halves +, + without the best 5, + with +0.05R extra cost (2y and 6y).
# Overlap: 23% of trades also taken by S9432 (USTEC evening), below 30%. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9450-DIPOC-USTEC-Evening"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.0   # the bots' adapter reads SL_ATR before sl_series; the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 16, 20
K = 0.75


def _raw(d):
    s1, sl1 = X.di_cross(d, 20, 2.0)
    s2, sl2r = X.vp_trend_pull(d, 96, 50, 2.0, 2)
    sl2 = X.widen(d, sl2r, 2.5)
    s1 = np.asarray(s1).astype(np.int8)
    s2 = np.asarray(s2).astype(np.int8)
    s = s1.copy()
    sl = np.asarray(sl1, float).copy()
    m = (s == 0) & (s2 != 0)
    s[m] = s2[m]
    sl[m] = np.asarray(sl2, float)[m]
    return s, sl


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = _raw(d)[0].copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * _raw(d)[1]
