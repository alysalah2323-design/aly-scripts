# s9439 - S9439-InsideDay-Gold-2h: SLOW script (daily batch for 30 Dec 2026, built 29 Dec evening). Idea = inside-day breakout (factory S9728), on 2-hour candles.
# Only trades that start 02:00-12:00 Cairo (UTC+2, inside SMALL open hours). Stop = 0.75x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2y n82 (0.8/wk) avg +0.42R +34R; Exness 6y +27R avg +0.13R (21:+6 22:+3 23:-11 24:-3 25:+23 26:+9); all 2y neighbours +.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Typical trade ~6-8 h. Listed for XAUUSDm. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9439-InsideDay-Gold-2h"
TF_MIN = 120
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 2, 12
K = 0.75


def _raw(d):
    return X.inside_day_break(d, 1.5)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("XAU"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(_raw(d)[1], float)
