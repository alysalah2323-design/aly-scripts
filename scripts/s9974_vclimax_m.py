# s9974 - S9974-VolClimax-M: MEDIUM script (weekly batch #6 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# volume climax reversal: 2x volume, new 24-bar extreme, long wick.
# For XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 15m candles.
# Stop 2.0 x ATR, target 2.0R, closed after 240 min at the latest. Logic in s9941_flowlib.py.
import numpy as np
import s9941_flowlib as F

NAME = "S9974-VolClimax-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(F.vol_climax(d, 24, 40, 2.0, 0.45, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return F.vol_climax(d, 24, 40, 2.0, 0.45, 2.0)[1]
