# s9855_tvlib.py - helpers for the weekly batch #4 (1 Jan 2027): MEDIUM 2-4 h / SLOW 4-8 h scripts, no scalps, no guards.
# New idea families: popular open-source TradingView indicators turned into rule-based entries (Squeeze Momentum, QQE,
# WaveTrend, SSL channel, Range Filter, zero-lag EMA cross, Volty-Expan-Close, Awesome Oscillator, KST, Choppiness),
# Larry Williams daily volatility breakout, z-score mean reversion in a trend, daily close-location continuation, outside bars,
# and VOLUME ideas from PAST candles only (anchored VWAP from the last confirmed swing, Ease of Movement, Volume Zone
# Oscillator, high-volume-bar level retest, 3-day balance -> imbalance breakout of the composite value area, fractal break
# with volume).
# Only numpy + salylib + older helper libs. Not a script itself (file name ends with "lib").
# Every helper uses ONLY past/current candles: a signal on candle i never changes when later candles arrive.
import numpy as np
import salylib as L
import s8801_weeklib as W
import s9700_slowlib as X
import s9741_swinglib as SW
import s9824_indexlib as IX

base = W.base
out = X.out
S = L._shift
ema = SW.ema
sma = SW.sma
crossup = SW.crossup
crossdn = SW.crossdn
trend_ok = SW.trend_ok
_days = SW._days


def _std(x, n):
    x = np.asarray(x, float); r = np.full(len(x), np.nan)
    if len(x) >= n:
        r[n - 1:] = np.lib.stride_tricks.sliding_window_view(x, n).std(axis=1)
    return r


def _linreg_end(x, n):
    """end value of the least-squares line through the last n values."""
    x = np.asarray(x, float); r = np.full(len(x), np.nan)
    if len(x) >= n:
        w = np.lib.stride_tricks.sliding_window_view(x, n)
        k = np.arange(n, dtype=float); km = k.mean()
        slope = ((w - w.mean(axis=1, keepdims=True)) * (k - km)).sum(axis=1) / ((k - km) ** 2).sum()
        r[n - 1:] = w.mean(axis=1) + slope * (n - 1 - km)
    return r


def _slope_up(e):
    with np.errstate(invalid="ignore"):
        return e > S(e, 3), e < S(e, 3)


def _sw_stop(buy, c, h, l, a, k=8, pad=0.3, cap=3.0):
    with np.errstate(invalid="ignore"):
        sl = np.where(buy, c - L._roll_min(l, k) + pad * a, L._roll_max(h, k) - c + pad * a)
    return np.minimum(sl, cap * a)


def _pack(buy, sell, d, slm, k=8, cool=4, maxday=1):
    o, h, l, c, t, v, a = base(d)
    return out(buy, sell, d, slm, _sw_stop(np.asarray(buy, bool), c, h, l, a, k), cool=cool, maxday=maxday)


# ---------------------------------------------------------------- TradingView-style momentum / trend
def sqz_mom(d, n=20, kc=1.5, minsq=4, trend=100, slm=2.0, maxday=1):
    """LazyBear Squeeze Momentum: Bollinger(2) inside Keltner(kc) for >= minsq candles, then the squeeze fires; momentum
    (linreg of close minus the Donchian/SMA midline) is positive and rising, EMA(trend) rising -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    m = sma(c, n); sd = _std(c, n); rng = sma(L._true_range(h, l, c), n)
    with np.errstate(invalid="ignore"):
        on = (m + 2 * sd < m + kc * rng) & (m - 2 * sd > m - kc * rng)
    cnt = np.zeros(len(c))
    for i in range(1, len(c)):
        cnt[i] = cnt[i - 1] + 1 if on[i] else 0
    mid = (L._roll_max(h, n) + L._roll_min(l, n)) / 2
    val = _linreg_end(c - (mid + m) / 2, n)
    up, dn = _slope_up(ema(c, trend))
    with np.errstate(invalid="ignore"):
        fire = ~on & (S(cnt) >= minsq)
        buy = fire & (val > 0) & (val > S(val)) & up
        sell = fire & (val < 0) & (val < S(val)) & dn
    return _pack(buy, sell, d, slm, maxday=maxday)


def qqe_cross(d, n=14, sf=5, qf=4.236, trend=100, slm=2.0, maxday=1):
    """QQE: smoothed RSI crosses its ATR-of-RSI trailing line while on the right side of 50 and EMA(trend) agrees -> go."""
    o, h, l, c, t, v, a = base(d)
    r = W.rsi(c, n)
    rm = ema(r, sf)
    ar = np.abs(rm - S(rm))
    dar = ema(ema(ar, 2 * n - 1), 2 * n - 1) * qf
    tl = np.full(len(c), np.nan)
    for i in range(1, len(c)):
        if not (np.isfinite(rm[i]) and np.isfinite(dar[i])):
            continue
        p = tl[i - 1] if np.isfinite(tl[i - 1]) else rm[i] - dar[i]
        pr = rm[i - 1]
        if rm[i] > p and pr > p:
            tl[i] = max(p, rm[i] - dar[i])
        elif rm[i] < p and pr < p:
            tl[i] = min(p, rm[i] + dar[i])
        elif rm[i] > p:
            tl[i] = rm[i] - dar[i]
        else:
            tl[i] = rm[i] + dar[i]
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = crossup(rm, tl) & (rm > 50) & up
        sell = crossdn(rm, tl) & (rm < 50) & dn
    return _pack(buy, sell, d, slm, maxday=maxday)


def wavetrend(d, n1=10, n2=21, lvl=40, trend=100, slm=2.0, maxday=1):
    """LazyBear WaveTrend: wt1 crosses above wt2 below -lvl while EMA(trend) is rising -> buy the dip (mirror)."""
    o, h, l, c, t, v, a = base(d)
    ap = (h + l + c) / 3
    esa = ema(ap, n1); dd = ema(np.abs(ap - esa), n1)
    with np.errstate(invalid="ignore", divide="ignore"):
        ci = (ap - esa) / (0.015 * dd)
    wt1 = ema(ci, n2); wt2 = sma(wt1, 4)
    up, dn = _slope_up(ema(c, trend))
    with np.errstate(invalid="ignore"):
        buy = crossup(wt1, wt2) & (wt1 < -lvl) & up
        sell = crossdn(wt1, wt2) & (wt1 > lvl) & dn
    return _pack(buy, sell, d, slm, maxday=maxday)


def ssl_flip(d, n=10, trend=100, slm=2.0, maxday=1):
    """SSL channel (SMA of highs / SMA of lows): close above the high-SMA flips it up -> buy with the EMA trend (mirror)."""
    o, h, l, c, t, v, a = base(d)
    sh = sma(h, n); sl_ = sma(l, n)
    hlv = np.zeros(len(c))
    for i in range(1, len(c)):
        hlv[i] = 1 if c[i] > sh[i] else (-1 if c[i] < sl_[i] else hlv[i - 1])
    up, dn = trend_ok(c, trend)
    buy = (hlv > 0) & (S(hlv) <= 0) & up
    sell = (hlv < 0) & (S(hlv) >= 0) & dn
    return _pack(buy, sell, d, slm, maxday=maxday)


def range_filter(d, per=50, mult=2.5, slm=2.0, maxday=1):
    """guikroth Range Filter: a filter line that moves only when price leaves a smoothed range; its direction turns up and
    close is above it -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    ac = np.abs(c - S(c))
    rng = ema(ema(ac, per), 2 * per - 1) * mult
    f = np.full(len(c), np.nan); dirn = np.zeros(len(c))
    for i in range(1, len(c)):
        if not np.isfinite(rng[i]):
            continue
        p = f[i - 1] if np.isfinite(f[i - 1]) else c[i]
        f[i] = max(p, c[i] - rng[i]) if c[i] > p else min(p, c[i] + rng[i])
        dirn[i] = 1 if f[i] > p else (-1 if f[i] < p else dirn[i - 1])
    buy = (dirn > 0) & (S(dirn) <= 0) & (c > f)
    sell = (dirn < 0) & (S(dirn) >= 0) & (c < f)
    return _pack(buy, sell, d, slm, maxday=maxday)


def zlema(x, n):
    lag = (n - 1) // 2
    return ema(2 * x - np.r_[np.full(lag, x[0]), x[:-lag]] if lag else x, n)


def zl_cross(d, f=21, s=55, slm=2.0, maxday=1):
    """zero-lag EMA(f) crosses zero-lag EMA(s), close on the same side of the slow line -> go."""
    o, h, l, c, t, v, a = base(d)
    zf = zlema(c, f); zs = zlema(c, s)
    with np.errstate(invalid="ignore"):
        buy = crossup(zf, zs) & (c > zs)
        sell = crossdn(zf, zs) & (c < zs)
    return _pack(buy, sell, d, slm, maxday=maxday)


def volty_expan(d, n=5, k=1.0, trend=50, slm=2.0, maxday=1):
    """TradingView 'Volty Expan Close': close runs more than k x SMA(true range, n) beyond the previous close, with the
    EMA trend -> go."""
    o, h, l, c, t, v, a = base(d)
    atr = S(sma(L._true_range(h, l, c), n))
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = (c > S(c) + k * atr) & (c > o) & up
        sell = (c < S(c) - k * atr) & (c < o) & dn
    return _pack(buy, sell, d, slm, maxday=maxday, cool=8)


def ao_cross(d, trend=100, slm=2.0, maxday=1):
    """Bill Williams Awesome Oscillator (SMA5 - SMA34 of the median price) crosses zero with the EMA trend -> go."""
    o, h, l, c, t, v, a = base(d)
    hl2 = (h + l) / 2
    ao = sma(hl2, 5) - sma(hl2, 34)
    z = np.zeros(len(c))
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = crossup(ao, z) & up
        sell = crossdn(ao, z) & dn
    return _pack(buy, sell, d, slm, maxday=maxday, cool=8)


def kst_pull(d, trend=150, slm=2.0, maxday=1):
    """Pring KST crosses its 9-signal line from below zero while EMA(trend) is rising -> buy the pullback (mirror)."""
    o, h, l, c, t, v, a = base(d)
    with np.errstate(invalid="ignore", divide="ignore"):
        roc = lambda k: 100 * (c / S(c, k) - 1)
        kst = sma(roc(10), 10) + 2 * sma(roc(15), 10) + 3 * sma(roc(20), 10) + 4 * sma(roc(30), 15)
    sg = sma(kst, 9)
    up, dn = _slope_up(ema(c, trend))
    with np.errstate(invalid="ignore"):
        buy = crossup(kst, sg) & (kst < 0) & up
        sell = crossdn(kst, sg) & (kst > 0) & dn
    return _pack(buy, sell, d, slm, maxday=maxday)


def chop_trend(d, n=14, hi=58, lo=45, slm=2.0, maxday=1):
    """Choppiness Index drops from a range (> hi in the last 2n candles) below lo = a trend starts; go with EMA(20) slope
    and the close beyond the n-candle midpoint."""
    o, h, l, c, t, v, a = base(d)
    tr = L._true_range(h, l, c)
    hh = L._roll_max(h, n); ll = L._roll_min(l, n)
    with np.errstate(invalid="ignore", divide="ignore"):
        ch = 100 * np.log10(sma(tr, n) * n / (hh - ll)) / np.log10(n)
        was = L._roll_max(np.where(np.isfinite(ch), ch, 0), 2 * n) > hi
        go = crossdn(ch, np.full(len(c), float(lo))) & was
    up, dn = _slope_up(ema(c, 20))
    mid = (hh + ll) / 2
    with np.errstate(invalid="ignore"):
        buy = go & up & (c > mid)
        sell = go & dn & (c < mid)
    return _pack(buy, sell, d, slm, maxday=maxday)


def zscore_mr(d, n=50, z=2.0, trend=200, slm=2.0, maxday=1):
    """z-score of close vs its n-SMA crosses back above -z while EMA(trend) is still rising -> buy the stretch (mirror)."""
    o, h, l, c, t, v, a = base(d)
    with np.errstate(invalid="ignore", divide="ignore"):
        zs = (c - sma(c, n)) / _std(c, n)
    up, dn = _slope_up(ema(c, trend))
    with np.errstate(invalid="ignore"):
        buy = crossup(zs, np.full(len(c), -z)) & up
        sell = crossdn(zs, np.full(len(c), z)) & dn
    return _pack(buy, sell, d, slm, k=12, maxday=maxday)


def outside_bar(d, trend=50, top=0.25, big=0.8, slm=2.0, maxday=1):
    """outside candle (higher high AND lower low than the last one), range >= big x ATR, closes in the top quarter, with
    the EMA trend -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    up, dn = trend_ok(c, trend)
    rg = h - l
    with np.errstate(invalid="ignore", divide="ignore"):
        ob = (h > S(h)) & (l < S(l)) & (rg >= big * S(a))
        buy = ob & (c > o) & (h - c <= top * rg) & up
        sell = ob & (c < o) & (c - l <= top * rg) & dn
    return _pack(buy, sell, d, slm, k=2, maxday=maxday)


# ---------------------------------------------------------------- daily structure
def lw_vbo(d, start=0, k=0.5, until=1260, n_days=20, slm=2.0):
    """Larry Williams volatility breakout: from the first candle at/after `start` (Cairo), close beyond the day's open
    +/- k x YESTERDAY's range, daily trend not against it -> go. Once a day. Stop back at the day open (1-3 ATR)."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = IX._daily(d, n_days)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for j in range(1, len(st)):
        s, e = st[j], en[j]
        R = DH[j - 1] - DL[j - 1]
        i0 = next((i for i in range(s, e) if mod[i] >= start), None)
        if i0 is None or not (R > 0):
            continue
        op = o[i0]
        for i in range(i0, e):
            if mod[i] >= until or not np.isfinite(a[i]):
                continue
            if tr[j] >= 0 and c[i] > op + k * R:
                buy[i] = True; sl[i] = c[i] - op; break
            if tr[j] <= 0 and c[i] < op - k * R:
                sell[i] = True; sl[i] = op - c[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def close_loc(d, start=540, until=960, top=0.8, slm=2.0):
    """yesterday closed in the top 20% of its range -> today, after `start` (Cairo), the first up candle that closes above
    yesterday's close -> buy (mirror for a close in the bottom 20%). Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = IX._daily(d, 20)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    for j in range(1, len(st)):
        R = DH[j - 1] - DL[j - 1]
        if not (R > 0):
            continue
        loc = (DC[j - 1] - DL[j - 1]) / R
        side = 1 if loc >= top else (-1 if loc <= 1 - top else 0)
        if side == 0:
            continue
        for i in range(st[j], en[j]):
            if mod[i] < start or mod[i] >= until or not np.isfinite(a[i]):
                continue
            if side > 0 and c[i] > DC[j - 1] and c[i] > o[i]:
                buy[i] = True; break
            if side < 0 and c[i] < DC[j - 1] and c[i] < o[i]:
                sell[i] = True; break
    return _pack(buy, sell, d, slm, k=8, cool=0, maxday=0)


# ---------------------------------------------------------------- VOLUME (past candles only)
def avwap_pivot(d, k=5, trend=100, slm=2.0, maxday=1):
    """anchored VWAP from the last CONFIRMED swing low (k candles each side, known k candles later): in an uptrend price
    dips to that AVWAP and closes back above it with an up candle -> buy. Mirror from the last swing high. Once per anchor."""
    o, h, l, c, t, v, a = base(d)
    tp = (h + l + c) / 3
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    up, dn = trend_ok(c, trend)
    lo_pv = lo_v = hi_pv = hi_v = 0.0; lo_on = hi_on = False
    for i in range(2 * k, N):
        p = i - k
        if l[p] == l[p - k:i + 1].min():                  # swing low at p, confirmed now (uses bars up to i only)
            lo_pv = float((tp[p:i] * v[p:i]).sum()); lo_v = float(v[p:i].sum()); lo_on = True
        if h[p] == h[p - k:i + 1].max():
            hi_pv = float((tp[p:i] * v[p:i]).sum()); hi_v = float(v[p:i].sum()); hi_on = True
        if lo_on:
            av = lo_pv / lo_v
            if up[i] and l[i] <= av < c[i] and c[i] > o[i]:
                buy[i] = True; lo_on = False
        if hi_on:
            av = hi_pv / hi_v
            if dn[i] and h[i] >= av > c[i] and c[i] < o[i]:
                sell[i] = True; hi_on = False
        lo_pv += tp[i] * v[i]; lo_v += v[i]; hi_pv += tp[i] * v[i]; hi_v += v[i]
    return _pack(buy, sell, d, slm, k=2 * k, maxday=maxday)


def eom_cross(d, n=14, trend=50, slm=2.0, maxday=1):
    """Arms Ease of Movement (midpoint move x range / volume, n-SMA) crosses zero with the EMA trend -> go."""
    o, h, l, c, t, v, a = base(d)
    hl2 = (h + l) / 2
    with np.errstate(invalid="ignore", divide="ignore"):
        emv = (hl2 - S(hl2)) * (h - l) / (v / np.nanmedian(v))
    e = sma(emv, n)
    up, dn = trend_ok(c, trend)
    z = np.zeros(len(c))
    with np.errstate(invalid="ignore"):
        buy = crossup(e, z) & up
        sell = crossdn(e, z) & dn
    return _pack(buy, sell, d, slm, maxday=maxday, cool=8)


def vzo_cross(d, n=14, lvl=0.0, trend=60, slm=2.0, maxday=1):
    """Khalil/Steckler Volume Zone Oscillator (signed volume EMA / volume EMA) crosses above lvl while price is above a
    rising EMA(trend) -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    sv = np.sign(c - S(c)) * v
    with np.errstate(invalid="ignore", divide="ignore"):
        vz = 100 * ema(np.nan_to_num(sv), n) / ema(v, n)
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = crossup(vz, np.full(len(c), lvl)) & up
        sell = crossdn(vz, np.full(len(c), -lvl)) & dn
    return _pack(buy, sell, d, slm, maxday=maxday, cool=8)


def hv_level(d, n=50, m=2.5, within=40, slm=2.0, maxday=1):
    """a high-volume candle (volume > m x the PAST n-candle average) marks its midpoint; within `within` candles price comes
    back to that level and closes away from it in the candle's direction -> go. Once per level."""
    o, h, l, c, t, v, a = base(d)
    va = S(sma(v, n))
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    lvl = np.nan; side = 0; born = -1
    for i in range(1, N):
        if side and i - born <= within and i - born >= 2 and np.isfinite(a[i]):
            if side > 0 and l[i] <= lvl < c[i] and c[i] > o[i]:
                buy[i] = True; side = 0
            elif side < 0 and h[i] >= lvl > c[i] and c[i] < o[i]:
                sell[i] = True; side = 0
        if np.isfinite(va[i]) and v[i] > m * va[i] and abs(c[i] - o[i]) > 0.5 * (h[i] - l[i]):
            lvl = (h[i] + l[i]) / 2; side = 1 if c[i] > o[i] else -1; born = i
    return _pack(buy, sell, d, slm, k=6, maxday=maxday)


def balance_break(d, nd=3, vm=1.0, start=540, until=1260, slm=2.0):
    """VOLUME PROFILE balance -> imbalance: the value areas of the last nd completed Cairo days all overlap (balance);
    today a close beyond the nd-day COMPOSITE value area with volume above its past-20 average -> go. Once a day.
    Stop back at the composite POC (1-3 ATR)."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    tp = (h + l + c) / 3
    va20 = S(sma(v, 20))
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    prof = [W.profile(tp[s:e], v[s:e]) if e - s >= 8 else None for s, e in zip(st, en)]
    for j in range(nd, len(st)):
        ps = prof[j - nd:j]
        if any(p is None for p in ps):
            continue
        if max(p[2] for p in ps) >= min(p[1] for p in ps):
            continue
        s0 = st[j - nd]; P, H, Lo = W.profile(tp[s0:st[j]], v[s0:st[j]])
        for i in range(st[j], en[j]):
            if mod[i] < start or mod[i] >= until or not np.isfinite(a[i]) or not np.isfinite(va20[i]):
                continue
            if v[i] < vm * va20[i]:
                continue
            if c[i] > H and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - P; break
            if c[i] < Lo and c[i] < o[i]:
                sell[i] = True; sl[i] = P - c[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def fractal_vol(d, trend=50, vm=1.2, slm=2.0, maxday=1):
    """Bill Williams fractal breakout: close above the last confirmed up-fractal (known 2 candles later) with volume above
    vm x its past-20 average, in the EMA trend -> buy (mirror). Once per fractal."""
    o, h, l, c, t, v, a = base(d)
    va = S(sma(v, 20))
    up, dn = trend_ok(c, trend)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    fh = fl = np.nan
    for i in range(4, N):
        p = i - 2
        if h[p] > max(h[p - 2], h[p - 1], h[p + 1], h[p + 2]):
            fh = h[p]
        if l[p] < min(l[p - 2], l[p - 1], l[p + 1], l[p + 2]):
            fl = l[p]
        vok = np.isfinite(va[i]) and v[i] > vm * va[i]
        if np.isfinite(fh) and c[i] > fh and vok and up[i]:
            buy[i] = True; fh = np.nan
        elif np.isfinite(fl) and c[i] < fl and vok and dn[i]:
            sell[i] = True; fl = np.nan
    return _pack(buy, sell, d, slm, k=6, maxday=maxday)
