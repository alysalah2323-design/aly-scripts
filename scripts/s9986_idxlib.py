# s9986_idxlib.py - helpers for extra run #4 (1 Jan 2027): index-tuned variants of the 4 Exness 2021-2026 survivors
# (Camarilla break, CCI trend break, day-fib pullback, new closing high). Adds what s9896_structlib lacks:
# Camarilla H3/L3 FADE (touch and reject) and MONTHLY floor-pivot levels (kept for later use).
# Levels come from COMPLETED days / months only. Only numpy + salylib + older helper libs. Not a script (name ends in "lib").
# Every helper uses ONLY past/current candles: a signal on candle i never changes when later candles arrive.
import numpy as np
import s9896_structlib as X

base = X.base
out = X.out
_days = X._days


def cam3_fade(d, trend=0, ws=0, we=1440, slm=2.0, pad=0.3):
    """daily Camarilla: candle pokes above H3 but stays under H4 and closes back below H3 (down candle) -> SELL
    (mirror at L3 / L4 -> BUY). Once per Cairo day. Stop beyond H4 / L4 (+pad ATR), 1-3 ATR. trend>0: only against
    nothing - the fade is taken only when the EMA(trend) is NOT strongly the other way (flat or same side)."""
    o, h, l, c, t, v, a = base(d)
    H3, L3, _, _ = X.levels(d, "cam3")
    H4, L4, _, _ = X.levels(d, "cam4")
    up, dn = X._trend(c, trend)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        for i in range(s, e):
            if not (np.isfinite(H3[i]) and np.isfinite(a[i])) or not (ws <= mod[i] < we):
                continue
            if h[i] >= H3[i] and h[i] < H4[i] and c[i] < H3[i] and c[i] < o[i] and not (trend and up[i]):
                sell[i] = True; sl[i] = H4[i] - c[i] + pad * a[i]; break
            if l[i] <= L3[i] and l[i] > L4[i] and c[i] > L3[i] and c[i] > o[i] and not (trend and dn[i]):
                buy[i] = True; sl[i] = c[i] - L4[i] + pad * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def month_levels(d, kind="pp"):
    """(up level, down level, up stop, down stop) from the PREVIOUS completed Cairo calendar month's floor pivots."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    mon = np.asarray(day, "int64").astype("datetime64[D]").astype("datetime64[M]").astype("int64")
    N = len(c); PH = np.full(N, np.nan); PL = np.full(N, np.nan); PC = np.full(N, np.nan)
    ms = np.r_[0, np.flatnonzero(np.diff(mon)) + 1]; me = np.r_[ms[1:], N]
    last = None
    for s, e in zip(ms, me):
        if last is not None:
            PH[s:e], PL[s:e], PC[s:e] = last
        if e - s >= 20:
            last = (h[s:e].max(), l[s:e].min(), c[e - 1])
    pp = (PH + PL + PC) / 3; rg = PH - PL
    if kind == "pp":
        return pp, pp, pp - 0.15 * rg, pp + 0.15 * rg
    if kind == "r1":
        return 2 * pp - PL, 2 * pp - PH, pp, pp
    raise ValueError(kind)


def month_break(d, kind="pp", trend=100, ws=0, we=1440, slm=2.0, pad=0.3):
    """first close through the monthly level with the EMA trend, once per Cairo day; stop at the stop level (1-3 ATR)."""
    o, h, l, c, t, v, a = base(d)
    U, D, SU, SD = month_levels(d, kind)
    up, dn = X._trend(c, trend)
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
    return out(buy, sell, d, slm, np.minimum(np.abs(sl), 3 * a), cool=0)
