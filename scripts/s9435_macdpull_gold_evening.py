# s9435 - S9435-MACDPull-Gold-Evening: MEDIUM script (daily batch 29 Dec 2026; idea from the 25 Dec weekly factory S9707, on 1-hour candles).
# MACD above/below zero and the histogram turns back with the trend (pullback over), 1h gold, evening hours.
# Only trades that start 16:00-24:00 Cairo (UTC+2). Stop = 0.6x the factory stop. Target 2.0R, closed after 240 min at the latest.
# 2-year test (gold 1h, Exness data, costs in): n 121 (~1.1/week), avg +0.17R, year 1 +10.2R, year 2 +9.8R, 4 of 4 quarters +, without top 5 +10.3R, +0.05R cost +14.0R, no repaint; neighbours: hours 14-24 +, stop 0.4/0.5 +, target 1.5/3.0 +.
# 5 years (2021-2026): +26R, 5 of 6 years positive (2021 -5.8R). Typical trade ~4 h (often the 240 min time exit).
# Listed for XAUUSDm (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9435-MACDPull-Gold-Evening"
TF_MIN = 60
TP_R = 2.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 240
H0, H1 = 16, 24
K = 0.6


def _raw(d):
    return X.macd_zero_pull(d, 12, 26, 9, 2.0, 2)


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
