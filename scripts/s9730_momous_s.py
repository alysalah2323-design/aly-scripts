# s9730 - S9730-MomoUS-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# intraday momentum: US move 16:30-18:30 Cairo continues (same side of VWAP).
# All assets. Stop 2.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9730-MomoUS-S"
TF_MIN = 15
SL_ATR, TP_R = 2.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.intraday_momo(d, 990, 1110, 0.5, 2.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.intraday_momo(d, 990, 1110, 0.5, 2.5)[1]
