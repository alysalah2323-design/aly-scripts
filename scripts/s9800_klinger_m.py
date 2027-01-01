# s9800 - S9800-Klinger-M: MEDIUM script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 2-4 h).
# VOLUME: Klinger oscillator crosses its signal from the other side of zero, with EMA100 trend.
# All assets (15m candles). Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9800-Klinger-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.klinger(d, 34, 55, 13, 100, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.klinger(d, 34, 55, 13, 100, 2.0, 2)[1]
