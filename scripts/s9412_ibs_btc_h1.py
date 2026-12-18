# s9412 - S9412-IBS-BTC-H1: LONG script (daily batch 18 Dec 2026, asset of the day = BTC).
# 1-hour "IBS" bounce: the candle closes near its low (IBS <= 0.10) in the day's direction -> buy the bounce (mirror for sells).
# All hours. Stop 1 x ATR, target 2R, closed after 240 min at the latest.
# 2-year test (BTC 1h, Exness data, costs in, entry next candle): picked on year 1 only (+29.8R), year 2 +4.8R,
# about 2.7 trades/week, avg +0.12R, win ~48%, 3 of 4 half-years positive, +24.9R without its 5 best trades,
# positive with +0.05R extra cost, every neighbour setting positive. Listed for BTCUSDm (BIG bot first; SMALL only after BIG proves it).
import numpy as np
import s8850_week3lib as W3

NAME = "S9412-IBS-BTC-H1"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 2.0
MAX_HOLD_MIN = 240
LO, M, SLM, DAYF = 0.1, 2, 1.0, 1


def signals_series(d):
    return np.asarray(W3.ibs_rev(d, LO, M, SLM, DAYF)[0]).astype(np.int8).copy()


def sl_series(d):
    return W3.ibs_rev(d, LO, M, SLM, DAYF)[1]
