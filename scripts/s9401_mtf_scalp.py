# s9401 - S9401-ALY-MTF-Scalp: MTF family (Aly 15 Dec 2026) - scalp - very short trades (minutes).
# Frames: entry M1 / confirm M5 / trend M15. Trend + confirm agree, then the first M1 candle that turns the same way = entry.
# Choppy M1 (Choppiness 14 > 61.8) -> no trade. Stop = nearest M1 swing (+0.1 ATR). Target = TP_R x stop, taken only when the
# nearest M1 swing on the other side is at least that far. All assets. Goes straight to the BIG bot at full lot (tested_big.json);
# no 2-year gate (Aly). Logic in s9400_mtflib.py.
import s9400_mtflib as X

NAME = "S9401-ALY-MTF-Scalp"
TF_MIN = 1
SL_ATR, TP_R = 1.0, 1.0
MAX_HOLD_MIN = 120
FRAMES = ("M1", "M5", "M15")


def signals_series(d):
    return X.script_series(d, *FRAMES, TP_R)[0]


def sl_series(d):
    return X.script_series(d, *FRAMES, TP_R)[1]
