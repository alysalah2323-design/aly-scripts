# s9735 - S9735-VPPOCPull-M: MEDIUM script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 2-4 h).
# VOLUME PROFILE: trend pullback to the rolling 96-candle POC.
# All assets. Stop = structure stop, never under 2.5 x ATR, target 2.0R, closed after 240 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9735-VPPOCPull-M"
TF_MIN = 15
SL_ATR, TP_R = 2.5, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.vp_trend_pull(d, 96, 50, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.widen(d, X.vp_trend_pull(d, 96, 50, 2.0, 2)[1], 2.5)
