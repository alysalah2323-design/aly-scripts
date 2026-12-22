# s9416 - S9416-TrendRunner-USTEC: MEDIUM script (daily batch 22 Dec 2026, asset of the day = USTEC).
# Library idea S516 "TrendRunner" (EMA 20 crosses EMA 100 while the slow EMA 2400 agrees), from Desktop SCRIPTS_LIB.
# All hours. Stop 1.5 x ATR, target 2R, closed after 240 min at the latest.
# 2-year test (USTEC 15m, Exness data, costs in, entry next candle): picked on year 1 only (+10.2R), year 2 +15.3R,
# about 2.9 trades/week, avg +0.14R, 3 of 4 quarters positive, positive without its 5 best trades, + with +0.05R cost,
# every neighbour setting positive. 5 years (2021-2026): +11R, 4 of 6 years positive. Typical trade ~2.5 h.
# Listed for USTECm (BIG bot first; SMALL only after BIG proves it).
import numpy as np
import s516_btc_trendrunner as _M
from tvlib import atr as _atr

NAME = "S9416-TrendRunner-USTEC"
TF_MIN = 15
SL_ATR, TP_R = 1.5, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_M.signals_series(d)).astype(np.int8).copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    return s


def sl_series(d):
    return _atr(np.asarray(d["high"], float), np.asarray(d["low"], float), np.asarray(d["close"], float), 14) * SL_ATR
