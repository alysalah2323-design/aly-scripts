# s9712 - S9712-DIcross-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h +DI/-DI cross with ADX >= 20 (last 3 candles).
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9712-DIcross-S"
TF_MIN = 60
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.di_cross(d, 20, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.di_cross(d, 20, 2.0)[1]
