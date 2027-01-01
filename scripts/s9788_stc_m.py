# s9788 - S9788-STC-M: MEDIUM script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 2-4 h).
# Schaff trend cycle crosses 25 up / 75 down in the direction of EMA100.
# All assets (15m candles). Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9788-STC-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.stc_cross(d, 100, 25, 75, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.stc_cross(d, 100, 25, 75, 2.0, 2)[1]
