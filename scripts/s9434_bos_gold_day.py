# s9434 - S9434-BOS-Gold-Day: SLOW script (daily batch 29 Dec 2026; idea from the 25 Dec weekly factory S9726, on 1-hour candles).
# Break of structure after a higher low / lower high (1h gold), day hours.
# Only trades that start 08:00-20:00 Cairo (UTC+2). Stop = 0.4x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2-year test (gold 1h, Exness data, costs in): n 315 (~2.9/week), avg +0.13R, year 1 +30.9R, year 2 +9.5R, 4 of 4 quarters +, without top 5 +25.6R, +0.05R cost +24.6R, no repaint; neighbours: hours 8-16/14-24/16-24 +, stop 0.5/0.6 +, target 2.0 +.
# 5 years (2021-2026): +85R, 5 of 6 years positive (2022 -0.6R). Typical trade ~4 h (median 227 min).
# Listed for XAUUSDm (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9434-BOS-Gold-Day"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 8, 20
K = 0.4


def _raw(d):
    return X.bos(d, 3, 1.5)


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
