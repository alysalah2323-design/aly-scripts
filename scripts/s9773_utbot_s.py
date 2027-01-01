# s9773 - S9773-UTBot-S: SLOW script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h UT-Bot (2.5 x ATR10) flip with EMA50 filter.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9773-UTBot-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.ut_bot(d, 2.5, 10, 50, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.ut_bot(d, 2.5, 10, 50, 1.5)[1]
