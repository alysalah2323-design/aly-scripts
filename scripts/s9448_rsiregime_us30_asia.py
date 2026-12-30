# s9448 - S9448-RSIRegime-US30-Asia: MEDIUM script (daily batch, built 31 Dec 00:40 - Aly: at least 2 trades a week, non-gold). Idea = RSI regime pullback (factory S9717), on 15-minute candles.
# Only trades that start 00:00-08:00 Cairo (UTC+2, inside SMALL open hours). Stop = 1.0x the factory stop. Target 3.0R, closed after 240 min at the latest.
# 2y n130 (2.1/wk) avg +0.17R +22.5R, median trade ~4h; Exness 6y +24.0R (21:+12 22:-20 23:-4 24:+1 25:+4 26:+31); all neighbours +. Overlap: <=5% with S9408/S9441/S9443/S9445.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Listed for US30. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9448-RSIRegime-US30-Asia"
TF_MIN = 15
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 240
H0, H1 = 0, 8
K = 1.0


def _raw(d):
    return X.rsi_regime_pull(d, 14, 20, 2.0, 2)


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
