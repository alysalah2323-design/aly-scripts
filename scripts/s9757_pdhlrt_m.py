# s9757 - S9757-PDHLRetest-M: MEDIUM script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# break of yesterday's high/low, then a retest that holds (once a day).
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9757-PDHLRetest-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.pdhl_retest(d, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.pdhl_retest(d, 2.0)[1]
