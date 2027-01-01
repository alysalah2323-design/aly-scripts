# s9819 - S9819-Klinger-S: SLOW script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 4-8 h).
# VOLUME: Klinger oscillator crosses its signal from the other side of zero, with EMA100 trend.
# All assets (60m candles). Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9819-Klinger-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.klinger(d, 34, 55, 13, 100, 1.5, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.klinger(d, 34, 55, 13, 100, 1.5, 1)[1]
