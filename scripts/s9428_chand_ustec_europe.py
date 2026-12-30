# s9428 - S9428-Chand-USTEC-Europe: SLOW script (daily batch 27 Dec 2026, started early 26 Dec; all-assets mode; idea from the 25 Dec weekly factory S9704).
# 1-hour chandelier-stop flip (trend turns) on Nasdaq, European hours only.
# Only trades that start 08:00-16:00 Cairo (UTC+2). Target 3.0R, closed after 480 min at the latest.
# 2-year test (USTEC 1h, Exness data, costs in): year 1 +17.7R, year 2 +19.0R, all 4 quarters +, ~1.8 trades/week, avg +0.32R, luck checks passed (neighbours stop 0.6/1.0, target 2.5, hours 7-15/9-17/8-20 all +, without top 5 +, +0.05R cost +, no repaint).
# 5 years (2021-2026): +9R (2023-24 weak, 2025-26 strong). Typical trade ~7 h.
# Listed for USTECm (BIG bot first; SMALL after 4 trades in BIG - fast proof). Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9428-Chand-USTEC-Europe"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 8, 16
STOP_K = 0.75          # stop = 0.75 x the factory script's stop (tested 0.6 / 1.0 neighbours, both positive)


def _sig(d):
    return X.chandelier_flip(d, 22, 3.0, 2.0)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_sig(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("USTEC"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return STOP_K * np.asarray(_sig(d)[1], dtype=float)
