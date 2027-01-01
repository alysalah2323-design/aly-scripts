# s9457 - S9457-SPREAD-HTFTrend-JP225-AM: "SPREAD" script (2 Jan 2027, Aly 01:19): only wins if trading costs are LOW.
# Idea: the 4-hour trend (slope of EMA80 on 1h candles over the last 4 candles) + this 1h candle closes beyond the previous
# candle's high (buy, trend up) / low (sell, trend down). Once a day, candle closes 08:00-12:00 Cairo. Stop 1.0 x ATR14, target 1.5R, max 480 min.
# Median trade ~4 h, ~2.8 trades/week.
# Tests with LOW cost (spread x0.4, +0.02R): 2y +19.6R, Exness 6y +53.3R, unseen 2016-2020 +21.9R (4 of 5 years +).
# At today's Standard-account cost it loses on 6y / unseen data - the BIG lab shows the real-cost result.
import numpy as np
from tvlib import ema as _ema

NAME = "S9457-SPREAD-HTFTrend-JP225-AM"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 480
W0, W1, K, EF = 8, 12, 4, 20


def signals_series(d):
    c = np.asarray(d["close"], float); H = np.asarray(d["high"], float); L = np.asarray(d["low"], float)
    n = len(c); s = np.zeros(n, np.int8)
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("JP225"):
        return s
    t = d.get("time")
    if t is None:
        return s
    tf = int(d.get("tf", TF_MIN) or TF_MIN); t = np.asarray(t, dtype="int64")
    cm = ((t + tf * 60 + 7200) % 86400) // 60; day = (t + tf * 60 + 7200) // 86400
    e = _ema(c, EF * K); sl = e - np.r_[np.full(K, np.nan), e[:-K]]
    w = (cm > W0 * 60) & (cm <= W1 * 60)
    s[w & (sl > 0) & (c > np.r_[np.nan, H[:-1]])] = 1
    s[w & (sl < 0) & (c < np.r_[np.nan, L[:-1]])] = -1
    last = None
    for i in np.flatnonzero(s):
        if day[i] == last: s[i] = 0
        else: last = day[i]
    h = cm // 60
    s[((h >= 12) & (h < 16)) | (h >= 20)] = 0      # SMALL open hours only (a 12:00 / 20:00 close is outside)
    return s
