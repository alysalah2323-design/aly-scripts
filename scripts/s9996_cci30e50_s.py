# s9996 - S9996-CCI30E50-S: SLOW script (extra run #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# CCI(30) pushes back above 0 after < -80, price above rising EMA50 (mirror).
# Index-tuned variant of the Exness 2021-2026 survivors; for DE30, US30, USTEC, JP225 first, works on all assets. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9896_structlib.py.
import numpy as np
import s9896_structlib as X

NAME = "S9996-CCI30E50-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.osc_break(d, 'cci', 30, 0.0, -80.0, 0.0, 12, 50, 1.5, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.osc_break(d, 'cci', 30, 0.0, -80.0, 0.0, 12, 50, 1.5, 1)[1]
