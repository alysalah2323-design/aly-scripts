# s9438 - S9438-DevPOC-Gold-2h: SLOW script (daily batch for 30 Dec 2026, built 29 Dec evening). Idea = developing value-area POC shift (factory S9734), on 2-hour candles.
# Only trades that start 02:00-12:00 Cairo (UTC+2, inside SMALL open hours). Stop = 0.75x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2y n139 (1.3/wk) avg +0.22R +30R; Exness 6y +46R avg +0.12R (21:+19 22:+3 23:-4 24:-9 25:+20 26:+16); all 2y neighbours +.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Typical trade ~6-8 h. Listed for XAUUSDm. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9438-DevPOC-Gold-2h"
TF_MIN = 120
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 2, 12
K = 0.75


def _raw(d):
    return X.dev_poc_shift(d, 4, 1.5)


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
