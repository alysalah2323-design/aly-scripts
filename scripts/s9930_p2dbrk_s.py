# s9930 - S9930-P2DBrk-S: SLOW script (extra batch #5 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# close beyond the 2-day (slow: 3-day) high/low with the EMA trend.
# Built like the 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9930-P2DBrk-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.range_break(d, 3, 100, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.range_break(d, 3, 100, 1.5)[1]
