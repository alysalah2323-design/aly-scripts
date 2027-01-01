# s9851 - S9851-SessVWAP-S: SLOW script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# daily trend: pullback to the VWAP anchored at the European cash open, close back on the trend side.
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9851-SessVWAP-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.vwap_dtrend(d, 600, 1260, 20, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.vwap_dtrend(d, 600, 1260, 20, 1.5)[1]
