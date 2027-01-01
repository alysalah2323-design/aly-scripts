# s9941_flowlib.py - helpers for weekly batch #6 (1 Jan 2027): MEDIUM 2-4 h / SLOW 4-8 h trades only, no scalps, no guards.
# New families: Andean oscillator (alexgrover), Ehlers Laguerre RSI, Ehlers decycler, McGinley Dynamic, Tillson T3, TRIX,
# Chande CMO, DecisionPoint PMO, Mass-Index bulge, Chande VIDYA, Dual Thrust range breakout, Monday-range breakout,
# and VOLUME ideas: Chaikin oscillator, VWMA-vs-SMA, volume-climax reversal, multi-day balance (value area) breakout,
# previous-day profile shape (P / b) bias, poor high / poor low break, anchored VWAP from the previous day's extremes.
# Only numpy + salylib + older helper libs. Not a script itself (file name ends with "lib").
# Every helper uses ONLY past/current candles: a signal on candle i never changes when later candles arrive.
import numpy as np
import salylib as L
import s8801_weeklib as W
import s9700_slowlib as X
import s9741_swinglib as SW

base = W.base
out = X.out
S = L._shift
ema = SW.ema
sma = SW.sma
up = SW.crossup
dn = SW.crossdn
_days = SW._days


def _tr(c, n, slope=3):
    """uptrend / downtrend masks: close above a rising EMA(n) / below a falling one. n=0 -> both always allowed."""
    if not n:
        o = np.ones(len(c), bool)
        return o, o
    e = ema(c, n)
    with np.errstate(invalid="ignore"):
        return (c > e) & (e > S(e, slope)), (c < e) & (e < S(e, slope))


def _rec(x0, f, n):
    """tiny helper: run a recursive filter f(prev, i) -> value for i in 1..n-1, starting at x0."""
    r = np.empty(n); r[0] = x0
    for i in range(1, n):
        r[i] = f(r[i - 1], i)
    return r


# ---------------------------------------------------------------- TREND / MOMENTUM
def andean(d, n=50, sig=9, trend=0, slm=2.0, cool=8, maxday=1):
    """Andean oscillator: bull component crosses above bear component (and above its signal EMA) -> buy; mirror sell."""
    o, h, l, c, t, v, a = base(d)
    N = len(c)
    if N < 3:
        return out(np.zeros(N, bool), np.zeros(N, bool), d, slm)
    al = 2.0 / (n + 1)
    m = np.nanmean(c[:1]) or 1.0                      # scale by the first close (only cancels out in comparisons)
    C = c / m; O = o / m; C2 = C * C; O2 = O * O
    u1 = np.empty(N); u2 = np.empty(N); d1 = np.empty(N); d2 = np.empty(N)
    u1[0] = d1[0] = C[0]; u2[0] = d2[0] = C2[0]
    for i in range(1, N):
        u1[i] = max(C[i], O[i], u1[i - 1] - (u1[i - 1] - C[i]) * al)
        d1[i] = min(C[i], O[i], d1[i - 1] + (C[i] - d1[i - 1]) * al)
        u2[i] = max(C2[i], O2[i], u2[i - 1] - (u2[i - 1] - C2[i]) * al)
        d2[i] = min(C2[i], O2[i], d2[i - 1] + (C2[i] - d2[i - 1]) * al)
    bull = np.sqrt(np.maximum(d2 - d1 * d1, 0)); bear = np.sqrt(np.maximum(u2 - u1 * u1, 0))
    bull[:n] = np.nan; bear[:n] = np.nan
    s = ema(np.maximum(bull, bear), sig)
    tu, td = _tr(c, trend)
    with np.errstate(invalid="ignore"):
        buy = up(bull, bear) & (bull > 0.5 * s) & tu
        sell = up(bear, bull) & (bear > 0.5 * s) & td
    return out(buy, sell, d, slm, cool=cool, maxday=maxday)


def laguerre(d, g=0.6, lo=0.2, hi=0.8, trend=100, slm=2.0, cool=8, maxday=1):
    """Ehlers Laguerre RSI: in an uptrend it crosses back above `lo` (pullback over) -> buy; mirror sell."""
    o, h, l, c, t, v, a = base(d)
    N = len(c)
    L0 = np.zeros(N); L1 = np.zeros(N); L2 = np.zeros(N); L3 = np.zeros(N)
    if N:
        L0[0] = L1[0] = L2[0] = L3[0] = c[0]
    for i in range(1, N):
        L0[i] = (1 - g) * c[i] + g * L0[i - 1]
        L1[i] = -g * L0[i] + L0[i - 1] + g * L1[i - 1]
        L2[i] = -g * L1[i] + L1[i - 1] + g * L2[i - 1]
        L3[i] = -g * L2[i] + L2[i - 1] + g * L3[i - 1]
    cu = np.maximum(L0 - L1, 0) + np.maximum(L1 - L2, 0) + np.maximum(L2 - L3, 0)
    cd = np.maximum(L1 - L0, 0) + np.maximum(L2 - L1, 0) + np.maximum(L3 - L2, 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        lr = np.where(cu + cd > 0, cu / (cu + cd), 0.5)
    lr[:20] = np.nan
    tu, td = _tr(c, trend)
    buy = up(lr, np.full(N, lo)) & tu
    sell = dn(lr, np.full(N, hi)) & td
    return out(buy, sell, d, slm, cool=cool, maxday=maxday)


def decycler(d, hp=60, trend_slope=4, slm=2.0, cool=8, maxday=1):
    """Ehlers simple decycler (price minus 2-pole high-pass): close crosses it while the decycler itself is rising/falling."""
    o, h, l, c, t, v, a = base(d)
    N = len(c)
    ang = 0.707 * 2 * np.pi / hp
    al = (np.cos(ang) + np.sin(ang) - 1) / np.cos(ang)
    hpf = np.zeros(N)
    for i in range(2, N):
        hpf[i] = ((1 - al / 2) ** 2 * (c[i] - 2 * c[i - 1] + c[i - 2]) + 2 * (1 - al) * hpf[i - 1]
                  - (1 - al) ** 2 * hpf[i - 2])
    dc = c - hpf
    dc[:hp] = np.nan
    with np.errstate(invalid="ignore"):
        buy = up(c, dc) & (dc > S(dc, trend_slope))
        sell = dn(c, dc) & (dc < S(dc, trend_slope))
    return out(buy, sell, d, slm, cool=cool, maxday=maxday)


def mcginley(c, n):
    c = np.asarray(c, float)
    N = len(c); md = np.empty(N)
    if not N:
        return md
    md[0] = c[0]
    for i in range(1, N):
        p = md[i - 1]
        r = c[i] / p if p else 1.0
        r = min(max(r, 0.5), 2.0)
        md[i] = p + (c[i] - p) / (0.6 * n * r ** 4)
    md[:n] = np.nan
    return md


def mcg_cross(d, f=14, s=50, trend=0, slm=2.0, cool=8, maxday=1):
    """fast McGinley Dynamic crosses the slow one (optional EMA trend filter)."""
    o, h, l, c, t, v, a = base(d)
    mf = mcginley(c, f); ms = mcginley(c, s)
    tu, td = _tr(c, trend)
    return out(up(mf, ms) & tu, dn(mf, ms) & td, d, slm, cool=cool, maxday=maxday)


def mcg_pull(d, n=34, slope=6, slm=2.0, cool=8, maxday=1):
    """price dips to a rising McGinley line (low touches it) and closes back above -> buy; mirror sell."""
    o, h, l, c, t, v, a = base(d)
    md = mcginley(c, n)
    with np.errstate(invalid="ignore"):
        rise = md > S(md, slope); fall = md < S(md, slope)
        buy = rise & (l <= md) & (c > md) & (c > o) & (S(c) > S(md))
        sell = fall & (h >= md) & (c < md) & (c < o) & (S(c) < S(md))
    return out(buy, sell, d, slm, cool=cool, maxday=maxday)


def t3(c, n=8, vf=0.7):
    e1 = ema(c, n); e2 = ema(e1, n); e3 = ema(e2, n); e4 = ema(e3, n); e5 = ema(e4, n); e6 = ema(e5, n)
    a2 = vf * vf; a3 = a2 * vf
    c1 = -a3; c2 = 3 * a2 + 3 * a3; c3 = -6 * a2 - 3 * vf - 3 * a3; c4 = 1 + 3 * vf + a3 + 3 * a2
    return c1 * e6 + c2 * e5 + c3 * e4 + c4 * e3


def t3_turn(d, n=8, vf=0.7, trend=100, slm=2.0, cool=8, maxday=1):
    """Tillson T3 turns up (was falling, now rising) in an EMA uptrend -> buy; mirror sell."""
    o, h, l, c, t, v, a = base(d)
    x = t3(c, n, vf)
    with np.errstate(invalid="ignore"):
        r = x > S(x); pr = S(x) > S(x, 2)
        f = x < S(x); pf = S(x) < S(x, 2)
    tu, td = _tr(c, trend)
    return out(r & ~pr & tu, f & ~pf & td, d, slm, cool=cool, maxday=maxday)


def trix_cross(d, n=15, sig=9, trend=100, slm=2.0, cool=8, maxday=1):
    """TRIX crosses its signal line on the side of the EMA trend."""
    o, h, l, c, t, v, a = base(d)
    e = ema(ema(ema(np.log(np.maximum(c, 1e-12)), n), n), n)
    tx = (e - S(e)) * 1e4
    s = ema(tx, sig)
    tu, td = _tr(c, trend)
    return out(up(tx, s) & tu, dn(tx, s) & td, d, slm, cool=cool, maxday=maxday)


def cmo_pull(d, n=14, lvl=30, trend=100, slm=2.0, cool=8, maxday=1):
    """Chande Momentum Oscillator crosses back above -lvl inside an uptrend -> buy; mirror sell."""
    o, h, l, c, t, v, a = base(d)
    ch = c - S(c)
    u = L._roll_mean(np.where(ch > 0, ch, 0.0), n) * n
    w = L._roll_mean(np.where(ch < 0, -ch, 0.0), n) * n
    with np.errstate(invalid="ignore", divide="ignore"):
        cmo = np.where(u + w > 0, 100 * (u - w) / (u + w), 0)
    tu, td = _tr(c, trend)
    N = len(c)
    return out(up(cmo, np.full(N, -lvl)) & tu, dn(cmo, np.full(N, lvl)) & td, d, slm, cool=cool, maxday=maxday)


def pmo_cross(d, a1=35, a2=20, sig=10, trend=0, slm=2.0, cool=8, maxday=1):
    """DecisionPoint Price Momentum Oscillator crosses its signal (buy only below zero-ish rising, mirror)."""
    o, h, l, c, t, v, a = base(d)
    roc = (c / S(c) - 1) * 100
    x = 10 * ema(ema(roc, a1), a2)
    s = ema(x, sig)
    tu, td = _tr(c, trend)
    return out(up(x, s) & tu, dn(x, s) & td, d, slm, cool=cool, maxday=maxday)


def mass_bulge(d, n=25, hi=27.0, lo=26.5, look=25, slm=2.0, cool=12, maxday=1):
    """Dorsey Mass Index reversal bulge (goes above `hi`, then back below `lo`): trade against the prior `look`-bar move."""
    o, h, l, c, t, v, a = base(d)
    rg = h - l
    e1 = ema(rg, 9); e2 = ema(e1, 9)
    with np.errstate(invalid="ignore", divide="ignore"):
        mi = sma(e1 / e2, n) * n
    N = len(c)
    was = np.zeros(N, bool); seen = False
    for i in range(N):
        if np.isfinite(mi[i]) and mi[i] > hi:
            seen = True
        was[i] = seen
        if seen and np.isfinite(mi[i]) and mi[i] < lo:
            seen = False
    trig = dn(mi, np.full(N, lo)) & S(was.astype(float), 1).astype(bool) if N > 1 else np.zeros(N, bool)
    mv = c - S(c, look)
    with np.errstate(invalid="ignore"):
        e9 = ema(c, 9)
        buy = trig & (mv < 0) & (c > e9)
        sell = trig & (mv > 0) & (c < e9)
    return out(buy, sell, d, slm, cool=cool, maxday=maxday)


def vidya(c, n=20, cm=9):
    c = np.asarray(c, float); N = len(c)
    ch = c - S(c)
    u = L._roll_mean(np.where(ch > 0, ch, 0.0), cm) * cm
    w = L._roll_mean(np.where(ch < 0, -ch, 0.0), cm) * cm
    with np.errstate(invalid="ignore", divide="ignore"):
        k = np.where(u + w > 0, np.abs(u - w) / (u + w), 0.0)
    k = np.nan_to_num(k)
    al = 2.0 / (n + 1)
    r = np.empty(N)
    if N:
        r[0] = c[0]
    for i in range(1, N):
        r[i] = r[i - 1] + al * k[i] * (c[i] - r[i - 1])
    r[:n + cm] = np.nan
    return r


def vidya_break(d, n=20, cm=9, band=0.5, slm=2.0, cool=8, maxday=1):
    """close clears a rising Chande VIDYA by `band` ATR (first close beyond the band) -> buy; mirror sell."""
    o, h, l, c, t, v, a = base(d)
    x = vidya(c, n, cm)
    with np.errstate(invalid="ignore"):
        ub = x + band * a; lb = x - band * a
        buy = up(c, ub) & (x > S(x, 3))
        sell = dn(c, lb) & (x < S(x, 3))
    return out(buy, sell, d, slm, cool=cool, maxday=maxday)


# ---------------------------------------------------------------- DAY / WEEK STRUCTURE
def _daily_table(o, h, l, c, st, en):
    """open/high/low/close of each COMPLETED Cairo day (list index = day number)."""
    return [(o[s], h[s:e].max(), l[s:e].min(), c[e - 1], e - s) for s, e in zip(st, en)]


def dual_thrust(d, nd=4, k=0.5, ws=540, we=1260, slm=2.0):
    """Dual Thrust: range = max(HH-LC, HC-LL) of the last nd completed days; close above day open + k*range -> buy,
    below open - k*range -> sell (inside the Cairo window, one trade per side per day)."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    N = len(c); UB = np.full(N, np.nan); LB = np.full(N, np.nan)
    tab = _daily_table(o, h, l, c, st, en)
    for j, (s, e) in enumerate(zip(st, en)):
        past = [x for x in tab[max(0, j - nd):j] if x[4] >= 8]
        if len(past) < nd:
            continue
        HH = max(x[1] for x in past); LL = min(x[2] for x in past)
        HC = max(x[3] for x in past); LC = min(x[3] for x in past)
        rg = max(HH - LC, HC - LL)
        UB[s:e] = o[s] + k * rg; LB[s:e] = o[s] - k * rg
    ok = L.in_window(mod, ws, we)
    buy = up(c, UB) & ok
    sell = dn(c, LB) & ok
    return out(buy, sell, d, slm, cool=4, maxday=1)


def monday_range(d, trend=0, slm=2.0):
    """Monday (first Cairo day of the week) range; Tue-Fri first close above Monday high -> buy, below Monday low -> sell."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    N = len(c); MH = np.full(N, np.nan); ML = np.full(N, np.nan); wk = (day + 3) // 7
    cur_wk = None; mon = None; first_day = None
    for s, e in zip(st, en):
        w = wk[s]
        if w != cur_wk:
            cur_wk = w; mon = None; first_day = day[s]
            if (e - s) >= 8:
                mon = (h[s:e].max(), l[s:e].min())
            continue
        if mon is not None and day[s] != first_day:
            MH[s:e], ML[s:e] = mon
    tu, td = _tr(c, trend)
    buy = up(c, MH) & tu
    sell = dn(c, ML) & td
    sig, sl = out(buy, sell, d, slm, cool=4, maxday=1)
    # only the first break per side per week
    seen = set()
    for i in np.flatnonzero(sig):
        key = (wk[i], int(sig[i]))
        if key in seen:
            sig[i] = 0
        else:
            seen.add(key)
    return sig, sl


# ---------------------------------------------------------------- VOLUME
def chaikin_osc(d, f=3, s=10, trend=50, slm=2.0, cool=8, maxday=1):
    """Chaikin oscillator (EMA3 - EMA10 of the accumulation/distribution line) crosses zero with the EMA trend."""
    o, h, l, c, t, v, a = base(d)
    rg = h - l
    with np.errstate(invalid="ignore", divide="ignore"):
        mfm = np.where(rg > 0, ((c - l) - (h - c)) / rg, 0.0)
    adl = np.cumsum(mfm * v)
    x = ema(adl, f) - ema(adl, s)
    z = np.zeros(len(c))
    tu, td = _tr(c, trend)
    return out(up(x, z) & tu, dn(x, z) & td, d, slm, cool=cool, maxday=maxday)


def vwma_sma(d, n=20, trend=100, slm=2.0, cool=8, maxday=1):
    """volume-weighted MA crosses above the plain SMA of the same length (volume backs the up-move) in an uptrend."""
    o, h, l, c, t, v, a = base(d)
    with np.errstate(invalid="ignore", divide="ignore"):
        vw = sma(c * v, n) / sma(v, n)
    sm = sma(c, n)
    tu, td = _tr(c, trend)
    return out(up(vw, sm) & tu, dn(vw, sm) & td, d, slm, cool=cool, maxday=maxday)


def vol_climax(d, look=24, vn=40, vm=2.0, wick=0.45, slm=2.0, cool=12, maxday=1):
    """volume climax reversal: volume >= vm x average of the past vn candles, the candle makes a `look`-bar low, long lower
    wick and closes in its upper half -> buy (mirror for tops). Stop beyond the climax candle."""
    o, h, l, c, t, v, a = base(d)
    va = S(L._roll_mean(v, vn))
    ll = S(L._roll_min(l, look)); hh = S(L._roll_max(h, look))
    rg = h - l
    with np.errstate(invalid="ignore", divide="ignore"):
        big = v >= vm * va
        lw = (np.minimum(o, c) - l) / np.where(rg > 0, rg, np.nan)
        uw = (h - np.maximum(o, c)) / np.where(rg > 0, rg, np.nan)
        pos = (c - l) / np.where(rg > 0, rg, np.nan)
        buy = big & (l < ll) & (lw >= wick) & (pos >= 0.5)
        sell = big & (h > hh) & (uw >= wick) & (pos <= 0.5)
        sl = np.where(buy, c - l + 0.3 * a, h - c + 0.3 * a)
        sl = np.maximum(sl, slm * a)
    return out(buy, sell, d, slm, sl=sl, cool=cool, maxday=maxday)


def balance_break(d, nd=3, maxw=1.2, vm=1.0, ws=540, we=1320, slm=2.0):
    """multi-day balance: value area of the last nd completed Cairo days (volume profile) is narrow (width <= maxw x
    average daily range); first close beyond VAH / VAL with volume >= vm x average -> go with the break."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    tp = (h + l + c) / 3
    N = len(c); VH = np.full(N, np.nan); VL = np.full(N, np.nan)
    for j in range(nd, len(st)):
        s0 = st[j - nd]; e0 = en[j - 1]
        lens = [en[k] - st[k] for k in range(j - nd, j)]
        if min(lens) < 8:
            continue
        P, H, Lo = W.profile(tp[s0:e0], v[s0:e0], 30)
        adr = np.mean([h[st[k]:en[k]].max() - l[st[k]:en[k]].min() for k in range(j - nd, j)])
        if H - Lo <= maxw * adr:
            VH[st[j]:en[j]] = H; VL[st[j]:en[j]] = Lo
    va = S(L._roll_mean(v, 40))
    ok = L.in_window(mod, ws, we)
    with np.errstate(invalid="ignore"):
        vol = v >= vm * va
    buy = up(c, VH) & ok & vol
    sell = dn(c, VL) & ok & vol
    return out(buy, sell, d, slm, cool=4, maxday=1)


def _prev_profile_full(d, bins=24):
    """per candle, from the PREVIOUS completed Cairo day: POC, VAH, VAL, day high, day low, share of volume in top / bottom bin."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    tp = (h + l + c) / 3
    N = len(c); R = np.full((N, 7), np.nan)
    last = None
    for s, e in zip(st, en):
        if last is not None:
            R[s:e] = last
        if e - s >= 8:
            P, H, Lo = W.profile(tp[s:e], v[s:e], bins)
            lo_, hi_ = tp[s:e].min(), tp[s:e].max()
            if hi_ > lo_:
                hist, _ = np.histogram(tp[s:e], np.linspace(lo_, hi_, bins + 1), weights=v[s:e])
                mx = hist.max() or 1.0
                last = (P, H, Lo, h[s:e].max(), l[s:e].min(), hist[-1] / mx, hist[0] / mx)
    return R, mod


def shape_bias(d, top=0.66, ws=540, we=1260, slm=2.0):
    """previous day's profile shape: P-shape (POC in the top third of the day) -> buy the first close back above that POC
    after trading below it today; b-shape (POC in the bottom third) -> sell the first close back below it."""
    o, h, l, c, t, v, a = base(d)
    R, mod = _prev_profile_full(d)
    P, DH, DL = R[:, 0], R[:, 3], R[:, 4]
    with np.errstate(invalid="ignore", divide="ignore"):
        loc = (P - DL) / (DH - DL)
        pshape = loc >= top; bshape = loc <= 1 - top
    ok = L.in_window(mod, ws, we)
    buy = up(c, P) & pshape & ok
    sell = dn(c, P) & bshape & ok
    return out(buy, sell, d, slm, cool=4, maxday=1)


def poor_extreme(d, thr=0.5, ws=540, we=1320, slm=2.0):
    """'poor' (un-auctioned) previous-day high: the top bin of yesterday's profile holds >= thr of the biggest bin ->
    market tends to come back and take it out: first close above yesterday's high -> buy; poor low -> sell below it."""
    o, h, l, c, t, v, a = base(d)
    R, mod = _prev_profile_full(d)
    DH, DL, TOP, BOT = R[:, 3], R[:, 4], R[:, 5], R[:, 6]
    ok = L.in_window(mod, ws, we)
    with np.errstate(invalid="ignore"):
        buy = up(c, DH) & (TOP >= thr) & ok
        sell = dn(c, DL) & (BOT >= thr) & ok
    return out(buy, sell, d, slm, cool=4, maxday=1)


def avwap_pdx(d, ws=540, we=1260, slm=2.0):
    """anchored VWAP from the candle that made the previous Cairo day's HIGH (and one from its LOW), carried into today:
    close crosses above the AVWAP-from-high -> buyers absorbed the high's sellers -> buy; below AVWAP-from-low -> sell."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    tp = (h + l + c) / 3
    cpv = np.cumsum(tp * v); cv = np.cumsum(v)
    N = len(c); AH = np.full(N, np.nan); AL = np.full(N, np.nan)
    for j in range(1, len(st)):
        s0, e0 = st[j - 1], en[j - 1]
        if e0 - s0 < 8:
            continue
        ih = s0 + int(np.argmax(h[s0:e0])); il = s0 + int(np.argmin(l[s0:e0]))
        s, e = st[j], en[j]
        idx = np.arange(s, e)
        bh = cpv[ih - 1] if ih > 0 else 0.0; vh = cv[ih - 1] if ih > 0 else 0.0
        bl = cpv[il - 1] if il > 0 else 0.0; vl = cv[il - 1] if il > 0 else 0.0
        AH[s:e] = (cpv[idx] - bh) / (cv[idx] - vh)
        AL[s:e] = (cpv[idx] - bl) / (cv[idx] - vl)
    ok = L.in_window(mod, ws, we)
    buy = up(c, AH) & ok
    sell = dn(c, AL) & ok
    return out(buy, sell, d, slm, cool=4, maxday=1)
