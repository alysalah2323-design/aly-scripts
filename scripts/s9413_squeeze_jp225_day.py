# s9413 - S9413-Squeeze-JP225-Day: MEDIUM script (daily batch 18 Dec 2026; BTC had no medium passer -> filled from JP225).
# 15-minute squeeze: Bollinger bands inside the Keltner channel (30 candles, 1.75 ATR) for 3+ candles, then a close
# outside the Bollinger band -> go with it. ONLY trades that start 02:00-14:00 Cairo.
# Stop 1 x ATR, target 2R, closed after 120 min at the latest.
# 2-year test (JP225 15m, Exness data, costs in, entry next candle): picked on year 1 only (+20.1R), year 2 +3.8R,
# about 3.2 trades/week, avg +0.12R, win ~52%, 3 of 4 half-years positive, +14.2R without its 5 best trades,
# positive with +0.05R extra cost, every neighbour setting positive. Listed for JP225m (BIG bot first; SMALL only after BIG proves it).
import datetime as _dt
import numpy as np
import s8801_weeklib as W
try:
    from zoneinfo import ZoneInfo as _ZI
    _CAI = _ZI("Africa/Cairo")
except Exception:
    _CAI = _dt.timezone(_dt.timedelta(hours=2))

NAME = "S9413-Squeeze-JP225-Day"
TF_MIN = 15
SL_ATR, TP_R = 1.0, 2.0
MAX_HOLD_MIN = 120
H0, H1 = 2, 14           # Cairo hours when a new trade may start (entry = next candle open)
N, KC = 30, 1.75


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
    s = np.asarray(W.squeeze_release(d, N, KC)[0]).astype(np.int8).copy()
    return _hours_ok(d, s)


def sl_series(d):
    return W.squeeze_release(d, N, KC)[1]
