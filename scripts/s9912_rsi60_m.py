# s9912 - S9912-RSI60-M: MEDIUM script (extra batch #5 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# RSI(14) breaks above 60 after being under 45, in a rising EMA200 (mirror 40/55).
# Built like the 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 30m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9912-RSI60-M"
TF_MIN = 30
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.osc_break(d, 'rsi', 14, 60.0, 45.0, 50.0, 12, 200, 2.0, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.osc_break(d, 'rsi', 14, 60.0, 45.0, 50.0, 12, 200, 2.0, 1)[1]
