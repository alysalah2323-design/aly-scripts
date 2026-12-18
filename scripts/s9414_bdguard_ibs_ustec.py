# S9414-BDG-IBS-USTEC: BAD-DAY GUARD (daily batch 18 Dec 2026; the BTC guard pick failed the 5-year check -> USTEC). USTEC, 1-hour candles, all hours.
# Idea (s8850 ibs_rev): the candle closes near its low (IBS <= 0.10) in the day's direction -> go with the day (mirror for sells).
# Stop 1 x ATR, target 3R, closed after 240 min at the latest.
# Runs in the BIG bot ONLY on bad days (after the 4th losing trade of the day) - the bot's guard logic does that.
# Test on those bad days (USTEC 2 years, costs in): picked on the first half (45 trades +12.8R), second half 43 trades +5.0R,
# avg +0.20R, 3 of 4 quarters positive, positive without its 5 best trades, every neighbour setting positive; checked bar-by-bar = no repaint.
# 5 years ALL days (HistData): -9.6R (bad days alone can't be found in 5-year data) - the guard judge turns it OFF if it loses live.
import numpy as np
import s8850_week3lib as W3

NAME = "S9414-BDG-IBS-USTEC"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 3.0
MAX_HOLD_MIN = 240
LO, M, SLM, DAYF = 0.1, 1, 1.0, 1


def signals_series(d):
    n = len(d["close"])
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("USTEC"):
        return np.zeros(n, np.int8)
    return np.asarray(W3.ibs_rev(d, LO, M, SLM, DAYF)[0]).astype(np.int8)


def sl_series(d):
    return W3.ibs_rev(d, LO, M, SLM, DAYF)[1]
