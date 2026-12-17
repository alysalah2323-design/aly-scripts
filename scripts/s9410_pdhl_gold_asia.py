# s9410 - S9410-PDHL-Gold-Asia: LONG script (daily batch 17 Dec 2026, asset of the day = gold).
# 30-minute close breaks yesterday's high (low) for the first time while today is up (down) from its open -> go with the break.
# ONLY trades that start 00:00-08:00 Cairo. Stop 1 x ATR, target 1.5R, closed after 240 min at the latest (typical trade ~45 min, some run 4h).
# 2-year test (gold 30m, Exness data, costs in, entry next candle): picked on year 1 only (+18.2R), year 2 +34.5R,
# about 2.7 trades/week, avg +0.18R, win ~49%, ALL 4 half-years positive, +45R without its 5 best trades,
# positive with +0.05R extra cost, every neighbour setting positive. Listed for XAUUSDm (BIG bot first; SMALL only after BIG proves it).
import datetime as _dt
import numpy as np
import s8840_week2lib as W2
try:
    from zoneinfo import ZoneInfo as _ZI
    _CAI = _ZI("Africa/Cairo")
except Exception:
    _CAI = _dt.timezone(_dt.timedelta(hours=2))

NAME = "S9410-PDHL-Gold-Asia"
TF_MIN = 30
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 240
H0, H1 = 0, 8            # Cairo hours when a new trade may start (entry = next candle open)
SLM = 1.0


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
    s = np.asarray(W2.pdhl_break_day(d, SLM)[0]).astype(np.int8).copy()
    return _hours_ok(d, s)


def sl_series(d):
    return W2.pdhl_break_day(d, SLM)[1]
