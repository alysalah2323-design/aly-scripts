# s9827 - S9827-ORBTK-M: MEDIUM script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# Tokyo cash open range (00:00 UTC) break, only with the daily trend (think JP225).
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9827-ORBTK-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.orb_trend(d, 0, 30, 240, 10, True, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.orb_trend(d, 0, 30, 240, 10, True, 2.0)[1]
