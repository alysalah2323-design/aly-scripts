# s9733 - S9733-VWAPPull-M: MEDIUM script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 2-4 h).
# rising day VWAP, dip to VWAP and close back above.
# All assets. Stop = structure stop, never under 2.5 x ATR, target 2.0R, closed after 240 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9733-VWAPPull-M"
TF_MIN = 15
SL_ATR, TP_R = 2.5, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.vwap_trend_pull(d, 8, 2.0, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.widen(d, X.vwap_trend_pull(d, 8, 2.0, 1)[1], 2.5)
