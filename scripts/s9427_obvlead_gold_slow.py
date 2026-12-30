# s9427 - S9427-OBVLead-Gold-Slow: SLOW script (daily batch 26 Dec 2026, gold focus day 3; idea from the 25 Dec weekly factory, S97xx).
# 1-hour OBV leads price to a new extreme (S9714 idea). Stop 1.25 x ATR (or the structure stop).
# Only trades that start 00:00-24:00 Cairo (UTC+2). Target 2.0R, closed after 480 min at the latest.
# 2-year test (gold 1h, Exness data, costs in, entry next candle): year 1 +9.5R, year 2 +32.6R, all 4 quarters +, ~2 trades/week, avg +0.19R, all luck checks passed (neighbours, without top 5, +0.05R cost, no repaint).
# 5 years (2021-2026): +19R (2022 weak, 2025-26 strong). Typical trade ~5.5 h.
# Listed for XAUUSDm (BIG bot first; SMALL only after BIG proves it). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9427-OBVLead-Gold-Slow"
TF_MIN = 60
TP_R = 2.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
ARGS = (50, 0.5, 1.25)
H0, H1 = 0, 24


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(X.obv_lead(d, *ARGS)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("XAUUSD"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None and (H0, H1) != (0, 24):
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return X.obv_lead(d, *ARGS)[1]
