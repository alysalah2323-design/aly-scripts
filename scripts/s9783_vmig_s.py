# s9783 - S9783-VMig-S: SLOW script (weekly batch 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# VOLUME PROFILE: 1h value migration (rolling POC of 48 candles) + pullback to value edge.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9741_swinglib.py.
import numpy as np
import s9741_swinglib as X

NAME = "S9783-VMig-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.value_migrate_pull(d, 48, 12, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.value_migrate_pull(d, 48, 12, 1.5)[1]
