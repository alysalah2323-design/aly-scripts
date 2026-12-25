# s9700_slowlib.py - helpers for the 25 Dec 2026 weekly batch: MEDIUM (2-4 h) and SLOW (4-8 h) trades only (no scalps, no guards).
# Trend, session, daily structure, swing and volume-profile ideas on 15m / 1h candles.
# Only numpy + salylib + s8801_weeklib. Not a script itself (file name ends with "lib").
# Every helper uses ONLY past/current candles: a signal on candle i never changes when later candles arrive.
import numpy as np
import salylib as L
import s8801_weeklib as W

base = W.base
ema = W.ema
rsi = W.rsi


# ---------------------------------------------------------------- common output
def _day(t):
    return L.cairo_minutes(t)


def cooldown(sig, k):
    """after a signal, no new signal for k candles (keeps one trade per setup)."""
    sig = np.asarray(sig, np.int8).copy()
    last = -10 ** 9
    for i in np.flatnonzero(sig):
        if i - last < k:
            sig[i] = 0
        else:
            last = i
    return sig


def cap_day(sig, day, maxn=1):
    """keep only the first maxn signals of each Cairo day."""
    sig = np.asarray(sig, np.int8).copy()
    cnt = {}
    for i in np.flatnonzero(sig):
        k = int(day[i])
        if cnt.get(k, 0) >= maxn:
            sig[i] = 0
        else:
            cnt[k] = cnt.get(k, 0) + 1
    return sig


def out(buy, sell, d, slm=1.5, sl=None, cool=4, maxday=0, minm=1.0):
    """signal array (int8) + stop distance in price. Stop = given structure stop or slm x ATR, never below minm x ATR."""
    o, h, l, c, t, v, a = base(d)
    with np.errstate(invalid="ignore"):
        buy = np.asarray(buy, bool) & np.isfinite(a)
        sell = np.asarray(sell, bool) & np.isfinite(a) & ~buy
    sig = np.where(buy, 1, np.where(sell, -1, 0)).astype(np.int8)
    sig = W.one_per_setup(sig)
    if cool:
        sig = cooldown(sig, cool)
    if maxday:
        sig = cap_day(sig, _day(t)[1], maxday)
    if sl is None:
        sl = slm * a
    with np.errstate(invalid="ignore"):
        sl = np.where(np.isfinite(sl) & (sl >= minm * a), sl, np.maximum(minm, 1.0) * a)
        sl = np.where(np.isfinite(sl) & (sl > 0), sl, np.nanmean(a) if np.isfinite(a).any() else 1.0)
    return sig, sl


def day_open_vwap(d):
    """Cairo-day open, day VWAP, Cairo minute and day id (per candle)."""
    o, h, l, c, t, v, a = base(d)
    mod, day = _day(t)
    tp = (h + l + c) / 3
    n = len(c); dop = np.full(n, np.nan); vw = np.full(n, np.nan); k = np.zeros(n, int)
    st = np.r_[0, np.flatnonzero(np.diff(day)) + 1]; en = np.r_[st[1:], n]
    for s, e in zip(st, en):
        dop[s:e] = o[s]
        vw[s:e] = np.cumsum(v[s:e] * tp[s:e]) / np.cumsum(v[s:e])
        k[s:e] = np.arange(e - s)
    return dop, vw, mod, day, k


# ---------------------------------------------------------------- TREND
def supertrend_dir(h, l, c, a, mult):
    n = len(c); dr = np.zeros(n, int); up = np.full(n, np.nan); dn = np.full(n, np.nan)
    hl2 = (h + l) / 2
    for i in range(n):
        if not np.isfinite(a[i]):
            continue
        bu = hl2[i] - mult * a[i]; bd = hl2[i] + mult * a[i]
        if i == 0 or dr[i - 1] == 0:
            up[i], dn[i], dr[i] = bu, bd, 1 if c[i] >= hl2[i] else -1
            continue
        up[i] = max(bu, up[i - 1]) if c[i - 1] > up[i - 1] else bu
        dn[i] = min(bd, dn[i - 1]) if c[i - 1] < dn[i - 1] else bd
        dr[i] = 1 if c[i] > dn[i - 1] else (-1 if c[i] < up[i - 1] else dr[i - 1])
    return dr, up, dn


def st_flip(d, mult=3.0, ha=False, trend=0, slm=1.5, maxday=0):
    """Supertrend flips up (down) -> buy (sell). ha: Heikin-Ashi candle must agree. trend: close on the right side of EMA(trend)."""
    o, h, l, c, t, v, a = base(d)
    dr, up, dn = supertrend_dir(h, l, c, a, mult)
    pd = np.r_[0, dr[:-1]]
    buy = (dr == 1) & (pd == -1); sell = (dr == -1) & (pd == 1)
    if ha:
        hc = (o + h + l + c) / 4; ho = np.empty(len(c)); ho[0] = (o[0] + c[0]) / 2
        for i in range(1, len(c)):
            ho[i] = (ho[i - 1] + hc[i - 1]) / 2
        buy &= hc > ho; sell &= hc < ho
    if trend:
        e = ema(c, trend)
        with np.errstate(invalid="ignore"):
            buy &= c > e; sell &= c < e
    with np.errstate(invalid="ignore"):
        sl = np.where(buy, c - up, dn - c)
        sl = np.minimum(sl, 2.5 * a)
    return out(buy, sell, d, slm, sl, cool=2, maxday=maxday)


def chandelier_flip(d, n=22, mult=3.0, slm=2.0, maxday=0):
    """Chandelier exit (HH(n) - mult ATR / LL(n) + mult ATR) flips -> trade the new direction."""
    o, h, l, c, t, v, a = base(d)
    ls = L._shift(L._roll_max(h, n)) - mult * a
    ss = L._shift(L._roll_min(l, n)) + mult * a
    N = len(c); dr = np.zeros(N, int)
    for i in range(1, N):
        if not (np.isfinite(ls[i]) and np.isfinite(ss[i])):
            continue
        dr[i] = 1 if c[i] > ss[i] else (-1 if c[i] < ls[i] else dr[i - 1])
    pd = np.r_[0, dr[:-1]]
    buy = (dr == 1) & (pd == -1); sell = (dr == -1) & (pd == 1)
    return out(buy, sell, d, slm, None, cool=4, maxday=maxday)


def donchian_trend(d, n=20, trend=100, slm=2.0, cool=8, maxday=0):
    """first close above the n-candle high (below the low) in the EMA(trend) direction (Turtle-style, hourly)."""
    o, h, l, c, t, v, a = base(d)
    hh = L._shift(L._roll_max(h, n)); ll = L._shift(L._roll_min(l, n)); e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        buy = (c > hh) & (L._shift(c) <= L._shift(hh)) & (c > e)
        sell = (c < ll) & (L._shift(c) >= L._shift(ll)) & (c < e)
    return out(buy, sell, d, slm, None, cool=cool, maxday=maxday)


def macd_zero_pull(d, f=12, s=26, g=9, slm=1.5, maxday=0):
    """MACD line above zero (trend up) and the histogram turns from negative to positive -> buy the pullback end."""
    o, h, l, c, t, v, a = base(d)
    m = ema(c, f) - ema(c, s)
    m2 = np.where(np.isfinite(m), m, 0.0); sg = ema(m2, g); sg[~np.isfinite(m)] = np.nan
    hi = m - sg
    with np.errstate(invalid="ignore"):
        buy = (m > 0) & (hi > 0) & (L._shift(hi) <= 0)
        sell = (m < 0) & (hi < 0) & (L._shift(hi) >= 0)
    return out(buy, sell, d, slm, None, cool=4, maxday=maxday)


def ribbon_pull(d, a1=8, a2=21, a3=55, slm=1.5, maxday=0):
    """EMA 8 > 21 > 55 stacked; candle dips to the EMA21 and closes back above EMA8 -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    e1, e2, e3 = ema(c, a1), ema(c, a2), ema(c, a3)
    with np.errstate(invalid="ignore"):
        buy = (e1 > e2) & (e2 > e3) & (l <= e2) & (c > e1) & (c > o)
        sell = (e1 < e2) & (e2 < e3) & (h >= e2) & (c < e1) & (c < o)
        sl = np.where(buy, c - np.minimum(l, e3) + 0.2 * a, np.maximum(h, e3) - c + 0.2 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


def adx_di(h, l, c, n=14):
    up = np.r_[0, np.diff(h)]; dn = np.r_[0, -np.diff(l)]
    pdm = np.where((up > dn) & (up > 0), up, 0.0); mdm = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr = L._true_range(h, l, c)
    def rma(x):
        r = np.full(len(x), np.nan)
        if len(x) > n:
            r[n] = x[1:n + 1].mean()
            for i in range(n + 1, len(x)):
                r[i] = (r[i - 1] * (n - 1) + x[i]) / n
        return r
    atr_ = rma(tr)
    with np.errstate(invalid="ignore", divide="ignore"):
        pdi = 100 * rma(pdm) / atr_; mdi = 100 * rma(mdm) / atr_
        dx = 100 * np.abs(pdi - mdi) / np.maximum(pdi + mdi, 1e-12)
    dx0 = np.where(np.isfinite(dx), dx, 0.0)
    adx = rma(dx0); adx[:2 * n] = np.nan
    return pdi, mdi, adx


def di_cross(d, lvl=20, slm=2.0, maxday=0):
    """+DI crosses above -DI while ADX >= lvl (trend strong enough) -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    pdi, mdi, adx = adx_di(h, l, c)
    with np.errstate(invalid="ignore"):
        strong = L._roll_max(np.where(np.isfinite(adx), adx, 0.0), 3) >= lvl
        buy = (pdi > mdi) & (L._shift(pdi) <= L._shift(mdi)) & strong
        sell = (pdi < mdi) & (L._shift(pdi) >= L._shift(mdi)) & strong
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def tk_cross(d, slm=2.0, maxday=0):
    """Ichimoku: Tenkan(9) crosses Kijun(26) with price above (below) the cloud built from older candles -> go."""
    o, h, l, c, t, v, a = base(d)
    tk = (L._roll_max(h, 9) + L._roll_min(l, 9)) / 2
    kj = (L._roll_max(h, 26) + L._roll_min(l, 26)) / 2
    sa = L._shift((tk + kj) / 2, 26); sb = L._shift((L._roll_max(h, 52) + L._roll_min(l, 52)) / 2, 26)
    with np.errstate(invalid="ignore"):
        top = np.maximum(sa, sb); bot = np.minimum(sa, sb)
        buy = (tk > kj) & (L._shift(tk) <= L._shift(kj)) & (c > top)
        sell = (tk < kj) & (L._shift(tk) >= L._shift(kj)) & (c < bot)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def linreg_pull(d, n=50, k=1.0, slm=1.5, maxday=0):
    """50-candle regression slope up; price dipped below line - k*std and now closes back above it -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    N = len(c); mid = np.full(N, np.nan); sd = np.full(N, np.nan); sl_ = np.full(N, np.nan)
    x = np.arange(n) - (n - 1) / 2; sxx = (x * x).sum()
    if N >= n:
        w = np.lib.stride_tricks.sliding_window_view(c, n)
        b = (w * x).sum(axis=1) / sxx; m = w.mean(axis=1)
        line = m + b * x[-1]
        res = w - (m[:, None] + b[:, None] * x)
        mid[n - 1:] = line; sd[n - 1:] = res.std(axis=1); sl_[n - 1:] = b
    lo, hi = mid - k * sd, mid + k * sd
    with np.errstate(invalid="ignore"):
        buy = (sl_ > 0) & (L._shift(c) < L._shift(lo)) & (c > lo) & (c > o)
        sell = (sl_ < 0) & (L._shift(c) > L._shift(hi)) & (c < hi) & (c < o)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def rsi_regime_pull(d, n=14, look=20, slm=1.5, maxday=0):
    """Bull regime (RSI stayed above 40 for `look` candles) -> RSI dips under 50 and crosses back above 55 -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    r = rsi(c, n)
    mn = L._roll_min(np.where(np.isfinite(r), r, 0.0), look); mx = L._roll_max(np.where(np.isfinite(r), r, 100.0), look)
    dipped = L._roll_min(np.where(np.isfinite(r), r, 100.0), 5) < 50
    popped = L._roll_max(np.where(np.isfinite(r), r, 0.0), 5) > 50
    with np.errstate(invalid="ignore"):
        buy = (mn > 40) & dipped & (r > 55) & (L._shift(r) <= 55)
        sell = (mx < 60) & popped & (r < 45) & (L._shift(r) >= 45)
    return out(buy, sell, d, slm, None, cool=6, maxday=maxday)


def bb_trend_mr(d, n=20, k=2.0, trend=200, slm=1.5, maxday=0):
    """close back inside the lower (upper) Bollinger band while price is above (below) EMA(trend) -> buy (sell) the dip."""
    o, h, l, c, t, v, a = base(d)
    m = L._roll_mean(c, n); sd = np.sqrt(np.maximum(L._roll_mean(c * c, n) - m * m, 0)); e = ema(c, trend)
    lo, hi = m - k * sd, m + k * sd
    with np.errstate(invalid="ignore"):
        buy = (L._shift(c) < L._shift(lo)) & (c > lo) & (c > e)
        sell = (L._shift(c) > L._shift(hi)) & (c < hi) & (c < e)
        sl = np.where(buy, c - L._roll_min(l, 3) + 0.3 * a, L._roll_max(h, 3) - c + 0.3 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


def impulse_pull(d, big=2.0, retr=0.5, within=6, slm=1.5, maxday=0):
    """big impulse candle (range >= big ATR, body >= 70%), price retraces `retr` of it within `within` candles,
    then a candle closes back in the impulse direction -> go with the impulse."""
    o, h, l, c, t, v, a = base(d)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    rng = h - l; body = np.abs(c - o)
    last = None
    for i in range(1, N):
        if np.isfinite(a[i - 1]) and rng[i - 1] >= big * a[i - 1] and body[i - 1] >= 0.7 * rng[i - 1]:
            last = (i - 1, 1 if c[i - 1] > o[i - 1] else -1, h[i - 1], l[i - 1], False)
        if last is None:
            continue
        j, dr, ih, il, touched = last
        if i - j > within:
            last = None; continue
        lvl = ih - retr * (ih - il) if dr == 1 else il + retr * (ih - il)
        if dr == 1 and l[i] <= lvl:
            touched = True
        if dr == -1 and h[i] >= lvl:
            touched = True
        if dr == 1 and (l[i] < il or c[i] < il):
            last = None; continue
        if dr == -1 and (h[i] > ih or c[i] > ih):
            last = None; continue
        last = (j, dr, ih, il, touched)
        if touched and i > j + 1:
            if dr == 1 and c[i] > o[i] and c[i] > c[i - 1]:
                buy[i] = True; sl[i] = c[i] - min(l[j + 1:i + 1].min(), il + 0.3 * (ih - il)) + 0.2 * a[i]; last = None
            elif dr == -1 and c[i] < o[i] and c[i] < c[i - 1]:
                sell[i] = True; sl[i] = max(h[j + 1:i + 1].max(), ih - 0.3 * (ih - il)) - c[i] + 0.2 * a[i]; last = None
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=4, maxday=maxday)


def nr_break(d, k=7, trend=50, slm=1.5, maxday=0):
    """previous candle = narrowest range of the last k; this candle closes beyond it in the EMA(trend) direction -> go."""
    o, h, l, c, t, v, a = base(d)
    rng = h - l
    ph, pl, pr = L._shift(h), L._shift(l), L._shift(rng)
    nr = pr <= L._shift(L._roll_min(rng, k))
    e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        buy = nr & (c > ph) & (c > e); sell = nr & (c < pl) & (c < e)
    return out(buy, sell, d, slm, None, cool=4, maxday=maxday)


def pivots_conf(h, l, k=3):
    """last confirmed swing high/low known at each candle (pivot with k candles each side, known k candles later),
    plus the previous one."""
    N = len(h); sh = np.full(N, np.nan); sl = np.full(N, np.nan); psh = np.full(N, np.nan); psl = np.full(N, np.nan)
    a = b = pa = pb = np.nan
    for i in range(N):
        p = i - k
        if p >= k:
            w = h[p - k:i + 1]
            if h[p] == w.max() and (w[:k] < h[p]).all():
                pa, a = a, h[p]
            w = l[p - k:i + 1]
            if l[p] == w.min() and (w[:k] > l[p]).all():
                pb, b = b, l[p]
        sh[i], sl[i], psh[i], psl[i] = a, b, pa, pb
    return sh, sl, psh, psl


def bos(d, k=3, slm=1.5, maxday=0):
    """Break of structure: higher low already in place (last swing low > previous one) and price closes above the last
    swing high -> buy (mirror). Stop below the last swing low (capped)."""
    o, h, l, c, t, v, a = base(d)
    sh, sl_, psh, psl = pivots_conf(h, l, k)
    with np.errstate(invalid="ignore"):
        buy = (sl_ > psl) & (c > sh) & (L._shift(c) <= L._shift(sh))
        sell = (sh < psh) & (c < sl_) & (L._shift(c) >= L._shift(sl_))
        sl = np.where(buy, c - sl_ + 0.2 * a, sh - c + 0.2 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=4, maxday=maxday)


def inside_day_break(d, slm=1.5):
    """yesterday (Cairo day) was an inside day or the narrowest of the last 4 days (NR4); today the first close beyond
    yesterday's high/low -> go."""
    o, h, l, c, t, v, a = base(d)
    mod, day = _day(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    st = np.r_[0, np.flatnonzero(np.diff(day)) + 1]; en = np.r_[st[1:], N]
    hist = []
    for s, e in zip(st, en):
        if len(hist) >= 4:
            (h2, l2), (h1, l1) = hist[-2], hist[-1]
            nr4 = (h1 - l1) <= min(x[0] - x[1] for x in hist[-4:])
            if (h1 <= h2 and l1 >= l2) or nr4:
                for i in range(s, e):
                    if c[i] > h1:
                        buy[i] = True; break
                    if c[i] < l1:
                        sell[i] = True; break
        if e - s >= 4:
            hist.append((h[s:e].max(), l[s:e].min()))
    return out(buy, sell, d, slm, None, cool=0)


def obv_lead(d, n=50, near=0.5, slm=1.5, maxday=0):
    """OBV makes a new n-candle high while price is still just under its n-candle high (within `near` ATR) -> buy early."""
    o, h, l, c, t, v, a = base(d)
    obv = np.cumsum(np.sign(np.r_[0, np.diff(c)]) * v)
    oh, ol = L._shift(L._roll_max(obv, n)), L._shift(L._roll_min(obv, n))
    hh, ll = L._shift(L._roll_max(h, n)), L._shift(L._roll_min(l, n))
    with np.errstate(invalid="ignore"):
        buy = (obv > oh) & (c < hh) & (c >= hh - near * a) & (c > o)
        sell = (obv < ol) & (c > ll) & (c <= ll + near * a) & (c < o)
    return out(buy, sell, d, slm, None, cool=8, maxday=maxday)


# ---------------------------------------------------------------- SESSION / DAY
def ib_break(d, start, len_min=60, until=240, slm=1.5):
    """initial balance = first len_min minutes from Cairo `start`; first close outside it before start+until, with the
    day (close vs Cairo day open) -> go. Stop = IB middle (capped 3 ATR)."""
    o, h, l, c, t, v, a = base(d)
    dop, vw, mod, day, _ = day_open_vwap(d)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    cur = None; rh = -np.inf; rl = np.inf; used = False
    for i in range(N):
        if day[i] != cur:
            cur, rh, rl, used = day[i], -np.inf, np.inf, False
        m = mod[i]
        if start <= m < start + len_min:
            rh = max(rh, h[i]); rl = min(rl, l[i]); continue
        if used or not np.isfinite(rh) or not (start + len_min <= m < start + until):
            continue
        mid = (rh + rl) / 2
        if c[i] > rh and c[i] > dop[i]:
            buy[i], sl[i], used = True, c[i] - mid, True
        elif c[i] < rl and c[i] < dop[i]:
            sell[i], sl[i], used = True, mid - c[i], True
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def intraday_momo(d, start, check, k=0.5, slm=1.5):
    """Gao-style intraday momentum: at Cairo minute `check`, if price moved >= k ATR*sqrt(hours) from the open at `start`
    and is on the same side of the day VWAP -> trade with that move (one per day)."""
    o, h, l, c, t, v, a = base(d)
    dop, vw, mod, day, _ = day_open_vwap(d)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    cur = None; so = np.nan; done = False
    for i in range(N):
        if day[i] != cur:
            cur, so, done = day[i], np.nan, False
        if not np.isfinite(so) and mod[i] >= start and mod[i] < check:
            so = o[i]
        if done or not np.isfinite(so) or mod[i] < check or not np.isfinite(a[i]):
            continue
        done = True
        mv = c[i] - so; thr = k * a[i] * max(1.0, np.sqrt((check - start) / 60.0))
        if mv > thr and c[i] > vw[i]:
            buy[i] = True
        elif mv < -thr and c[i] < vw[i]:
            sell[i] = True
    return out(buy, sell, d, slm, None, cool=0)


def vwap_trend_pull(d, after=4, slm=1.5, maxday=1):
    """day VWAP rising (falling) and price above (below) it; a candle dips to VWAP and closes back above it -> buy (mirror)."""
    o, h, l, c, t, v, a = base(d)
    dop, vw, mod, day, k = day_open_vwap(d)
    with np.errstate(invalid="ignore"):
        rise = vw > L._shift(vw, 4)
        fall = vw < L._shift(vw, 4)
        ok = k >= after
        buy = ok & rise & (c > dop) & (l <= vw) & (c > vw) & (c > o)
        sell = ok & fall & (c < dop) & (h >= vw) & (c < vw) & (c < o)
        sl = np.where(buy, c - l + 0.5 * a, h - c + 0.5 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=4, maxday=maxday)


# ---------------------------------------------------------------- VOLUME PROFILE
prev_day_profile = W.prev_day_profile
rolling_profile = W.rolling_profile


def vp_trend_pull(d, N=96, trend=50, slm=1.5, maxday=0):
    """trend up (close > rising EMA) and price pulls back to the rolling POC (last N candles) and closes back above it -> buy."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = rolling_profile(d, N)
    e = ema(c, trend)
    with np.errstate(invalid="ignore"):
        eup = e > L._shift(e, 5); edn = e < L._shift(e, 5)
        buy = eup & (c > e) & (l <= P) & (c > P) & (c > o)
        sell = edn & (c < e) & (h >= P) & (c < P) & (c < o)
        sl = np.where(buy, c - l + 0.5 * a, h - c + 0.5 * a)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


def va80(d, slm=1.5):
    """80% rule: day opens outside yesterday's value area, then 2 closes in a row back inside -> trade toward the other side."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = prev_day_profile(d)
    mod, day = _day(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    cur = None; side = 0; used = False; ext = np.nan
    for i in range(N):
        if day[i] != cur:
            cur, used = day[i], False
            side = 0
            if np.isfinite(H[i]):
                side = 1 if o[i] > H[i] else (-1 if o[i] < Lo[i] else 0)
            ext = h[i] if side == 1 else l[i]
        if side == 0 or used or i == 0:
            continue
        ext = max(ext, h[i]) if side == 1 else min(ext, l[i])
        ins = Lo[i] < c[i] < H[i]; pins = day[i - 1] == day[i] and Lo[i] < c[i - 1] < H[i]
        if ins and pins:
            used = True
            if side == 1:
                sell[i] = True; sl[i] = min(ext, H[i] + 1.0 * a[i]) - c[i] + 0.3 * a[i]
            else:
                buy[i] = True; sl[i] = c[i] - max(ext, Lo[i] - 1.0 * a[i]) + 0.3 * a[i]
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def naked_poc(d, slm=1.5, wait=4):
    """first test of yesterday's POC today: day opened above it, price touches it and within `wait` candles a candle closes
    back above it (up candle) -> buy (mirror). A close more than 1 ATR through the POC cancels the setup."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = prev_day_profile(d)
    mod, day = _day(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    cur = None; side = 0; tch = -1; done = False
    for i in range(N):
        if day[i] != cur:
            cur, done, tch = day[i], False, -1
            side = 0 if not np.isfinite(P[i]) else (1 if o[i] > P[i] else -1)
        if done or side == 0 or not np.isfinite(a[i]):
            continue
        if tch < 0 and ((side == 1 and l[i] <= P[i]) or (side == -1 and h[i] >= P[i])):
            tch = i
        if tch < 0:
            continue
        if i - tch > wait or (side == 1 and c[i] < P[i] - a[i]) or (side == -1 and c[i] > P[i] + a[i]):
            done = True; continue
        if side == 1 and c[i] > P[i] and c[i] > o[i]:
            buy[i] = done = True
        elif side == -1 and c[i] < P[i] and c[i] < o[i]:
            sell[i] = done = True
    return out(buy, sell, d, slm, None, cool=0)


def vp_break_vol(d, N=96, vm=1.3, slm=1.5, maxday=0):
    """close moves out of the rolling value area (last N candles) with volume >= vm x average -> go with the break."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = rolling_profile(d, N)
    av = L._shift(L._roll_mean(v, 20))
    with np.errstate(invalid="ignore"):
        buy = (c > H) & (L._shift(c) <= L._shift(H)) & (v >= vm * av) & (c > o)
        sell = (c < Lo) & (L._shift(c) >= L._shift(Lo)) & (v >= vm * av) & (c < o)
        sl = np.where(buy, c - P, P - c)
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=6, maxday=maxday)


def dev_poc_shift(d, after=8, slm=1.5):
    """value migration: today's developing POC (from the day's candles so far) moves above yesterday's VAH (below VAL)
    and price is on the same side of it -> go with the migration (once a day)."""
    o, h, l, c, t, v, a = base(d)
    P, H, Lo = prev_day_profile(d)
    mod, day = _day(t)
    tp = (h + l + c) / 3
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    st = np.r_[0, np.flatnonzero(np.diff(day)) + 1]; en = np.r_[st[1:], N]
    for s, e in zip(st, en):
        if not np.isfinite(H[s]):
            continue
        for i in range(s + after, e):
            dp = W.profile(tp[s:i + 1], v[s:i + 1], 16)[0]
            if dp > H[i] and c[i] > dp and c[i] > o[i]:
                buy[i] = True; break
            if dp < Lo[i] and c[i] < dp and c[i] < o[i]:
                sell[i] = True; break
    return out(buy, sell, d, slm, None, cool=0)


def failed_break(d, look=20, k=2, slm=1.5):
    """failed breakout of the `look`-candle high/low (closes back inside within k candles) -> trade back (salylib stop hunt)."""
    o, h, l, c, t, v, a = base(d)
    s, sl = L.stop_hunt(d, look, k)
    return out(s == 1, s == -1, d, slm, np.minimum(sl, 3 * a), cool=6)


def widen(d, sl, k):
    """stop never tighter than k x ATR (keeps trades open for hours, not minutes)."""
    a = base(d)[6]
    with np.errstate(invalid="ignore"):
        return np.where(np.isfinite(a), np.maximum(sl, k * a), sl)
