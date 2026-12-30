# s9444 - S9444-MACDPull-BTC-Evening: SLOW script (daily batch for 31 Dec 2026, built 30 Dec evening - non-gold only). Idea = MACD above/below zero, histogram turns back with the trend (factory S9708), on 30-minute candles.
# Only trades that start 16:00-20:00 Cairo (UTC+2, inside SMALL open hours). Stop = 0.75x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2y n228 (2.1/wk) avg +0.135R +30.7R, median trade ~1h50; Exness 6y +31.5R avg +0.05R (21:+12 22:-9 23:-9 24:+10 25:+11 26:+17); neighbours 75% +. Overlap: 27% of trades also taken by S9407 (BIG only), <=5% with other BTC scripts.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Listed for BTC. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9444-MACDPull-BTC-Evening"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 16, 20
K = 0.75


def _raw(d):
    return X.macd_zero_pull(d, 12, 26, 9, 1.5)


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
