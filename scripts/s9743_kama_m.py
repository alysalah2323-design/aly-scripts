# s9743 - S9743-KAMA-M: MEDIUM script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# close crosses KAMA(10,2,30) with efficiency ratio >= 0.3 and KAMA sloping the same way.
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9743-KAMA-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.kama_cross(d, 10, 0.3, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.kama_cross(d, 10, 0.3, 2.0, 2)[1]
