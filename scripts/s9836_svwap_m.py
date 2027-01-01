# s9836 - S9836-SessVWAP-M: MEDIUM script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# daily trend: pullback to the VWAP anchored at the European cash open, close back on the trend side.
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9836-SessVWAP-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.vwap_dtrend(d, 600, 1200, 10, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.vwap_dtrend(d, 600, 1200, 10, 2.0)[1]
