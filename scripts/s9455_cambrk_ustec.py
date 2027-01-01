# s9455 - S9455-CamBrk-USTEC: MEDIUM script (1 Jan 2027, replacement round after the Exness 6-year audit).
# Idea = factory S9793: daily Camarilla levels from yesterday's range; the first 15m close beyond H4 / L4 -> go with it (once a day).
# Only trades that start inside SMALL open hours (00:00-12:00 and 16:00-20:00 Cairo, UTC+2). Stop = 0.75 x the factory stop.
# Target 2.0R, closed after 240 min at the latest.
# 2y (cache_live) n151 (2.4/wk) +11.8R (+4.2R after +0.05R cost), median trade ~3h; Exness 6y n630 +51.3R (+19.8R after cost),
# EVERY year positive (21:+8 22:+13 23:+10 24:+8 25:+1 26:+12). Luck checks: both halves +, + without the best 5 (2y and 6y).
# Overlap 17% with S9432 and S9450, 7% with S9454.
import numpy as np
import s9785_swing2lib as X

NAME = "S9455-CamBrk-USTEC"
TF_MIN = 15
TP_R = 2.0
SL_ATR = 1.5   # the bots' adapter reads SL_ATR before sl_series; the stop still comes from sl_series
MAX_HOLD_MIN = 240
K = 0.75


def _raw(d):
    s, sl = X.camarilla(d, 'break', 2.0)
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
        s[((h >= 12) & (h < 16)) | (h >= 20)] = 0
    return s


def sl_series(d):
    return K * _raw(d)[1]
