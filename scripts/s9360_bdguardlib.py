# s9360_bdguardlib.py - helper for the BAD-DAY GUARDS (8 Dec 2026, Aly). Not a script (name ends in "lib").
# A bad-day guard = an original script (found in this folder by its NAME line) on ONE asset, ALL hours.
# The main BOT / BOT_GROUP run them only after 4 losing trades today (normal scripts stop); they have their own -40$ stop.
# 2-year test (picked on one year, tested on the other): after 4 losers, guards instead of normal scripts
# y1 +3,072$ / y2 +2,271$ vs +701$ / +8$ now. On paper (BOT_PAPER) they trade every day (record only).
import numpy as np
import s9300_guardlib as G


def make(orig_name, asset):
    o = G.load_original(orig_name)

    def signals_series(d):
        n = len(d["close"])
        sym = str(d.get("symbol", "") or "").upper()
        if o is None or (sym and not sym.startswith(asset)):
            return np.zeros(n, np.int8)
        return np.nan_to_num(np.asarray(o.signals_series(d), float)).astype(np.int8)

    sl = (lambda d: o.sl_series(d)) if (o is not None and hasattr(o, "sl_series")) else None
    return o, signals_series, sl
