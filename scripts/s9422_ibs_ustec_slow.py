# s9422 - S9422-IBS-USTEC-Slow: SLOW script (daily batch 24 Dec 2026; gold and BTC ran dry on the 5-year filter -> filled from the next asset, USTEC).
# 1-hour IBS bounce: the candle closes near its low (IBS <= 0.2) in the day's direction -> buy the bounce (mirror for sells).
# Only trades that start 14:00-24:00 Cairo (UTC+2). Stop 1.0 x ATR, target 2.5R, closed after 480 min at the latest.
# 2-year test (USTEC 1h, Exness data, costs in, entry next candle): first year +21.2R, second year +4.2R, about 2.7 trades/week,
# avg +0.15R, 3 of 4 quarters positive, positive without its 5 best trades, + with +0.05R cost, neighbours positive, no repaint.
# 5 years (2021-2026): +5R (2021 -18R, 2026 +22R). Typical trade ~2.8 h. Listed for USTECm (BIG first; SMALL only after BIG proves it).
import numpy as np
import s8850_week3lib as W3

NAME = "S9422-IBS-USTEC-Slow"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 2.5
MAX_HOLD_MIN = 480
ARGS = (0.2, 1, 1.0, 1)
H0, H1 = 14, 24


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(W3.ibs_rev(d, *ARGS)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None and (H0, H1) != (0, 24):
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return W3.ibs_rev(d, *ARGS)[1]
