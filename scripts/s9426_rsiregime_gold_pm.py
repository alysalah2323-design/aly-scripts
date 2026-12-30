# s9426 - S9426-RSIRegime-Gold-PM: SLOW script (daily batch 26 Dec 2026, gold focus day 3; idea from the 25 Dec weekly factory, S97xx).
# 1-hour RSI regime pullback (S9718 idea). Stop 1.0 x ATR (or the structure stop).
# Only trades that start 14:00-24:00 Cairo (UTC+2). Target 3.0R, closed after 480 min at the latest.
# 2-year test (gold 1h, Exness data, costs in, entry next candle): year 1 +14.6R, year 2 +17.3R, all 4 quarters +, ~1.2 trades/week, avg +0.25R, all luck checks passed (neighbours, without top 5, +0.05R cost, no repaint).
# 5 years (2021-2026): +32R, 4 of 6 years positive. Typical trade ~4-5 h.
# Listed for XAUUSDm (BIG bot first; SMALL only after BIG proves it). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9426-RSIRegime-Gold-PM"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
ARGS = (14, 20, 1.0)
H0, H1 = 14, 24


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(X.rsi_regime_pull(d, *ARGS)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("XAUUSD"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None and (H0, H1) != (0, 24):
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return X.rsi_regime_pull(d, *ARGS)[1]
