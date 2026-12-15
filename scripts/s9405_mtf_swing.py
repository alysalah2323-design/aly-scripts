# s9405 - S9405-ALY-MTF-Swing: MTF family (Aly 15 Dec 2026) - swing trades (up to 1 day).
# Frames: entry H1 / confirm H4 / trend D1. Trend + confirm agree, then the first H1 candle that turns the same way = entry.
# Choppy H1 (Choppiness 14 > 61.8) -> no trade. Stop = nearest H1 swing (+0.1 ATR). Target = TP_R x stop, taken only when the
# nearest H1 swing on the other side is at least that far. All assets. Goes straight to the BIG bot at full lot (tested_big.json);
# no 2-year gate (Aly). Logic in s9400_mtflib.py.
import s9400_mtflib as X

NAME = "S9405-ALY-MTF-Swing"
TF_MIN = 15
SL_ATR, TP_R = 1.0, 1.0
MAX_HOLD_MIN = 1440
FRAMES = ("H1", "H4", "D1")


def signals_series(d):
    return X.script_series(d, *FRAMES, TP_R)[0]


def sl_series(d):
    return X.script_series(d, *FRAMES, TP_R)[1]
