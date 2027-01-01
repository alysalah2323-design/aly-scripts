# s9897 - S9897-CamH3-M: MEDIUM script (extra batch #5 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# daily Camarilla: first close beyond H3/L3 with an EMA trend filter, stop at yesterday's close.
# Built like the 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9897-CamH3-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.level_break(d, 'cam3', False, 50, 0, 1440, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.level_break(d, 'cam3', False, 50, 0, 1440, 2.0)[1]
