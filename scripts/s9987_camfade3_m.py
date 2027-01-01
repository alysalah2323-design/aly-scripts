# s9987 - S9987-CamFade3-M: MEDIUM script (extra run #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# daily Camarilla H3/L3 fade (poke, reject, stay inside H4/L4), stop beyond H4/L4.
# Index-tuned variant of the Exness 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 1.5R, closed after 240 min at the latest. Logic in s9986_idxlib.py.
import numpy as np
import s9986_idxlib as X

NAME = "S9987-CamFade3-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 1.5
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.cam3_fade(d, 0, 0, 1440, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.cam3_fade(d, 0, 0, 1440, 2.0)[1]
