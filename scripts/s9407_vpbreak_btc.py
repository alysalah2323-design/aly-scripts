# s9407 - S9407-VPBreak-BTC: MEDIUM script (daily batch 16 Dec 2026). Volume-profile break (s8801 vp_break_hold): 2 closes in a row
# above yesterday's value area high (below the value area low) after being inside -> trade the break. 30-minute candles,
# ONLY trades that start 08:00-20:00 Cairo. Stop beyond the break candles, target 3R, closed after 240 min at the latest (typical ~3.5 h).
# 2-year test (BTC 30m, Oct 2024 - Dec 2026, costs in, entry next candle): first year +28.9R / second year +35.0R, avg +0.11R,
# about 5 trades/week, 3 of 4 half-years positive, +49R without its 5 best trades, positive with +0.05R extra cost, neighbour settings positive.
# Listed in tested_big.json for BTCUSDm only (BIG bot first; SMALL only after it proves itself in BIG).
import datetime as _dt
import numpy as np
import s8801_weeklib as W
try:
    from zoneinfo import ZoneInfo as _ZI
    _CAI = _ZI("Africa/Cairo")
except Exception:
    _CAI = _dt.timezone(_dt.timedelta(hours=2))

NAME = "S9407-VPBreak-BTC"
TF_MIN = 30
SL_ATR, TP_R = 1.0, 3.0
MAX_HOLD_MIN = 240
H0, H1 = 8, 20           # Cairo hours when a new trade may start (entry = next candle open)
K = 2


def _raw(d):
    P, H, Lo = W.prev_day_profile(d)
    return W.vp_break_hold(d, P, H, Lo, K)


def signals_series(d):
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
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


def sl_series(d):
    return _raw(d)[1]
