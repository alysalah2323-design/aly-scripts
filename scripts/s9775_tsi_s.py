# s9775 - S9775-TSI-S: SLOW script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h TSI/signal cross with EMA50 filter.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9775-TSI-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.tsi_cross(d, 25, 13, 13, 50, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.tsi_cross(d, 25, 13, 13, 50, 1.5)[1]
