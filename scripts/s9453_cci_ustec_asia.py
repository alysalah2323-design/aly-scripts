# s9453 - S9453-CCI-USTEC-Asia: MEDIUM script (1 Jan 2027, replacement round after the Exness 6-year audit).
# Idea = factory S9772: CCI(20) breaks +-100 in the EMA50 direction, here on 30-minute candles. Only trades that start 00:00-08:00
# Cairo (UTC+2, inside SMALL open hours). Stop = 0.75 x the factory stop. Target 3.0R, closed after 240 min at the latest.
# 2y (cache_live) n132 (2.1/wk) +15.3R (+8.7R after +0.05R cost), median trade ~4h; Exness 6y n389 +37.1R (+17.6R after cost)
# (21:-1 22:+7 23:+7 24:+5 25:+2 26:+17). Luck checks: both halves + (2y and 6y), + without the best 5. Overlap 1% with USTEC scripts.
import numpy as np
import s9741_swinglib as X

NAME = "S9453-CCI-USTEC-Asia"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.125   # the bots' adapter reads SL_ATR before sl_series; the stop still comes from sl_series
MAX_HOLD_MIN = 240
H0, H1 = 0, 8
K = 0.75


def _raw(d):
    s, sl = X.cci_trend(d, 20, 50, 1.5)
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
