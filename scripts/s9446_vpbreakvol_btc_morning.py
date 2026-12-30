# s9446 - S9446-VPBreakVol-BTC-Morning: SLOW script (daily batch for 31 Dec 2026, built 30 Dec evening - non-gold only). Idea = 1h close leaves the rolling value area with 1.3x volume (factory S9738), on 1-hour candles.
# Only trades that start 02:00-12:00 Cairo (UTC+2, inside SMALL open hours). Stop = 0.75x the factory stop. Target 1.5R, closed after 480 min at the latest.
# 2y n55 (0.5/wk, rare) avg +0.37R +20.3R, median trade ~2h55; Exness 6y +19.2R (21:+1 22:-5 23:-1 24:+11 25:+6 26:+8); neighbours 75% +. Overlap: 15% with S9407, <=7% with other BTC scripts.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Listed for BTC. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9446-VPBreakVol-BTC-Morning"
TF_MIN = 60
TP_R = 1.5
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 2, 12
K = 0.75


def _raw(d):
    return X.vp_break_vol(d, 72, 1.3, 1.5)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("BTC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(_raw(d)[1], float)
