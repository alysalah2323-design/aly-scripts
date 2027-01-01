# s9461 - S9461-FractVol-DE30 (2 Jan 2027, real-cost search, Aly 01:35). Factory idea S9895 (Bill Williams fractal breakout
# with volume > 1.1 x average, in the EMA trend; logic in s9855_tvlib.py) on Germany only, new trades only in SMALL open hours.
# 60m candles, stop 1.5 x ATR (or the structure stop), target 2.0R, max 480 min (~8 h). ~3.4 trades/week.
# REAL cost: 2y +5.7R, Exness 6y +26.5R (halves +), unseen 2016-2020 +3.6R on 122 trades (3 of 5 years +) - thin edge, the BIG lab decides.
import numpy as np
import s9855_tvlib as X

NAME = "S9461-FractVol-DE30"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    s = np.asarray(X.fractal_vol(d, 50, 1.1, 1.5, 1)[0]).astype(np.int8).copy()
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("DE30"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[((h >= 12) & (h < 16)) | (h >= 20)] = 0
    return s


def sl_series(d):
    return X.fractal_vol(d, 50, 1.1, 1.5, 1)[1]
