# s9716 - S9716-VA80-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# Market-profile 80% rule: open outside yesterday's value area, 2 closes back inside -> other side.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9716-VA80-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.va80(d, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.va80(d, 1.5)[1]
