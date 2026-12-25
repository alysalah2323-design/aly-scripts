# s9727 - S9727-IBLondon-M: MEDIUM script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 2-4 h).
# London initial balance (first hour from 10:00 Cairo) broken with the day.
# All assets. Stop = structure stop, never under 2.0 x ATR, target 2.0R, closed after 240 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9727-IBLondon-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.ib_break(d, 600, 60, 240, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.widen(d, X.ib_break(d, 600, 60, 240, 2.0)[1], 2.0)
