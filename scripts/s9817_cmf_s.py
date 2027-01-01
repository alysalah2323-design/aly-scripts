# s9817 - S9817-CMF-S: SLOW script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 4-8 h).
# VOLUME: Chaikin money flow crosses +/-0.05 with price on the side of a rising/falling EMA50.
# All assets (60m candles). Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9817-CMF-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.cmf_cross(d, 20, 0.05, 50, 1.5, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.cmf_cross(d, 20, 0.05, 50, 1.5, 1)[1]
