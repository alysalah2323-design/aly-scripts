# s9415 - S9415-Simple-USTEC-Asia: SLOW script (daily batch 22 Dec 2026, asset of the day = USTEC).
# Library idea F7136 "Simple" (MACD above 0 + RSI(7) + Bollinger(12) push), from Desktop SCRIPTS_LIB.
# ONLY trades that start 00:00-08:00 Cairo (UTC+2). Stop 1 x ATR, target 2.5R, closed after 480 min at the latest.
# 2-year test (USTEC 15m, Exness data, costs in, entry next candle): picked on year 1 only (+19.0R), year 2 +4.0R,
# about 3.1 trades/week, avg +0.12R, 3 of 4 quarters positive, positive without its 5 best trades, + with +0.05R cost,
# every neighbour setting positive. 5 years (2021-2026): +45R, 5 of 6 years positive (2023 -4R). Typical trade ~2.3 h.
# Listed for USTECm (BIG bot first; SMALL only after BIG proves it).
import numpy as np
import s7136_ft_simple as _M
from tvlib import atr as _atr

NAME = "S9415-Simple-USTEC-Asia"
TF_MIN = 15
SL_ATR, TP_R = 1.0, 2.5
MAX_HOLD_MIN = 480
H0, H1 = 0, 8            # Cairo hours (UTC+2, same as the test) when a new trade may start


def _hours(d, s):
    t = d.get("time")
    if t is None:
        return np.zeros_like(s)
    t = np.asarray(t, dtype="int64"); tf = int(d.get("tf", TF_MIN) or TF_MIN)
    h = ((t + tf * 60 + 7200) // 3600) % 24
    s[(h < H0) | (h >= H1)] = 0
    return s


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_M.signals_series(d)).astype(np.int8).copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    return _hours(d, s)


def sl_series(d):
    return _atr(np.asarray(d["high"], float), np.asarray(d["low"], float), np.asarray(d["close"], float), 14) * SL_ATR
