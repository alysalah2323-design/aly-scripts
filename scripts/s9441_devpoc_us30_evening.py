# s9441 - S9441-DevPOC-US30-Evening: SLOW script (daily batch for 31 Dec 2026, built 29 Dec evening - Aly asked for non-gold scripts). Idea = developing value-area POC shift (factory S9734), on 30-minute candles.
# Only trades that start 16:00-20:00 Cairo (UTC+2, inside SMALL open hours). Stop = 1.0x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2y n54 (0.9/wk) avg +0.45R +24R; Exness 6y +57R avg +0.33R, EVERY year + (21:+7 22:+1 23:+3 24:+2 25:+29 26:+15); all 2y neighbours +.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Listed for US30. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9441-DevPOC-US30-Evening"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 16, 20
K = 1.0


def _raw(d):
    return X.dev_poc_shift(d, 4, 1.5)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("US30"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(_raw(d)[1], float)
