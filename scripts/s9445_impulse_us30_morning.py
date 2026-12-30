# s9445 - S9445-ImpulsePull-US30-Morning: SLOW script (daily batch for 31 Dec 2026, built 30 Dec evening - non-gold only). Idea = big impulse candle, 50% pullback, candle turns back with the impulse (factory S9722), on 30-minute candles.
# Only trades that start 00:00-12:00 Cairo (UTC+2, inside SMALL open hours). Stop = 0.75x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2y n40 (0.7/wk, rare) avg +0.65R +26.0R, median trade ~2h30; Exness 6y +21.2R (21:-7 22:+10 23:+14 24:-20 25:+2 26:+22); all neighbours +. Overlap: 2 of 40 trades with S9408, 0 with S9441/S9443.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Listed for US30. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9445-ImpulsePull-US30-Morning"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 0, 12
K = 0.75


def _raw(d):
    return X.impulse_pull(d, 1.7, 0.5, 6, 1.5)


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
