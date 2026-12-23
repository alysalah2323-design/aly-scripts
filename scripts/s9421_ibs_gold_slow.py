# s9421 - S9421-IBS-Gold-Slow: SLOW script (daily batch 23 Dec 2026; JP225 and US30 ran dry on the 5-year filter -> filled from the next asset, GOLD).
# 1-hour IBS bounce, deeper (IBS <= 0.10), wider stop - holds up to 8 hours.
# All hours. Stop 1.5 x ATR, target 3.0R, closed after 480 min at the latest.
# 2-year test (gold 1h, Exness data, costs in, entry next candle): picked on year 1 only (+28.0R), year 2 +4.1R,
# about 2.1 trades/week, avg +0.14R, all luck checks passed (neighbours, without top 5, quarters, +0.05R cost, no repaint).
# 5 years (2021-2026): +7.6R, 4 of 6 years positive. Typical trade ~8 h. Listed for XAUUSDm (BIG bot first; SMALL only after BIG proves it).
import numpy as np
import s8850_week3lib as W3

NAME = "S9421-IBS-Gold-Slow"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 3.0
MAX_HOLD_MIN = 480
ARGS = (0.1, 1, 1.5, 1)
H0, H1 = 0, 24


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(W3.ibs_rev(d, *ARGS)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("XAUUSD"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None and (H0, H1) != (0, 24):
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return W3.ibs_rev(d, *ARGS)[1]
