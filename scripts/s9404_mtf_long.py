# s9404 - S9404-ALY-MTF-Long: MTF family (Aly 15 Dec 2026) - longer trades (up to ~12 hours).
# Frames: entry M30 / confirm H1 / trend H4. Trend + confirm agree, then the first M30 candle that turns the same way = entry.
# Choppy M30 (Choppiness 14 > 61.8) -> no trade. Stop = nearest M30 swing (+0.1 ATR). Target = TP_R x stop, taken only when the
# nearest M30 swing on the other side is at least that far. All assets. Goes straight to the BIG bot at full lot (tested_big.json);
# no 2-year gate (Aly). Logic in s9400_mtflib.py.
import s9400_mtflib as X

NAME = "S9404-ALY-MTF-Long"
TF_MIN = 15
SL_ATR, TP_R = 1.0, 1.0
MAX_HOLD_MIN = 720
FRAMES = ("M30", "H1", "H4")


def signals_series(d):
    return X.script_series(d, *FRAMES, TP_R)[0]


def sl_series(d):
    return X.script_series(d, *FRAMES, TP_R)[1]
