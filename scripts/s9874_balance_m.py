# s9874 - S9874-Balance-M: MEDIUM script (weekly batch #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# VOLUME PROFILE: 3 overlapping daily value areas (balance), close beyond the composite VA with volume -> imbalance.
# Written for XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9855_tvlib.py.
import numpy as np
import s9855_tvlib as X

NAME = "S9874-Balance-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.balance_break(d, 3, 1.0, 540, 1260, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.balance_break(d, 3, 1.0, 540, 1260, 2.0)[1]
