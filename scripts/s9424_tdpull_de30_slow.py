# s9424 - S9424-TDPull-DE30-Slow: SLOW script (daily batch 24 Dec 2026, third script; gold/BTC dry on the 5-year filter -> DE30).
# Trend-day pullback on 1h candles: day already moved 0.2 day-ranges from its open, candle dips to EMA20 and closes back with the day.
# All hours. Stop 1.5 x ATR, target 3.0R, closed after 480 min at the latest.
# 2-year test (DE30 1h, Exness data, costs in, entry next candle): first year +9.7R, second year +11.0R, about 2.9 trades/week,
# avg +0.11R, 3 of 4 quarters positive, positive without top 5, + with +0.05R cost, neighbours positive, no repaint.
# 5 years (2021-2026): +16R (2021-23 negative, 2024-26 positive). Typical trade ~5 h. Listed for DE30m (BIG first; SMALL only after BIG proves it).
import numpy as np
import s8840_week2lib as W2

NAME = "S9424-TDPull-DE30-Slow"
TF_MIN = 60
SL_ATR, TP_R = 1.0, 3.0
MAX_HOLD_MIN = 480
SLM, K = 1.5, 0.2


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(W2.trend_day_pull(d, K, SLM)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("DE30"):
        return np.zeros_like(s)
    return s


def sl_series(d):
    return W2.trend_day_pull(d, K, SLM)[1]
