# s9715 - S9715-LinReg-M: MEDIUM script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 2-4 h).
# 64-candle regression up, dip under line-1std then close back above.
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9715-LinReg-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.linreg_pull(d, 64, 1.0, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.linreg_pull(d, 64, 1.0, 2.0, 2)[1]
