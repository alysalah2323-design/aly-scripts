# s9721 - S9721-ImpulsePull-M: MEDIUM script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 2-4 h).
# big impulse candle (1.7 ATR), 50% retrace, candle turns back with the impulse.
# All assets. Stop = structure stop, never under 2.5 x ATR, target 2.0R, closed after 240 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9721-ImpulsePull-M"
TF_MIN = 15
SL_ATR, TP_R = 2.5, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.impulse_pull(d, 1.7, 0.5, 6, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.widen(d, X.impulse_pull(d, 1.7, 0.5, 6, 2.0, 2)[1], 2.5)
