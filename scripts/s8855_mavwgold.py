# s8855 - S8855-MavWGold-H4: child of S97 MavilimW (real winner on USTEC). MavilimW line turns up (down) while today is up (down).
# Weekly batch 4 Dec 2026 for BOT_PAPER (paper first). Trades of 1-4 hours (closed after 240 min at the latest).
# 2-year test (Oct 2024 - Oct 2026, costs included, entry next candle) - gold: y1 +7.4R / y2 +6.1R. Listed in tested.json for XAUUSDm only.
import salylib as L
import s8801_weeklib as W
import s8850_week3lib as W3

NAME = "S8855-MavWGold-H4"
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 240


def signals_series(d):
    return W3.mavw_turn(d, 1, 2.0, 1)[0]


def sl_series(d):
    return W3.mavw_turn(d, 1, 2.0, 1)[1]
