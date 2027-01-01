# s9993 - S9993-WeekMidBrk-S: SLOW script (extra run #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# prior-WEEK midpoint break with EMA50 trend, stop at the prior-week low/high (capped 3 ATR).
# Index-tuned variant of the Exness 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9993-WeekMidBrk-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.level_break(d, 'mid', True, 50, 0, 1440, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.level_break(d, 'mid', True, 50, 0, 1440, 1.5)[1]
