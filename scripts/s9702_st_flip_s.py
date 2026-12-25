# s9702 - S9702-STFlip-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h Supertrend(14,3) flip, stop at the Supertrend line (capped 2.5 ATR).
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9702-STFlip-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.st_flip(d, 3.0, False, 0, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.st_flip(d, 3.0, False, 0, 1.5)[1]
