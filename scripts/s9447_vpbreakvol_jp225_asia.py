# s9447 - S9447-VPBreakVol-JP225-Asia: MEDIUM script (daily batch, built 31 Dec 00:40 - Aly: at least 2 trades a week, non-gold). Idea = 15m close leaves the rolling value area with 1.3x volume (factory S9737), on 15-minute candles.
# Only trades that start 00:00-08:00 Cairo (UTC+2, inside SMALL open hours). Stop = 0.75x the factory stop. Target 3.0R, closed after 240 min at the latest.
# 2y n192 (3.0/wk) avg +0.13R +25.6R, median trade ~2h30; Exness 6y +51.7R (21:+18 22:-5 23:-6 24:+15 25:+0 26:+30); all neighbours +. Overlap: 32% with S9413 (fails 6y), 26% with S9433, <=5% others.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Listed for JP225. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9447-VPBreakVol-JP225-Asia"
TF_MIN = 15
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 240
H0, H1 = 0, 8
K = 0.75


def _raw(d):
    return X.vp_break_vol(d, 96, 1.3, 2.0, 2)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("JP225"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(X.widen(d, _raw(d)[1], 2.0), float)
