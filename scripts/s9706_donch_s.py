# s9706 - S9706-Donch20-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h Turtle 20-candle breakout in the EMA100 direction.
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.5R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9706-Donch20-S"
TF_MIN = 60
SL_ATR, TP_R = 2.0, 2.5
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.donchian_trend(d, 20, 100, 2.0, 8)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.donchian_trend(d, 20, 100, 2.0, 8)[1]
