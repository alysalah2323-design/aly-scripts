# s9908 - S9908-P2DBrk-M: MEDIUM script (extra batch #5 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# close beyond the 2-day (slow: 3-day) high/low with the EMA trend.
# Built like the 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9908-P2DBrk-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.range_break(d, 2, 50, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.range_break(d, 2, 50, 2.0)[1]
