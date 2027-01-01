# s9896_structlib.py - helpers for the extra batch #5 (1 Jan 2027): MEDIUM 2-4 h / SLOW 4-8 h, no scalps, no guards.
# Built like the 4 ideas that survived the Exness 2021-2026 audit (Camarilla break, CCI trend break, day-fib pullback,
# new closing high in a rising EMA): daily / weekly structure levels (Camarilla H3/H4/H5, floor and weekly pivots, prior-day
# and prior-2-day range, prior-day midpoint) broken or retested, oscillator breaks (CCI, Fisher, RSI14, Williams %R) inside
# a slow EMA trend, and n-bar closing-high continuation. Aimed to fire 2-4+ times a week per asset.
# Levels come from COMPLETED days / weeks only. Only numpy + salylib + older helper libs. Not a script (name ends in "lib").
# Every helper uses ONLY past/current candles: a signal on candle i never changes when later candles arrive.
import numpy as np
import salylib as L
import s8801_weeklib as W
import s9700_slowlib as X
import s9741_swinglib as SW
import s9785_swing2lib as S2

base = W.base
out = X.out
S = L._shift
ema = SW.ema
sma = SW.sma
nz = SW.nz
_days = SW._days
_prev_day_hlc = S2._prev_day_hlc


def _trend(c, n):
    """+1 / -1 / 0: close above a rising EMA(n) / below a falling one (n=0 -> always allowed both ways)."""
    if not n:
        return np.ones(len(c), bool), np.ones(len(c), bool)
    e = ema(c, n)
    with np.errstate(invalid="ignore"):
        return (c > e) & (e > S(e, 5)), (c < e) & (e < S(e, 5))


def _periods(t, week):
    mod, day, st, en = _days(t)
    if not week:
        return mod, day, st, en
    wk = (day + 3) // 7                                   # Monday-start week id of the Cairo day
    st = np.r_[0, np.flatnonzero(np.diff(wk)) + 1]
    return mod, wk, st, np.r_[st[1:], len(t)]


def prev_hlc(d, week=False):
    """per candle: high, low, close of the PREVIOUS completed Cairo day (or Monday-start week); plus period starts/ends."""
    o, h, l, c, t, v, a = base(d)
    mod, pid, st, en = _periods(t, week)
    N = len(c); PH = np.full(N, np.nan); PL = np.full(N, np.nan); PC = np.full(N, np.nan)
    last = None
    for s, e in zip(st, en):
        if last is not None:
            PH[s:e], PL[s:e], PC[s:e] = last
        if e - s >= 4:
            last = (h[s:e].max(), l[s:e].min(), c[e - 1])
    return PH, PL, PC, st, en


def levels(d, kind, week=False):
    """(up level, down level, up stop level, down stop level) per candle from the previous day / week."""
    PH, PL, PC, st, en = prev_hlc(d, week)
    rg = PH - PL
    with np.errstate(invalid="ignore", divide="ignore"):
        if kind == "cam3":
            return PC + rg * 1.1 / 4, PC - rg * 1.1 / 4, PC, PC
        if kind == "cam4":
            return PC + rg * 1.1 / 2, PC - rg * 1.1 / 2, PC + rg * 1.1 / 4, PC - rg * 1.1 / 4
        if kind == "cam5":
            H5 = PH / PL * PC; L5 = PC - (H5 - PC)
            return H5, L5, PC + rg * 1.1 / 2, PC - rg * 1.1 / 2
        pp = (PH + PL + PC) / 3
        if kind == "pp":
            return pp, pp, pp - 0.25 * rg, pp + 0.25 * rg
        if kind == "r1":
            return 2 * pp - PL, 2 * pp - PH, pp, pp
        if kind == "pdhl":
            return PH, PL, (PH + PL) / 2, (PH + PL) / 2
        if kind == "mid":
            m = (PH + PL) / 2
            return m, m, PL, PH
    raise ValueError(kind)


def level_break(d, kind, week=False, trend=0, ws=0, we=1440, slm=2.0, pad=0.3):
    """first close that crosses the level (up candle above the up level / down candle below the down level) with the EMA
    trend, inside the Cairo window, once per Cairo day. Stop at the stop level (+pad ATR), capped at 3 ATR."""
    o, h, l, c, t, v, a = base(d)
    U, D, SU, SD = levels(d, kind, week)
    up, dn = _trend(c, trend)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        for i in range(max(s, 1), e):
            if not (np.isfinite(U[i]) and np.isfinite(a[i])) or not (ws <= mod[i] < we):
                continue
            if up[i] and c[i] > U[i] and c[i - 1] <= U[i] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - SU[i] + pad * a[i]; break
            if dn[i] and c[i] < D[i] and c[i - 1] >= D[i] and c[i] < o[i]:
                sell[i] = True; sl[i] = SD[i] - c[i] + pad * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def level_retest(d, kind, week=False, trend=0, slm=2.0):
    """after a close beyond the level earlier today, price dips back to it and an up candle closes back above it -> buy
    (mirror). Once per Cairo day. Stop below the dip (+0.3 ATR), 1-3 ATR."""
    o, h, l, c, t, v, a = base(d)
    U, D, SU, SD = levels(d, kind, week)
    up, dn = _trend(c, trend)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        above = below = False
        for i in range(s, e):
            if not (np.isfinite(U[i]) and np.isfinite(a[i])):
                continue
            if above and up[i] and l[i] <= U[i] < c[i] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - l[i] + 0.3 * a[i]; break
            if below and dn[i] and h[i] >= D[i] > c[i] and c[i] < o[i]:
                sell[i] = True; sl[i] = h[i] - c[i] + 0.3 * a[i]; break
            if c[i] > U[i] + 0.2 * a[i]:
                above = True
            if c[i] < D[i] - 0.2 * a[i]:
                below = True
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def range_break(d, ndays=2, trend=50, slm=2.0):
    """first close above the high (below the low) of the last ndays COMPLETED Cairo days, with the EMA trend. Once a day.
    Stop at the middle of that range (+0.3 ATR), capped at 3 ATR."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    DH = np.array([h[s:e].max() for s, e in zip(st, en)]); DL = np.array([l[s:e].min() for s, e in zip(st, en)])
    up, dn = _trend(c, trend)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for j in range(ndays, len(st)):
        hi = DH[j - ndays:j].max(); lo = DL[j - ndays:j].min(); mid = (hi + lo) / 2
        for i in range(max(st[j], 1), en[j]):
            if not np.isfinite(a[i]):
                continue
            if up[i] and c[i] > hi and c[i - 1] <= hi and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - max(mid, c[i] - 3 * a[i]) + 0.3 * a[i]; break
            if dn[i] and c[i] < lo and c[i - 1] >= lo and c[i] < o[i]:
                sell[i] = True; sl[i] = min(mid, c[i] + 3 * a[i]) - c[i] + 0.3 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


# ---------------------------------------------------------------- oscillator breaks inside a slow trend
def _cci(h, l, c, n):
    tp = (h + l + c) / 3; m = sma(tp, n)
    md = np.full(len(c), np.nan)
    if len(c) >= n:
        w = np.lib.stride_tricks.sliding_window_view(tp, n)
        md[n - 1:] = np.abs(w - w.mean(axis=1)[:, None]).mean(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (tp - m) / np.maximum(0.015 * md, 1e-12)


def _wr(h, l, c, n):
    hh = L._roll_max(h, n); ll = L._roll_min(l, n)
    with np.errstate(invalid="ignore", divide="ignore"):
        return -100 * (hh - c) / np.maximum(hh - ll, 1e-12)


def osc_series(d, kind, n):
    o, h, l, c, t, v, a = base(d)
    if kind == "cci":
        return _cci(h, l, c, n)
    if kind == "rsi":
        return W.rsi(c, n)
    if kind == "fisher":
        return S2.fisher(h, l, n)
    if kind == "wr":
        return _wr(h, l, c, n)
    raise ValueError(kind)


def osc_break(d, kind, n, up_lvl, reset, mid, look=12, trend=100, slm=2.0, maxday=1):
    """the oscillator pushes above up_lvl after having been below `reset` in the last `look` candles, price above a rising
    EMA(trend) -> buy. Mirror around `mid` for sells. One per push, at most maxday a day."""
    o, h, l, c, t, v, a = base(d)
    x = osc_series(d, kind, n)
    dn_lvl = 2 * mid - up_lvl; dreset = 2 * mid - reset
    up, dn = _trend(c, trend)
    with np.errstate(invalid="ignore"):
        buy = (x > up_lvl) & (S(x) <= up_lvl) & (L._roll_min(nz(S(x), mid), look) < reset) & up
        sell = (x < dn_lvl) & (S(x) >= dn_lvl) & (L._roll_max(nz(S(x), mid), look) > dreset) & dn
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


# ---------------------------------------------------------------- new closing highs / lows in a trend
def close_high(d, look=20, trend=50, slope=5, slm=1.5, cool=10, maxday=1):
    """close above the highest close of the previous `look` candles while EMA(trend) is higher than `slope` candles ago
    -> buy (mirror for a new closing low in a falling EMA)."""
    o, h, l, c, t, v, a = base(d)
    hc = S(L._roll_max(c, look)); lc = S(L._roll_min(c, look))
    e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        buy = (c > hc) & (e > S(e, slope))
        sell = (c < lc) & (e < S(e, slope))
    return out(buy, sell, d, slm, None, cool=cool, maxday=maxday)


day_fib_pull = SW.day_fib_pull
cci_trend = SW.cci_trend
