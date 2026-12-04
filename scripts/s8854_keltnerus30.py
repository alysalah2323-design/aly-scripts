# s8854 - S8854-KeltnerUS30-1h-H4: child of S51 Keltner (real winner on JP225). Close breaks out of a 1-hour-speed Keltner channel (EMA 80 +- 1.5 ATR) in the direction of today's move.
# Weekly batch 4 Dec 2026 for BOT_PAPER (paper first). Trades of 1-4 hours (closed after 240 min at the latest).
# 2-year test (Oct 2024 - Oct 2026, costs included, entry next candle) - US30: y1 +13.6R / y2 +12.3R. Listed in tested.json for US30m only.
import salylib as L
import s8801_weeklib as W
import s8850_week3lib as W3

NAME = "S8854-KeltnerUS30-1h-H4"
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 240


def signals_series(d):
    return W3.keltner_break(d, 1.5, 4, 2.0, 1)[0]


def sl_series(d):
    return W3.keltner_break(d, 1.5, 4, 2.0, 1)[1]
