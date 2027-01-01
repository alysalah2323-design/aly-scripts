# s9777 - S9777-RSIDiv-S: SLOW script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h RSI divergence at confirmed swings.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9777-RSIDiv-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.rsi_div(d, 3, 14, 30, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.rsi_div(d, 3, 14, 30, 1.5)[1]
