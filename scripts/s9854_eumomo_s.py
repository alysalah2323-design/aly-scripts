# s9854 - S9854-EUMomo-S: SLOW script (batch #3 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# European-morning momentum: first 90-120 min after 10:00 Cairo move > 1 ATR with the daily trend -> go.
# Written for all assets, aimed first at indices (DE30, US30, USTEC, JP225). 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9824_indexlib.py.
import numpy as np
import s9824_indexlib as X

NAME = "S9854-EUMomo-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.morning_momo(d, 600, 720, 0.7, 20, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.morning_momo(d, 600, 720, 0.7, 20, 1.5)[1]
