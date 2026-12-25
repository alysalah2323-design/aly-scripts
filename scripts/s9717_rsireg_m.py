# s9717 - S9717-RSIRegime-M: MEDIUM script (weekly batch 25 Dec 2026 for BOT_PAPER, paper only, trades about 2-4 h).
# RSI bull regime (>40), dip under 50, back over 55.
# All assets. Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9717-RSIRegime-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.rsi_regime_pull(d, 14, 20, 2.0, 2)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.rsi_regime_pull(d, 14, 20, 2.0, 2)[1]
