# s9722 - S9722-ImpulsePull-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h big impulse candle (1.7 ATR), 50% retrace, candle turns back with the impulse.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9722-ImpulsePull-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.impulse_pull(d, 1.7, 0.5, 6, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.impulse_pull(d, 1.7, 0.5, 6, 1.5)[1]
