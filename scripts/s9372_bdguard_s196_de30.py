# S9372-BDG-S196-DE30: BAD-DAY GUARD (8 Dec 2026). Original: S196-IchimokuTK on DE30, ALL hours (no time window), 60-minute candles.
# Runs in the main BOT / BOT_GROUP only after the bad-day losers count. Signals, stop and target from the original script.
import s9360_bdguardlib as BG

_O, signals_series, _sl = BG.make("S196-IchimokuTK", "DE30")
NAME = "S9372-BDG-S196-DE30"
TF_MIN = 60
SL_ATR = float(getattr(_O, "SL_ATR", 1.0)) if _O else 1.0
TP_R = float(getattr(_O, "TP_R", 1.5)) if _O else 1.5
MAX_HOLD_MIN = int(getattr(_O, "MAX_HOLD_MIN", 240) or 240) if _O else 240
ORIGINAL_FOUND = _O is not None
if _sl is not None:
    sl_series = _sl
