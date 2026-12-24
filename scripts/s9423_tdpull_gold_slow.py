# s9423 - S9423-TDPull-Gold-Slow: SLOW script (daily batch 24 Dec 2026, GOLD focus). BIG BOT ONLY (gold "recent years" trial, Aly 24 Dec):
# passed the 2-year test and all luck checks, and 2024 / 2025 / 2026 are all positive, but the full 5 years lose (-14R: 2022 -25R, 2023 -36R,
# gold ranged then). So it is in tested_big.json only, NOT in small_ok.json - it can reach SMALL only after passing the full 5-year test.
# Trend-day pullback: on a day that already moved 0.2 day-ranges from its open, the 30m candle dips to the EMA20 and closes back
# with the day -> join the day's move. ONLY trades that start 08:00-16:00 Cairo (UTC+2). Stop 2.0 x ATR, target 2.0R, max 480 min.
# 2-year test (gold 30m, Exness data, costs in, entry next candle): first year +27.3R, second year +10.4R, about 2.6 trades/week,
# avg +0.13R, 3 of 4 quarters positive, positive without top 5, + with +0.05R cost, no repaint. Typical trade ~5.4 h.
import numpy as np
import s8840_week2lib as W2

NAME = "S9423-TDPull-Gold-Slow"
TF_MIN = 30
SL_ATR, TP_R = 1.0, 2.0
MAX_HOLD_MIN = 480
SLM, K = 2.0, 0.2
H0, H1 = 8, 16


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(W2.trend_day_pull(d, K, SLM)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("XAUUSD"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[(h < H0) | (h >= H1)] = 0
    return s


def sl_series(d):
    return W2.trend_day_pull(d, K, SLM)[1]
