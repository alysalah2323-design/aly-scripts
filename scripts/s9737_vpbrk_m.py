# s9737 - S9737-VPBreakVol-M: MEDIUM script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 2-4 h).
# VOLUME PROFILE: close leaves the rolling value area with 1.3x volume.
# All assets. Stop = structure stop, never under 2.0 x ATR, target 2.0R, closed after 240 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9737-VPBreakVol-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.vp_break_vol(d, 96, 1.3, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.widen(d, X.vp_break_vol(d, 96, 1.3, 2.0, 2)[1], 2.0)
