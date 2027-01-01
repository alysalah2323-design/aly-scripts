# s9990 - S9990-CamH4US-M: MEDIUM script (extra run #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# daily Camarilla H4/L4 break in US cash hours (Cairo 16:30-23:00), EMA200 trend (US30/USTEC first).
# Index-tuned variant of the Exness 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 30m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9990-CamH4US-M"
TF_MIN = 30
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.level_break(d, 'cam4', False, 200, 990, 1380, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.level_break(d, 'cam4', False, 200, 990, 1380, 2.0)[1]
