# S9369-BDG-S8620-USTEC: BAD-DAY GUARD (8 Dec 2026). Original: S8620-Whale-NY-b10-h45-tp3 on USTEC, ALL hours (no time window), 60-minute candles.
# Runs in the main BOT / BOT_GROUP only after the bad-day losers count. Signals, stop and target from the original script.
import s9360_bdguardlib as BG

_O, signals_series, _sl = BG.make("S8620-Whale-NY-b10-h45-tp3", "USTEC")
NAME = "S9369-BDG-S8620-USTEC"
TF_MIN = 60
SL_ATR = float(getattr(_O, "SL_ATR", 1.0)) if _O else 1.0
TP_R = float(getattr(_O, "TP_R", 1.5)) if _O else 1.5
MAX_HOLD_MIN = int(getattr(_O, "MAX_HOLD_MIN", 240) or 240) if _O else 240
ORIGINAL_FOUND = _O is not None
if _sl is not None:
    sl_series = _sl
