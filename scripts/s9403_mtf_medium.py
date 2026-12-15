# s9403 - S9403-ALY-MTF-Medium: MTF family (Aly 15 Dec 2026) - medium trades (hours).
# Frames: entry M15 / confirm H1 / trend H4. Trend + confirm agree, then the first M15 candle that turns the same way = entry.
# Choppy M15 (Choppiness 14 > 61.8) -> no trade. Stop = nearest M15 swing (+0.1 ATR). Target = TP_R x stop, taken only when the
# nearest M15 swing on the other side is at least that far. All assets. Goes straight to the BIG bot at full lot (tested_big.json);
# no 2-year gate (Aly). Logic in s9400_mtflib.py.
import s9400_mtflib as X

NAME = "S9403-ALY-MTF-Medium"
TF_MIN = 15
SL_ATR, TP_R = 1.0, 1.0
MAX_HOLD_MIN = 480
FRAMES = ("M15", "H1", "H4")


def signals_series(d):
    return X.script_series(d, *FRAMES, TP_R)[0]


def sl_series(d):
    return X.script_series(d, *FRAMES, TP_R)[1]
