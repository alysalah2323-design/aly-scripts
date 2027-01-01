# s9882 - S9882-Volty-S: SLOW script (weekly batch #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# TradingView Volty-Expan-Close: close expands > 1 x SMA(TR,5) past the last close, with the EMA trend.
# Written for XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9855_tvlib.py.
import numpy as np
import s9855_tvlib as X

NAME = "S9882-Volty-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.volty_expan(d, 5, 0.9, 50, 1.5, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.volty_expan(d, 5, 0.9, 50, 1.5, 1)[1]
