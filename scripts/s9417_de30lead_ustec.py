# s9417 - S9417-DE30Lead-USTEC: SLOW script (daily batch 22 Dec 2026, Aly's "outside the box" idea: Germany leads Nasdaq).
# At 13:00 UTC (15:00 Cairo in winter): if DE30 moved >= 0.3 x its 14-day average daily range between 07:00 and 13:00 UTC
# (Europe's morning), trade USTEC in the SAME direction. Stop = 0.25 x USTEC's 14-day average daily range,
# no fixed target (TP_R 8 = practically none), closed after 360 min (19:00 UTC) at the latest. Mon-Fri only.
# Control: USTEC's own morning move gives nothing (avg 0.00R) - the signal really comes from Germany.
# 5-year test (2021-2026, 1-minute data, spread in): 691 trades (~2.3/week), win 36%, avg +0.16R, years +3/+22/-3/+20/+35/+34R,
# all 4 quarters positive, +73R without its 5 best trades, + with +0.05R cost, every neighbour setting positive;
# picked on 2021-23 only -> 2024-26 still positive (all 24 settings tried positive in 2024-26).
# Needs DE30 candles: the bot passes only USTEC, so live it reads DE30m M15 straight from MetaTrader5 (read-only).
# Listed for USTECm (BIG bot first; SMALL only after BIG proves it).
import numpy as np

NAME = "S9417-DE30Lead-USTEC"
TF_MIN = 15
SL_ATR, TP_R = 1.0, 8.0
MAX_HOLD_MIN = 360
LEAD_SYM = "DE30m"
L0, L1 = 7, 13          # UTC hours: DE30 move from the 07:00 open to the 13:00 open; USTEC entry at 13:00
THR, SLF, DAYS = 0.3, 0.25, 14


def _lead_bars(d):
    if d.get("lead") is not None:                       # backtest passes DE30 candles here
        return d["lead"]
    try:
        import MetaTrader5 as mt5
        mt5.symbol_select(LEAD_SYM, True)
        r = mt5.copy_rates_from_pos(LEAD_SYM, mt5.TIMEFRAME_M15, 0, 3000)
        if r is None or len(r) < 500:
            return None
        return {"time": r["time"].astype("int64"), "open": r["open"].astype(float),
                "high": r["high"].astype(float), "low": r["low"].astype(float), "close": r["close"].astype(float)}
    except Exception:
        return None


def _adr(t, h, l, day0):
    m = (t >= day0 - DAYS * 86400) & (t < day0)
    if m.sum() < 200:
        return np.nan
    dd = t[m] // 86400
    u, inv = np.unique(dd, return_inverse=True)
    hi = np.full(len(u), -np.inf); lo = np.full(len(u), np.inf)
    np.maximum.at(hi, inv, h[m]); np.minimum.at(lo, inv, l[m])
    return float(np.mean(hi - lo))


def _open_at(b, ts):
    i = np.searchsorted(b["time"], ts)
    if i >= len(b["time"]) or b["time"][i] - ts > 900:
        return np.nan
    return float(b["open"][i])


def _calc(d, last_only=True):
    t = np.asarray(d["time"], dtype="int64"); n = len(t)
    tf = int(d.get("tf", TF_MIN) or TF_MIN)
    s = np.zeros(n, np.int8); sl = np.full(n, np.nan)
    sym = str(d.get("symbol", "") or "").upper()
    if n == 0 or (sym and not sym.startswith("USTEC")):
        return s, sl
    ent = t + tf * 60                                    # entry = next candle open
    cand = np.flatnonzero((ent % 86400) == L1 * 3600)
    if last_only:
        cand = cand[cand == n - 1]
    if len(cand) == 0:
        return s, sl
    lb = _lead_bars(d)
    if lb is None:
        return s, sl
    lt = np.asarray(lb["time"], dtype="int64")
    h = np.asarray(d["high"], float); l = np.asarray(d["low"], float)
    for i in cand:
        day0 = int(ent[i] // 86400 * 86400)
        if ((day0 // 86400) + 4) % 7 >= 5:               # Sat / Sun
            continue
        a = _open_at(lb, day0 + L0 * 3600)
        j = np.searchsorted(lt, day0 + L1 * 3600)        # DE30 price at 13:00 = close of the candle before
        if j == 0 or not np.isfinite(a) or day0 + L1 * 3600 - lt[j - 1] > 1800:
            continue
        b = float(lb["close"][j - 1])
        ra = _adr(lt, np.asarray(lb["high"], float), np.asarray(lb["low"], float), day0)
        rg = _adr(t, h, l, day0)
        if not (np.isfinite(ra) and np.isfinite(rg)) or ra <= 0 or rg <= 0:
            continue
        mv = (b - a) / ra
        if abs(mv) >= THR:
            s[i] = 1 if mv > 0 else -1
            sl[i] = SLF * rg
    return s, sl


def signals_series(d):
    return _calc(d, last_only=not bool(d.get("full")))[0]


def sl_series(d):
    return _calc(d, last_only=not bool(d.get("full")))[1]
