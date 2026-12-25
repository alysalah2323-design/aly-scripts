# s9728 - S9728-InsideDay-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# yesterday was an inside day or NR4 day; first close beyond yesterday's range.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9728-InsideDay-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.inside_day_break(d, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.inside_day_break(d, 1.5)[1]
