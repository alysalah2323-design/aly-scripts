# s9967 - S9967-DualThrust-S: SLOW script (weekly batch #6 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# Dual Thrust: day open +/- 0.4 x 3-day range breakout, Cairo 08:00-20:00.
# For XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 60m candles.
# Stop 1.5 x ATR, target 2.0R, closed after 480 min at the latest. Logic in s9941_flowlib.py.
import numpy as np
import s9941_flowlib as F

NAME = "S9967-DualThrust-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(F.dual_thrust(d, 3, 0.4, 480, 1200, 1.5)[0]).astype(np.int8).copy()


def sl_series(d):
    return F.dual_thrust(d, 3, 0.4, 480, 1200, 1.5)[1]
