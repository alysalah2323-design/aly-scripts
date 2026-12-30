# s9449 - S9449-DevPOC-US30-SmallHours: SLOW script (daily batch, built 31 Dec 01:10 - Aly: at least 2 trades a week, non-gold). Idea = developing value-area POC shift (factory S9734, same idea as S9441 but 1-hour candles and all SMALL hours), on 1-hour candles.
# Only trades that start 00:00-12:00 or 16:00-20:00 Cairo (UTC+2, all SMALL open hours). Stop = 1.0x the factory stop. Target 3.0R, closed after 480 min at the latest.
# 2y n224 (3.5/wk) avg +0.08R +18.2R, median trade ~8h (most end at the 480-min time exit); Exness 6y +21.2R (21:-11 22:-12 23:+7 24:+7 25:+18 26:+12); all neighbours +. Overlap: 14% with S9441, <=8% with other US30 scripts.
# Luck checks on 2y: both halves +, still + without the best 5 trades, still + with +0.05R extra cost. Listed for US30. Logic in s9700_slowlib.py.
import numpy as np
import s9700_slowlib as X

NAME = "S9449-DevPOC-US30-SmallHours"
TF_MIN = 60
TP_R = 3.0
SL_ATR = 1.0   # 30 Dec fix: the bots\' adapter reads SL_ATR before sl_series (missing = every signal errored); the stop still comes from sl_series
MAX_HOLD_MIN = 480
H0, H1 = 0, 12   # plus 16-20 (all SMALL open hours)
K = 1.0


def _raw(d):
    return X.dev_poc_shift(d, 4, 1.5)


def signals_series(d):
    sym = str(d.get("symbol", "") or "").upper()
    s = np.asarray(_raw(d)[0]).astype(np.int8).copy()
    if sym and not sym.startswith("US30"):
        return np.zeros_like(s)
    t = d.get("time")
    if t is not None:
        tf = int(d.get("tf", TF_MIN) or TF_MIN)
        h = ((np.asarray(t, dtype="int64") + tf * 60 + 7200) // 3600) % 24
        s[((h >= 12) & (h < 16)) | (h >= 20)] = 0      # trades only 00-12 and 16-20 Cairo
    return s


def sl_series(d):
    return K * np.asarray(_raw(d)[1], float)
