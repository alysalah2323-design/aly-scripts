# s9975 - S9975-VolClimax-S: SLOW script (weekly batch #6 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# volume climax reversal: 1.8x volume, new 24-bar extreme, long wick.
# For XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 60m candles.
# Stop 1.5 x ATR, target 2.0R, closed after 480 min at the latest. Logic in s9941_flowlib.py.
import numpy as np
import s9941_flowlib as F

NAME = "S9975-VolClimax-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(F.vol_climax(d, 24, 40, 1.8, 0.4, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return F.vol_climax(d, 24, 40, 1.8, 0.4, 1.5)[1]
