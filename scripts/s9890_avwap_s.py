# s9890 - S9890-AVWAP-S: SLOW script (weekly batch #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# VOLUME: anchored VWAP from the last confirmed swing, dip to it and close back in the trend.
# Written for XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9855_tvlib.py.
import numpy as np
import s9855_tvlib as X

NAME = "S9890-AVWAP-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.avwap_pivot(d, 4, 100, 1.5, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.avwap_pivot(d, 4, 100, 1.5, 1)[1]
