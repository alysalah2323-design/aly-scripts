# S9411-BDG-KST-Gold: BAD-DAY GUARD (daily batch 17 Dec 2026, asset of the day = gold). Gold, 1-hour candles, all hours.
# Idea (s8850 kst_cross, the S136 "Know Sure Thing" momentum line crossing its signal line, with the day filter on).
# Stop 1 x ATR, target 3R, closed after 240 min at the latest.
# Runs in the BIG bot ONLY on bad days (after the 4th losing trade of the day) - the bot's guard logic does that.
# Test on those bad days (gold 2 years, costs in): picked on the first half (27 trades +9.8R), second half 72 trades +8.9R,
# avg +0.19R, ALL 4 quarters positive, positive without its 5 best trades, every neighbour setting positive; checked bar-by-bar = no repaint.
import numpy as np
import s8850_week3lib as W3

NAME = "S9411-BDG-KST-Gold"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 3.0
MAX_HOLD_MIN = 240
M, SLM, DAYF = 1, 1.0, 1


def signals_series(d):
    n = len(d["close"])
    sym = str(d.get("symbol", "") or "").upper()
    if sym and not sym.startswith("XAUUSD"):
        return np.zeros(n, np.int8)
    return np.asarray(W3.kst_cross(d, M, SLM, DAYF)[0]).astype(np.int8)


def sl_series(d):
    return W3.kst_cross(d, M, SLM, DAYF)[1]
