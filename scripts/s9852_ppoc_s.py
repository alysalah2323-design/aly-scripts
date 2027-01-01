# s9852 - S9852-PDPOC-S: SLOW script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# VOLUME PROFILE: daily trend, open beyond yesterday's POC, dip to the POC and close back (09:00-21:00 Cairo).
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9852-PDPOC-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.ppoc_dtrend(d, 540, 1260, 20, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.ppoc_dtrend(d, 540, 1260, 20, 1.5)[1]
