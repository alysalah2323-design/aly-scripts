# s9758 - S9758-DayFib-M: MEDIUM script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# trend day pulls back into the 38-62% zone of the day's range, then turns (once a day).
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9758-DayFib-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.day_fib_pull(d, 240, 1.0, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.day_fib_pull(d, 240, 1.0, 2.0)[1]
