# S9375-BDG-F7034-GBPUSD: BAD-DAY GUARD (9 Dec 2026) = the S93xx F7033 guard on GBPUSD, using F7034-PivotSourceFast
# (same signals as F7033-PivotSource, checked on 2 years of M15 data, about 40x faster - the old one froze the bots).
# Runs in the main BOT / BOT_GROUP only on a bad day. ALL hours. Signals, stop and target from the original script.
import s9360_bdguardlib as BG

_O, signals_series, _sl = BG.make("F7034-PivotSourceFast", "GBPUSD")
NAME = "S9375-BDG-F7034-GBPUSD"
TF_MIN = 15
SL_ATR = float(getattr(_O, "SL_ATR", 1.0)) if _O else 1.0
TP_R = float(getattr(_O, "TP_R", 1.5)) if _O else 1.5
MAX_HOLD_MIN = int(getattr(_O, "MAX_HOLD_MIN", 240) or 240) if _O else 240
ORIGINAL_FOUND = _O is not None
if _sl is not None:
    sl_series = _sl
