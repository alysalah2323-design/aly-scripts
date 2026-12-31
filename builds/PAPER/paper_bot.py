# paper_bot.py - BOT_PAPER v2a (no secrets in code) - v1z (2026-12-30, 30DEC_B): = v1y + 2-year-tested scripts go to the bots on THEIR OWN candles (TF_MIN:
#   30m -> M30, 1h -> H1, 2h -> H2, 4h -> H4) instead of always M15 - the 2-year/6-year tests use TF_MIN. Old graduates.json items
#   of tested scripts are corrected at start and every fast-lane round (fix_grad_tf). Mirrors / untested paper winners keep M15.
# paper_bot.py - BOT_PAPER v1y (2026-12-29, 29DEC_A): = v1x + US500m in ASSETS (for the S9437 VA80 US500 script, tested_big fast lane).
# paper_bot.py - BOT_PAPER v1x (2026-12-18, 18DEC_A): = v1w + only the BIG bot's assets (XAU, BTC, USTEC, US30, JP225, DE30, EURUSD).
# paper_bot.py - BOT_PAPER v1w (2026-12-17, 17DEC_B): = v1v + copies scripts/small_ok.json (2-year-tested list) to Desktop\SHARED for the SMALL bot.
# paper_bot.py - BOT_PAPER v1v (2026-12-17, Aly): = v1u with the UNTESTED promotion OFF (UNTESTED_ON = False): a paper winner that
#   did not pass the 2-year test stays WINNER (paper only). Each day the daily batch runs the 2-year test + luck checks on the paper
#   winners; passers go to tested_big.json -> fast lane to BIG. Why (test 17 Dec): after 20-80 paper trades the next 20 trades were
#   about -0.08 to -0.10R; scripts that passed a 16-month both-halves test: -0.01R, 54% winning.
# paper_bot.py - BOT_PAPER v1u (2026-12-15, Aly): = v1t +
#   1. tested_big.json + guards_big.json (GitHub scripts/) copied to Desktop\SHARED every hour. Scripts in tested_big.json
#      (daily batch, MTF Medium/Long/Swing on all assets) take the FAST LANE to the BIG bot (full lot there); the SMALL bot only
#      gets them after they prove themselves in BIG (it reads only tested.json).
#   2. UNTESTED paper winners can be promoted again: 20+ counted paper trades on 7+ different days, avg >= +0.45R (after the 0.1R
#      paper cost) -> BIG bot (half lot for its first 8 trades, max 3 promoted per asset). Before v1u they stayed WINNER (paper only).
# paper_bot.py - BOT_PAPER v1t (2026-12-10): FAST LANE - scripts in tested.json (passed the 2-year test) go to the main bot at once (half lot), no 30 paper trades; they keep trading on paper too.
# v1s (2026-12-03): paper winners are promoted to the real bots ONLY if listed in tested.json (passed the 2-year test).
# paper_bot.py - BOT_PAPER v1q (2026-12-01): HARDER PROMOTION (agreed 1 Dec - 55 promotions lost -430$ for real, most passed
#   exactly at the 20-trade line = luck): (1) normal scripts need 30 counted trades (the 20-trade "early" path now also needs 30);
#   slow scripts stay 10 trades avg >= +0.50R; (2) ONE-WAY check: if more than 80% of the counted trades are the same side
#   (all BUY or all SELL) it is not promoted - it only won because the market went one way (the 6 gold MIRROR scripts of
#   18 Nov incl. "always buy" reversed were all SELL); promoted ones that fail are taken back at start. Beat always-buy/sell stays.
# paper_bot.py - BOT_PAPER v1p (2026-11-26): every promotion writes "typ_min" (average paper trade length, minutes) to graduates.json,
#   and older promotions get it at start -> the real bots apply the day rules (DAYDIR / CHOP) to 20m-2h promoted scripts.
# paper_bot.py - BOT_PAPER v1o (2026-11-24): PULLBACK version of the main BOT's scripts (EARLY_ENTRY test: waiting
#   for a 0.3 ATR better price, max 60 min, was the only entry that helped: +0.08R both years, RANDOM only +0.03).
#   Every main-BOT script+asset (the ones that already run BE / TRAIL / CUT) also runs "-PB": on its signal it waits
#   up to 60 minutes for price to come back 0.3 ATR, then enters there with the same stop / target distances; if price
#   never comes back there is no trade. Like the other exit versions it can only become WINNER (paper only).
# paper_bot.py - BOT_PAPER v1n (2026-11-24): PROMOTION PER SESSION (agreed 24 Nov). A script+asset that is not good overall
#   can still be promoted for ONE Cairo session (ASIA 00-09 / LONDON 09-15 / US 15-23) when its paper trades in that session
#   alone pass the same rules (30 trades avg >= +0.25R or 20 trades avg >= +0.40R, max 3 a day counted, 7+ days, beat
#   always-buy/sell in that session, not a twin, max 3 promoted per asset). The real bots then trade it ONLY in that session
#   (the other sessions go into graduates.json "blocked_sessions", which v42+ bots already read). Session trades are kept
#   in their own list that an OUT does not wipe (only a take-back does).
# paper_bot.py - BOT_PAPER v1m (2026-11-24): MAX 3 PROMOTED scripts per asset (agreed 24 Nov - 10 of 11 promotions were BTC
#   and trade together). A 4th joins only if its paper average is better than the weakest of the 3 (that one is taken back);
#   at start, assets with more than 3 keep their best 3 (by paper average since promotion), the rest are taken back.
# paper_bot.py - BOT_PAPER v1l (2026-11-24): (1) SLOW scripts (fewer than 2 paper trades a week) are promoted after 10
#   counted trades with avg >= +0.50R (7+ days, beat always-buy/sell, half lot as usual); (2) SHADOW "guard day": at 14:00 Cairo
#   the average of today's closed GUARD paper trades -> guard_day.csv ("GUARD DAY" when 3+ trades and avg >= +0.40R; changes
#   nothing); (3) phone alerts with the free ntfy app: Desktop\SHARED\ntfy.txt = your secret topic name (no account, no key).
# paper_bot.py - BOT_PAPER v1k (2026-11-18): fairer promotion - never promote "Always" baseline scripts; must beat
#   always-buy / always-sell on the same asset and days by +0.20R; trades from 7+ different days (max 3 a day counted); twins of a promoted
#   script stay paper only; promoted scripts that fail these checks are taken back (graduates.json "removed").
# paper_bot.py - BOT_PAPER v1j (2026-11-18): the BRAIN sheet gets only the important rows (PROMOTED, WINNER and
#   scripts close to promotion: 10+ paper trades with avg > 0), max 300 rows, so the Google sheet opens fast again.
#   Everything is still saved on the VPS (paper_trades.csv, paper_state.json).
# paper_bot.py - BOT_PAPER v1i (2026-11-18): + new scripts from GitHub every hour (aly-scripts), scripts OUT for 14
#   days are retired (not run), failed speed tests remembered (fast restart), 1-minute scripts (whale) with own stop
#   and time exit, WHALE ADD experiment (enter only after the run is confirmed).
# paper_bot.py - BOT_PAPER v1h (2026-11-17): = v1g + a mouse click inside the window no longer freezes the bot
#   (Windows "QuickEdit / Select" mode switched off for this window).
# paper_bot.py - BOT_PAPER v1g (2026-11-17): + at start, EVERY script+asset is judged once on the trades it already has
#   (before: only when its next paper trade closed) -> early promotions from old trades happen right away.
# paper_bot.py - BOT_PAPER v1f (2026-11-17): fixes the very slow start on the 2-core VPS:
#   * runs at LOW priority (BELOW NORMAL) so the two real bots and MT5 always go first;
#   * speed test measures the script's OWN CPU time on a SECOND run (the first run only warms up / compiles), so a busy
#     VPS no longer drops good scripts as "too slow"; limit 1.0 s CPU;
#   * scripts that passed are remembered in lib_speed.json (by file date) -> next starts skip their test.
# paper_bot.py - BOT_PAPER v1e (2026-11-17): same as v1d + progress lines while starting (shows where it is slow).
# paper_bot.py - BOT_PAPER v1d (2026-11-17): + MIRROR twins, 3 MAJORITY scripts, exit variants (break-even / trail /
#   early cut) for the main BOT's scripts, EARLY promotion (20 trades avg >= +0.40R), promoted scripts carry their
#   losing Cairo sessions (blocked in the real bots), compact state (the full trade list stays in paper_trades.csv).
# paper_bot.py - BOT_PAPER v1c (2026-11-14): OUT scripts keep trading on paper and come back (to TEST) when their last 8 paper trades win - like the brain in the real bots
# paper_bot.py - BOT_PAPER v1b (2026-11-14): fix - Google sheet SSL certificates (certifi, like the real bots)
# paper_bot.py - BOT_PAPER v1 (2026-11-14): the SCRIPT TOURNAMENT. Sends NO orders - paper trades only.
#  - loads every script of the library folder (Desktop\SCRIPTS_LIB = copy of tvbt\OLD\scripts)
#    except random ones, the ones known to use future data, and very slow ones (> 0.5 s per run)
#  - runs each script on 14 assets, 15-minute candles, its own stop (SL_ATR x ATR14) and target (TP_R x stop)
#  - a paper trade opens at the live ask (buy) / bid (sell) and closes at stop or target, checked on 1-minute
#    candles (stop first if both in the same minute), real spread + 0.05R extra cost, like the brain's paper
#  - same bot-wide rules as the real bots: no Saturday, Friday no new trades from 14:00 Cairo, no new trades
#    12-15 Cairo, Monday 02 03 08 09 12 20 22 Cairo off, weekend closed (not BTC), Friday 20:30 UTC close (not BTC),
#    spread > 2x normal -> skip, one trade per script per asset, 1 hour pause after a loss on that script+asset
#  - RULES (only trades since the last change of state count):
#      8+ paper trades and average <= 0 -> OUT (keeps trading on paper; back to TEST when its last 8 trades average > 0)
#      30+ trades avg >= +0.25R, or (v1d) 20+ trades avg >= +0.40R -> PROMOTED: written to Desktop\SHARED\graduates.json
#      with its losing Cairo sessions (8+ trades and avg < 0 in ASIA 0-9 / LONDON 9-15 / US 15-23 / LATE 23-24) blocked;
#      BOT v42 and BOT_GROUP v7 trade it for real only in its other sessions (0.5x lot for its first 8 real trades).
#  - v1d NEW PLAYERS (paper only):
#      MIRROR  every script also runs reversed (BUY<->SELL) as "<name>-MIRROR"; a winning mirror is promoted through
#              a small wrapper file pmir_<module>.py written into the library (real bots load it like any script).
#      MAJORITY (each on 14 assets, stop 1 ATR, target 1.5x):
#              MAJ-ALL   all scripts vote on the same 15m candle: 10+ votes and 3x more on one side -> that side
#              MAJ-WIN   only scripts WINNING on this asset (8+ trades, avg > 0): 3+ votes, 3x more on one side
#              REV-LOSE  only scripts that are OUT on this asset: 5+ votes, 3x more on one side -> the OPPOSITE side
#      EXITS   the main BOT's scripts (Desktop\BOT\plan.py, matched to the library by their S-number) on their own
#              assets in 3 more versions: BE (stop to entry after +50% of the target), TRAIL (after +50% the stop
#              follows the best price at half the stop distance), CUT (stop at -0.5R). Compared with the normal one.
#      Majority and exit versions are experiments: when they win they are marked WINNER (paper only), not sent to real.
#  - status to the BRAIN Google sheet (tabs "BOT_PAPER - status / changes") if brain_sheet.txt is in this folder
# Run: run_paper.bat (restarts by itself if it stops). Stop: close the window.
import os, sys, io, json, time, glob, zlib, re, zipfile, importlib, importlib.util, statistics, contextlib, warnings, urllib.request, ssl
from datetime import datetime, timezone
import numpy as np
import MetaTrader5 as mt5

warnings.filterwarnings("ignore")
FOLDER = os.path.dirname(os.path.abspath(__file__))
DESK = os.path.join(os.path.expanduser("~"), "Desktop")
LIB_DIR = os.path.join(DESK, "SCRIPTS_LIB")
if os.path.exists(os.path.join(FOLDER, "lib_path.txt")):
    LIB_DIR = open(os.path.join(FOLDER, "lib_path.txt"), encoding="utf-8").read().strip().strip('"')
SHARED = os.path.join(DESK, "SHARED")
GRAD_FILE = os.path.join(SHARED, "graduates.json")
BOT_PLAN = os.path.join(DESK, "BOT", "plan.py")
STATE_FILE = os.path.join(FOLDER, "paper_state.json")
TRADES_CSV = os.path.join(FOLDER, "paper_trades.csv")
CHANGES_CSV = os.path.join(FOLDER, "paper_changes.csv")
GUARD_CSV = os.path.join(FOLDER, "guard_day.csv")       # v1l
NTFY_PATH = os.path.join(SHARED, "ntfy.txt")            # v1l: one line = the ntfy topic name (shared by all bots)
try:
    from zoneinfo import ZoneInfo
    CAIRO = ZoneInfo("Africa/Cairo")
except Exception:
    CAIRO = None

ASSETS = ["XAUUSDm", "BTCUSDm", "USTECm", "US30m", "JP225m", "DE30m", "EURUSDm", "US500m"]   # v1y (29DEC_A, Aly): + US500m for S9437. v1x (18DEC_A, Aly): same assets as the BIG bot -
          # silver, oil, UK100, HK50, STOXX50, USDJPY, GBPUSD off (removed from BIG). Open paper trades on them still close normally.
TF_MIN = 15
BARS = 2000
SLX = 1.0                     # stop = SL_ATR x ATR (the backtest's "SLx1" - shorter trades)
EXTRA_R = 0.05
OUT_TRADES, PROMO_TRADES, PROMO_AVG = 8, 30, 0.25      # agreed 14 Nov: 30 trades avg >= +0.25R
PROMO_EXTRA_R = 0.10                                   # v1r (2 Dec): every paper trade counts 0.1R worse when judging promotion (paper is easier than real;
                                                       # 2-year test: promotions 209 -> 46, their next 20 real trades -0.105R -> -0.086R)
EARLY_TRADES, EARLY_AVG = 30, 0.40                     # v1q: was 20 (v1d) - 20-trade promotions were mostly luck
ONE_WAY_MAX, ONE_WAY_KNOWN = 0.80, 0.70                # v1q: > 80% same side -> not promoted (checked when 70%+ sides are known)
MAX_PER_ASSET = 3                                       # v1m: at most 3 promoted scripts per asset
PROMO_SESSIONS = [("ASIA", 0, 9), ("LONDON", 9, 15), ("US", 15, 23)]   # v1n: sessions that can be promoted alone
SLOW_RATE, SLOW_TRADES, SLOW_AVG = 2.0, 10, 0.50       # v1l (agreed 24 Nov): < 2 trades a week -> 10 trades avg >= +0.50R
GUARD_WORD, GUARD_HOUR, GUARD_MIN_N, GUARD_AVG = "-GUARD-", 14, 3, 0.40   # v1l shadow "guard day" at 14:00 Cairo
SESSIONS = [("ASIA", 0, 9), ("LONDON", 9, 15), ("US", 15, 23), ("LATE", 23, 24)]   # Cairo hours
SESSION_BLOCK_TRADES = 8                               # a session is blocked only with 8+ trades and avg < 0
MIRROR = True
MAJ = {"MAJ-ALL": (10, 3.0, "all", False), "MAJ-WIN": (3, 3.0, "win", False), "REV-LOSE": (5, 3.0, "out", True)}
MAJ_SL_ATR, MAJ_TP_R = 1.0, 1.5
EXITS = ("BE", "TRAIL", "CUT")
PB_ATR, PB_WAIT_SEC = 0.3, 3600                         # v1o: pullback entry - 0.3 ATR better price, wait 60 min
RS_KEEP = 500
MAX_HOLD_SEC = 2 * 86400
LOSS_PAUSE_SEC = 3600
MAX_SPREAD_X = 2.0
MAX_SIGNAL_AGE = 420          # a 15m candle is used up to 7 minutes after it closed
SLOW_SEC = 1.0                                         # v1f: CPU seconds on the 2nd run (was 0.5 s clock)
LOOKAHEAD = ("F7050", "F7051", "F7052", "F7042", "F7170", "F7033", "F7501", "F7507")   # all checked 14 Nov: they use future data
MONDAY_BAD = {2, 3, 8, 9, 12, 20, 22}
def _secret(key):
    """31DEC_A: the sheet secret lives only on the VPS (Desktop\\SHARED\\secrets.json, made by make_secrets.py) - no secrets in code."""
    try:
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "SHARED", "secrets.json"), encoding="utf-8") as f:
            return str(json.load(f).get(key, "") or "")
    except Exception:
        return ""


SHEET_SECRET = _secret("SHEET_SECRET")
SAVE_EVERY_SEC = 120
SHEET_MIN_TRADES, SHEET_MAX_ROWS = 10, 300             # v1j: light Google sheet
BASE_WORD = "always"                                    # v1k: baseline (yardstick) scripts - never promoted
BEAT_MARGIN, BASE_MIN_TRADES = 0.20, 5                  # v1k: must beat the yardstick by this much (needs 5+ yardstick trades)
DAY_CAP = 3                                             # v1k: at most 3 trades per Cairo day count toward promotion
MIN_DAYS = 7                                            # v1k: counted trades from at least this many Cairo days
TWIN_SHARE = 0.60                                       # v1k: 60%+ same trades as a promoted script -> twin
RETIRE_DAYS = 14                                        # v1i: OUT this long (base and mirror) -> not run any more
GITHUB_ZIP = "https://codeload.github.com/alysalah2323-design/aly-scripts/zip/refs/heads/main"
GITHUB_EVERY_SEC = 3600                                 # v1i: new scripts pulled every hour
M1_BARS = 600                                           # v1i: 1-minute candles read for 1-minute scripts
M1_MAX_AGE = 45                                         # v1i: a 1-minute signal older than this is skipped
ADD_MOVE, ADD_WAIT_SEC = 0.5, 180                       # v1i: WHALE ADD = run of half a stop within 3 minutes
try:                                   # certificates for HTTPS (same as the real bots)
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except Exception:
    SSL_CTX = ssl.create_default_context()

# v1d compact state: per script+asset statistics instead of every closed trade (those are in paper_trades.csv)
S = {"open": [], "k": {}, "status": {}, "last_bar": {}, "last_bar1": {}, "pending": [], "base": {}}
LOG_CHANGES = []
SAVED = {"t": 0}


def now_cairo(ts=None):
    ts = time.time() if ts is None else ts
    return datetime.fromtimestamp(ts, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(ts)


def save(force=False):
    if not force and time.time() - SAVED["t"] < SAVE_EVERY_SEC:
        return
    SAVED["t"] = time.time()
    tmp = STATE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(S, f)
    os.replace(tmp, STATE_FILE)


def kinfo(k, name="", sym=""):
    return S["k"].setdefault(k, {"name": name, "sym": sym, "n": 0, "sum": 0.0, "win": 0, "mins": 0.0, "rs": [], "last_loss": 0})


def load():
    try:
        with open(STATE_FILE, encoding="utf-8") as f:
            old = json.load(f)
    except Exception:
        return
    S["open"] = old.get("open", [])
    S["status"] = old.get("status", {})
    S["last_bar"] = old.get("last_bar", {})
    S["k"] = old.get("k", {})
    S["last_bar1"] = old.get("last_bar1", {})
    S["pending"] = old.get("pending", [])
    S["base"] = old.get("base", {})
    S["guard_today"] = old.get("guard_today", [])        # v1l
    S["guard_day_done"] = old.get("guard_day_done", "")
    if "closed" in old:                                  # migrate a v1c state (one time)
        for t in sorted(old["closed"], key=lambda x: x.get("t1", 0)):
            add_closed(t["key"], t.get("name", ""), t["symbol"], t["t0"], t["t1"], t["R"], t.get("min", 0.0))
        print(f"Migrated {len(old['closed'])} paper trades from the v1c state to the compact v1d state.")
    for p in S["open"]:                                  # v1c open trades: fill the v1d fields
        p.setdefault("exit", None)
        p.setdefault("stop", p["entry"] - p["sl_d"] if p["buy"] else p["entry"] + p["sl_d"])
        p.setdefault("best", p["entry"])


def is_base(name):
    return BASE_WORD in str(name).lower()


def add_closed(k, name, sym, t0, t1, R, mins, side=None):
    if is_base(name) and var_of(k) in ("", "MIR"):      # v1k: yardstick history per asset and side
        side = "SELL" if (var_of(k) == "MIR") != ("sell" in str(name).lower()) else "BUY"
        h = S["base"].setdefault(f"{sym}|{side}", [])
        h.append([int(t0), float(R)])
        del h[:-3000]
    if GUARD_WORD in str(name) and var_of(k) == "":       # v1l: guard closes for the 14:00 shadow
        S.setdefault("guard_today", []).append([int(t1), float(R)])
        del S["guard_today"][:-200]
    ki = kinfo(k, name, sym)
    ki["n"] += 1; ki["sum"] += R; ki["win"] += int(R > 0); ki["mins"] += mins
    since = int(S["status"].get(k, {}).get("t", 0))
    if t0 >= since:
        ki["rs"].append([int(t0), float(R)])
        ki["rs"] = ki["rs"][-RS_KEEP:]
    if side in (1, -1):                                   # v1q: side of every trade (one-way check)
        sd = ki.setdefault("sd", [])
        sd.append([int(t0), int(side)])
        del sd[:-2 * RS_KEEP]
    srs = ki.setdefault("srs", [])                       # v1n: session list (an OUT does not wipe it)
    if t0 >= int(ki.get("srs_since", 0)):
        srs.append([int(t0), float(R)])
        del srs[:-RS_KEEP]
    if R < 0:
        ki["last_loss"] = max(ki["last_loss"], int(t1))


def csv_row(path, header, row):
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8") as f:
        if new:
            f.write(",".join(header) + "\n")
        f.write(",".join(str(x).replace(",", ";") for x in row) + "\n")


NTFY = {"topic": None, "t": 0}


def ntfy(title, msg, prio=3, tags=""):
    """v1l: phone alert through ntfy.sh (free app, no account). Never blocks or crashes the bot."""
    if time.time() - NTFY["t"] > 300:
        NTFY["t"] = time.time()
        try:
            NTFY["topic"] = open(NTFY_PATH, encoding="utf-8").read().strip().split()[0]
        except Exception:
            NTFY["topic"] = None
    if not NTFY["topic"]:
        return
    def _send(topic=NTFY["topic"]):
        try:
            req = urllib.request.Request("https://ntfy.sh/" + topic, data=str(msg).encode("utf-8"),
                                         headers={"Title": str(title).encode("ascii", "ignore").decode(), "Priority": str(prio), "Tags": tags})
            urllib.request.urlopen(req, timeout=10, context=SSL_CTX).read()
        except Exception as err:
            print(f"{now_cairo():%H:%M}  ntfy error: {err}")
    import threading
    threading.Thread(target=_send, daemon=True).start()


ASSET_AR = {"XAUUSDm": "الدهب", "BTCUSDm": "البيتكوين", "JP225m": "اليابان JP225", "US30m": "US30", "USTECm": "ناسداك USTEC",
            "XAGUSDm": "الفضة", "DE30m": "ألمانيا DE30", "UK100m": "UK100", "HK50m": "HK50"}


def guard_day_check():
    """v1l SHADOW: once a day at 14:00 Cairo (weekdays) -> average of today's closed GUARD paper trades."""
    c = now_cairo()
    if c.weekday() >= 5 or c.hour < GUARD_HOUR or S.get("guard_day_done") == str(c.date()):
        return
    S["guard_day_done"] = str(c.date())
    rs = [r for t1, r in S.get("guard_today", []) if now_cairo(t1).date() == c.date()]
    n = len(rs); avg = sum(rs) / n if n else 0.0
    on = n >= GUARD_MIN_N and avg >= GUARD_AVG
    csv_row(GUARD_CSV, ["date", "guard_trades_closed_before_14", "avg_R", "opinion"],
            [str(c.date()), n, round(avg, 3), "GUARD DAY" if on else "normal"])
    print(f"{c:%H:%M}  GUARD DAY shadow: {n} guard trades this morning, avg {avg:+.2f}R -> {'GUARD DAY' if on else 'normal'}")
    if on:
        ntfy("GUARD DAY", f"الحراس كسبوا الصبح: {n} صفقات، متوسط {avg:+.2f}R. النهارده ممكن يبقى يوم حراس (ظل على الورق بس).", 5, "shield")
    S["guard_today"] = []


# ------------------------------------------------------------------ library
def load_library():
    if LIB_DIR not in sys.path:
        sys.path.insert(0, LIB_DIR)
    mods, skipped = [], []
    files = sorted(glob.glob(os.path.join(LIB_DIR, "s*.py")))
    t_start = time.time()
    for n_, f in enumerate(files, 1):
        if n_ % 50 == 0 or n_ == len(files):
            print(f"{now_cairo():%H:%M:%S}  loading scripts {n_}/{len(files)} ({time.time() - t_start:.0f}s)", flush=True)
        m = os.path.basename(f)[:-3]
        one = load_one(m)
        if one is None:
            continue
        if isinstance(one, str):
            skipped.append((m, one)); continue
        mods.append(one)
    return mods, skipped


def load_one(m):
    """v1i: (m, name, module, SL_ATR, TP_R) or a reason (str) or None (helper file)."""
    if m.endswith("lib"):
        return None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            mod = importlib.import_module(m)
    except Exception as e:
        return f"cannot load: {str(e)[:50]}"
    name = getattr(mod, "NAME", m)
    if not hasattr(mod, "signals_series"):
        return None
    if "andom" in name:
        return "random"
    if name.startswith(LOOKAHEAD):
        return "uses future data"
    return (m, name, mod, float(getattr(mod, "SL_ATR", 1.0)), float(getattr(mod, "TP_R", 1.0)))


def tf_of(mod):
    return int(getattr(mod, "TF_MIN", 15))


def exit_set(mods):
    """v1d: (module, asset) pairs of the main BOT's scripts that also run in BE / TRAIL / CUT versions."""
    try:
        spec = importlib.util.spec_from_file_location("_bot_plan", BOT_PLAN)
        pm = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(pm)
        plan = pm.PLAN
    except Exception as e:
        print(f"BOT plan not read ({e}) - no exit versions")
        return set()
    by_id = {}
    for m, name, *_ in mods:
        by_id.setdefault(name.split("-")[0], m)
    out = set()
    for pname, p in plan.items():
        m = by_id.get(pname.split("-")[0])
        if m:
            for a in p.get("assets", []):
                if a in ASSETS:
                    out.add((m, a))
    return out


def atr14(h, l, c):
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h - l, np.maximum(abs(h - pc), abs(l - pc)))
    out = np.full(len(c), np.nan)
    if len(c) > 14:
        out[13] = tr[:14].mean()
        for i in range(14, len(c)):
            out[i] = (out[i - 1] * 13 + tr[i]) / 14
    return out


def no_click_freeze():
    """v1h: switch off QuickEdit so clicking inside the black window does not pause the bot."""
    try:
        import ctypes
        k = ctypes.windll.kernel32
        h = k.GetStdHandle(-10)
        mode = ctypes.c_uint32()
        if k.GetConsoleMode(h, ctypes.byref(mode)):
            k.SetConsoleMode(h, (mode.value & ~0x0040) | 0x0080)      # - QUICK_EDIT, + EXTENDED_FLAGS
            return True
    except Exception:
        pass
    return False


def low_priority():
    """v1f: BELOW NORMAL priority on Windows, so the real bots and MT5 are never slowed by the paper bot."""
    try:
        import ctypes
        k = ctypes.windll.kernel32
        k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)
        return True
    except Exception:
        return False


def time_check(mods, d, d1=None):
    """Drops scripts that crash or are really slow. v1f: own CPU time of a 2nd run; passed scripts remembered."""
    path = os.path.join(FOLDER, "lib_speed.json")
    try:
        known = json.load(open(path, encoding="utf-8"))
    except Exception:
        known = {}
    keep, dropped, new_known = [], [], dict(known)
    t_start = time.time()
    for n_, m in enumerate(mods, 1):
        if n_ % 50 == 0 or n_ == len(mods):
            print(f"{now_cairo():%H:%M:%S}  speed test {n_}/{len(mods)} ({time.time() - t_start:.0f}s, {len(dropped)} dropped)",
                  flush=True)
        try:
            stamp = os.path.getmtime(m[2].__file__)
        except Exception:
            stamp = 0
        kn = known.get(m[0])
        if kn == stamp or (isinstance(kn, list) and kn[0] == stamp and kn[1] == "ok"):
            keep.append(m); continue
        if isinstance(kn, list) and kn[0] == stamp:                      # v1i: failed before, same file -> still out
            dropped.append((m[0], kn[1])); continue
        dd = d1 if (d1 is not None and tf_of(m[2]) == 1) else d
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                s = m[2].signals_series(dict(dd))                    # 1st run: warm-up / compile, not timed
                t0 = time.process_time()
                s = m[2].signals_series(dict(dd))
                dt = time.process_time() - t0
            ok = len(s) == len(dd["close"])
        except Exception as e:
            dropped.append((m[0], f"error: {str(e)[:50]}")); new_known[m[0]] = [stamp, f"error: {str(e)[:50]}"]; continue
        if not ok:
            dropped.append((m[0], "wrong length")); new_known[m[0]] = [stamp, "wrong length"]; continue
        if dt > SLOW_SEC:
            dropped.append((m[0], f"too slow {dt:.1f}s CPU")); new_known[m[0]] = [stamp, f"too slow {dt:.1f}s CPU"]; continue
        keep.append(m); new_known[m[0]] = [stamp, "ok"]
    try:
        json.dump(new_known, open(path, "w", encoding="utf-8"))
    except Exception:
        pass
    return keep, dropped


# ------------------------------------------------------------------ rules
def blocked(sym, ts):
    c = now_cairo(ts)
    u = datetime.fromtimestamp(ts, tz=timezone.utc)
    if c.weekday() == 5:
        return "Saturday"
    if c.weekday() == 4 and c.hour >= 14:
        return "Friday after 14:00"
    if 12 <= c.hour < 15:
        return "quiet 12-15"
    if c.weekday() == 0 and c.hour in MONDAY_BAD:
        return "Monday hour"
    if not sym.startswith("BTC"):
        if u.weekday() == 6 and u.hour < 23 or u.weekday() == 4 and u.hour >= 20:
            return "weekend"
    return None


def key_of(m, sym, var=""):
    return f"{m}{('~' + var) if var else ''}|{sym}"


def var_of(k):
    m = k.split("|")[0]
    if m in MAJ:
        return "MAJ"
    return m.split("~")[1] if "~" in m else ""


# ------------------------------------------------------------------ paper trades
def open_paper(k, m, name, sym, side, sl_d, tp_d, bar_t, ex=None, max_sec=0):
    tick = mt5.symbol_info_tick(sym)
    if tick is None or tick.ask <= 0:
        return "no price"
    buy = side == 1
    entry = tick.ask if buy else tick.bid
    stop_d = sl_d * (0.5 if ex == "CUT" else 1.0)
    S["open"].append({"key": k, "mod": m, "name": name, "symbol": sym, "buy": buy, "entry": entry,
                      "sl_d": sl_d, "tp_d": tp_d, "t0": int(time.time()), "last": int(time.time()), "bar": bar_t,
                      "exit": ex, "stop": entry - stop_d if buy else entry + stop_d, "best": entry,
                      "max_sec": int(max_sec)})
    if GUARD_WORD in str(name) and ex is None and var_of(k) == "":
        ntfy("GUARD ON", f"الحراس اشتغلوا (ورق): {name} على {ASSET_AR.get(sym, sym)} {'شراء' if buy else 'بيع'}", 5, "shield")
    return "PAPER OPEN"


def friday_close_due(sym, ts):
    if sym.startswith("BTC"):
        return False
    u = datetime.fromtimestamp(ts, tz=timezone.utc)
    return u.weekday() == 4 and (u.hour, u.minute) >= (20, 30)


def step_minute(p, x, spr):
    """One 1-minute candle for an open paper trade. Exit checked FIRST with the current stop (stop before target in the
    same minute), then the stop is moved for the next minute (BE / TRAIL). Returns R or None."""
    e, sl_d, tp_d = p["entry"], p["sl_d"], p["tp_d"]
    if p["buy"]:
        if x["low"] <= p["stop"]:
            return (p["stop"] - e) / sl_d
        if x["high"] >= e + tp_d:
            return tp_d / sl_d
        p["best"] = max(p["best"], float(x["high"]))
        if p["exit"] in ("BE", "TRAIL") and p["best"] >= e + 0.5 * tp_d:
            new = e if p["exit"] == "BE" else p["best"] - 0.5 * sl_d
            p["stop"] = max(p["stop"], new)
    else:
        if x["high"] + spr >= p["stop"]:
            return (e - p["stop"]) / sl_d
        if x["low"] + spr <= e - tp_d:
            return tp_d / sl_d
        p["best"] = min(p["best"], float(x["low"]) + spr)
        if p["exit"] in ("BE", "TRAIL") and p["best"] <= e - 0.5 * tp_d:
            new = e if p["exit"] == "BE" else p["best"] + 0.5 * sl_d
            p["stop"] = min(p["stop"], new)
    return None


def update_open():
    now = int(time.time())
    still, closed = [], []
    infos = {}
    for p in S["open"]:
        sym = p["symbol"]
        info = infos.get(sym) or mt5.symbol_info(sym)
        infos[sym] = info
        r = mt5.copy_rates_range(sym, mt5.TIMEFRAME_M1, datetime.fromtimestamp(p["last"] - 60, tz=timezone.utc),
                                 datetime.fromtimestamp(now, tz=timezone.utc))
        res = None
        if info is not None and r is not None:
            for x in r:
                if int(x["time"]) < p["t0"] - 60 or int(x["time"]) < p.get("done_min", 0):
                    continue
                res = step_minute(p, x, float(x["spread"]) * info.point)
                p["done_min"] = int(x["time"]) + 60        # never replay a minute (BE / TRAIL stops move)
                if res is not None:
                    break
        if res is None and (now - p["t0"] > MAX_HOLD_SEC or friday_close_due(sym, now)
                            or (p.get("max_sec") and now - p["t0"] >= p["max_sec"])):
            tick = mt5.symbol_info_tick(sym)
            if tick is not None and tick.bid > 0:
                px = tick.bid if p["buy"] else tick.ask
                res = (px - p["entry"]) / p["sl_d"] * (1 if p["buy"] else -1)
        p["last"] = now
        if res is None:
            still.append(p); continue
        R = round(res - EXTRA_R, 3); mins = round((now - p["t0"]) / 60, 1)
        add_closed(p["key"], p["name"], sym, p["t0"], now, R, mins, 1 if p["buy"] else -1)
        closed.append(p)
        csv_row(TRADES_CSV, ["close_time", "script", "asset", "side", "R", "minutes"],
                [f"{now_cairo():%Y-%m-%d %H:%M}", p["name"], sym, "BUY" if p["buy"] else "SELL", R, mins])
    S["open"] = still
    for p in closed:
        judge(p["key"], p["mod"], p["name"], p["symbol"])
    return len(closed)


def sess_rs(k, a, b):
    """v1n: the script's session-list trades opened in Cairo hours a..b."""
    return [[t, r] for t, r in kinfo(k).get("srs", []) if a <= now_cairo(t).hour < b]


def promo_rs(k):
    """v1n: the trades a PROMOTED script is judged on (its sessions only, when promoted per session)."""
    ss = S["status"].get(k, {}).get("sess")
    if ss:
        return [x for a, b in ss for x in sess_rs(k, a, b)]
    return kinfo(k)["rs"]


def promo_check(k, name, sym, rs=None, hours=None):
    """v1k: None if the script may be promoted, else the reason why not. v1n: rs / hours = one session only."""
    if is_base(name):
        return "baseline (yardstick) script - never promoted"
    seed_base()
    if rs is None:
        rs = kinfo(k)["rs"]
    if not rs:
        return "no trades"
    days = {now_cairo(t).date() for t, _ in rs}
    if len(days) < MIN_DAYS:
        return f"trades from only {len(days)} days (needs {MIN_DAYS})"
    t_a, t_b = min(t for t, _ in rs), max(t for t, _ in rs)
    avg = sum(r for _, r in rs) / len(rs)
    best = None
    for side in ("BUY", "SELL"):
        b = [r for t, r in S["base"].get(f"{sym}|{side}", []) if t_a <= t <= t_b
             and (hours is None or hours[0] <= now_cairo(t).hour < hours[1])]
        if len(b) >= BASE_MIN_TRADES:
            best = max(best if best is not None else -9, sum(b) / len(b))
    if best is not None and avg - best < BEAT_MARGIN:
        return f"not better than always-buy/sell ({avg:+.2f}R vs {best:+.2f}R)"
    ow = one_way(k, rs)                                   # v1q
    if ow:
        return ow
    mine = {t // 60 for t, _ in rs}
    for k2, st in S["status"].items():
        if k2 == k or st.get("state") != "PROMOTED" or not k2.endswith("|" + sym):
            continue
        other = {t // 60 for t, _ in promo_rs(k2)}
        if other and len(mine & other) >= TWIN_SHARE * min(len(mine), len(other)):
            return "twin of " + k2.split("|")[0]
    return None


def one_way(k, rs):
    """v1q: None, or the reason when more than ONE_WAY_MAX of the trades are the same side."""
    sd = {}
    for t, v in kinfo(k).get("sd", []):
        sd[int(t) // 60] = v
    sides = []
    for t, _ in rs:
        m = int(t) // 60
        v = sd.get(m, sd.get(m - 1, sd.get(m + 1)))
        if v is not None:
            sides.append(v)
    if not rs or len(sides) < ONE_WAY_KNOWN * len(rs):
        return None                                        # not enough known sides yet
    buy = sum(1 for v in sides if v == 1) / len(sides)
    if max(buy, 1 - buy) > ONE_WAY_MAX:
        return f"one-way: {max(buy, 1 - buy) * 100:.0f}% {'BUY' if buy >= 0.5 else 'SELL'} - won only because the market went one way"
    return None


def seed_sides():
    """v1q, first start only: fill every script+asset's side list from paper_trades.csv (same name + asset)."""
    if S.get("sd_seeded"):
        return 0
    S["sd_seeded"] = 1
    import csv as _csv
    by = {}
    for k, ki in S["k"].items():
        if var_of(k) in ("", "MIR") and "sd" not in ki:
            by[(ki.get("name", ""), ki.get("sym", k.split("|")[1]))] = k
    n = 0
    try:
        with open(TRADES_CSV, encoding="utf-8") as f:
            for row in _csv.DictReader(f):
                k = by.get((row.get("script", ""), row.get("asset", "")))
                if k is None:
                    continue
                try:
                    dt = datetime.strptime(row["close_time"], "%Y-%m-%d %H:%M")
                    dt = dt.replace(tzinfo=CAIRO) if CAIRO is not None else dt
                    t = int(dt.timestamp() - float(row.get("minutes") or 0) * 60)
                    S["k"][k].setdefault("sd_tmp", []).append([t, 1 if row.get("side") == "BUY" else -1])
                    n += 1
                except Exception:
                    continue
    except Exception:
        pass
    for k in by.values():
        ki = S["k"][k]
        ki["sd"] = sorted(ki.pop("sd_tmp", []))[-2 * RS_KEEP:]
    save(force=True)
    return n


def kavg(k):
    rs = promo_rs(k)
    return sum(r for _, r in rs) / len(rs) if rs else -9.0


def promoted_on(sym, skip=None):
    return [k2 for k2, st in S["status"].items() if st.get("state") == "PROMOTED" and not st.get("fast") and k2.endswith("|" + sym) and k2 != skip]


def take_back(k, why):
    """v1k: a PROMOTED script that fails the checks goes back to TEST and is written to graduates.json "removed"."""
    m, sym = k.split("|")
    ki = kinfo(k)
    name = ki.get("name", m)
    real_name = f"{name}-{sym.replace('m', '') if sym.endswith('m') else sym}-P15"[:40]
    try:
        g = json.load(open(GRAD_FILE, encoding="utf-8"))
    except Exception:
        g = {"items": []}
    g["items"] = [x for x in g.get("items", []) if x.get("name") != real_name]
    rem = g.setdefault("removed", [])
    if not any(x.get("name") == real_name for x in rem):
        rem.append({"name": real_name, "symbol": sym, "why": why, "time": int(time.time())})
    tmp = GRAD_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(g, f, indent=1)
    os.replace(tmp, GRAD_FILE)
    pr = promo_rs(k)
    n = len(pr); avg = (sum(r for _, r in pr) / n) if n else 0.0
    ki["srs"] = []; ki["srs_since"] = int(time.time())  # v1n: session list starts again too
    set_state(k, "TEST", n, avg, "TAKEN BACK from the real bots: " + why)


SEEDED = {"done": False}


def seed_base():
    """v1k: first start - build the always-buy / always-sell history from paper_trades.csv."""
    if S["base"] or SEEDED["done"]:
        return 0
    SEEDED["done"] = True
    import csv as _csv
    n = 0
    try:
        with open(TRADES_CSV, encoding="utf-8") as f:
            for row in _csv.DictReader(f):
                if not is_base(row.get("script", "")):
                    continue
                try:
                    dt = datetime.strptime(row["close_time"], "%Y-%m-%d %H:%M")
                    dt = dt.replace(tzinfo=CAIRO) if CAIRO is not None else dt
                    t = int(dt.timestamp() - float(row.get("minutes") or 0) * 60)
                    S["base"].setdefault(f"{row['asset']}|{row['side']}", []).append([t, float(row["R"])])
                    n += 1
                except Exception:
                    continue
    except Exception:
        return 0
    for h in S["base"].values():
        h.sort(); del h[:-3000]
    return n


def seed_sessions():
    """v1n, first start only: fill every script+asset's session list from paper_trades.csv (same name + asset)."""
    if S.get("srs_seeded"):
        return 0
    S["srs_seeded"] = 1
    import csv as _csv
    by = {}
    for k, ki in S["k"].items():
        if var_of(k) in ("", "MIR") and "srs" not in ki:
            by[(ki.get("name", ""), ki.get("sym", k.split("|")[1]))] = k
    n = 0
    try:
        with open(TRADES_CSV, encoding="utf-8") as f:
            for row in _csv.DictReader(f):
                k = by.get((row.get("script", ""), row.get("asset", "")))
                if k is None:
                    continue
                try:
                    dt = datetime.strptime(row["close_time"], "%Y-%m-%d %H:%M")
                    dt = dt.replace(tzinfo=CAIRO) if CAIRO is not None else dt
                    t = int(dt.timestamp() - float(row.get("minutes") or 0) * 60)
                    S["k"][k].setdefault("srs_tmp", []).append([t, float(row["R"])])
                    n += 1
                except Exception:
                    continue
    except Exception:
        pass
    for k in by.values():
        ki = S["k"][k]
        x = sorted(ki.pop("srs_tmp", []))
        ki["srs"] = x[-RS_KEEP:]
    save(force=True)
    return n


def recheck_promoted():
    """v1k: at start, check every PROMOTED script again (best one of a twin group stays)."""
    pro = [k for k, st in S["status"].items() if st.get("state") == "PROMOTED" and not st.get("fast")]   # v1t: fast-lane scripts are judged by the main bot, not here
    pro.sort(key=lambda k: -kavg(k))
    kept, back = [], 0
    per = {}                                              # v1m: keep the best MAX_PER_ASSET per asset
    for k in pro:
        per.setdefault(k.split("|")[1], []).append(k)
    for sym, ks in per.items():
        ks.sort(key=kavg, reverse=True)
        for k in ks[MAX_PER_ASSET:]:
            take_back(k, f"max {MAX_PER_ASSET} promoted scripts per asset - weaker than the best {MAX_PER_ASSET} on {sym} ({kavg(k):+.2f}R)")
            back += 1
    pro = [k for k in pro if S["status"][k].get("state") == "PROMOTED"]
    for k in pro:
        S["status"][k]["state"] = "CHECK"                 # not counted as promoted while checked
        ss = S["status"][k].get("sess")
        why = promo_check(k, kinfo(k).get("name", k), k.split("|")[1], rs=promo_rs(k),
                          hours=tuple(ss[0]) if ss and len(ss) == 1 else None)
        if why is None:
            S["status"][k]["state"] = "PROMOTED"; kept.append(k)
        else:
            S["status"][k]["state"] = "PROMOTED"
            take_back(k, why); back += 1
    return len(kept), back


def judge(k, m, name, sym):
    """v1n: the normal (all-day) judge first; if the script is still not promoted, try each session alone."""
    judge_all(k, m, name, sym)
    if S["status"].get(k, {}).get("state", "TEST") in ("TEST", "OUT") and var_of(k) in ("", "MIR"):
        judge_sessions(k, m, name, sym)


def judge_sessions(k, m, name, sym):
    stt = S["status"].get(k, {})
    good = []
    for nm, a, b in PROMO_SESSIONS:
        x = sess_rs(k, a, b)
        day_n, rc = {}, []
        for t, r in x:
            dd = now_cairo(t).date(); day_n[dd] = day_n.get(dd, 0) + 1
            if day_n[dd] <= DAY_CAP:
                rc.append([t, r])
        n = len(rc); avg = (sum(r for _, r in rc) / n - PROMO_EXTRA_R) if n else 0.0
        if not ((n >= PROMO_TRADES and avg >= PROMO_AVG) or (n >= EARLY_TRADES and avg >= EARLY_AVG)):
            continue
        hold = promo_check(k, name, sym, rs=rc, hours=(a, b))
        if hold is None:
            good.append((nm, a, b, n, avg))
        elif stt.get("shold") != nm + ": " + hold.split(" (")[0]:
            S["status"].setdefault(k, {"state": "TEST", "t": int(time.time())})["shold"] = nm + ": " + hold.split(" (")[0]
            print(f"{now_cairo():%H:%M}  {m} on {sym}: good in {nm} ({n} trades, {avg:+.2f}R) but not promoted - {hold}")
    if not good:
        return
    n = sum(g[3] for g in good); avg = sum(g[3] * g[4] for g in good) / n
    others = promoted_on(sym, skip=k)                     # same max 3 per asset
    if len(others) >= MAX_PER_ASSET:
        weakest = min(others, key=kavg)
        if avg <= kavg(weakest):
            hold = f"max {MAX_PER_ASSET} promoted on {sym} - not better than the weakest ({kavg(weakest):+.2f}R)"
            if stt.get("shold") != hold.split(" (")[0]:
                S["status"].setdefault(k, {"state": "TEST", "t": int(time.time())})["shold"] = hold.split(" (")[0]
                print(f"{now_cairo():%H:%M}  {m} on {sym}: good in {'+'.join(g[0] for g in good)} but not promoted - {hold}")
            return
        take_back(weakest, f"replaced by a better script on {sym} (max {MAX_PER_ASSET} per asset): {name} {avg:+.2f}R vs {kavg(weakest):+.2f}R")
    keep = [[g[1], g[2]] for g in good]
    bl = [[a, b] for _, a, b in SESSIONS if [a, b] not in keep]
    why = " + ".join(f"{g[0]} only: {g[3]} paper trades, avg {g[4]:+.2f}R" for g in good)
    if not is_tested(name, sym):                           # v1s
        set_state(k, "WINNER", n, avg, why + " - not 2-year tested, paper only")
        return
    set_state(k, "PROMOTED", n, avg, why)
    S["status"][k]["sess"] = keep
    promote(k, m, name, sym, n, avg, bl=bl)


def judge_all(k, m, name, sym):
    """Only trades since the last state change count. TEST -> OUT (8+ trades, avg <= 0) or PROMOTED (30+ trades avg
    >= +0.25R, or 20+ trades avg >= +0.40R). OUT keeps trading on paper -> back to TEST when its last 8 average > 0.
    Experiments (majority, exit versions) become WINNER (paper only) instead of PROMOTED and keep trading."""
    stt = S["status"].get(k, {})
    st = stt.get("state", "TEST")
    if st == "PROMOTED":
        return
    rs = [r for _, r in kinfo(k, name, sym)["rs"]]
    n = len(rs); avg = sum(rs) / n if n else 0.0
    if st == "OUT":
        last = rs[-OUT_TRADES:]
        if len(last) >= OUT_TRADES and sum(last) / len(last) > 0:
            set_state(k, "TEST", len(last), sum(last) / len(last), f"back: last {len(last)} paper trades won")
        return
    if n >= OUT_TRADES and avg <= 0:
        set_state(k, "OUT", n, avg, f"{n} paper trades, avg {avg:+.2f}R (keeps trading on paper)")
        return
    if st == "WINNER" and var_of(k) not in ("", "MIR"):     # v1u: main-script WINNERs (untested) are judged again
        return
    day_n, rc = {}, []                                    # v1k: max DAY_CAP trades per Cairo day count for promotion
    for t, r in kinfo(k)["rs"]:
        dd = now_cairo(t).date(); day_n[dd] = day_n.get(dd, 0) + 1
        if day_n[dd] <= DAY_CAP:
            rc.append(r)
    n = len(rc); avg = (sum(rc) / n - PROMO_EXTRA_R) if n else 0.0
    early = n >= EARLY_TRADES and avg >= EARLY_AVG
    allrs = kinfo(k)["rs"]
    weeks = (time.time() - allrs[0][0]) / 604800 if allrs else 0
    slow = weeks >= 1 and len(allrs) / weeks < SLOW_RATE and n >= SLOW_TRADES and avg >= SLOW_AVG    # v1l
    n_days = len({now_cairo(t).date() for t, _ in kinfo(k)["rs"]})
    untested_ok = UNTESTED_ON and n >= UNTESTED_TRADES and n_days >= UNTESTED_DAYS and avg >= UNTESTED_AVG    # v1u; v1v: OFF
    if st == "WINNER" and not untested_ok:                 # v1u: a WINNER moves only by the untested rule
        return
    if (n >= PROMO_TRADES and avg >= PROMO_AVG) or early or slow or untested_ok:
        why = f"{n} paper trades, avg {avg:+.2f}R" + (" (early: strong)" if early and n < PROMO_TRADES else "") + \
              (f" (slow script: {len(allrs) / weeks:.1f} trades a week)" if slow and not early and n < PROMO_TRADES else "")
        if var_of(k) in ("", "MIR"):
            hold = promo_check(k, name, sym)              # v1k: fair promotion checks
            if hold is not None:
                if hold.startswith("twin of"):
                    if st == "WINNER":                    # v1u: already WINNER - don't log it again
                        return
                    set_state(k, "WINNER", n, avg, why + f" - {hold}, paper only")
                elif stt.get("hold") != hold.split(" (")[0]:
                    S["status"].setdefault(k, {"state": "TEST", "t": int(time.time())})["hold"] = hold.split(" (")[0]
                    print(f"{now_cairo():%H:%M}  {m} on {sym}: good ({why}) but not promoted - {hold}")
                return
            others = promoted_on(sym, skip=k)                  # v1m: max 3 promoted per asset
            if len(others) >= MAX_PER_ASSET:
                weakest = min(others, key=kavg)
                if avg <= kavg(weakest):
                    hold = f"max {MAX_PER_ASSET} promoted on {sym} - not better than the weakest ({kavg(weakest):+.2f}R)"
                    if stt.get("hold") != hold.split(" (")[0]:
                        S["status"].setdefault(k, {"state": "TEST", "t": int(time.time())})["hold"] = hold.split(" (")[0]
                        print(f"{now_cairo():%H:%M}  {m} on {sym}: good ({why}) but not promoted - {hold}")
                    return
                take_back(weakest, f"replaced by a better script on {sym} (max {MAX_PER_ASSET} per asset): {name} {avg:+.2f}R vs {kavg(weakest):+.2f}R")
            if not is_tested(name, sym) and not untested_ok:   # v1s; v1u: untested winners pass with 20 trades / 7 days / +0.45R
                if st != "WINNER":
                    set_state(k, "WINNER", n, avg, why + " - not 2-year tested, paper only")
                return
            if not is_tested(name, sym):
                why += f" (untested: {n} trades on {n_days} days, avg {avg:+.2f}R)"
            set_state(k, "PROMOTED", n, avg, why)
            promote(k, m, name, sym, n, avg)
        else:
            set_state(k, "WINNER", n, avg, why + " - experiment, paper only (keeps trading)")


def set_state(k, state, n, avg, why):
    S["status"][k] = {"state": state, "t": int(time.time())}
    if state in ("OUT", "TEST"):
        kinfo(k)["rs"] = []                              # only trades after this change count
    m, sym = k.split("|")
    row = [f"{now_cairo():%Y-%m-%d %H:%M}", m, sym, state, n, round(avg, 3), why]
    csv_row(CHANGES_CSV, ["time", "script", "asset", "now", "trades", "avg R", "why"], row)
    LOG_CHANGES.append(row)
    print(f"{now_cairo():%H:%M}  {m} on {sym} -> {state} ({why})")


def blocked_sessions(k):
    """Cairo sessions with 8+ counted paper trades and average < 0 (blocked when promoted)."""
    out = []
    rs = kinfo(k)["rs"]
    for nm, a, b in SESSIONS:
        x = [r for t0, r in rs if a <= now_cairo(t0).hour < b]
        if len(x) >= SESSION_BLOCK_TRADES and sum(x) / len(x) < 0:
            out.append([a, b])
    return out


def mirror_module(m):
    """Writes the small wrapper pmir_<m>.py into the library (not loaded by this bot, which only loads s*.py)."""
    wm = f"pmir_{m}"
    path = os.path.join(LIB_DIR, wm + ".py")
    if not os.path.exists(path):
        txt = ("# MIRROR of " + m + " written by BOT_PAPER v1d: same signals, BUY <-> SELL. Paper-promoted.\n"
               "import importlib\nimport numpy as np\n"
               f"_b = importlib.import_module(\"{m}\")\n"
               "NAME = getattr(_b, \"NAME\", \"" + m + "\") + \"-MIRROR\"\n"
               "SL_ATR = float(getattr(_b, \"SL_ATR\", 1.0))\nTP_R = float(getattr(_b, \"TP_R\", 1.0))\n"
               "TF_MIN = int(getattr(_b, \"TF_MIN\", 15))\nMAX_HOLD_MIN = int(getattr(_b, \"MAX_HOLD_MIN\", 0))\n"
               "if hasattr(_b, \"sl_series\"):\n    sl_series = _b.sl_series\n\n\n"
               "def signals_series(d):\n    return (-np.asarray(_b.signals_series(d))).astype(np.int8)\n")
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(txt)
        os.replace(tmp, path)
    return wm


TESTED_FILE = os.path.join(SHARED, "tested.json")
TESTED_BIG_FILE = os.path.join(SHARED, "tested_big.json")      # v1u: BIG-bot-only list (fast lane, full lot in BIG)
GUARDS_BIG_FILE = os.path.join(SHARED, "guards_big.json")      # v1u: new guards for the BIG bot (it loads them itself)
UNTESTED_TRADES, UNTESTED_DAYS, UNTESTED_AVG = 20, 7, 0.45     # v1u (Aly 15 Dec): untested paper winners -> BIG again
UNTESTED_ON = False   # v1v (Aly 17 Dec): OFF - paper winners reach BIG only after the 2-year test (daily batch -> tested_big.json)
PROMOTE_ONLY_TESTED = True   # v1s (Aly 3 Dec): paper winners reach the real bots ONLY if they also passed the 2-year test (both years)


def is_tested(name, sym):
    """v1s: True if script+asset is listed in tested.json ({"items":[{"name":"S8841-...","asset":"XAUUSDm"}]}); matched by S-number."""
    if not PROMOTE_ONLY_TESTED:
        return True
    if "MIRROR" in str(name).upper():                      # v1t: the mirror (reversed signals) of a tested script was NOT tested
        return False
    items = []
    for _tf in (TESTED_FILE, TESTED_BIG_FILE):                 # v1u: both lists
        try:
            items += json.load(open(_tf, encoding="utf-8")).get("items", [])
        except Exception:
            pass
    if not items:
        return False
    num = re.match(r"([SF]\d+)", str(name))
    num = num.group(1) if num else str(name)
    for it in items:
        n2 = re.match(r"([SF]\d+)", str(it.get("name", "")))
        if n2 and n2.group(1) == num and str(it.get("asset", "")) in (sym, ""):
            return True
    return False


def promote(k, m, name, sym, n, avg, bl=None):
    os.makedirs(SHARED, exist_ok=True)
    try:
        g = json.load(open(GRAD_FILE, encoding="utf-8"))
    except Exception:
        g = {"items": []}
    is_mir = var_of(k) == "MIR"
    mod = mirror_module(m) if is_mir else m
    real_name = f"{name}-{sym.replace('m', '') if sym.endswith('m') else sym}-P15"[:40]
    if any(x["name"] == real_name for x in g["items"]):
        return
    if bl is None:
        bl = blocked_sessions(k)
    tf = "M1" if int(getattr(sys.modules.get(m), "TF_MIN", 15)) == 1 else "M15"      # v1i
    if not is_mir and is_tested(name, sym):                                         # v1z: tested scripts on their own candles
        tf = tf_name(getattr(sys.modules.get(m), "TF_MIN", 15))
    g["items"].append({"mod": mod, "name": real_name, "symbol": sym, "tf": tf, "sl_x": SLX,
                       "magic": 500000 + zlib.crc32(real_name.encode()) % 400000, "promoted": int(time.time()),
                       "paper_trades": n, "paper_avg": round(avg, 3), "blocked_sessions": bl,
                       "typ_min": (round(kinfo(k)["mins"] / kinfo(k)["n"], 1) if kinfo(k)["n"] else None)})   # v1p: average trade length -> day rules in the bots (v1t: unknown = None, not 0)
    tmp = GRAD_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(g, f, indent=1)
    os.replace(tmp, GRAD_FILE)
    print(f"{now_cairo():%H:%M}  PROMOTED -> {real_name} written to graduates.json (blocked Cairo sessions: {bl or 'none'})")
    ntfy("PROMOTED", f"سكريبت اترقى من الورق للبوتين: {real_name} ({n} صفقة، متوسط {avg:+.2f}R)", 4, "star")


TF_NAMES = {1: "M1", 5: "M5", 10: "M10", 15: "M15", 30: "M30", 60: "H1", 120: "H2", 240: "H4"}   # v1z: the bots' MT5 timeframes


def tf_name(tf_min):
    """v1z: TF_MIN (minutes) -> the bots' timeframe name; anything the bots can't read stays M15."""
    try:
        return TF_NAMES.get(int(tf_min), "M15")
    except Exception:
        return "M15"


def fix_grad_tf():
    """v1z: graduates.json items of 2-year-tested scripts (not mirrors) get the timeframe of their module's TF_MIN.
    Returns how many items were changed. The bots read "tf" when they load a graduate (restart BIG/SMALL after a change)."""
    try:
        g = json.load(open(GRAD_FILE, encoding="utf-8"))
    except Exception:
        return 0
    changed = 0
    for it in g.get("items", []):
        mod = str(it.get("mod", ""))
        if "~" in mod or "MIRROR" in str(it.get("name", "")).upper():
            continue
        if not is_tested(it.get("name", ""), it.get("symbol", "")):
            continue
        m = sys.modules.get(mod)
        if m is None:
            try:
                if LIB_DIR not in sys.path:
                    sys.path.insert(0, LIB_DIR)
                m = importlib.import_module(mod)
            except Exception:
                continue
        want = tf_name(getattr(m, "TF_MIN", 15))
        if want != "M1" and it.get("tf") != want:
            print(f"{now_cairo():%H:%M}  v1z: {it.get('name')} timeframe {it.get('tf', 'M15')} -> {want} (its own candles, as in the 2-year test)")
            it["tf"] = want
            changed += 1
    if changed:
        tmp = GRAD_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(g, f, indent=1)
        os.replace(tmp, GRAD_FILE)
    return changed


FAST_LANE = True     # v1t (Aly 10 Dec): 2-year-tested scripts skip the paper stage; the main bot's brain judges them (BOT_GROUP only after they prove themselves in main)
FAST = {"last": 0}


def is_fast(k):
    return bool(S["status"].get(k, {}).get("fast"))


def fast_lane(all_mods, assets):
    """v1t: every loaded script+asset listed in tested.json is promoted at once (not mirrors, not baselines)."""
    if not FAST_LANE or time.time() - FAST["last"] < 600:
        return 0
    FAST["last"] = time.time()
    items = []
    for _tf in (TESTED_FILE, TESTED_BIG_FILE):                 # v1u: tested_big.json too
        try:
            items += json.load(open(_tf, encoding="utf-8")).get("items", [])
        except Exception:
            pass
    if not items:
        return 0
    done = 0
    for one in all_mods:
        m, name = one[0], one[1]
        if is_base(name) or "~" in m:
            continue
        for sym in assets:
            k = f"{m}|{sym}"
            if S["status"].get(k, {}).get("state") == "PROMOTED" or not is_tested(name, sym):
                continue
            ki = kinfo(k, name, sym)
            n = len(ki["rs"]); avg = (sum(r for _, r in ki["rs"]) / n) if n else 0.0
            set_state(k, "PROMOTED", n, avg, "FAST LANE: passed the 2-year test - straight to the main bot at half lot (no paper stage)")
            S["status"][k]["fast"] = True
            promote(k, m, name, sym, n, avg, bl=[])
            done += 1
    if done:
        save(force=True)
    return done


def backfill_typ():
    """v1p: add "typ_min" (average paper trade length) to graduates already promoted before v1p."""
    try:
        g = json.load(open(GRAD_FILE, encoding="utf-8"))
    except Exception:
        return 0
    names = {}
    for k, ki in S["k"].items():
        sym = ki.get("sym") or k.split("|")[1]
        nm = ki.get("name") or k.split("|")[0]
        rn = f"{nm}-{sym.replace('m', '') if sym.endswith('m') else sym}-P15"[:40]
        if ki.get("n"):
            names[rn] = round(ki["mins"] / ki["n"], 1)
    done = 0
    for it in g.get("items", []):
        if it.get("typ_min") is None and it.get("name") in names:
            it["typ_min"] = names[it["name"]]
            done += 1
    if done:
        tmp = GRAD_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(g, f, indent=1)
        os.replace(tmp, GRAD_FILE)
    return done


# ------------------------------------------------------------------ sheet
SHEET = {"url": "", "last": 0}


def sheet_sync(mods_n):
    if not SHEET["url"] or time.time() - SHEET["last"] < 300:
        return
    SHEET["last"] = time.time()
    rows = []
    for k, ki in S["k"].items():
        if not ki["n"]:
            continue
        m, sym = k.split("|")
        st = S["status"].get(k, {}).get("state", "TEST")
        if st not in ("PROMOTED", "WINNER") and not (ki["n"] >= SHEET_MIN_TRADES and ki["sum"] > 0):
            continue                                   # v1j: only the important rows go to the sheet
        rows.append([ki["name"], m, sym, st, ki["n"], round(ki["sum"] / ki["n"], 3), round(ki["sum"], 2),
                     round(100 * ki["win"] / ki["n"]), round(ki["mins"] / ki["n"])])
    order = {"PROMOTED": 0, "WINNER": 1, "TEST": 2, "OUT": 3}
    rows.sort(key=lambda r: (order.get(r[3], 9), -r[5]))
    rows = rows[:SHEET_MAX_ROWS]
    n_out = sum(1 for v in S["status"].values() if v.get("state") == "OUT")
    rows.insert(0, ["SUMMARY", f"{mods_n} scripts x {len(ASSETS)} assets (+mirror, majority, exit versions) | "
                    f"sheet shows PROMOTED, WINNER and TEST with {SHEET_MIN_TRADES}+ trades avg > 0 | {n_out} OUT not shown",
                    "", "", sum(ki["n"] for ki in S["k"].values()), "", "", "", ""])
    body = json.dumps({"secret": SHEET_SECRET, "bot": "BOT_PAPER",
                       "status_header": ["script", "file", "asset", "now", "paper trades", "avg R", "total R",
                                         "win %", "avg minutes"],
                       "status": rows,
                       "changes_header": ["time", "script", "asset", "now", "trades", "avg R", "why"],
                       "changes": LOG_CHANGES}).encode("utf-8")
    try:
        req = urllib.request.Request(SHEET["url"], data=body, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=60, context=SSL_CTX) as r:
            ok = json.loads(r.read().decode("utf-8")).get("ok")
        if ok:
            LOG_CHANGES.clear()
    except Exception as err:
        print(f"{now_cairo():%H:%M}  sheet not updated (will retry): {err}")


# ------------------------------------------------------------------ main
LAST = {"hour": 0}
EXITSET = set()


def state_of(k):
    return S["status"].get(k, {}).get("state", "TEST")


def can_open(k, busy):
    if k in busy or state_of(k) == "PROMOTED":
        return False
    return time.time() - S["k"].get(k, {}).get("last_loss", 0) >= LOSS_PAUSE_SEC


def retired(m, sym):
    """v1i: OUT for RETIRE_DAYS (and its MIRROR too) -> not run any more (saves CPU on the small VPS)."""
    if (m, sym) in EXITSET:
        return False
    now = time.time()
    for var in (("", "MIR") if MIRROR else ("",)):
        st = S["status"].get(key_of(m, sym, var), {})
        if st.get("state") != "OUT" or now - st.get("t", now) < RETIRE_DAYS * 86400:
            return False
    return True


def bars1(sym):
    r = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M1, 0, M1_BARS + 1)
    if r is None or len(r) < 200:
        return None, None
    r = r[:-1]
    d = {"time": r["time"].astype("int64"), "open": r["open"].astype(float), "high": r["high"].astype(float),
         "low": r["low"].astype(float), "close": r["close"].astype(float), "volume": r["tick_volume"].astype(float),
         "tf": 1, "symbol": sym}
    return d, r


def pending_check(busy):
    """v1i WHALE ADD: enter only when the run is confirmed (half a stop in our favour within 3 minutes)."""
    now = time.time()
    keep = []
    for q in S["pending"]:
        if q.get("kind") == "PB":                          # v1o pullback entry
            if now - q["t0"] > PB_WAIT_SEC or q["key"] in busy:
                continue
            tick = mt5.symbol_info_tick(q["symbol"])
            if tick is None or tick.ask <= 0:
                keep.append(q); continue
            hit = tick.ask <= q["lim"] if q["side"] == 1 else tick.bid >= q["lim"]
            if not hit:
                keep.append(q); continue
            if can_open(q["key"], busy) and open_paper(q["key"], q["mod"], q["name"], q["symbol"], q["side"], q["sl_d"],
                                                       q["tp_d"], q["bar"], max_sec=q.get("max_sec", 0)) == "PAPER OPEN":
                busy.add(q["key"])
            continue
        if now - q["t0"] > ADD_WAIT_SEC:
            continue
        tick = mt5.symbol_info_tick(q["symbol"])
        if tick is None or tick.ask <= 0:
            keep.append(q); continue
        px = tick.ask if q["side"] == 1 else tick.bid
        if (px - q["ref"]) * q["side"] < ADD_MOVE * q["sl_d"]:
            keep.append(q); continue
        sl_d = abs(px - q["stop_px"]); tp_d = abs(q["tp_px"] - px)
        if sl_d > 0 and tp_d > 0 and can_open(q["key"], busy):
            if open_paper(q["key"], q["mod"], q["name"], q["symbol"], q["side"], sl_d, tp_d, q["bar"],
                          max_sec=q.get("max_sec", 0)) == "PAPER OPEN":
                busy.add(q["key"])
    S["pending"] = keep


def step_m1(mods1, assets, quiet=False):
    """v1i: 1-minute scripts (whale). Runs once per new 1-minute candle."""
    busy = {p["key"] for p in S["open"]}
    pending_check(busy)                                  # v1o: also the 15m pullback orders
    if not mods1:
        return
    for sym in assets:
        d, r = bars1(sym)
        if d is None:
            continue
        bt = int(d["time"][-1])
        if S["last_bar1"].get(sym) == bt:
            continue
        S["last_bar1"][sym] = bt
        if time.time() - (bt + 60) > M1_MAX_AGE or blocked(sym, time.time()):
            continue
        info = mt5.symbol_info(sym); tick = mt5.symbol_info_tick(sym)
        if info is None or tick is None:
            continue
        normal = statistics.median(float(x) for x in r["spread"][-300:]) * info.point
        if normal > 0 and (tick.ask - tick.bid) > normal * MAX_SPREAD_X:
            continue
        a = float(atr14(d["high"], d["low"], d["close"])[-1])
        if not np.isfinite(a) or a <= 0:
            continue
        opened = 0
        for m, name, mod, sl_atr, tp_r in mods1:
            if retired(m, sym):
                continue
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    sig = int(mod.signals_series(dict(d))[-1])
                    if sig == 0:
                        continue
                    sl = float(mod.sl_series(dict(d))[-1]) if hasattr(mod, "sl_series") else a * sl_atr * SLX
            except Exception:
                continue
            if not (np.isfinite(sl) and sl > 0 and tp_r > 0):
                continue
            hold = int(getattr(mod, "MAX_HOLD_MIN", 0)) * 60
            for var, side, nm in (("", sig, name), ("MIR", -sig, name + "-MIRROR")) if MIRROR else (("", sig, name),):
                kk = key_of(m, sym, var)
                if can_open(kk, busy) and open_paper(kk, m, nm, sym, side, sl, sl * tp_r, bt, max_sec=hold) == "PAPER OPEN":
                    busy.add(kk); opened += 1
            ka = key_of(m, sym, "ADD")                    # WHALE ADD: waits for the confirmed run
            if can_open(ka, busy) and not any(q["key"] == ka for q in S["pending"]):
                ref = tick.ask if sig == 1 else tick.bid
                S["pending"].append({"key": ka, "mod": m, "name": name + "-ADD", "symbol": sym, "side": sig, "ref": ref,
                                     "sl_d": sl, "stop_px": ref - sig * sl, "tp_px": ref + sig * sl * tp_r,
                                     "t0": time.time(), "bar": bt, "max_sec": hold})
        if opened and not quiet:
            print(f"{now_cairo():%H:%M}  {sym} 1-minute: {opened} paper trades opened")


GH = {"last": 0}


def github_sync(mods, mods1, d15, d1):
    """v1i: every hour copy NEW script files from GitHub (aly-scripts/scripts) into SCRIPTS_LIB and add them live."""
    if time.time() - GH["last"] < GITHUB_EVERY_SEC:
        return
    GH["last"] = time.time()
    try:
        ctx = ssl.create_default_context()
        try:
            import certifi
            ctx = ssl.create_default_context(cafile=certifi.where())
        except Exception:
            pass
        with urllib.request.urlopen(GITHUB_ZIP, timeout=60, context=ctx) as r:
            data = r.read()
        z = zipfile.ZipFile(io.BytesIO(data))
    except Exception as e:
        print(f"{now_cairo():%H:%M}  GitHub: not reached ({str(e)[:60]}) - will try again in 1 hour")
        return
    new, upd = [], []
    for zi in z.infolist():
        parts = zi.filename.split("/")
        if len(parts) < 3 or parts[-2] != "scripts":
            continue
        base = parts[-1]
        _dst = {"tested.json": TESTED_FILE, "tested_big.json": TESTED_BIG_FILE, "guards_big.json": GUARDS_BIG_FILE,
                "small_ok.json": os.path.join(SHARED, "small_ok.json")}.get(base)   # v1w: + small_ok.json (read by the SMALL bot)
        if _dst:                                           # v1s: tested.json; v1u: + tested_big.json, guards_big.json
            try:
                data_ = z.read(zi)
                json.loads(data_.decode("utf-8"))          # v1u: never copy a broken file
                os.makedirs(SHARED, exist_ok=True)
                with open(_dst + ".tmp", "wb") as f:
                    f.write(data_)
                os.replace(_dst + ".tmp", _dst)
            except Exception as e:
                print(f"{now_cairo():%H:%M}  {base} not saved: {e}")
            continue
        if not re.fullmatch(r"s[a-z0-9_]+\.py", base):
            continue
        target = os.path.join(LIB_DIR, base)
        if os.path.exists(target):
            if re.fullmatch(r"s94\d\d_[a-z0-9_]+\.py", base):    # v1z: daily-batch scripts (S94xx) ARE updated when GitHub has a fixed copy
                try:
                    data_ = z.read(zi)
                    with open(target, "rb") as f:
                        same = f.read() == data_
                    if not same:
                        with open(target + ".tmp", "wb") as f:
                            f.write(data_)
                        os.replace(target + ".tmp", target)
                        upd.append(base[:-3])
                except Exception as e:
                    print(f"{now_cairo():%H:%M}  {base} not updated: {e}")
            continue                                       # never overwrite other scripts already in the library
        tmp = target + ".tmp"
        with open(tmp, "wb") as f:
            f.write(z.read(zi))
        os.replace(tmp, target)
        new.append(base[:-3])
    if upd:
        print(f"{now_cairo():%H:%M}  v1z: {len(upd)} fixed S94xx script files updated from GitHub ({', '.join(sorted(upd))[:200]}) - restart BIG + SMALL to use them", flush=True)
    if not new:
        return
    importlib.invalidate_caches()
    have = {x[0] for x in mods} | {x[0] for x in mods1}
    cand, skipped = [], []
    for m in sorted(new):                                  # helpers (...lib) first are just files; scripts loaded here
        if m in have:
            continue
        one = load_one(m)
        if one is None:
            continue
        if isinstance(one, str):
            skipped.append((m, one)); continue
        cand.append(one)
    ok, dropped = time_check(cand, d15, d1) if d15 is not None else ([], [])
    for m, why in skipped + dropped:
        csv_row(os.path.join(FOLDER, "skipped_scripts.csv"), ["file", "why"], [m, why])
    n1 = 0
    for x in ok:
        if tf_of(x[2]) == 1:
            mods1.append(x); n1 += 1
        else:
            mods.append(x)
    print(f"{now_cairo():%H:%M}  GitHub: {len(new)} new files, {len(ok)} new scripts joined the tournament "
          f"({n1} on 1-minute candles), {len(skipped) + len(dropped)} left out")


M1RUN = {"mods1": [], "assets": []}


def step(mods, assets, quiet=False):
    update_open()
    for sym in assets:
        if M1RUN["mods1"]:
            step_m1(M1RUN["mods1"], M1RUN["assets"], quiet)    # v1i: whale signals must be fresh
        d, r = bars(sym)
        if d is None:
            continue
        bt = int(d["time"][-1])
        if S["last_bar"].get(sym) == bt:
            continue
        S["last_bar"][sym] = bt
        close_t = bt + TF_MIN * 60
        if time.time() - close_t > MAX_SIGNAL_AGE:
            continue
        why = blocked(sym, time.time())
        if why:
            continue
        info = mt5.symbol_info(sym); tick = mt5.symbol_info_tick(sym)
        if info is None or tick is None:
            continue
        normal = statistics.median(float(x) for x in r["spread"][-300:]) * info.point
        if normal > 0 and (tick.ask - tick.bid) > normal * MAX_SPREAD_X:
            continue
        a = float(atr14(d["high"], d["low"], d["close"])[-1])
        if not np.isfinite(a) or a <= 0:
            continue
        busy = {p["key"] for p in S["open"]}
        t_sym = time.time(); opened = 0
        votes = {"all": [0, 0], "win": [0, 0], "out": [0, 0]}
        for m, name, mod, sl_atr, tp_r in mods:
            if retired(m, sym):                        # v1i: OUT for 14 days -> not run
                continue
            try:                                       # v1d: every script votes, even when it can't trade now
                with contextlib.redirect_stdout(io.StringIO()):
                    s = int(mod.signals_series(dict(d))[-1])
            except Exception:
                continue
            if s == 0:
                continue
            k = key_of(m, sym)
            side_i = 0 if s == 1 else 1
            votes["all"][side_i] += 1
            st = state_of(k)
            rs = S["k"].get(k, {}).get("rs", [])
            if st == "TEST" and len(rs) >= OUT_TRADES and sum(r for _, r in rs) / len(rs) > 0:
                votes["win"][side_i] += 1
            if st == "OUT":
                votes["out"][side_i] += 1
            sl = a * sl_atr * SLX
            if hasattr(mod, "sl_series"):              # v1i: script's own stop (e.g. stop hunt: beyond the trap)
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        own = float(mod.sl_series(dict(d))[-1])
                    if np.isfinite(own) and own > 0:
                        sl = own
                except Exception:
                    pass
            hold = int(getattr(mod, "MAX_HOLD_MIN", 0)) * 60
            if sl <= 0 or tp_r <= 0:
                continue
            players = [("", s, name, None)]
            if MIRROR:
                players.append(("MIR", -s, name + "-MIRROR", None))
            if (m, sym) in EXITSET:
                players += [(v, s, f"{name}-{v}", v) for v in EXITS]
            for var, side, nm, ex in players:
                kk = key_of(m, sym, var)
                if can_open(kk, busy) and open_paper(kk, m, nm, sym, side, sl, sl * tp_r, bt, ex, max_sec=hold) == "PAPER OPEN":
                    opened += 1
            if (m, sym) in EXITSET:                        # v1o: PULLBACK version waits for a better price
                kp = key_of(m, sym, "PB")
                if can_open(kp, busy) and not any(q["key"] == kp for q in S["pending"]):
                    S["pending"].append({"kind": "PB", "key": kp, "mod": m, "name": name + "-PB", "symbol": sym, "side": s,
                                         "lim": float(d["close"][-1]) - s * PB_ATR * a, "sl_d": sl, "tp_d": sl * tp_r,
                                         "t0": time.time(), "bar": bt, "max_sec": hold})
        for mk, (min_v, ratio, group, reverse) in MAJ.items():
            b, se = votes[group]
            side = 1 if b >= min_v and b >= ratio * max(se, 1) else (-1 if se >= min_v and se >= ratio * max(b, 1) else 0)
            if side and reverse:
                side = -side
            kk = f"{mk}|{sym}"
            if side and can_open(kk, busy):
                sl = a * MAJ_SL_ATR
                if open_paper(kk, mk, mk, sym, side, sl, sl * MAJ_TP_R, bt) == "PAPER OPEN":
                    opened += 1
        if not quiet:
            print(f"{now_cairo():%H:%M}  {sym}: {opened} paper trades opened ({time.time() - t_sym:.0f}s) "
                  f"votes buy/sell {votes['all'][0]}/{votes['all'][1]}")
    if update_open():
        save(force=True)
    guard_day_check()                                    # v1l shadow
    save()
    sheet_sync(len(mods))
    if time.time() - LAST["hour"] > 3600:
        LAST["hour"] = time.time()
        n_out = sum(1 for v in S["status"].values() if v["state"] == "OUT")
        n_pro = sum(1 for v in S["status"].values() if v["state"] == "PROMOTED")
        n_win = sum(1 for v in S["status"].values() if v["state"] == "WINNER")
        n_ret = sum(1 for m, *_ in mods for a in S["last_bar"] if retired(m, a))
        print(f"{now_cairo():%H:%M}  STATUS: {sum(ki['n'] for ki in S['k'].values())} closed, {len(S['open'])} open, "
              f"{n_out} OUT, {n_pro} PROMOTED, {n_win} WINNER (paper only), {n_ret} script+asset retired (OUT {RETIRE_DAYS}+ days)")


def bars(sym):
    r = mt5.copy_rates_from_pos(sym, mt5.TIMEFRAME_M15, 0, BARS + 1)
    if r is None or len(r) < 500:
        return None, None
    r = r[:-1]                                    # closed candles only
    d = {"time": r["time"].astype("int64"), "open": r["open"].astype(float), "high": r["high"].astype(float),
         "low": r["low"].astype(float), "close": r["close"].astype(float), "volume": r["tick_volume"].astype(float),
         "tf": TF_MIN, "symbol": sym}
    return d, r


def main():
    global EXITSET
    path = ""
    if os.path.exists(os.path.join(FOLDER, "mt5_path.txt")):
        path = open(os.path.join(FOLDER, "mt5_path.txt"), encoding="utf-8").read().strip().strip('"')
    while not (mt5.initialize(path=path) if path else mt5.initialize()) or mt5.account_info() is None:
        print(f"{now_cairo():%H:%M:%S}  waiting for MT5...")
        time.sleep(30)
    acc = mt5.account_info()
    print("Low priority (real bots first): " + ("ON" if low_priority() else "not available")
          + " | click-freeze off: " + ("ON" if no_click_freeze() else "not available"))
    print(f"BOT_PAPER v2a (no secrets in code) - v1z (tested scripts on their own candles) - v1y (+ US500m) - v1w (+ small_ok.json for SMALL) - v1v (untested promotion OFF - only 2-year-tested scripts go to BIG) - v1u (tested_big.json -> BIG bot fast lane; untested winners promoted again: {UNTESTED_TRADES} trades on {UNTESTED_DAYS}+ days, avg >= +{UNTESTED_AVG}R) - v1t (FAST LANE: 2-year-tested scripts go to the main bot at once) - v1s (only 2-year-tested scripts can be promoted - tested.json) - v1r (promotion judged with 0.1R extra cost per paper trade) - v1q (harder promotion: 30 trades, not one-way) - v1p (promotions carry their average trade length) - v1o - SCRIPT TOURNAMENT (paper only, NO orders). Prices from MT5 account {acc.login}.")
    if not os.path.isdir(LIB_DIR):
        print(f"STOP: script library not found: {LIB_DIR}")
        input("Press Enter to close...")
        return
    try:
        SHEET["url"] = open(os.path.join(FOLDER, "brain_sheet.txt"), encoding="utf-8").read().strip()
    except Exception:
        pass
    load()
    save(force=True)
    assets = [a for a in ASSETS if mt5.symbol_select(a, True)]
    print(f"Loading the library {LIB_DIR} ...")
    mods, skipped = load_library()
    d0 = d1 = None
    for a in assets:
        print(f"{now_cairo():%H:%M:%S}  reading prices {a} ...", flush=True)
        d0, _ = bars(a)
        d1, _ = bars1(a)
        if d0 is not None:
            break
    mods, dropped = time_check(mods, d0, d1) if d0 is not None else (mods, [])
    mods1 = [x for x in mods if tf_of(x[2]) == 1]          # v1i: 1-minute scripts (whale) run in their own loop
    mods = [x for x in mods if tf_of(x[2]) != 1]
    M1RUN["mods1"], M1RUN["assets"] = mods1, assets
    for m, why in skipped + dropped:
        csv_row(os.path.join(FOLDER, "skipped_scripts.csv"), ["file", "why"], [m, why])
    print(f"{now_cairo():%H:%M:%S}  reading the BOT plan ...", flush=True)
    EXITSET = exit_set(mods)
    loaded = {m for m, *_ in mods} | {m for m, *_ in mods1}   # v1g: judge everything once (v1k: 1-minute ones too)
    print(f"{now_cairo():%H:%M:%S}  session lists (v1n) filled from paper_trades.csv: {seed_sessions()} trades", flush=True)
    print(f"{now_cairo():%H:%M:%S}  trade sides (v1q one-way check) filled from paper_trades.csv: {seed_sides()} trades", flush=True)
    before = {k: v.get("state") for k, v in S["status"].items()}
    for k, ki in list(S["k"].items()):
        base = k.split("|")[0].split("~")[0]
        if base in loaded or base in MAJ:
            judge(k, base, ki.get("name", base), ki.get("sym", k.split("|")[1]))
    print(f"{now_cairo():%H:%M:%S}  yardstick (always buy / always sell) history: {seed_base() or sum(len(v) for v in S['base'].values())} trades", flush=True)
    kept_n, back_n = recheck_promoted()                   # v1k: promoted scripts checked again with the fair rules
    print(f"{now_cairo():%H:%M:%S}  v1t FAST LANE: {fast_lane(mods + mods1, assets)} 2-year-tested script+asset sent to the main bot now", flush=True)
    print(f"{now_cairo():%H:%M:%S}  v1p: average trade length added to {backfill_typ()} older promotions in graduates.json", flush=True)
    print(f"{now_cairo():%H:%M:%S}  v1z: {fix_grad_tf()} tested scripts moved to their own candles in graduates.json (restart BIG + SMALL after this)", flush=True)
    print(f"{now_cairo():%H:%M:%S}  promoted scripts checked again: {kept_n} kept, {back_n} TAKEN BACK from the real bots",
          flush=True)
    moved = sum(1 for k, v in S["status"].items() if before.get(k) != v.get("state"))
    print(f"{now_cairo():%H:%M:%S}  judged all on old trades: {moved} changed (see paper_changes.csv)", flush=True)
    save(force=True)
    print(f"{len(mods)} scripts run x {len(assets)} assets = {len(mods) * len(assets)} script+asset on paper"
          f"{' (+ the same number of MIRROR twins)' if MIRROR else ''} + {len(MAJ)} majority scripts x {len(assets)} assets"
          f" + {len(EXITSET)} main-bot script+asset in {len(EXITS)} exit versions + PULLBACK | left out {len(skipped) + len(dropped)}"
          f" (skipped_scripts.csv) | OUT after {OUT_TRADES} trades avg <= 0, PROMOTED after {PROMO_TRADES} trades avg >= "
          f"+{PROMO_AVG}R or {EARLY_TRADES} trades avg >= +{EARLY_AVG}R")
    n_out = sum(1 for v in S["status"].values() if v["state"] == "OUT")
    n_pro = sum(1 for v in S["status"].values() if v["state"] == "PROMOTED")
    print(f"So far: {sum(ki['n'] for ki in S['k'].values())} paper trades closed, {len(S['open'])} open, {n_out} OUT, {n_pro} PROMOTED")
    print("-" * 60)
    print(f"{now_cairo():%H:%M:%S}  GitHub: looking for new scripts ...", flush=True)
    try:
        github_sync(mods, mods1, d0, d1)
    except Exception as err:
        print(f"{now_cairo():%H:%M}  GitHub error: {err}")
    print(f"{now_cairo():%H:%M:%S}  1-minute scripts: {len(mods1)} | first round of all scripts (can take a few minutes) ...",
          flush=True)
    while True:
        try:
            step_m1(mods1, assets)
            step(mods, assets)
            step_m1(mods1, assets)
            github_sync(mods, mods1, d0, d1)
            nf = fast_lane(mods + mods1, assets)            # v1t: new tested scripts from the weekly batch
            if nf:
                fix_grad_tf()                              # v1z
            if nf:
                print(f"{now_cairo():%H:%M}  v1t FAST LANE: {nf} new 2-year-tested script+asset sent to the main bot")
        except Exception as err:
            print(f"{now_cairo():%H:%M}  error: {err}")
            if mt5.account_info() is None:
                mt5.shutdown(); time.sleep(20)
                (mt5.initialize(path=path) if path else mt5.initialize())
        time.sleep(5)


if __name__ == "__main__":
    main()
