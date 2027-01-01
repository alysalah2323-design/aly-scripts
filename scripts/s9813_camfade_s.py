# s9813 - S9813-CamFade-S: SLOW script (weekly batch 1 Jan 2027 #2 for BOT_PAPER, paper only, trades about 4-8 h).
# daily Camarilla: tag of H3/L3 and close back inside -> fade (once a day).
# All assets (60m candles). Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest.
# Logic in s9785_swing2lib.py.
import numpy as np
import s9785_swing2lib as X

NAME = "S9813-CamFade-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.camarilla(d, 'fade', 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.camarilla(d, 'fade', 1.5)[1]
