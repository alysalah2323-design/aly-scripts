# s9824_indexlib.py - helpers for the 1 Jan 2027 batch #3 (MEDIUM 2-4 h / SLOW 4-8 h, no scalps, no guards).
# Aimed first at stock INDICES (DE30, US30, USTEC, JP225) but written for all assets: ideas with a long record across regimes -
# cash-session opening ranges traded only WITH a slow daily trend filter, previous-day value-area open-drive, cash-open gap
# fade, daily IBS / "double 7" pullbacks in a daily uptrend, previous-day low/high reclaim, session-VWAP and previous-day POC
# pullbacks in a daily trend, volatility-adjusted momentum with a daily filter, European-morning momentum.
# Daily bars are built from the intraday candles by Cairo day; a day's trend uses COMPLETED days only.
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
_days = SW._days


def _daily(d, n_days=20):
    """per candle: day index, session minute (Cairo), and per completed-day arrays + daily trend (+1/-1/0) of each day,
    from the previous n_days completed daily closes (prev close vs SMA, SMA not falling/rising over 3 days)."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    nd = len(st)
    DO = o[st]; DC = c[en - 1]
    DH = np.array([h[s:e].max() for s, e in zip(st, en)]); DL = np.array([l[s:e].min() for s, e in zip(st, en)])
    tr = np.zeros(nd, int)
    for j in range(n_days + 4, nd):
        sm = DC[j - n_days:j].mean(); sm3 = DC[j - n_days - 3:j - 3].mean()
        if DC[j - 1] > sm and sm >= sm3:
            tr[j] = 1
        elif DC[j - 1] < sm and sm <= sm3:
            tr[j] = -1
    return mod, st, en, DO, DH, DL, DC, tr


def _sess_min(t, mod, utc):
    return ((np.asarray(t, "int64") % 86400) // 60) if utc else mod


def orb_trend(d, start, len_min, until, n_days=20, utc=False, slm=2.0):
    """cash-session opening range [start, start+len_min) (minutes, Cairo or UTC); before `until`, first close beyond the range
    IN THE DIRECTION OF THE DAILY TREND -> go. Once a day. Stop other side of the range (capped at 3 ATR)."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    m = _sess_min(t, mod, utc)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for j, (s, e) in enumerate(zip(st, en)):
        if tr[j] == 0:
            continue
        rh, rl, done = -np.inf, np.inf, False
        for i in range(s, e):
            if start <= m[i] < start + len_min:
                rh = max(rh, h[i]); rl = min(rl, l[i]); continue
            if m[i] < start + len_min or m[i] >= until or not np.isfinite(rh) or not np.isfinite(a[i]):
                continue
            if tr[j] > 0 and c[i] > rh and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - rl + 0.2 * a[i]; break
            if tr[j] < 0 and c[i] < rl and c[i] < o[i]:
                sell[i] = True; sl[i] = rh - c[i] + 0.2 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def open_drive_va(d, start, until, n_days=20, slm=2.0):
    """open-drive from value: the cash session opens ABOVE yesterday's value area (VAH) and the daily trend is not down;
    before `until` price pulls back to the VAH and closes back above it with an up candle -> buy (mirror at VAL). Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    P, H, Lo = W.prev_day_profile(d)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for j, (s, e) in enumerate(zip(st, en)):
        i0 = next((i for i in range(s, e) if mod[i] >= start), None)
        if i0 is None or not np.isfinite(H[i0]):
            continue
        side = 1 if (o[i0] > H[i0] and tr[j] >= 0) else (-1 if (o[i0] < Lo[i0] and tr[j] <= 0) else 0)
        if side == 0:
            continue
        for i in range(i0 + 1, e):
            if mod[i] >= until or not np.isfinite(a[i]):
                break
            if side > 0 and l[i] <= H[i] + 0.1 * a[i] and c[i] > H[i] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - min(l[i], H[i]) + 0.5 * a[i]; break
            if side < 0 and h[i] >= Lo[i] - 0.1 * a[i] and c[i] < Lo[i] and c[i] < o[i]:
                sell[i] = True; sl[i] = max(h[i], Lo[i]) - c[i] + 0.5 * a[i]; break
            if (side > 0 and c[i] < P[i]) or (side < 0 and c[i] > P[i]):
                break                                          # fell back to yesterday's POC: setup dead
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def gap_fade(d, start, prev_close, k=1.5, within=120, slm=2.0):
    """cash-open gap fade: move from yesterday's cash close (last candle before `prev_close` minute) to today's cash open is
    bigger than k ATR; within `within` minutes a candle closes back through the opening price -> trade toward yesterday's
    close (gap fill). Once a day. Stop beyond the extreme since the open."""
    o, h, l, c, t, v, a = base(d)
    mod, day, st, en = _days(t)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    ref = None
    for s, e in zip(st, en):
        i0 = next((i for i in range(s, e) if mod[i] >= start), None)
        if i0 is not None and ref is not None and np.isfinite(a[i0]):
            gap = o[i0] - ref
            if abs(gap) > k * a[i0]:
                for i in range(i0, e):
                    if mod[i] >= start + within or not np.isfinite(a[i]):
                        break
                    if gap > 0 and c[i] < o[i0] and c[i] < o[i] and c[i] > ref:
                        sell[i] = True; sl[i] = h[i0:i + 1].max() - c[i] + 0.2 * a[i]; break
                    if gap < 0 and c[i] > o[i0] and c[i] > o[i] and c[i] < ref:
                        buy[i] = True; sl[i] = c[i] - l[i0:i + 1].min() + 0.2 * a[i]; break
        pc = [i for i in range(s, e) if mod[i] < prev_close]
        ref = c[pc[-1]] if pc else None
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def daily_ibs(d, start, n_days=20, lo=0.25, slm=2.0):
    """daily IBS pullback: yesterday closed in the bottom `lo` of its range (IBS) while the daily trend is UP -> buy at the
    first candle of the cash session `start` (mirror: top of range in a daily downtrend -> sell)."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    for j in range(1, len(st)):
        rg = DH[j - 1] - DL[j - 1]
        if tr[j] == 0 or rg <= 0:
            continue
        ibs = (DC[j - 1] - DL[j - 1]) / rg
        i0 = next((i for i in range(st[j], en[j]) if mod[i] >= start), None)
        if i0 is None:
            continue
        if tr[j] > 0 and ibs < lo:
            buy[i0] = True
        elif tr[j] < 0 and ibs > 1 - lo:
            sell[i0] = True
    return out(buy, sell, d, slm, None, cool=0)


def double7(d, start, n_days=20, k=7, slm=2.0):
    """'double 7' pullback: yesterday's close is the lowest close of the last k days while it is still above the n_days
    daily SMA -> buy at the cash open `start` (mirror: highest close under the SMA -> sell)."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    for j in range(max(n_days, k) + 1, len(st)):
        sm = DC[j - n_days:j].mean(); last = DC[j - k:j]
        i0 = next((i for i in range(st[j], en[j]) if mod[i] >= start), None)
        if i0 is None:
            continue
        if DC[j - 1] > sm and DC[j - 1] <= last.min():
            buy[i0] = True
        elif DC[j - 1] < sm and DC[j - 1] >= last.max():
            sell[i0] = True
    return out(buy, sell, d, slm, None, cool=0)


def pdl_reclaim(d, ws, we, n_days=20, slm=2.0):
    """daily uptrend: between ws and we (Cairo min) price trades under YESTERDAY'S LOW and closes back above it with an up
    candle -> buy (mirror at yesterday's high in a downtrend). Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for j in range(1, len(st)):
        if tr[j] == 0:
            continue
        s, e = st[j], en[j]
        for i in range(s, e):
            if not (ws <= mod[i] < we) or not np.isfinite(a[i]):
                continue
            if tr[j] > 0 and l[i] < DL[j - 1] and c[i] > DL[j - 1] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - l[s:i + 1].min() + 0.3 * a[i]; break
            if tr[j] < 0 and h[i] > DH[j - 1] and c[i] < DH[j - 1] and c[i] < o[i]:
                sell[i] = True; sl[i] = h[s:i + 1].max() - c[i] + 0.3 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def vwap_dtrend(d, start, until, n_days=20, slm=2.0):
    """session VWAP (anchored at the cash open `start`) pullback in a daily trend: after 60 min, previous close above VWAP,
    price dips to VWAP and closes back above with an up candle -> buy (mirror). Once a day, before `until`."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    tp = (h + l + c) / 3
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for j, (s, e) in enumerate(zip(st, en)):
        if tr[j] == 0:
            continue
        pv = pw = 0.0; i0 = None
        for i in range(s, e):
            if mod[i] < start:
                continue
            if i0 is None:
                i0 = i
            if pw > 0 and mod[i] >= start + 60 and mod[i] < until and np.isfinite(a[i]):
                vw = pv / pw                                    # VWAP of the candles BEFORE this one
                if tr[j] > 0 and c[i - 1] > vw and l[i] <= vw and c[i] > vw and c[i] > o[i]:
                    buy[i] = True; sl[i] = c[i] - min(l[i], vw) + 0.4 * a[i]; break
                if tr[j] < 0 and c[i - 1] < vw and h[i] >= vw and c[i] < vw and c[i] < o[i]:
                    sell[i] = True; sl[i] = max(h[i], vw) - c[i] + 0.4 * a[i]; break
            pv += tp[i] * v[i]; pw += v[i]
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def ppoc_dtrend(d, ws, we, n_days=20, slm=2.0):
    """yesterday's POC as support in a daily uptrend: day opened above it; between ws and we price dips to the POC and closes
    back above with an up candle -> buy (mirror). Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    P, H, Lo = W.prev_day_profile(d)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool); sl = np.full(N, np.nan)
    for j, (s, e) in enumerate(zip(st, en)):
        if tr[j] == 0 or not np.isfinite(P[s]):
            continue
        if (tr[j] > 0 and o[s] <= P[s]) or (tr[j] < 0 and o[s] >= P[s]):
            continue
        for i in range(s, e):
            if not (ws <= mod[i] < we) or not np.isfinite(a[i]):
                continue
            if tr[j] > 0 and l[i] <= P[i] and c[i] > P[i] and c[i] > o[i]:
                buy[i] = True; sl[i] = c[i] - min(l[i], Lo[i]) + 0.3 * a[i]; break
            if tr[j] < 0 and h[i] >= P[i] and c[i] < P[i] and c[i] < o[i]:
                sell[i] = True; sl[i] = max(h[i], H[i]) - c[i] + 0.3 * a[i]; break
    return out(buy, sell, d, slm, np.minimum(sl, 3 * a), cool=0)


def atr_mom(d, n=24, thr=1.0, n_days=20, slm=2.0, maxday=1):
    """volatility-adjusted momentum: (close - close n ago) / (ATR x sqrt(n)) crosses above thr while the daily trend is up
    -> buy (mirror). One per cross, at most maxday a day."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    dtr = np.zeros(len(c), int)
    for j, (s, e) in enumerate(zip(st, en)):
        dtr[s:e] = tr[j]
    with np.errstate(invalid="ignore", divide="ignore"):
        z = (c - S(c, n)) / (a * np.sqrt(n))
        buy = (dtr > 0) & (z > thr) & (S(z) <= thr)
        sell = (dtr < 0) & (z < -thr) & (S(z) >= -thr)
    return out(buy, sell, d, slm, None, cool=n, maxday=maxday)


def morning_momo(d, start, check, k=1.0, n_days=20, slm=2.0):
    """session-morning momentum: at the first candle at/after `check`, the move since the cash open `start` is more than k
    ATR in the direction of the daily trend -> go with it for the rest of the day. Once a day."""
    o, h, l, c, t, v, a = base(d)
    mod, st, en, DO, DH, DL, DC, tr = _daily(d, n_days)
    N = len(c); buy = np.zeros(N, bool); sell = np.zeros(N, bool)
    for j, (s, e) in enumerate(zip(st, en)):
        if tr[j] == 0:
            continue
        i0 = next((i for i in range(s, e) if mod[i] >= start), None)
        i1 = next((i for i in range(s, e) if mod[i] >= check), None)
        if i0 is None or i1 is None or i1 <= i0 or not np.isfinite(a[i1]):
            continue
        mv = c[i1] - o[i0]
        if tr[j] > 0 and mv > k * a[i1]:
            buy[i1] = True
        elif tr[j] < 0 and mv < -k * a[i1]:
            sell[i1] = True
    return out(buy, sell, d, slm, None, cool=0)
