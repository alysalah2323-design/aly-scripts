# s9988 - S9988-CamFade3-S: SLOW script (extra run #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# daily Camarilla H3/L3 fade, skipped when EMA200 trend is against the fade.
# Index-tuned variant of the Exness 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 1.5R, closed after 480 min at the latest. Logic in s9986_idxlib.py.
import numpy as np
import s9986_idxlib as X

NAME = "S9988-CamFade3-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 1.5
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.cam3_fade(d, 200, 0, 1440, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.cam3_fade(d, 200, 0, 1440, 1.5)[1]
