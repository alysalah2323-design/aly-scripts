# s9451 - S9451-OBVVP-DE30-Morning: SLOW script (daily batch 31 Dec 2026, evening run - non-gold, 2+ trades/week rule).
# Idea = two factory signals in ONE script (either one fires): OBV leads price (factory S9714) OR volume-profile breakout with volume
# (factory S9738), on 15-minute candles. Only trades that start 10:00-12:00 Cairo (UTC+2, Frankfurt morning, inside SMALL open hours).
# Factory stop (x1.0). Target 3.0R, closed after 480 min at the latest.
# 2y n170 (2.7/wk) avg +0.152R +25.8R, median trade ~2h40; Exness 6y n828 +80.3R avg +0.097R (21:+23 22:+11 23:-19 24:+5 25:+41 26:+19);
# neighbours 88% +. Luck checks: both halves +, + without the best 5, + with +0.05R extra cost (2y and 6y).
# Overlap: 29% of trades also taken by S9424 (DE30 slow), below 30%. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9451-OBVVP-DE30-Morning"
TF_MIN = 15
TP_R = 3.0
SL_ATR = 1.0   # the bots' adapter reads SL_ATR before sl_series; the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 10, 12
K = 1.0


def _raw(d):
    s1, sl1 = X.obv_lead(d, 50, 0.5, 1.5)
    s2, sl2 = X.vp_break_vol(d, 72, 1.3, 1.5)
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
    if sym and not sym.startswith("DE30"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * _raw(d)[1]
