# s9785_swing2lib.py - helpers for the 1 Jan 2027 (2nd) weekly batch: MEDIUM (2-4 h) and SLOW (4-8 h) trades only (no scalps,
# no guards). New families: Keltner pullback, Ehlers Fisher cross, Schaff trend cycle, Ichimoku cloud break, ADX-trend pullback,
# Donchian-mid pullback, MACD-histogram divergence, daily Camarilla (H4/L4 break, H3/L3 fade), classic pivot R1/S1 break,
# weekly-open reclaim and VOLUME ideas (MFI pullback, Chaikin money flow, Elder force index, Klinger, volume-weighted MACD,
# previous-week value area retest, Asia value-area break in London/NY, developing POC + VWAP confluence pullback).
# Only numpy + salylib + s8801_weeklib + s9700_slowlib + s9741_swinglib. Not a script itself (file name ends with "lib").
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
crossup = SW.crossup
crossdn = SW.crossdn
trend_ok = SW.trend_ok
nz = SW.nz
_days = SW._days


def _lvl(x, v):
    return np.full(len(x), float(v))


def _sw_stop(buy, c, h, l, a, k=6, pad=0.3):
    with np.errstate(invalid="ignore"):
        sl = np.where(buy, c - L._roll_min(l, k) + pad * a, L._roll_max(h, k) - c + pad * a)
    return np.minimum(sl, 3 * a)


# ---------------------------------------------------------------- TREND / MOMENTUM
def keltner_pull(d, n=20, k=2.0, slm=2.0, maxday=0):
    """Keltner trend pullback: EMA(n) rising and price closed above the upper band (EMA + k ATR) in the last 12 candles;
    now price dips to the EMA (low <= EMA) and closes back above it with an up candle -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    e = ema(c, n)
    with np.errstate(invalid="ignore"):
        up_b = e + k * a; dn_b = e - k * a
        was_up = L._roll_max(nz(c - up_b, -1e18), 12) > 0
        was_dn = L._roll_max(nz(dn_b - c, -1e18), 12) > 0
        buy = (e > S(e, 3)) & was_up & (l <= e) & (c > e) & (c > o)
        sell = (e < S(e, 3)) & was_dn & (h >= e) & (c < e) & (c < o)
    return out(buy, sell, d, slm, _sw_stop(buy, c, h, l, a), cool=8, maxday=maxday)


def fisher(h, l, n=10):
    hl2 = (h + l) / 2; hh = L._roll_max(hl2, n); ll = L._roll_min(hl2, n)
    N = len(h); val = np.zeros(N); fi = np.full(N, np.nan); vp = 0.0; fp = 0.0
    for i in range(N):
        if not np.isfinite(hh[i]):
            continue
        rg = hh[i] - ll[i]
        x = 0.66 * (((hl2[i] - ll[i]) / rg if rg > 0 else 0.5) - 0.5) + 0.67 * vp
        x = min(max(x, -0.999), 0.999)
        f = 0.5 * np.log((1 + x) / (1 - x)) + 0.5 * fp
        vp, fp = x, f; fi[i] = f
    return fi


def fisher_cross(d, n=10, trend=100, lvl=1.0, slm=2.0, maxday=0):
    """Ehlers Fisher transform turns up from below -lvl (crosses its 1-candle lag) while EMA(trend) rises -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    f = fisher(h, l, n); fl = S(f)
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = up & crossup(f, fl) & (fl < -lvl)
        sell = dn & crossdn(f, fl) & (fl > lvl)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def stc(c, fast=23, slow=50, cyc=10):
    m = ema(c, fast) - ema(c, slow)
    def stoch_smooth(x):
        lo = L._roll_min(nz(x, np.nan), cyc); hi = L._roll_max(nz(x, np.nan), cyc)
        r = np.full(len(x), np.nan); p = np.nan
        for i in range(len(x)):
            if not (np.isfinite(x[i]) and np.isfinite(lo[i])):
                continue
            k = 100 * (x[i] - lo[i]) / (hi[i] - lo[i]) if hi[i] > lo[i] else (p if np.isfinite(p) else 50.0)
            p = k if not np.isfinite(p) else p + 0.5 * (k - p)
            r[i] = p
        return r
    return stoch_smooth(stoch_smooth(m))


def stc_cross(d, trend=100, lo=25, hi=75, slm=2.0, maxday=0):
    """Schaff trend cycle crosses up through lo (down through hi) in the direction of EMA(trend) -> go."""
    o, h, l, c, t, v, a = base(d)
    s = stc(c); up, dn = trend_ok(c, trend)
    buy = up & crossup(s, _lvl(c, lo)); sell = dn & crossdn(s, _lvl(c, hi))
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def ichi_cloud(d, slm=2.0, maxday=0):
    """Ichimoku cloud break: close crosses above the cloud (spans drawn 26 ahead, so only data 26+ candles old), tenkan >
    kijun and close above the close 26 candles ago -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    tk = (L._roll_max(h, 9) + L._roll_min(l, 9)) / 2; kj = (L._roll_max(h, 26) + L._roll_min(l, 26)) / 2
    sa = S((tk + kj) / 2, 26); sb = S((L._roll_max(h, 52) + L._roll_min(l, 52)) / 2, 26)
    with np.errstate(invalid="ignore"):
        top = np.maximum(sa, sb); bot = np.minimum(sa, sb)
        buy = crossup(c, top) & (tk > kj) & (c > S(c, 26))
        sell = crossdn(c, bot) & (tk < kj) & (c < S(c, 26))
    return out(buy, sell, d, slm, None, cool=10, maxday=maxday)


def adx_pull(d, n=20, lvl=22, slm=2.0, maxday=0):
    """strong trend (ADX >= lvl and rising over 3 candles, +DI > -DI); price dips to EMA(n) and closes back above -> buy."""
    o, h, l, c, t, v, a = base(d)
    pdi, mdi, adx = X.adx_di(h, l, c)
    e = ema(c, n)
    with np.errstate(invalid="ignore"):
        strong = (adx >= lvl) & (adx > S(adx, 3))
        buy = strong & (pdi > mdi) & (l <= e) & (c > e) & (c > o)
        sell = strong & (mdi > pdi) & (h >= e) & (c < e) & (c < o)
    return out(buy, sell, d, slm, _sw_stop(buy, c, h, l, a), cool=8, maxday=maxday)


def donch_mid(d, big=55, n=20, within=12, slm=2.0, maxday=0):
    """price made a fresh `big`-candle high in the last `within` candles, pulls back to the middle of the n-candle Donchian
    channel and closes back above it with an up candle -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    hb = S(L._roll_max(h, big)); lb = S(L._roll_min(l, big))
    with np.errstate(invalid="ignore"):
        nh = L._roll_max(nz((h > hb).astype(float) * 1.0), within) > 0
        nl = L._roll_max(nz((l < lb).astype(float) * 1.0), within) > 0
        mid = (L._roll_max(h, n) + L._roll_min(l, n)) / 2
        buy = nh & ~nl & (l <= mid) & (c > mid) & (c > o)
        sell = nl & ~nh & (h >= mid) & (c < mid) & (c < o)
    return out(buy, sell, d, slm, _sw_stop(buy, c, h, l, a, 8), cool=10, maxday=maxday)


def macd_div(d, look=20, slm=2.0, maxday=0):
    """MACD-histogram divergence: low is the lowest of `look` candles but the histogram now is higher than its low of the
    older part of the window (and negative, turning up) -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    m, hi = SW.macd_hist(c)
    old_min = S(L._roll_min(nz(hi, 0), look - 5), 5); old_max = S(L._roll_max(nz(hi, 0), look - 5), 5)
    with np.errstate(invalid="ignore"):
        buy = (l <= L._roll_min(l, look)) & (hi < 0) & (hi > S(hi)) & (hi > 0.6 * old_min) & (old_min < 0) & (c > o)
        sell = (h >= L._roll_max(h, look)) & (hi > 0) & (hi < S(hi)) & (hi < 0.6 * old_max) & (old_max > 0) & (c < o)
    return out(buy, sell, d, slm, _sw_stop(buy, c, h, l, a, 4), cool=10, maxday=maxday)


# ---------------------------------------------------------------- DAY / WEEK LEVELS
def _prev_day_hlc(d):
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    N = len(c); PH = np.full(N, np.nan); PL = np.full(N, np.nan); PC = np.full(N, np.nan)
    last = None
    for s, e in zip(st, en):
        if last is not None:
            PH[s:e], PL[s:e], PC[s:e] = last
        if e - s >= 4:
            last = (h[s:e].max(), l[s:e].min(), c[e - 1])
    return PH, PL, PC, st, en


def camarilla(d, mode="break", slm=2.0):
    """daily Camarilla levels from the previous Cairo day. break: first close beyond H4 (L4) -> go with it.
    fade: price tags H3 (L3) and closes back inside with a down (up) candle -> fade toward the pivot. Once a day."""
    o, h, l, c, t, v, a = base(d)
    PH, PL, PC, st, en = _prev_day_hlc(d)
    rg = PH - PL
    H3 = PC + rg * 1.1 / 4; L3 = PC - rg * 1.1 / 4; H4 = PC + rg * 1.1 / 2; L4 = PC - rg * 1.1 / 2
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        if not np.isfinite(rg[s]) or rg[s] <= 0:
            continue
        for i in range(s + 1, e):
            if not np.isfinite(a[i]):
                continue
            if mode == "break":
                if c[i] > H4[i] and c[i - 1] <= H4[i] and c[i] > o[i]:
                    buy[i] = True; sl[i] = c[i] - H3[i] + 0.3 * a[i]; break
                if c[i] < L4[i] and c[i - 1] >= L4[i] and c[i] < o[i]:
                    sell[i] = True; sl[i] = L3[i] - c[i] + 0.3 * a[i]; break
            else:
                if h[i] >= H3[i] and c[i] < H3[i] and c[i] < o[i] and h[i] < H4[i]:
                    sell[i] = True; sl[i] = H4[i] - c[i] + 0.2 * a[i]; break
                if l[i] <= L3[i] and c[i] > L3[i] and c[i] > o[i] and l[i] > L4[i]:
                    buy[i] = True; sl[i] = c[i] - L4[i] + 0.2 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def pivot_break(d, slm=2.0):
    """classic floor pivots of the previous Cairo day: first close above R1 (below S1) after the day opened between S1 and
    R1, with the close above (below) the pivot P -> go. Once a day. Stop back under R1 (above S1)."""
    o, h, l, c, t, v, a = base(d)
    PH, PL, PC, st, en = _prev_day_hlc(d)
    P = (PH + PL + PC) / 3; R1 = 2 * P - PL; S1 = 2 * P - PH
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        if not np.isfinite(P[s]) or not (S1[s] < o[s] < R1[s]):
            continue
        for i in range(s + 1, e):
            if not np.isfinite(a[i]):
                continue
            if c[i] > R1[i] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - R1[i] + 0.6 * a[i]; break
            if c[i] < S1[i] and c[i] < o[i]:
                sell[i] = True; sl[i] = S1[i] - c[i] + 0.6 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def week_open_reclaim(d, trend=100, slm=2.0, maxday=1):
    """weekly open (first candle of the week, Cairo Monday) reclaim: close crosses back above the week open while EMA(trend)
    rises -> buy (mirror). At most maxday a day."""
    o, h, l, c, t, v, a = base(d)
    mod, day = L.cairo_minutes(t)
    wk = (day + 3) // 7                                     # day 0 = Thu 1 Jan 1970 -> weeks start on Monday
    N = len(c); wo = np.full(N, np.nan)
    st = np.r_[0, np.flatnonzero(np.diff(wk)) + 1]; en = np.r_[st[1:], N]
    for s, e in zip(st, en):
        wo[s:e] = o[s]
    wo[:en[0]] = np.nan                                     # first (maybe partial) week: unknown open
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = up & crossup(c, wo) & (c > o)
        sell = dn & crossdn(c, wo) & (c < o)
    return out(buy, sell, d, slm, _sw_stop(buy, c, h, l, a), cool=8, maxday=maxday)


# ---------------------------------------------------------------- VOLUME (past candles' volume only)
def mfi(h, l, c, v, n=14):
    tp = (h + l + c) / 3; mf = tp * v; d_ = np.r_[0, np.diff(tp)]
    pos = L._roll_mean(np.where(d_ > 0, mf, 0.0), n); neg = L._roll_mean(np.where(d_ < 0, mf, 0.0), n)
    with np.errstate(invalid="ignore", divide="ignore"):
        return 100 - 100 / (1 + pos / np.maximum(neg, 1e-12))


def mfi_pull(d, trend=100, lo=30, slm=2.0, maxday=0):
    """Money Flow Index pullback: EMA(trend) rising, MFI was under lo in the last 6 candles and now crosses up through 45
    -> buy (mirror with 100-lo / 55)."""
    o, h, l, c, t, v, a = base(d)
    m = mfi(h, l, c, v); up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = up & (L._roll_min(nz(m, 50), 6) < lo) & crossup(m, _lvl(c, 45))
        sell = dn & (L._roll_max(nz(m, 50), 6) > 100 - lo) & crossdn(m, _lvl(c, 55))
    return out(buy, sell, d, slm, _sw_stop(buy, c, h, l, a), cool=8, maxday=maxday)


def cmf_cross(d, n=20, lvl=0.05, trend=50, slm=2.0, maxday=0):
    """Chaikin money flow crosses above +lvl (below -lvl) with price above a rising EMA(trend) (below a falling one) -> go."""
    o, h, l, c, t, v, a = base(d)
    with np.errstate(invalid="ignore", divide="ignore"):
        mfm = np.where(h > l, ((c - l) - (h - c)) / np.maximum(h - l, 1e-12), 0.0)
        cmf = L._roll_mean(mfm * v, n) / np.maximum(L._roll_mean(v, n), 1e-12)
    up, dn = trend_ok(c, trend)
    buy = up & crossup(cmf, _lvl(c, lvl)); sell = dn & crossdn(cmf, _lvl(c, -lvl))
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def force_pull(d, trend=50, slm=2.0, maxday=0):
    """Elder force index: trend up (EMA(trend) rising, close above it), 2-EMA of force index dips below zero and now turns
    back above zero -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    fi = ema(np.r_[0, np.diff(c)] * v, 2)
    up, dn = trend_ok(c, trend)
    z = _lvl(c, 0)
    buy = up & crossup(fi, z) & (c > o); sell = dn & crossdn(fi, z) & (c < o)
    return out(buy, sell, d, slm, _sw_stop(buy, c, h, l, a), cool=8, maxday=maxday)


def klinger(d, f=34, s=55, g=13, trend=100, slm=2.0, maxday=0):
    """Klinger volume oscillator crosses its signal line below zero (above zero) in the direction of EMA(trend) -> go."""
    o, h, l, c, t, v, a = base(d)
    tp = h + l + c; tr = np.where(np.r_[0, np.diff(tp)] >= 0, 1.0, -1.0)
    vf = v * tr
    kvo = ema(vf, f) - ema(vf, s); sg = ema(kvo, g)
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = up & crossup(kvo, sg) & (kvo < 0)
        sell = dn & crossdn(kvo, sg) & (kvo > 0)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def vwmacd(d, f=12, s=26, g=9, slm=2.0, maxday=0):
    """volume-weighted MACD (VWMA12 - VWMA26) crosses its signal line while above zero (below zero) -> go with the trend."""
    o, h, l, c, t, v, a = base(d)
    with np.errstate(invalid="ignore", divide="ignore"):
        vw = lambda n: L._roll_mean(c * v, n) / np.maximum(L._roll_mean(v, n), 1e-12)
        m = vw(f) - vw(s)
    sg = ema(m, g)
    with np.errstate(invalid="ignore"):
        buy = crossup(m, sg) & (m > 0); sell = crossdn(m, sg) & (m < 0)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def _prev_week_profile(d):
    o, h, l, c, t, v, a = base(d)
    mod, day = L.cairo_minutes(t)
    wk = (day + 3) // 7; tp = (h + l + c) / 3
    N = len(c); P = np.full(N, np.nan); H = np.full(N, np.nan); Lo = np.full(N, np.nan)
    st = np.r_[0, np.flatnonzero(np.diff(wk)) + 1]; en = np.r_[st[1:], N]
    last = None
    for s, e in zip(st, en):
        if last is not None:
            P[s:e], H[s:e], Lo[s:e] = last
        if e - s >= 20:
            last = W.profile(tp[s:e], v[s:e], 32)
    return P, H, Lo


def pw_va_retest(d, slm=2.0, maxday=1):
    """previous-week value area retest: price has closed above last week's VAH for the last 3 candles before this one,
    dips to the VAH (low <= VAH) and closes back above with an up candle -> buy (mirror at VAL)."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = _prev_week_profile(d)
    with np.errstate(invalid="ignore"):
        above = (S(c) > H) & (S(c, 2) > H) & (S(c, 3) > H)
        below = (S(c) < Lo) & (S(c, 2) < Lo) & (S(c, 3) < Lo)
        buy = above & (l <= H + 0.1 * a) & (c > H) & (c > o)
        sell = below & (h >= Lo - 0.1 * a) & (c < Lo) & (c < o)
        sl = np.where(buy, c - np.minimum(l, H) + 0.5 * a, np.maximum(h, Lo) - c + 0.5 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=8, maxday=maxday)


def asia_va_break(d, until=1020, vm=1.0, slm=2.0):
    """Asia value-area break: volume profile of the Cairo 00:00-09:00 candles; between 09:00 and `until` two closes in a
    row above the Asia VAH (below VAL) with volume above the 20-candle average -> go. Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    tp = (h + l + c) / 3; av = S(L._roll_mean(v, 20))
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        asia = [i for i in range(s, e) if mod[i] < 540]
        if len(asia) < 4 or mod[s] > 60:
            continue
        P, VH, VL = W.profile(tp[asia], v[asia], 24)
        for i in range(asia[-1] + 2, e):
            if mod[i] < 540 or mod[i] >= until or not (np.isfinite(a[i]) and np.isfinite(av[i])):
                continue
            if c[i] > VH and c[i - 1] > VH and v[i] >= vm * av[i] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - P + 0.3 * a[i]; break
            if c[i] < VL and c[i - 1] < VL and v[i] >= vm * av[i] and c[i] < o[i]:
                sell[i] = True; sl[i] = P - c[i] + 0.3 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def poc_vwap_pull(d, after=240, near=0.6, slm=2.0):
    """developing day POC and day VWAP close together (within `near` ATR) and both under price after `after` minutes of the
    Cairo day: price pulls back into that zone and closes back above it with an up candle -> buy (mirror). Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    tp = (h + l + c) / 3
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        if mod[s] > 60:
            continue
        cv = np.cumsum(tp[s:e] * v[s:e]); cw = np.cumsum(v[s:e])
        for i in range(s + 4, e):
            if mod[i] < after or not np.isfinite(a[i]):
                continue
            vw = cv[i - s - 1] / cw[i - s - 1]                  # VWAP and POC of the day BEFORE this candle
            P = W.profile(tp[s:i], v[s:i], 20)[0]
            if abs(vw - P) > near * a[i]:
                continue
            zt, zb = max(vw, P), min(vw, P)
            if c[i - 1] > zt + 0.3 * a[i] and l[i] <= zt and c[i] > zt and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - min(l[i], zb) + 0.4 * a[i]; break
            if c[i - 1] < zb - 0.3 * a[i] and h[i] >= zb and c[i] < zb and c[i] < o[i]:
                sell[i] = True; sl[i] = max(h[i], zt) - c[i] + 0.4 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)
