# s9980 - S9980-PbShape-S: SLOW script (weekly batch #6 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# yesterday's P/b profile shape -> trade today's reclaim of its POC.
# For XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 60m candles.
# Stop 1.5 x ATR, target 2.0R, closed after 480 min at the latest. Logic in s9941_flowlib.py.
import numpy as np
import s9941_flowlib as F

NAME = "S9980-PbShape-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(F.shape_bias(d, 0.6, 480, 1260, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return F.shape_bias(d, 0.6, 480, 1260, 1.5)[1]
