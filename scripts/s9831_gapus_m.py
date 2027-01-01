# s9831 - S9831-GapUS-M: MEDIUM script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# US cash-open gap (vs yesterday 23:00 Cairo) fails at the open -> trade toward the gap fill.
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9831-GapUS-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.gap_fade(d, 990, 1380, 2.0, 120, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.gap_fade(d, 990, 1380, 2.0, 120, 2.0)[1]
