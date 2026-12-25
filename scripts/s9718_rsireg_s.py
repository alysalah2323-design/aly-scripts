# s9718 - S9718-RSIRegime-S: SLOW script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 4-8 h).
# 1h RSI bull regime (>40), dip under 50, back over 55.
# All assets. Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9718-RSIRegime-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.rsi_regime_pull(d, 14, 20, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.rsi_regime_pull(d, 14, 20, 1.5)[1]
