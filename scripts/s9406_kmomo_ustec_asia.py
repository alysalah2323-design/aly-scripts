# s9406 - S9406-KMomo-USTEC-Asia: FAST script (daily batch 16 Dec 2026). Child of the weekly-batch Keltner-momentum idea (s8840 keltner_momo):
# 15-minute close beyond EMA20 +- 1.5 ATR while EMA50 is rising (falling) -> go with it; ONLY trades that start 00:00-08:00 Cairo.
# Stop 1 x ATR, target 2R, closed after 120 min at the latest (typical trade ~75 min).
# Test (USTEC 15m, Sep 2025 - Dec 2026 = all USTEC data we have, costs in, entry next candle): 433 trades (6.8/week), avg +0.113R,
# first half +25.0R / second half +23.9R, all 4 quarters positive, +39R without its 5 best trades, +27R with +0.05R extra cost,
# neighbour settings positive. Listed in tested_big.json for USTECm only (BIG bot first; SMALL only after it proves itself in BIG).
import datetime as _dt
import numpy as np
import s8840_week2lib as W2
try:
    from zoneinfo import ZoneInfo as _ZI
    _CAI = _ZI("Africa/Cairo")
except Exception:
    _CAI = _dt.timezone(_dt.timedelta(hours=2))

NAME = "S9406-KMomo-USTEC-Asia"
TF_MIN = 15
SL_ATR, TP_R = 1.0, 2.0
MAX_HOLD_MIN = 120
H0, H1 = 0, 8            # Cairo hours when a new trade may start (entry = next candle open)
SLM, K = 1.0, 1.5


def _hours_ok(d, s):
    t = d.get("time")
    if t is None:                      # no candle times -> cannot check the hours -> no trade (safe)
        return np.zeros_like(s)
    t = np.asarray(t, dtype="int64")
    tf = int(d.get("tf", TF_MIN) or TF_MIN)
    for i in np.nonzero(s)[0]:
        h = _dt.datetime.fromtimestamp(int(t[i]) + tf * 60, _CAI).hour
        if not (H0 <= h < H1):
            s[i] = 0
    return s


def signals_series(d):
    s = np.asarray(W2.keltner_momo(d, SLM, K)[0]).astype(np.int8).copy()
    return _hours_ok(d, s)


def sl_series(d):
    return W2.keltner_momo(d, SLM, K)[1]
