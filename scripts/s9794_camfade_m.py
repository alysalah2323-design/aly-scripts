# s9794 - S9794-CamFade-M: MEDIUM script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 2-4 h).
# daily Camarilla: tag of H3/L3 and close back inside -> fade (once a day).
# All assets (15m candles). Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9794-CamFade-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.camarilla(d, 'fade', 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.camarilla(d, 'fade', 2.0)[1]
