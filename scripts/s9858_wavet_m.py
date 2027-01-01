# s9858 - S9858-WaveTrend-M: MEDIUM script (weekly batch #4 1 Jan 2027 for BOT_PAPER, paper only, trades about 2-4 h).
# LazyBear WaveTrend: wt1/wt2 cross from the oversold/overbought zone in the EMA trend direction.
# Written for XAUUSD, BTCUSD, USTEC, US30, JP225, DE30, EURUSD. 15m candles.
# Stop 2.0 x ATR (or the structure stop), target 2.0R, closed after 240 min at the latest. Logic in s9855_tvlib.py.
import numpy as np
import s9855_tvlib as X

NAME = "S9858-WaveTrend-M"
TF_MIN = 15
SL_ATR, TP_R = 2.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return np.asarray(X.wavetrend(d, 10, 21, 30, 100, 2.0, 1)[0]).astype(np.int8).copy()


def sl_series(d):
    return X.wavetrend(d, 10, 21, 30, 100, 2.0, 1)[1]
