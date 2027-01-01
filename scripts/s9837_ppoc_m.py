# s9837 - S9837-PDPOC-M: MEDIUM script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# VOLUME PROFILE: daily trend, open beyond yesterday's POC, dip to the POC and close back (09:00-21:00 Cairo).
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 30m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9837-PDPOC-M"
TF_MIN = 30
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.ppoc_dtrend(d, 540, 1260, 10, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.ppoc_dtrend(d, 540, 1260, 10, 2.0)[1]
