# s9400_mtflib.py - MTF family (Aly 15 Dec 2026): 3 timeframes - TREND frame, CONFIRM frame, ENTRY frame.
# Idea (Aly): when the trend frame and the confirm frame point the same way, wait until the entry frame turns the same
# way too; the first closed entry-frame candle where all 3 agree = entry. Skip if the entry frame is choppy.
# Stop = nearest swing low (buy) / swing high (sell) on the entry frame; target side = nearest swing on the other side.
# Not a script itself (file name ends with "lib"). Only numpy + the standard library (+ MetaTrader5 when running live).
#
# Frame direction:  trend / confirm frame "up" = close above EMA50 and EMA50 higher than 3 candles ago (down = mirror)
#                   entry frame "up"           = close above EMA20 and EMA20 higher than 1 candle ago (down = mirror)
# Chop:             Choppiness Index(14) on the entry frame > 61.8 -> no trade
# Swings:           pivot low / high with 2 candles on each side (confirmed 2 candles later), last 50 entry candles
# Stop:             entry price - swing low + 0.1 ATR (buy); at least 0.3 ATR, at most 3 ATR (else no trade)
# Target filter:    the swing on the other side must be at least TP_R x stop away (so the fixed target sits before it)
#
# Live (inside BOT_PAPER / the BIG bot, MetaTrader5 running): the 3 frames are read straight from MT5 (closed candles
# only - a candle counts only once its close time <= the close time of the newest candle the bot gave the script).
# Backtest / no MT5: the frames are built from the candles the script was given. Same code path after that.
import time
import numpy as np

TF_SEC = {"M1": 60, "M5": 300, "M15": 900, "M30": 1800, "H1": 3600, "H4": 14400, "D1": 86400}
NBARS = 400                     # candles read per frame when live
_CACHE = {}                     # (symbol, frame) -> (time read, rates)

try:
    import MetaTrader5 as _mt5
except Exception:               # backtest machine: no MT5
    _mt5 = None


def ema(x, n):
    x = np.asarray(x, float); out = np.full(len(x), np.nan)
    if len(x) == 0:
        return out
    k = 2.0 / (n + 1); e = x[0]
    for i in range(len(x)):
        e = e + k * (x[i] - e) if i else x[0]
        out[i] = e
    out[:min(len(x), n)] = np.nan
    return out


def atr(h, l, c, n=14):
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h, pc) - np.minimum(l, pc)
    out = np.full(len(c), np.nan)
    if len(c) >= n:
        cs = np.r_[0.0, np.cumsum(tr)]
        out[n - 1:] = (cs[n:] - cs[:-n]) / n
    return out, tr


def chop(h, l, c, n=14):
    a, tr = atr(h, l, c, 1)
    out = np.full(len(c), np.nan)
    if len(c) <= n:
        return out
    sw = np.lib.stride_tricks.sliding_window_view
    s = sw(tr, n).sum(axis=1); hh = sw(h, n).max(axis=1); ll = sw(l, n).min(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        out[n - 1:] = 100 * np.log10(s / (hh - ll)) / np.log10(n)
    return out


def resample(t, o, h, l, c, sec):
    """Candles of `sec` seconds from smaller candles (open times). Returns open time + OHLC."""
    b = t // sec
    st = np.r_[0, np.flatnonzero(np.diff(b)) + 1]
    en = np.r_[st[1:], len(t)]
    return (b[st] * sec, o[st], np.maximum.reduceat(h, st), np.minimum.reduceat(l, st), c[en - 1])


def _base_sec(t):
    if len(t) < 3:
        return 60
    d = np.diff(t[-50:]); d = d[d > 0]
    return int(np.min(d)) if len(d) else 60


def _live_rates(symbol, frame):
    """Closed + forming candles of `frame` from MT5 (cached 20 s). None when MT5 is not there."""
    if _mt5 is None or not symbol:
        return None
    k = (symbol, frame); now = time.time()
    if k in _CACHE and now - _CACHE[k][0] < 20:
        return _CACHE[k][1]
    try:
        if _mt5.terminal_info() is None:
            return None
        r = _mt5.copy_rates_from_pos(symbol, getattr(_mt5, "TIMEFRAME_" + frame), 0, NBARS)
    except Exception:
        return None
    if r is None or len(r) < 60:
        return None
    _CACHE[k] = (now, r)
    return r


def frame_bars(d, frame, last_close):
    """(open time, o, h, l, c) of `frame`, only candles closed by `last_close` (unix s)."""
    sec = TF_SEC[frame]
    r = _live_rates(d.get("symbol"), frame)
    if r is not None:
        t = np.asarray(r["time"], "int64"); o = np.asarray(r["open"], float); h = np.asarray(r["high"], float)
        l = np.asarray(r["low"], float); c = np.asarray(r["close"], float)
    else:
        t = np.asarray(d["time"], "int64")
        t, o, h, l, c = resample(t, np.asarray(d["open"], float), np.asarray(d["high"], float),
                                 np.asarray(d["low"], float), np.asarray(d["close"], float), sec)
    keep = t + sec <= last_close
    return t[keep], o[keep], h[keep], l[keep], c[keep]


def direction(c, n, back):
    e = ema(c, n)
    eb = np.r_[np.full(back, np.nan), e[:-back]]
    with np.errstate(invalid="ignore"):
        return np.where((c > e) & (e > eb), 1, np.where((c < e) & (e < eb), -1, 0)).astype(np.int8)


def _align(close_t, state, at):
    """state of the newest frame candle closed at or before each time in `at` (0 if none)."""
    j = np.searchsorted(close_t, at, side="right") - 1
    out = np.zeros(len(at), np.int8)
    ok = j >= 0
    out[ok] = state[j[ok]]
    return out


def mtf(d, entry, confirm, trend, tp_r=1.0, look=50):
    """Signal (+1 / -1 / 0) and stop distance (price) per candle the bot gave the script, plus the swing
    target distance (for tests)."""
    t = np.asarray(d["time"], "int64"); n = len(t)
    sig = np.zeros(n, np.int8); sl = np.full(n, np.nan); tpd = np.full(n, np.nan)
    if n < 3:
        return sig, sl, tpd
    bsec = _base_sec(t)
    base_close = t + bsec
    last_close = int(base_close[-1])
    et, eo, eh, el, ec = frame_bars(d, entry, last_close)
    if len(ec) < 60:
        return sig, sl, tpd
    esec = TF_SEC[entry]; e_close = et + esec
    de = direction(ec, 20, 1)
    agree = de.copy()
    for fr in (confirm, trend):
        ft, fo, fh, fl, fc = frame_bars(d, fr, last_close)
        if len(fc) < 60:
            return sig, sl, tpd
        fd = direction(fc, 50, 3)
        st = _align(ft + TF_SEC[fr], fd, e_close)
        agree = np.where(agree == st, agree, 0).astype(np.int8)
    prev = np.r_[0, agree[:-1]]
    trig = (agree != 0) & (agree != prev)
    a, _ = atr(eh, el, ec, 14)
    ch = chop(eh, el, ec, 14)
    # confirmed pivots (2 candles each side): pivot at j is known at j + 2
    m = len(ec)
    pl = np.zeros(m, bool); ph = np.zeros(m, bool)
    if m >= 5:
        mid_l = el[2:-2]; mid_h = eh[2:-2]
        pl[2:-2] = (mid_l < el[1:-3]) & (mid_l < el[:-4]) & (mid_l <= el[3:-1]) & (mid_l <= el[4:])
        ph[2:-2] = (mid_h > eh[1:-3]) & (mid_h > eh[:-4]) & (mid_h >= eh[3:-1]) & (mid_h >= eh[4:])
    esig = np.zeros(m, np.int8); esl = np.full(m, np.nan); etp = np.full(m, np.nan)
    for k in np.flatnonzero(trig):
        if not np.isfinite(a[k]) or a[k] <= 0 or not np.isfinite(ch[k]) or ch[k] > 61.8:
            continue
        side = int(agree[k]); px = ec[k]
        lo = max(0, k - look); hi = k - 2                  # pivots confirmed by candle k
        if hi <= lo:
            continue
        idx = np.arange(lo, hi + 1)
        if side == 1:
            lows = idx[pl[lo:hi + 1] & (el[lo:hi + 1] < px)]
            highs = idx[ph[lo:hi + 1] & (eh[lo:hi + 1] > px)]
            if not len(lows) or not len(highs):
                continue
            s = px - el[lows[-1]] + 0.1 * a[k]; tg = eh[highs[-1]] - px
        else:
            highs = idx[ph[lo:hi + 1] & (eh[lo:hi + 1] > px)]
            lows = idx[pl[lo:hi + 1] & (el[lo:hi + 1] < px)]
            if not len(lows) or not len(highs):
                continue
            s = eh[highs[-1]] - px + 0.1 * a[k]; tg = px - el[lows[-1]]
        s = max(s, 0.3 * a[k])
        if s > 3 * a[k] or tg < tp_r * s:
            continue
        esig[k] = side; esl[k] = s; etp[k] = tg
    # put each entry-frame signal on the bot candle that closes at the same moment
    pos = np.searchsorted(base_close, e_close)
    ok = (pos < n) & (esig != 0)
    ok[ok] = base_close[pos[ok]] == e_close[ok]
    sig[pos[ok]] = esig[ok]; sl[pos[ok]] = esl[ok]; tpd[pos[ok]] = etp[ok]
    return sig, sl, tpd


def make(d, entry, confirm, trend, tp_r):
    """(signals, stops) for a script. Stop elsewhere = 1 ATR of the bot's own candles (never used without a signal)."""
    sig, sl, _ = mtf(d, entry, confirm, trend, tp_r)
    h = np.asarray(d["high"], float); l = np.asarray(d["low"], float); c = np.asarray(d["close"], float)
    a, _ = atr(h, l, c, 14)
    sl = np.where(np.isfinite(sl), sl, a)
    return sig, sl


_MEMO = {}


def script_series(d, entry, confirm, trend, tp_r):
    """make() with a small memo so signals_series + sl_series on the same candles run the work once."""
    t = d["time"]
    key = (d.get("symbol"), entry, confirm, trend, tp_r, len(t), int(t[-1]) if len(t) else 0,
           float(d["close"][-1]) if len(t) else 0.0)
    if key not in _MEMO:
        if len(_MEMO) > 200:
            _MEMO.clear()
        _MEMO[key] = make(d, entry, confirm, trend, tp_r)
    return _MEMO[key]
