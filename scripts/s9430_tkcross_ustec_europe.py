# s9430 - S9430-TKCross-USTEC-Europe: MEDIUM script (daily batch 27 Dec 2026, done early 26 Dec; all-assets mode; idea from the 25 Dec weekly factory S9713, moved to 30-minute candles).
# Ichimoku Tenkan/Kijun cross on 30-minute Nasdaq candles, European hours only. Stop = the factory script's own stop.
# Only trades that start 08:00-16:00 Cairo (UTC+2). Target 3.0R, closed after 240 min at the latest.
# 2-year test (USTEC 30m, Exness data, costs in): year 1 +13.2R, year 2 +16.4R, all 4 quarters +, ~1.3 trades/week, avg +0.37R, luck checks passed (neighbours stop 0.75/1.25, target 2.5, hours 7-15/9-17 all +, without top 5 +, +0.05R cost +, no repaint).
# 5 years (2021-2026): +51R, 5 of 6 years positive. Typical trade ~3-4 h.
# Listed for USTECm (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9430-TKCross-USTEC-Europe"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 240
H0, H1 = 8, 16


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(X.tk_cross(d, 2.0, 2)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return X.tk_cross(d, 2.0, 2)[1]
