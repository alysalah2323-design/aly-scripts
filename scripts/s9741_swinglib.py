# s9741_swinglib.py - helpers for the 1 Jan 2027 weekly batch: MEDIUM (2-4 h) and SLOW (4-8 h) trades only (no scalps, no guards).
# New families: Hull / KAMA / Elder impulse / Williams %R / Parabolic SAR / Aroon / StochRSI / CCI / UT-bot / Vortex / TSI trend ideas,
# day & week structure (prev-day break-retest, prior-week break, weekly VWAP, day fib pullback), swing patterns (RSI divergence,
# Connors 3-down pullback, Williams fractal + alligator, Heikin-Ashi turn) and VOLUME PROFILE (value-area rotation, acceptance above
# value, low-volume "vacuum" break, value migration pullback).
# Only numpy + salylib + s8801_weeklib + s9700_slowlib. Not a script itself (file name ends with "lib").
# Every helper uses ONLY past/current candles: a signal on candle i never changes when later candles arrive.
import numpy as np
import salylib as L
import s8801_weeklib as W
import s9700_slowlib as X

base = W.base
rsi = W.rsi
out = X.out
S = L._shift


# ---------------------------------------------------------------- small tools
def ema(x, n):
    """EMA that starts at the first finite value (NaN before it and for the first n values after it)."""
    x = np.asarray(x, float); r = np.full(len(x), np.nan)
    f = np.flatnonzero(np.isfinite(x))
    if len(f) == 0:
        return r
    s = f[0]; k = 2 / (n + 1); m = x[s]; r[s] = m
    for i in range(s + 1, len(x)):
        if np.isfinite(x[i]):
            m = m + k * (x[i] - m)
        r[i] = m
    r[:min(len(x), s + n)] = np.nan
    return r


def sma(x, n):
    """simple mean of the last n values (NaN while any of them is NaN; NaN at the start does not poison later values)."""
    x = np.asarray(x, float); r = np.full(len(x), np.nan)
    if len(x) >= n:
        r[n - 1:] = np.lib.stride_tricks.sliding_window_view(x, n).mean(axis=1)
    return r


def wma(x, n):
    n = max(int(n), 1); x = np.asarray(x, float); r = np.full(len(x), np.nan)
    if len(x) >= n:
        w = np.arange(1, n + 1, dtype=float)
        r[n - 1:] = np.lib.stride_tricks.sliding_window_view(x, n) @ w / w.sum()
    return r


def hma(x, n):
    return wma(2 * wma(x, n // 2) - wma(x, n), int(np.sqrt(n)))


def crossup(a, b):
    with np.errstate(invalid="ignore"):
        return (a > b) & (S(a) <= S(b))


def crossdn(a, b):
    with np.errstate(invalid="ignore"):
        return (a < b) & (S(a) >= S(b))


def nz(x, v=0.0):
    return np.where(np.isfinite(x), x, v)


def macd_hist(c, f=12, s=26, g=9):
    m = ema(c, f) - ema(c, s)
    return m, m - ema(m, g)


def trend_ok(c, n):
    e = ema(c, n)
    with np.errstate(invalid="ignore"):
        return (c > e) & (e > S(e, 3)), (c < e) & (e < S(e, 3))


# ---------------------------------------------------------------- TREND
def hull_turn(d, n=55, trend=200, slm=2.0, maxday=0):
    """Hull MA(n) turns up (down) while price is above (below) it and on the right side of EMA(trend) -> go."""
    o, h, l, c, t, v, a = base(d)
    hm = hma(c, n); up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = (hm > S(hm)) & (S(hm) <= S(hm, 2)) & (c > hm) & up
        sell = (hm < S(hm)) & (S(hm) >= S(hm, 2)) & (c < hm) & dn
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def kama(c, n=10, f=2, s=30):
    N = len(c); r = np.full(N, np.nan); er = np.full(N, np.nan)
    if N <= n:
        return r, er
    ch = np.abs(c[n:] - c[:-n]); vol = np.convolve(np.abs(np.diff(c)), np.ones(n), "valid")
    er[n:] = ch / np.maximum(vol, 1e-12)
    fs, ss = 2 / (f + 1), 2 / (s + 1)
    r[n] = c[n]
    for i in range(n + 1, N):
        sc = (er[i] * (fs - ss) + ss) ** 2
        r[i] = r[i - 1] + sc * (c[i] - r[i - 1])
    return r, er


def kama_cross(d, n=10, er_min=0.3, slm=2.0, maxday=0):
    """close crosses KAMA(10,2,30) while KAMA slopes the same way and the efficiency ratio shows a clean move -> go."""
    o, h, l, c, t, v, a = base(d)
    k, er = kama(c, n)
    with np.errstate(invalid="ignore"):
        buy = crossup(c, k) & (k > S(k, 2)) & (er >= er_min)
        sell = crossdn(c, k) & (k < S(k, 2)) & (er >= er_min)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def elder_impulse(d, slow=65, slm=2.0, maxday=0):
    """Elder impulse turns GREEN (EMA13 rising + MACD histogram rising) while the long EMA (slow, 'first screen') rises -> buy."""
    o, h, l, c, t, v, a = base(d)
    e13 = ema(c, 13); _, hi = macd_hist(c); up, dn = trend_ok(c, slow)
    with np.errstate(invalid="ignore"):
        g = (e13 > S(e13)) & (hi > S(hi)); r = (e13 < S(e13)) & (hi < S(hi))
        buy = g & ~(S(g.astype(float)) > 0) & up & (hi > 0)
        sell = r & ~(S(r.astype(float)) > 0) & dn & (hi < 0)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def wr_pull(d, n=14, trend=50, slm=2.0, maxday=0):
    """Williams %R pullback: trend up (EMA), %R dipped under -80 in the last 6 candles and now crosses back above -50 -> buy."""
    o, h, l, c, t, v, a = base(d)
    hh = L._roll_max(h, n); ll = L._roll_min(l, n)
    with np.errstate(invalid="ignore", divide="ignore"):
        wr = -100 * (hh - c) / np.maximum(hh - ll, 1e-12)
    up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = up & (L._roll_min(nz(wr, 0), 6) < -80) & crossup(wr, np.full(len(c), -50.0))
        sell = dn & (L._roll_max(nz(wr, -100), 6) > -20) & crossdn(wr, np.full(len(c), -50.0))
        sl = np.where(buy, c - L._roll_min(l, 6) + 0.3 * a, L._roll_max(h, 6) - c + 0.3 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


def psar(h, l, step=0.02, mx=0.2):
    N = len(h); sar = np.full(N, np.nan); dr = np.zeros(N, int)
    if N < 3:
        return sar, dr
    up = h[1] >= h[0]; s = l[0] if up else h[0]; ep = h[1] if up else l[1]; af = step
    for i in range(1, N):
        s = s + af * (ep - s)
        if up:
            s = min(s, l[i - 1], l[i - 2] if i >= 2 else l[i - 1])
            if l[i] < s:
                up, s, ep, af = False, ep, l[i], step
            elif h[i] > ep:
                ep, af = h[i], min(af + step, mx)
        else:
            s = max(s, h[i - 1], h[i - 2] if i >= 2 else h[i - 1])
            if h[i] > s:
                up, s, ep, af = True, ep, h[i], step
            elif l[i] < ep:
                ep, af = l[i], min(af + step, mx)
        sar[i] = s; dr[i] = 1 if up else -1
    return sar, dr


def psar_flip(d, trend=100, slm=2.0, maxday=0):
    """Parabolic SAR flips to long (short) on the side of a rising (falling) EMA(trend) -> go. Stop 2 ATR (SAR is too tight)."""
    o, h, l, c, t, v, a = base(d)
    sar, dr = psar(h, l); pd = np.r_[0, dr[:-1]]
    up, dn = trend_ok(c, trend)
    buy = (dr == 1) & (pd == -1) & up; sell = (dr == -1) & (pd == 1) & dn
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def aroon(h, l, n=25):
    N = len(h); au = np.full(N, np.nan); ad = np.full(N, np.nan)
    if N > n:
        wh = np.lib.stride_tricks.sliding_window_view(h, n + 1); wl = np.lib.stride_tricks.sliding_window_view(l, n + 1)
        ih = n - np.argmax(wh[:, ::-1], axis=1); il = n - np.argmin(wl[:, ::-1], axis=1)   # most recent extreme
        au[n:] = 100 * ih / n; ad[n:] = 100 * il / n
    return au, ad


def aroon_cross(d, n=25, lvl=70, slm=2.0, maxday=0):
    """Aroon Up crosses above Aroon Down and is >= lvl (fresh highs) -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    au, ad = aroon(h, l, n)
    with np.errstate(invalid="ignore"):
        buy = crossup(au, ad) & (au >= lvl); sell = crossdn(au, ad) & (ad >= lvl)
        buy |= (au >= lvl) & (S(au) < lvl) & (au > ad) & (ad <= 30)
        sell |= (ad >= lvl) & (S(ad) < lvl) & (ad > au) & (au <= 30)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def stochrsi_trend(d, n=14, trend=200, slm=2.0, maxday=0):
    """StochRSI %K crosses above %D from under 0.2 while price is above a rising EMA(trend) -> buy the dip (mirror)."""
    o, h, l, c, t, v, a = base(d)
    r = rsi(c, n); mn = L._roll_min(r, n); mx = L._roll_max(r, n)
    with np.errstate(invalid="ignore", divide="ignore"):
        st = (r - mn) / np.maximum(mx - mn, 1e-9)
    k = sma(st, 3); dd = sma(k, 3); up, dn = trend_ok(c, trend)
    with np.errstate(invalid="ignore"):
        buy = up & crossup(k, dd) & (L._roll_min(nz(k, 1), 4) < 0.2)
        sell = dn & crossdn(k, dd) & (L._roll_max(nz(k, 0), 4) > 0.8)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def cci_trend(d, n=20, trend=100, slm=2.0, maxday=0):
    """CCI(20) pushes above +100 after being under 0 in the last 12 candles, price above EMA(trend) -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    tp = (h + l + c) / 3; m = sma(tp, n)
    md = np.full(len(c), np.nan)
    if len(c) >= n:
        w = np.lib.stride_tricks.sliding_window_view(tp, n)
        md[n - 1:] = np.abs(w - w.mean(axis=1)[:, None]).mean(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        cc = (tp - m) / np.maximum(0.015 * md, 1e-12)
    e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        buy = (cc > 100) & (S(cc) <= 100) & (L._roll_min(nz(cc, 0), 12) < 0) & (c > e)
        sell = (cc < -100) & (S(cc) >= -100) & (L._roll_max(nz(cc, 0), 12) > 0) & (c < e)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def ut_bot(d, key=2.0, n=10, trend=100, slm=2.0, maxday=0):
    """UT-Bot style ATR trailing stop (key x ATR(n)); close crosses it in the EMA(trend) direction -> go."""
    o, h, l, c, t, v, a0 = base(d)
    a = L._roll_mean(L._true_range(h, l, c), n); N = len(c); tr = np.full(N, np.nan)
    for i in range(1, N):
        if not np.isfinite(a[i]):
            continue
        lo = key * a[i]; p = tr[i - 1]
        if not np.isfinite(p):
            tr[i] = c[i] - lo; continue
        if c[i] > p and c[i - 1] > p:
            tr[i] = max(p, c[i] - lo)
        elif c[i] < p and c[i - 1] < p:
            tr[i] = min(p, c[i] + lo)
        else:
            tr[i] = c[i] - lo if c[i] > p else c[i] + lo
    e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        buy = crossup(c, S(tr)) & (c > e); sell = crossdn(c, S(tr)) & (c < e)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def vortex_cross(d, n=14, trend=100, slm=2.0, maxday=0):
    """Vortex VI+ crosses above VI- (mirror) with price on the same side of EMA(trend) -> go."""
    o, h, l, c, t, v, a = base(d)
    vp = np.abs(h - np.r_[l[0], l[:-1]]); vm = np.abs(l - np.r_[h[0], h[:-1]]); tr = L._true_range(h, l, c)
    with np.errstate(invalid="ignore", divide="ignore"):
        s_tr = L._roll_mean(tr, n); vip = L._roll_mean(vp, n) / s_tr; vim = L._roll_mean(vm, n) / s_tr
    e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        buy = crossup(vip, vim) & (c > e) & (vip > 1.0); sell = crossdn(vip, vim) & (c < e) & (vim > 1.0)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def tsi_cross(d, r=25, s=13, g=13, trend=100, slm=2.0, maxday=0):
    """True Strength Index crosses its signal line in the direction of EMA(trend), TSI already on that side of zero -> go."""
    o, h, l, c, t, v, a = base(d)
    m = np.r_[0, np.diff(c)]
    with np.errstate(invalid="ignore", divide="ignore"):
        ts = 100 * ema(ema(m, r), s) / ema(ema(np.abs(m), r), s)
    sg = ema(ts, g); e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        buy = crossup(ts, sg) & (ts > 0) & (c > e); sell = crossdn(ts, sg) & (ts < 0) & (c < e)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


# ---------------------------------------------------------------- SWING PATTERNS
def ha_turn(d, trend=50, slm=2.0, maxday=0):
    """Heikin-Ashi: 2+ red HA candles, then a green HA candle with no lower wick, above EMA(trend) -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    hc = (o + h + l + c) / 4; ho = np.empty(len(c)); ho[0] = (o[0] + c[0]) / 2
    for i in range(1, len(c)):
        ho[i] = (ho[i - 1] + hc[i - 1]) / 2
    hl = np.minimum(l, np.minimum(ho, hc)); hh = np.maximum(h, np.maximum(ho, hc))
    g = hc > ho; r = hc < ho; e = ema(c, trend); tol = 0.02 * (hh - hl)
    with np.errstate(invalid="ignore"):
        buy = g & (hl >= ho - tol) & (S(r.astype(float)) > 0) & (S(r.astype(float), 2) > 0) & (c > e)
        sell = r & (hh <= ho + tol) & (S(g.astype(float)) > 0) & (S(g.astype(float), 2) > 0) & (c < e)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def rsi_div(d, k=3, n=14, within=40, slm=2.0, maxday=0):
    """RSI divergence at a confirmed swing: new swing low below the previous one but RSI higher (bullish), price now turning
    up -> buy (mirror). Signal on the candle that confirms the swing (k candles later). Stop under the swing low."""
    o, h, l, c, t, v, a = base(d)
    r = rsi(c, n); N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    lows = []; highs = []
    for i in range(2 * k, N):
        p = i - k
        w = l[p - k:i + 1]
        if l[p] == w.min() and (w[:k] > l[p]).all() and np.isfinite(r[p]):
            if lows and p - lows[-1][0] <= within and l[p] < lows[-1][1] and r[p] > lows[-1][2] + 2 and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - l[p] + 0.3 * a[i]
            lows.append((p, l[p], r[p]))
        w = h[p - k:i + 1]
        if h[p] == w.max() and (w[:k] < h[p]).all() and np.isfinite(r[p]):
            if highs and p - highs[-1][0] <= within and h[p] > highs[-1][1] and r[p] < highs[-1][2] - 2 and c[i] < o[i]:
                sell[i] = True; sl[i] = h[p] - c[i] + 0.3 * a[i]
            highs.append((p, h[p], r[p]))
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=4, maxday=maxday)


def connors_pull(d, trend=200, slm=2.0, maxday=0):
    """above EMA(trend): 3 lower closes in a row, then a close above the previous high -> buy the end of the dip (mirror)."""
    o, h, l, c, t, v, a = base(d)
    e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        dn3 = (S(c) < S(c, 2)) & (S(c, 2) < S(c, 3)) & (S(c, 3) < S(c, 4))
        up3 = (S(c) > S(c, 2)) & (S(c, 2) > S(c, 3)) & (S(c, 3) > S(c, 4))
        buy = dn3 & (c > S(h)) & (c > e); sell = up3 & (c < S(l)) & (c < e)
        sl = np.where(buy, c - L._roll_min(l, 4) + 0.3 * a, L._roll_max(h, 4) - c + 0.3 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


def smma(x, n):
    r = np.full(len(x), np.nan)
    if len(x) >= n:
        r[n - 1] = x[:n].mean()
        for i in range(n, len(x)):
            r[i] = (r[i - 1] * (n - 1) + x[i]) / n
    return r


def fractal_gator(d, slm=2.0, maxday=0):
    """Bill Williams: alligator open up (lips > teeth > jaw) and close breaks the last confirmed up-fractal -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    m = (h + l) / 2
    jaw = S(smma(m, 13), 8); teeth = S(smma(m, 8), 5); lips = S(smma(m, 5), 3)
    sh, slo, _, _ = X.pivots_conf(h, l, 2)
    with np.errstate(invalid="ignore"):
        buy = (lips > teeth) & (teeth > jaw) & (c > sh) & (S(c) <= S(sh))
        sell = (lips < teeth) & (teeth < jaw) & (c < slo) & (S(c) >= S(slo))
        sl = np.where(buy, c - teeth + 0.3 * a, teeth - c + 0.3 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


# ---------------------------------------------------------------- DAY / WEEK STRUCTURE
def _days(t):
    mod, day = L.cairo_minutes(t)
    st = np.r_[0, np.flatnonzero(np.diff(day)) + 1]
    return mod, day, st, np.r_[st[1:], len(t)]


def pdhl_retest(d, slm=2.0):
    """price broke yesterday's high earlier today (a close above it), comes back to retest it and closes above it again
    with an up candle -> buy (mirror). Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan); prev = None
    for s, e in zip(st, en):
        if prev is not None:
            ph, pl = prev; bu = bd = False
            for i in range(s, e):
                if not np.isfinite(a[i]):
                    continue
                if bu and l[i] <= ph + 0.25 * a[i] and c[i] > ph and c[i] > o[i] and l[i] >= ph - 1.0 * a[i]:
                    buy[i] = True; sl[i] = c[i] - min(l[i], ph - 0.3 * a[i]) + 0.3 * a[i]; break
                if bd and h[i] >= pl - 0.25 * a[i] and c[i] < pl and c[i] < o[i] and h[i] <= pl + 1.0 * a[i]:
                    sell[i] = True; sl[i] = max(h[i], pl + 0.3 * a[i]) - c[i] + 0.3 * a[i]; break
                if c[i] > ph + 0.3 * a[i]:
                    bu = True
                if c[i] < pl - 0.3 * a[i]:
                    bd = True
        if e - s >= 4:
            prev = (h[s:e].max(), l[s:e].min())
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def week_break(d, slm=2.0):
    """first close above last week's high (below last week's low) this week, with the close above (below) this week's open -> go."""
    o, h, l, c, t, v, a = base(d)
    mod, day = L.cairo_minutes(t)
    wk = (day + 3) // 7                                    # Monday-based week id
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    st = np.r_[0, np.flatnonzero(np.diff(wk)) + 1]; en = np.r_[st[1:], N]; prev = None
    for s, e in zip(st, en):
        if prev is not None:
            ph, pl = prev; ub = db = False
            for i in range(s, e):
                if not ub and c[i] > ph and c[i] > o[s]:
                    buy[i] = ub = True
                elif not db and c[i] < pl and c[i] < o[s]:
                    sell[i] = db = True
        if e - s >= 8:
            prev = (h[s:e].max(), l[s:e].min())
    return out(buy, sell, d, slm, None, cool=0)


def week_vwap_pull(d, slm=2.0, maxday=1):
    """weekly VWAP rising (falling), price above (below) it; a candle dips to it and closes back above with an up candle -> buy."""
    o, h, l, c, t, v, a = base(d)
    mod, day = L.cairo_minutes(t); wk = (day + 3) // 7; tp = (h + l + c) / 3
    N = len(c); vw = np.full(N, np.nan); k = np.zeros(N, int)
    st = np.r_[0, np.flatnonzero(np.diff(wk)) + 1]; en = np.r_[st[1:], N]
    for s, e in zip(st, en):
        vw[s:e] = np.cumsum(v[s:e] * tp[s:e]) / np.cumsum(v[s:e]); k[s:e] = np.arange(e - s)
    with np.errstate(invalid="ignore"):
        rise = vw > S(vw, 8); fall = vw < S(vw, 8); ok = k >= 8
        buy = ok & rise & (l <= vw) & (c > vw) & (c > o) & (S(c) > S(vw))
        sell = ok & fall & (h >= vw) & (c < vw) & (c < o) & (S(c) < S(vw))
        sl = np.where(buy, c - l + 0.5 * a, h - c + 0.5 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


def day_fib_pull(d, after_min=240, mv=1.0, slm=2.0):
    """trend day: at least after_min into the Cairo day, price > day open + mv ATR; it pulls back into the 38-62% zone of the
    day's range (high so far) and an up candle closes above the previous high -> buy (mirror). Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        dh = -np.inf; dl = np.inf; zb = zs = False
        for i in range(s, e):
            if i > s and mod[i] - mod[s] >= after_min and np.isfinite(a[i]):
                rg = dh - dl
                if rg > 0:
                    if dh - o[s] >= mv * a[i] and dh - c[i - 1] > 0:
                        if l[i] <= dh - 0.382 * rg and l[i] >= dh - 0.70 * rg:
                            zb = True
                    if o[s] - dl >= mv * a[i]:
                        if h[i] >= dl + 0.382 * rg and h[i] <= dl + 0.70 * rg:
                            zs = True
                    if zb and c[i] > o[i] and c[i] > h[i - 1] and c[i] > o[s]:
                        buy[i] = True; sl[i] = c[i] - min(l[s:i + 1][-6:].min(), c[i] - 0.5 * a[i]) + 0.3 * a[i]; break
                    if zs and c[i] < o[i] and c[i] < l[i - 1] and c[i] < o[s]:
                        sell[i] = True; sl[i] = max(h[s:i + 1][-6:].max(), c[i] + 0.5 * a[i]) - c[i] + 0.3 * a[i]; break
            dh = max(dh, h[i]); dl = min(dl, l[i])
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


# ---------------------------------------------------------------- VOLUME PROFILE (past candles' volume only)
def va_rotation(d, slm=2.0):
    """day opens INSIDE yesterday's value area; price tags VAH and closes back under it with a down candle -> sell toward
    the POC (mirror at VAL). Once a day."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = W.prev_day_profile(d)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        if not np.isfinite(H[s]) or not (Lo[s] < o[s] < H[s]) or H[s] - Lo[s] <= 0:
            continue
        for i in range(s + 1, e):
            if not np.isfinite(a[i]):
                continue
            if h[i] >= H[i] and c[i] < H[i] and c[i] < o[i] and c[i] > P[i]:
                sell[i] = True; sl[i] = h[s:i + 1].max() - c[i] + 0.4 * a[i]; break
            if l[i] <= Lo[i] and c[i] > Lo[i] and c[i] > o[i] and c[i] < P[i]:
                buy[i] = True; sl[i] = c[i] - l[s:i + 1].min() + 0.4 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def va_accept(d, slm=2.0):
    """acceptance out of value: day opens inside yesterday's value area, then 2 closes in a row above VAH (below VAL) -> go
    with it (buyers/sellers accepted new prices). Once a day. Stop back inside value (under VAH - 0.3 ATR)."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = W.prev_day_profile(d)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for s, e in zip(st, en):
        if not np.isfinite(H[s]) or not (Lo[s] <= o[s] <= H[s]):
            continue
        for i in range(s + 1, e):
            if not np.isfinite(a[i]):
                continue
            if c[i] > H[i] and c[i - 1] > H[i] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - H[i] + 0.5 * a[i]; break
            if c[i] < Lo[i] and c[i - 1] < Lo[i] and c[i] < o[i]:
                sell[i] = True; sl[i] = Lo[i] - c[i] + 0.5 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def lvn_vacuum(d, N=96, bins=24, thr=0.4, vm=1.2, slm=2.0, maxday=0):
    """strong candle (body >= 55%, volume >= vm x avg) closes with a LOW-VOLUME zone just ahead of it in the profile of the
    last N candles (next 2 bins < thr x mean bin volume) -> price tends to travel fast through thin volume: go."""
    o, h, l, c, t, v, a = base(d)
    tp = (h + l + c) / 3; n = len(c); buy = np.zeros(n, bool); sell = np.zeros(n, bool)
    av = S(L._roll_mean(v, 20)); rg = h - l; body = np.abs(c - o)
    for i in range(N, n):
        if not (np.isfinite(a[i]) and np.isfinite(av[i])) or v[i] < vm * av[i] or body[i] < 0.55 * rg[i]:
            continue
        lo, hi = tp[i - N:i].min(), tp[i - N:i].max()
        if not (hi > lo) or not (lo < c[i] < hi):
            continue
        hist, edges = np.histogram(tp[i - N:i], np.linspace(lo, hi, bins + 1), weights=v[i - N:i])
        mb = hist.mean(); b = min(int((c[i] - lo) / (hi - lo) * bins), bins - 1)
        if c[i] > o[i] and b + 2 < bins and hist[b + 1] < thr * mb and hist[b + 2] < thr * mb:
            buy[i] = True
        elif c[i] < o[i] and b - 2 >= 0 and hist[b - 1] < thr * mb and hist[b - 2] < thr * mb:
            sell[i] = True
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


def value_migrate_pull(d, N=96, lag=24, slm=2.0, maxday=0):
    """value migration: rolling POC now >= 1 ATR above the POC `lag` candles ago; price pulls back to the rolling VAH and
    closes back above it with an up candle -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = W.rolling_profile(d, N)
    with np.errstate(invalid="ignore"):
        up = P - S(P, lag) >= a; dn = S(P, lag) - P >= a
        buy = up & (l <= H) & (c > H) & (c > o)
        sell = dn & (h >= Lo) & (c < Lo) & (c < o)
        sl = np.where(buy, c - np.minimum(l, P) + 0.3 * a, np.maximum(h, P) - c + 0.3 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=8, maxday=maxday)


def hvn_reject(d, N=192, bins=32, slm=2.0, maxday=0):
    """rejection at the biggest high-volume node (rolling POC of the last N candles) from a trend: EMA50 up, price dips
    through the POC (low under it) and closes back above it with volume above average -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = W.rolling_profile(d, N, step=8)
    up, dn = trend_ok(c, 50); av = S(L._roll_mean(v, 20))
    with np.errstate(invalid="ignore"):
        buy = up & (l < P) & (c > P) & (c > o) & (v > av) & (S(c) > P)
        sell = dn & (h > P) & (c < P) & (c < o) & (v > av) & (S(c) < P)
        sl = np.where(buy, c - l + 0.5 * a, h - c + 0.5 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=8, maxday=maxday)
