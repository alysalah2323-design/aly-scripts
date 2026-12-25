# s9710 - S9710-Ribbon-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h EMA 8/21/55 stacked, dip to EMA21, close back over EMA8.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9710-Ribbon-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.ribbon_pull(d, 8, 21, 55, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.ribbon_pull(d, 8, 21, 55, 1.5)[1]
