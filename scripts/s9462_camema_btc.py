# s9462 - S9462-CamEMA-BTC (2 Jan 2027 daily search, real cost). Factory idea S9900 (support/resistance breakout: the first
# 15m close beyond yesterday's Camarilla H4 / L4, only with the slow EMA200 trend; logic in s9896_structlib.py) on Bitcoin only,
# new trades only in SMALL open hours. Stop 2.0 x ATR (or the structure stop), target 2.0R, max 240 min (~4 h). ~3 trades/week.
# REAL cost (spread + 0.02R): 2y +3.5R, Exness 6y +20.3R (halves +), unseen Binance 2018-2020 +53.0R (3 years +).
# Overlap with S9452 7%, S9442 1%.
import numpy as np
import s9896_structlib as X

NAME = "S9462-CamEMA-BTC"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    s = np.asarray(X.level_break(d, 'cam4', False, 200, 0, 1440, 2.0)[0]).astype(np.int8).copy()
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("BTC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[((h >= 12) & (h < 16)) | (h >= 20)] = 0
    return s


def sl_series(d):
    return X.level_break(d, 'cam4', False, 200, 0, 1440, 2.0)[1]
