# s9964 - S9964-VidyaBreak-M: MEDIUM script (weekly batch #6 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# close clears a rising Chande VIDYA 20 by 0.5 ATR.
# For XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 15m candles.
# Stop 2.0 x ATR, target 2.0R, closed after 240 min at the latest. Logic in s9941_flowlib.py.
import numpy as np
import s9941_flowlib as F

NAME = "S9964-VidyaBreak-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(F.vidya_break(d, 20, 9, 0.5, 2.0)[0]).astype(np.int8).copy()


def sl_series(d):
    return F.vidya_break(d, 20, 9, 0.5, 2.0)[1]
