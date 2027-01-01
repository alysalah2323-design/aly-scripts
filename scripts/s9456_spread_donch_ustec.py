# s9456 - S9456-SPREAD-Donch40-USTEC: "SPREAD" script (2 Jan 2027, Aly 01:19): only wins if trading costs are LOW
# (Raw Spread / Zero type account). Put in the BIG lab to watch it on the real (Standard) account costs.
# Idea: 1h close breaks the 40-candle high (buy) / low (sell) - Donchian breakout. Stop 1.0 x ATR14, target 1.5R, max 480 min.
# Only new trades inside SMALL open hours (00-12, 16-20 Cairo). Median trade ~2.6 h, ~5 trades/week.
# Tests with LOW cost (spread x0.4, +0.02R): 2y +14.9R, Exness 6y +73.5R, unseen 2016-2020 +70.3R (4 of 5 years +).
# At today's Standard-account cost it LOSES on 6y and unseen data - that is what the BIG lab will show.
import numpy as np
import pandas as pd

NAME = "S9456-SPREAD-Donch40-USTEC"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 480
N = 40


def signals_series(d):
    c = np.asarray(d["close"], float); H = np.asarray(d["high"], float); L = np.asarray(d["low"], float)
    s = np.zeros(len(c), np.int8)
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("USTEC"):
        return s
    hh = pd.Series(H).rolling(N).max().shift(1).values; ll = pd.Series(L).rolling(N).min().shift(1).values
    pc = np.r_[np.nan, c[:-1]]
    up = (c > hh) & (np.r_[False, pc[1:] <= hh[1:]]); dn = (c < ll) & (np.r_[False, pc[1:] >= ll[1:]])
    s[up] = 1; s[dn] = -1
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[((h >= 12) & (h < 16)) | (h >= 20)] = 0
    return s
