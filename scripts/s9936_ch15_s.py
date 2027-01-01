# s9936 - S9936-CH15-S: SLOW script (extra batch #5 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# new 15-bar closing high with EMA50 rising (survivor S9452 idea, all assets).
# Built like the 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9936-CH15-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.close_high(d, 15, 50, 5, 1.5, 10, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.close_high(d, 15, 50, 5, 1.5, 10, 1)[1]
