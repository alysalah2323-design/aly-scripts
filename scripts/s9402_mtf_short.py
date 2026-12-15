# s9402 - S9402-ALY-MTF-Short: MTF family (Aly 15 Dec 2026) - short trades (up to ~4 hours).
# Frames: entry M5 / confirm M15 / trend H1. Trend + confirm agree, then the first M5 candle that turns the same way = entry.
# Choppy M5 (Choppiness 14 > 61.8) -> no trade. Stop = nearest M5 swing (+0.1 ATR). Target = TP_R x stop, taken only when the
# nearest M5 swing on the other side is at least that far. All assets. Goes straight to the BIG bot at full lot (tested_big.json);
# no 2-year gate (Aly). Logic in s9400_mtflib.py.
import s9400_mtflib as X

NAME = "S9402-ALY-MTF-Short"
TF_MIN = 1
SL_ATR, TP_R = 1.0, 1.0
MAX_HOLD_MIN = 240
FRAMES = ("M5", "M15", "H1")


def signals_series(d):
    return X.script_series(d, *FRAMES, TP_R)[0]


def sl_series(d):
    return X.script_series(d, *FRAMES, TP_R)[1]
