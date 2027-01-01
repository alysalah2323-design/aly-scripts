# s9460 - S9460-CloseHi25-JP225 (2 Jan 2027, real-cost search, Aly 01:35: 3 more for the assets with few scripts).
# Factory idea S9999: a new 25-candle CLOSING high with a rising EMA200 -> buy (mirror for sell) - breakout of resistance
# in the trend; logic in s9896_structlib.py. Japan only, new trades only in SMALL open hours. 60m candles,
# stop 1.5 x ATR (or the structure stop), target 2.0R, max 480 min (~7 h). ~2.6 trades/week.
# REAL cost (spread + 0.02R): 2y +10.1R, Exness 6y +26.8R (halves +, no-top-5 +), unseen 2016-2020 +29.8R (3 of 5 years +).
import numpy as np
import s9896_structlib as X

NAME = "S9460-CloseHi25-JP225"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    s = np.asarray(X.close_high(d, 25, 200, 8, 1.5, 12, 1)[0]).astype(np.int8).copy()
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("JP225"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[((h >= 12) & (h < 16)) | (h >= 20)] = 0
    return s


def sl_series(d):
    return X.close_high(d, 25, 200, 8, 1.5, 12, 1)[1]
