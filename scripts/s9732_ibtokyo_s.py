# s9732 - S9732-IBTokyo-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# Tokyo 2-hour range (from 02:00 Cairo) broken with the day.
# All assets. Stop = structure stop, never under 3.5 x ATR, target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9732-IBTokyo-S"
TF_MIN = 15
SL_ATR, TP_R = 3.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.ib_break(d, 120, 120, 420, 2.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.widen(d, X.ib_break(d, 120, 120, 420, 2.5)[1], 3.5)
