# s9814 - S9814-PivR1-S: SLOW script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 4-8 h).
# classic daily pivots: first close above R1 / below S1 after opening between them (once a day).
# All assets (60m candles). Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9814-PivR1-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.pivot_break(d, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.pivot_break(d, 1.5)[1]
