# s9458 - S9458-SPREAD-MomEve-BTC: "SPREAD" script (2 Jan 2027, Aly 01:19): only wins if trading costs are LOW.
# Idea: evening momentum - 1h candle closing 16:00-20:00 Cairo, close above its 8-candle-ago close AND above a rising EMA50 -> buy
# (mirror for sell). Once a day. Stop 1.0 x ATR14, target 1.5R, max 480 min. Median trade ~2 h, ~6 trades/week.
# Tests with LOW cost (spread x0.4, +0.02R): 2y +2.6R, Exness 6y +58.9R, unseen Binance 2018-2020 +57.6R (3 of 3 years +).
# At today's Standard-account cost it loses - the BIG lab shows the real-cost result.
import numpy as np
from tvlib import ema as _ema

NAME = "S9458-SPREAD-MomEve-BTC"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 480
W0, W1, N, EF = 16, 20, 8, 50


def signals_series(d):
    c = np.asarray(d["close"], float); n = len(c); s = np.zeros(n, np.int8)
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("BTC"):
        return s
    t = d.get("time")
    if t is None:
        return s
    tf = int(d.get("tf", TF_MIN) or TF_MIN); t = np.asarray(t, dtype="int64")
    cm = ((t + tf * 60 + 7200) % 86400) // 60; day = (t + tf * 60 + 7200) // 86400
    e = _ema(c, EF); r = np.r_[np.full(N, np.nan), c[N:] - c[:-N]]; ep = np.r_[np.nan, e[:-1]]
    w = (cm > W0 * 60) & (cm <= W1 * 60)
    s[w & (r > 0) & (c > e) & (ep < e)] = 1
    s[w & (r < 0) & (c < e) & (ep > e)] = -1
    last = None
    for i in np.flatnonzero(s):
        if day[i] == last: s[i] = 0
        else: last = day[i]
    h = cm // 60
    s[((h >= 12) & (h < 16)) | (h >= 20)] = 0      # SMALL open hours only (a 12:00 / 20:00 close is outside)
    return s
