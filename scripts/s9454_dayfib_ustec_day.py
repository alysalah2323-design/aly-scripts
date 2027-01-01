# s9454 - S9454-DayFib-USTEC-Day: SLOW script (1 Jan 2027, replacement round after the Exness 6-year audit).
# Idea = factory S9758: a trend day pulls back into the 38-62% zone of the day's range, then turns (once a day), here on 1-hour
# candles. Only trades that start 00:00-12:00 Cairo (UTC+2, inside SMALL open hours). Stop = the factory stop. Target 3.0R,
# closed after 480 min at the latest.
# 2y (cache_live) n135 (2.1/wk) +16.6R (+9.9R after +0.05R cost); Exness 6y n489 +54.9R (+30.4R after cost)
# (21:+12 22:-4 23:+12 24:+1 25:+17 26:+17). Luck checks: both halves + (2y +3.6/+13.0, 6y +22.7/+32.2), + without the best 5.
# Overlap 16% with S9428, 6% with S9453.
import numpy as np
import s9741_swinglib as X

NAME = "S9454-DayFib-USTEC-Day"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 2.0   # the bots' adapter reads SL_ATR before sl_series; the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 0, 12
K = 1.0


def _raw(d):
    s, sl = X.day_fib_pull(d, 240, 1.0, 2.0)
    return np.asarray(s).astype(np.int8), np.asarray(sl, float)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = _raw(d)[0].copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * _raw(d)[1]
