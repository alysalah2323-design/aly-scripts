# s9437 - S9437-VA80-US500-Morning: SLOW script (29 Dec 2026, from the Exness 5-year search; idea = weekly factory S9716 80% rule, on 30-minute candles).
# Market-profile 80% rule: the day opens outside yesterday's value area, 2 closes back inside -> trade toward the other side.
# Only trades that start 09:00-12:00 Cairo (UTC+2, inside SMALL open hours). Stop = 1.5x the factory stop. Target 3.0R, closed after 480 min at the latest.
# Exness own data 2021-2026 (today's spread): n 56 (~1 a month), avg +0.34R, +19R, every year >= 0 (2021 +4, 2022 +2, 2023 0, 2024 +5, 2025 +4, 2026 +4);
# neighbours: hours 08-12 +20R, target 2.0 +17R, 1.5 +13R. Bot data (Nov 2025 - Dec 2026): 11 trades +4.8R, avg +0.43R. Typical trade ~4-5 h.
# RARE script (about 1 trade a month) - Aly agreed 29 Dec to try it in BIG anyway. Listed for US500m. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9437-VA80-US500-Morning"
TF_MIN = 30
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 9, 12
K = 1.5


def _raw(d):
    return X.va80(d, 1.5)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("US500"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return K * np.asarray(_raw(d)[1], float)
