# s9888 - S9888-LWVBO-S: SLOW script (weekly batch #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# Larry Williams volatility breakout: day open +/- 0.5 x yesterday's range, daily trend not against it.
# Written for XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9855_tvlib.py.
import numpy as np
import s9855_tvlib as X

NAME = "S9888-LWVBO-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.lw_vbo(d, 0, 0.6, 1260, 20, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.lw_vbo(d, 0, 0.6, 1260, 20, 1.5)[1]
