# S9408-BDG-TDPull-US30: BAD-DAY GUARD (daily batch 16 Dec 2026). US30, 30-minute candles, all hours.
# Idea (s8840 trend_day_pull): on a strong day (price moved 0.4 day-ranges from today's open) the 30m candle dips to EMA20 and closes
# back with the day -> join the day's move. Stop 1 x ATR, target 1.5R, closed after 240 min at the latest.
# Runs in the BIG bot ONLY on bad days (after the 4th losing trade of the day) - the bot's guard logic does that.
# Test on those bad days (US30 data Sep 2025 - Oct 2026, costs in): first half 42 trades +20.1R, second half 40 trades +8.4R,
# avg +0.35R, all 4 quarters positive, +21R without its 5 best trades, neighbour settings positive; signal checked bar-by-bar = no repaint.
import numpy as np
import s8840_week2lib as W2

NAME = "S9408-BDG-TDPull-US30"
TF_MIN = 30
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 240
SLM, K = 1.0, 0.4


def signals_series(d):
    n = len(d["close"])
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("US30"):
        return np.zeros(n, np.int8)
    return np.asarray(W2.trend_day_pull(d, K, SLM)[0]).astype(np.int8)


def sl_series(d):
    return W2.trend_day_pull(d, K, SLM)[1]
