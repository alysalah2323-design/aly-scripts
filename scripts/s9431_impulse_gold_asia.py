# s9431 - S9431-Impulse-Gold-Asia: SLOW script (daily batch 28 Dec 2026, started 26 Dec evening; idea from the 25 Dec weekly factory S9722, on 30-minute candles).
# Impulse then pullback entry on 30-minute gold candles, Asian hours only. Stop = the factory script's own stop.
# Only trades that start 00:00-08:00 Cairo (UTC+2). Target 3.0R, closed after 480 min at the latest.
# 2-year test (gold 30m, Exness data, costs in): year 1 +4.5R, year 2 +20.0R, 3 of 4 quarters +, ~1 trade/week, avg +0.22R, luck checks passed (neighbours stop 0.75/1.25, target 2.5, hours 1-9/0-7 all +, without top 5 +, +0.05R cost +, no repaint).
# 5 years (2021-2026): +25R, 4 of 6 years positive. Typical trade ~3-4 h.
# Listed for XAUUSDm (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9431-Impulse-Gold-Asia"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 0, 8


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(X.impulse_pull(d, 1.7, 0.5, 6, 1.5)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("XAUUSD"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return X.impulse_pull(d, 1.7, 0.5, 6, 1.5)[1]
