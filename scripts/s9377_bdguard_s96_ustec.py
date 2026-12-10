# S9377-BDG-S96-USTEC: BAD-DAY GUARD (10 Dec 2026). Original: S96-TrendMagic on USTEC, 60-minute candles, ONLY entries 08:00-14:00 Cairo (its tested London hours).
# 2-year test on bad days (after the 4th losing trade of the day), inside these hours: wins both years; signal checked bar-by-bar = no repaint.
# Runs in the main BOT only after the bad-day losers count. Signals, stop and target from the original script.
import datetime as _dt
import numpy as np
import s9360_bdguardlib as BG
try:
    from zoneinfo import ZoneInfo as _ZI
    _CAI = _ZI("Africa/Cairo")
except Exception:
    _CAI = _dt.timezone(_dt.timedelta(hours=2))

try:                                   # import the original by its file name (same module the main bot already uses -> shared numba cache)
    import s96_trendmagic as _O
    if getattr(_O, "NAME", "") != "S96-TrendMagic":
        raise ImportError("not the expected original")

    def _raw(d, _o=_O):
        n = len(d["close"])
        sym = str(d.get("symbol", "") or "").upper()
        if sym and not sym.startswith("USTEC"):
            return np.zeros(n, np.int8)
        return np.nan_to_num(np.asarray(_o.signals_series(d), float)).astype(np.int8)
    _sl = (lambda d: _O.sl_series(d)) if hasattr(_O, "sl_series") else None
except Exception:
    _O, _raw, _sl = BG.make("S96-TrendMagic", "USTEC")
NAME = "S9377-BDG-S96-USTEC"
TF_MIN = 60
H0, H1 = 8, 14          # Cairo hours when a new trade may start (entry = next candle open)
SL_ATR = float(getattr(_O, "SL_ATR", 1.0)) if _O else 1.0
TP_R = float(getattr(_O, "TP_R", 1.5)) if _O else 1.5
MAX_HOLD_MIN = int(getattr(_O, "MAX_HOLD_MIN", 240) or 240) if _O else 240
ORIGINAL_FOUND = _O is not None
if _sl is not None:
    sl_series = _sl


def signals_series(d):
    s = np.asarray(_raw(d)).copy()
    t = d.get("time")
    if len(s) == 0:
        return s
    if t is None:                      # no candle times -> cannot check the hours -> no trade (safe)
        return np.zeros_like(s)
    t = np.asarray(t, dtype="int64")
    for i in np.nonzero(s)[0]:
        h = _dt.datetime.fromtimestamp(int(t[i]) + TF_MIN * 60, _CAI).hour
        if not (H0 <= h < H1):
            s[i] = 0
    return s
