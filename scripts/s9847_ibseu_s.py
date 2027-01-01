# s9847 - S9847-DIBSEU-S: SLOW script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# daily IBS: weak close yesterday in a daily uptrend (strong close in a downtrend) -> enter at the European open.
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9847-DIBSEU-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.daily_ibs(d, 600, 20, 0.25, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.daily_ibs(d, 600, 20, 0.25, 1.5)[1]
