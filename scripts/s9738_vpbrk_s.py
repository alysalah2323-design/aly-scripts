# s9738 - S9738-VPBreakVol-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# VOLUME PROFILE: 1h close leaves the rolling value area with 1.3x volume.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9738-VPBreakVol-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.vp_break_vol(d, 72, 1.3, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.vp_break_vol(d, 72, 1.3, 1.5)[1]
