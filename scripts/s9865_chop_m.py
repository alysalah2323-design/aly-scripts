# s9865 - S9865-Chop-M: MEDIUM script (weekly batch #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# Choppiness Index falls out of a range (trend start), go with EMA20 slope.
# Written for XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9855_tvlib.py.
import numpy as np
import s9855_tvlib as X

NAME = "S9865-Chop-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.chop_trend(d, 14, 58, 45, 2.0, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.chop_trend(d, 14, 58, 45, 2.0, 1)[1]
