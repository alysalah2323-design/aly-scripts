# s9433 - S9433-Ribbon-JP225-Asia: MEDIUM script (daily batch 28 Dec 2026; idea from the 25 Dec weekly factory S9709, on 1-hour candles).
# EMA 8/21/55 stacked, dip to EMA21, close back over EMA8, on 1-hour JP225 candles, Asian hours only. Stop = half of the factory stop (0.5x).
# Only trades that start 00:00-08:00 Cairo (UTC+2). Target 3.0R, closed after 240 min at the latest.
# 2-year test (JP225 1h, Exness data, costs in): year 1 +7.7R, year 2 +16.8R, 3 of 4 quarters +, ~1.6 trades/week, avg +0.25R, luck checks passed (neighbours stop 0.4/0.6, target 2.0, hours 2-14 all +, without top 5 +, +0.05R cost +, no repaint).
# 5 years (2021-2026): +45R, 5 of 6 years positive. Typical trade ~3 h.
# Listed for JP225m (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9433-Ribbon-JP225-Asia"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 240
H0, H1 = 0, 8
K = 0.5


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(X.ribbon_pull(d, 8, 21, 55, 2.0, 2)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("JP225"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(X.ribbon_pull(d, 8, 21, 55, 2.0, 2)[1], float)
