# s9432 - S9432-STHA-USTEC-Evening: MEDIUM script (daily batch 28 Dec 2026; idea from the 25 Dec weekly factory S9701, on 1-hour candles).
# Supertrend(14,3) flip + Heikin-Ashi colour agrees + EMA100 side, on 1-hour USTEC candles, evening hours only. Stop = half of the factory stop (0.5x).
# Only trades that start 16:00-24:00 Cairo (UTC+2). Target 3.0R, closed after 240 min at the latest.
# 2-year test (USTEC 1h, Exness data, costs in): year 1 +16.8R, year 2 +7.1R, all 4 quarters +, ~1.3 trades/week, avg +0.28R, luck checks passed (neighbours stop 0.4/0.6/0.75, target 2.0, hours 14-24 all +, without top 5 +, +0.05R cost +, no repaint).
# 5 years (2021-2026): +47R, 6 of 6 years positive (stop 0.6: +54R). Typical trade ~3-4 h (often the 240 min time exit).
# Listed for USTECm (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9432-STHA-USTEC-Evening"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 240
H0, H1 = 16, 24
K = 0.5


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(X.st_flip(d, 3.0, True, 100, 2.0, 2)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(X.st_flip(d, 3.0, True, 100, 2.0, 2)[1], float)
