# s9436 - S9436-Donch-JP225-Day: MEDIUM script (daily batch 29 Dec 2026; idea from the 25 Dec weekly factory S9706, on 1-hour candles).
# Donchian 20 breakout in the direction of the 100 trend (1h JP225), day hours.
# Only trades that start 08:00-20:00 Cairo (UTC+2). Stop = 0.4x the factory stop. Target 1.5R, closed after 480 min at the latest.
# 2-year test (JP225 1h, Exness data, costs in): n 164 (~2.6/week), avg +0.11R, year 1 +0.3R, year 2 +18.0R, 3 of 4 quarters +, without top 5 +11.0R, +0.05R cost +10.0R, no repaint; neighbours: hours 8-16/14-24/16-24 +, target 2.0 +, stop 0.6 ~0 (weakest of the batch).
# 5 years (2021-2026): +41R, 5 of 6 years positive (2022 -10.7R). Typical trade ~2 h (median 123 min).
# Listed for JP225m (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9436-Donch-JP225-Day"
TF_MIN = 60
TP_R = 1.5
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 8, 20
K = 0.4


def _raw(d):
    return X.donchian_trend(d, 20, 100, 2.0, 8)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("JP225"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(_raw(d)[1], float)
