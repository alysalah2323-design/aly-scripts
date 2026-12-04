# s8853 - S8853-KeltnerJP-2h-H4: child of S51 Keltner (real winner on JP225). Close breaks out of a slow Keltner channel (EMA 160 +- 2 ATR) in the direction of today's move.
# Weekly batch 4 Dec 2026 for BOT_PAPER (paper first). Trades of 1-4 hours (closed after 240 min at the latest).
# 2-year test (Oct 2024 - Oct 2026, costs included, entry next candle) - JP225: y1 +12.3R / y2 +12.1R. Listed in tested.json for JP225m only.
import salylib as L
import s8801_weeklib as W
import s8850_week3lib as W3

NAME = "S8853-KeltnerJP-2h-H4"
SL_ATR, TP_R = 1.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return W3.keltner_break(d, 2.0, 8, 1.5, 1)[0]


def sl_series(d):
    return W3.keltner_break(d, 2.0, 8, 1.5, 1)[1]
