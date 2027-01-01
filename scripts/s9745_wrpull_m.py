# s9745 - S9745-WRPull-M: MEDIUM script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# Williams %R dips under -80 in an EMA50 up-trend and crosses back above -50 (mirror).
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9745-WRPull-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.wr_pull(d, 14, 50, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.wr_pull(d, 14, 50, 2.0, 2)[1]
