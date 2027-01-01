# s9850 - S9850-PDLReclaim-S: SLOW script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# daily trend: dip under yesterday's low (over yesterday's high) during 09:00-21:00 Cairo, close back -> go.
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9850-PDLReclaim-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.pdl_reclaim(d, 540, 1260, 20, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.pdl_reclaim(d, 540, 1260, 20, 1.5)[1]
