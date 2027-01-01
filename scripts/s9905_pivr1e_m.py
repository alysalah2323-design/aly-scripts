# s9905 - S9905-PivR1E-M: MEDIUM script (extra batch #5 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# daily pivot R1/S1 close-break with EMA100 trend, stop at the daily PP.
# Built like the 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9905-PivR1E-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.level_break(d, 'r1', False, 100, 0, 1440, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.level_break(d, 'r1', False, 100, 0, 1440, 2.0)[1]
