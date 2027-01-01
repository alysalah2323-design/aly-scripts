# s9878 - S9878-WaveTrend-S: SLOW script (weekly batch #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 4-8 h).
# LazyBear WaveTrend: wt1/wt2 cross from the oversold/overbought zone in the EMA trend direction.
# Written for XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 60m candles.
# Stop 1.5 x ATR (or the structure stop), target 2.0R, closed after 480 min at the latest. Logic in s9855_tvlib.py.
import numpy as np
import s9855_tvlib as X

NAME = "S9878-WaveTrend-S"
TF_MIN = 60
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 480


def signals_series(d):
    return np.asarray(X.wavetrend(d, 10, 21, 25, 100, 1.5, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.wavetrend(d, 10, 21, 25, 100, 1.5, 1)[1]
