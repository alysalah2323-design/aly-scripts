# F7034-PivotSourceFast: the SAME entries as F7033-PivotSource (ftstrats/f0166_HarmonicDivergence_fix.py through
# ft_adapter), rewritten so the slow divergence search runs on plain numpy arrays (no pandas cell access).
# Only the BUY side exists in the original (bullish divergences), so the bearish search is skipped.
# Checked against the original on 2 years of M15 data: identical signals (see test notes in the bot repo).
import os
import warnings
import numpy as np
import pandas as pd
from tvlib import live_signal
import ft_adapter as _fta          # also sets up the small freqtrade stand-in package


def _strategy_module():
    if hasattr(_fta, "_load"):
        import sys
        return sys.modules[_fta._load(SRC).__module__]
    import importlib.util
    if "_f0166_fast_src" not in _CACHE:
        spec = importlib.util.spec_from_file_location("_f0166_fast_src", SRC)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _CACHE["_f0166_fast_src"] = mod
    return _CACHE["_f0166_fast_src"]


_CACHE = {}

NAME = "F7034-PivotSourceFast"
SL_ATR, TP_R = 1.0, 1.0
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ftstrats", "f0166_HarmonicDivergence_fix.py")
_IND = ("rsi", "stoch", "roc", "uo", "ao", "macd", "cci", "cmf", "obv", "mfi", "adx")


def _bullish_any(close, piv_lows, inds):
    n = len(close)
    low_it = np.zeros(n, np.int64)
    last = 0
    for i in range(n):
        if not np.isnan(piv_lows[i]):
            last = i
        low_it[i] = last
    occ = list(dict.fromkeys(low_it.tolist()))
    pos = {p: k for k, p in enumerate(occ)}
    out = np.zeros(n, bool)
    for index in range(n):
        if low_it[index] != index:
            continue
        cur = index
        ci = pos[cur]
        for ind in inds:
            found = None
            for i in range(ci - 1, ci - 6, -1):
                prev = occ[i]                      # same as the original: a negative index wraps around
                a, b, x, y = piv_lows[cur], piv_lows[prev], ind[cur], ind[prev]
                if (a < b and x > y) or (a > b and x < y):
                    found = prev
                    break
            if found is None:
                continue
            prev = found
            length = cur - prev
            cp, cc, ip, ic = close[prev], close[cur], ind[prev], ind[cur]
            ok = True
            for i in range(1, length):
                if cp + (cc - cp) * i / length >= close[prev + i] or ip + (ic - ip) * i / length >= ind[prev + i]:
                    ok = False
                    break
            if ok:
                out[index] = True
    return out


def signals_series(d):
    m = _strategy_module()
    ta, qtpylib = m.ta, m.qtpylib
    n = len(d["close"])
    df = pd.DataFrame({"date": pd.to_datetime(np.asarray(d["time"], "int64"), unit="s", utc=True),
                       "open": np.asarray(d["open"], float), "high": np.asarray(d["high"], float),
                       "low": np.asarray(d["low"], float), "close": np.asarray(d["close"], float),
                       "volume": np.asarray(d["volume"], float)})
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        f = df
        f["rsi"] = ta.RSI(f)
        f["stoch"] = ta.STOCH(f)["slowk"]
        f["roc"] = ta.ROC(f)
        f["uo"] = ta.ULTOSC(f)
        f["ao"] = qtpylib.awesome_oscillator(f)
        f["macd"] = ta.MACD(f)["macd"]
        f["cci"] = ta.CCI(f)
        f["cmf"] = m.chaikin_money_flow(f, 20)
        f["obv"] = ta.OBV(f)
        f["mfi"] = ta.MFI(f)
        f["adx"] = ta.ADX(f)
        kel = m.emaKeltner(f)
        piv = m.pivot_points(f)
    close = f["close"].to_numpy(float)
    pl = piv["pivot_lows"].to_numpy(float)
    inds = [pd.to_numeric(f[c], errors="coerce").to_numpy(float) for c in _IND]
    anyb = _bullish_any(close, pl, inds)
    tbd_prev = np.zeros(n, bool)
    tbd_prev[1:] = anyb[:-1] & (close[:-1] > 0)
    low, high = f["low"].to_numpy(float), f["high"].to_numpy(float)
    kcl, kcu = np.asarray(kel["lower"], float), np.asarray(kel["upper"], float)
    two_bands_ok = ~((low < kcl) & (high > kcu))
    buy = tbd_prev & two_bands_ok & (f["volume"].to_numpy(float) > 0)
    sig = np.zeros(n, np.int8)
    sig[buy] = 1
    return sig


def signal(d):
    return live_signal(signals_series, d)
