# s8851 - S8851-IBSGold-2h-H4: child of S310 IBS (real winner on BTC). Price closes near the bottom of the last 2 hours' range while above the slow EMA and today is up (sell = mirror).
# Weekly batch 4 Dec 2026 for BOT_PAPER (paper first). Trades of 1-4 hours (closed after 240 min at the latest).
# 2-year test (Oct 2024 - Oct 2026, costs included, entry next candle) - gold: y1 +38.7R / y2 +16.4R. Listed in tested.json for XAUUSDm only.
import salylib as L
import s8801_weeklib as W
import s8850_week3lib as W3

NAME = "S8851-IBSGold-2h-H4"
SL_ATR, TP_R = 1.0, 2.0
MAX_HOLD_MIN = 240


def signals_series(d):
    return W3.ibs_rev(d, 0.15, 8, 2.0, 1)[0]


def sl_series(d):
    return W3.ibs_rev(d, 0.15, 8, 2.0, 1)[1]
