# s8852 - S8852-KSTGold-1h-H4: child of S136 KST (real winner on BTC 4h). Know Sure Thing (1-hour speed) crosses its signal line in the direction of today's move.
# Weekly batch 4 Dec 2026 for BOT_PAPER (paper first). Trades of 1-4 hours (closed after 240 min at the latest).
# 2-year test (Oct 2024 - Oct 2026, costs included, entry next candle) - gold: y1 +15.9R / y2 +13.7R. Listed in tested.json for XAUUSDm only.
import salylib as L
import s8801_weeklib as W
import s8850_week3lib as W3

NAME = "S8852-KSTGold-1h-H4"
SL_ATR, TP_R = 1.0, 1.5
MAX_HOLD_MIN = 240


def signals_series(d):
    return W3.kst_cross(d, 4, 1.5, 1)[0]


def sl_series(d):
    return W3.kst_cross(d, 4, 1.5, 1)[1]
