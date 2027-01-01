# s9799 - S9799-Force-M: MEDIUM script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 2-4 h).
# VOLUME: Elder force index (2) dips against the EMA50 trend and turns back through zero.
# All assets (15m candles). Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9799-Force-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.force_pull(d, 50, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.force_pull(d, 50, 2.0, 2)[1]
