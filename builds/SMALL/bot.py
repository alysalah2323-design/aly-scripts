# re-push 01JAN_B2 (1 Jan 23:29): same code as 01JAN_B, new sha so the UPDATER picks it up again
# bot.py - BOT_GROUP v19h (2027-01-02, 02JAN_E, Aly 16:55): trial team 14 -> 16: + S9456 USTEC (passes all 3 tests at the real cost) + S9462 BTC (new passer).
# bot.py - BOT_GROUP v19g (2027-01-02, 02JAN_D, Aly 02:05): TRIAL TEAM - only the 14 scripts that pass the new test (real cost + 2y + 6y + unseen) trade here till 1 Mar; the rest stay in BIG only.
# bot.py - BOT_GROUP v19f (2027-01-02, 02JAN_C, Aly 01:19): the 3 SPREAD scripts S9456-S9458 (win only at low cost) stay in the BIG lab, never here.
# bot.py - BOT_GROUP v19e (2027-01-02, 02JAN_A, Aly 00:38): the 53 BIG REMOVED_31DEC pairs + S96/S401/S88/S916 off for good here too (the TRIAL could trade them).
# bot.py - BOT_GROUP v19b (2026-12-31, 31DEC_G): = v19a + WIN30 ladder OFF for good (Aly 31 Dec 21:51 - cancelled; BIG RULES sheet -5.5$ on 20).
# bot.py - BOT_GROUP v19a (2026-12-31, 31DEC_F): = v18z + MKTAG same-way part: 75%+ of the same-way trades losing (was: ALL) -> no trade
#   (Aly 31 Dec 21:24: one late winner among many losers should not let SMALL in; 2-year test: 75-99% losing case is rare, n2 avg -0.05R).
# bot.py - BOT_GROUP v18z (2026-12-31, 31DEC_E): = v18y + MKTAG 'against' part only when those BIG trades are really WINNING (Aly 31 Dec 21:10):
#   80%+ of 2+ BIG trades on other assets the other way AND at least half of them in profit -> no trade. If they are losing, the market is
#   going our way -> trade allowed. 2-year test: refused trades against LOSING trades avg -0.01R (n82, nothing saved); against winning -0.03R.
# bot.py - BOT_GROUP v19d (2027-01-01, 01JAN_B): = v19c + TRIAL until 1 Mar 2027 (Aly 23:13): every BIG script trades here without BIG proof /
#   small_ok (normal lot) to test the day/week/month limits on many trades; losers still go to paper by the brain; 12 unseen-data losers off for good.
# bot.py - BOT_GROUP v19c (2026-12-31, 31DEC_H): = v19b + MARKET TURNED (TURN2, Aly 22:14): 2+ trades the same way closed in loss in 4h -> no new trade that way.
# bot.py - BOT_GROUP v18y (2026-12-31, 31DEC_D): = v18x + SPREAD RULE 3.4% -> 5% of the 5m ATR (Aly 31 Dec 21:09, same as BIG 52z33).
# bot.py - BOT_GROUP v18x (2026-12-31, 31DEC_C): = v18w + NO SECRETS IN THE CODE - sheet link/secret from Desktop\SHARED\secrets.json.
# bot.py - BOT_GROUP v18w (2026-12-31, 31DEC_B): = v18v + HOURS PASS (Aly 31 Dec 13:59): a small_ok.json item with "all_hours": true
#   may also open in SMALL's closed hours (quiet 12-16 and NIGHT 20-24 Cairo). Given only to scripts whose trades in those hours
#   win on Exness 6 years AND 2025-26. Friday 14:00 / Saturday / weekend / every other rule still apply.
# bot.py - BOT_GROUP v18v (2026-12-31, 31DEC_A): = v18u + IMMUNE OFF for good in SMALL (Aly 31 Dec 07:52). Exness test on SMALL's 6 scripts:
#   2 years refused 97 trades that averaged +0.03R (kept +0.04R) -> it cost ~+3R; 6 years it only cut 42% of trades (refused -0.065R vs kept -0.056R),
#   and in 2026 refused +28R of winners. It can't tell good trades from bad ones here. BIG keeps IMMUNE (its live refusals saved money).
# bot.py - BOT_GROUP v18u (2026-12-30, 30DEC_A): = v18t + week/month profit target stop.
# bot.py - BOT_GROUP v18t (2026-12-29, 29DEC_A): = v18s + own BAD DAY after 5 losing trades today (was 6).
# bot.py - BOT_GROUP SMALL BOT v18q (2026-12-28, 28DEC_D = 28DEC_C + when BIG is stopped SMALL's own trades on this asset still count, Aly): = v18p (28DEC_B) + MKTAG 'all same-way trades losing -> no trade' counts THIS asset too
#   (BIG's open trades on it + SMALL's own). Against-the-market part unchanged (other assets).
# bot.py - BOT_GROUP SMALL BOT v18p (2026-12-28, 28DEC_B, Aly): = v18o + protection rules OPPOSITE, DAYDIR, CHOP, AFTERNEWS, SOFT20, ASSET3 ALWAYS ON
#   (no longer follow BIG's rules brain - SMALL trades little). ASSETCUT (2 losers) NOT here: SMALL keeps ASSET3 (3 losers) - review 8 Jan.
# bot.py - BOT_GROUP SMALL BOT v18o (2026-12-27, 27DEC_A): = v18n + the trade comment + BOT Matrix show the REAL target $ (MT5's TP is the far 2x LOCK cap). Nothing else.
# bot.py - BOT_GROUP SMALL BOT v18n (2026-12-25, 25DEC_A): = v18m + MKTAG (Aly): no new trade AGAINST 80%+ of the 2+ trades the BIG bot
#   has open on other assets, or WITH them when they are all losing (reads Desktop\SHARED\open_BOT.json, needs BIG 52z21). Nothing is closed.
# v18m (2026-12-24, 24DEC_A): = v18l + LOCK stop at 95% of the target instead of +half (LOCK_AT 0.95). Nothing else.
# v18l (2026-12-23, 23DEC_A): = v18k + REPLACED: a small_ok.json item with "replaces" (fixed script from the
#   Loss reasons review) stops the old script here for good, before paper too (no comeback). Nothing else changed.
# bot.py - BOT_GROUP SMALL BOT v18k (2026-12-22, 22DEC_B): = v18j + a script THIS bot's brain sends to paper stays on paper
#   (normal comeback only) - BIG's 'proven' list no longer brings it straight back (S51 21 Dec, S34 22 Dec flip-flopped).
# bot.py - BOT_GROUP SMALL BOT v18j (2026-12-22, 22DEC_A): = v18i + NO GUARDS here, ASSET3 (3 losers on an asset -> off till 00:00),
#   HOT2 (asset with 2 wins while the day is losing -> 1.5x); both follow the BIG bot's rules brain.
# bot.py - BOT_GROUP SMALL BOT v18i (2026-12-18, 18DEC_A): = v18h + guards stop on Friday from 14:00 Cairo (like the normal scripts).
# bot.py - BOT_GROUP SMALL BOT v18h (2026-12-17, 17DEC_F): = v18g + PROTECT GOOD DAY: once today (closed + open) reached +20$ per 1000$ of
#   balance and then falls back to half of its best, every trade closes and no new trades until 00:00 Cairo (a winning day never turns into a losing one).
# bot.py - BOT_GROUP SMALL BOT v18g (2026-12-17, 17DEC_E): = v18f + the BIG bot's bad day no longer stops the normal scripts here -
#   SHADOW only: trades opened on a BIG bad day are logged to bigbad_shadow.json with their result (guards still follow BIG's bad day;
#   this bot's own bad day (6 losers) still stops normal scripts).
# bot.py - BOT_GROUP SMALL BOT v18f (2026-12-17, 17DEC_D): = v18e + a BIG-proven script joins here only if it ALSO passed the
#   2-year test (Desktop\SHARED\small_ok.json from GitHub via PAPER v1w); S25/S34/S51/S188 (here before 17 Dec) stay. Sheet: "WAIT TEST".
# bot.py - BOT_GROUP SMALL BOT v18e (2026-12-17, 17DEC_C): = v18d + RUBBER follows the BIG bot (OFF here; ON by itself when BIG's
#   rules brain lists it ready: LIVE 7+ days and still saving) - signal against a sharp 30-min move -> 1.5x lot.
# bot.py - BOT_GROUP SMALL BOT v18d (2026-12-17, 17DEC_B): = v18c + the LOT follows the BIG bot (Aly 17 Dec): a script at 1.5x in BIG
#   is 1.5x here at once, 1x in BIG = 1x here (no 8-trade half lot, no 20 trades here first). Needs BIG 52z15 (sends the lot).
# bot.py - BOT_GROUP SMALL BOT v18c (2026-12-17, 17DEC_A): = v18b + FIX: right after 00:00 the BIG bot's bad-day flag of YESTERDAY
#   was still used for up to 30 s (cached answer) -> false "bad day (BIG 7 losers)" message at 00:00 and today's bad-day message used up.
# bot.py - BOT_GROUP SMALL BOT v18b (2026-12-16, 16DEC_B): = v18 + BRAIN sheet / BOT Matrix: scripts not proven in BIG show "WAIT BIG" (not REAL),
#   OFF guards show "OFF"; a script that becomes proven / un-proven in BIG is logged in the BRAIN changes (in / out list).
# bot.py - BOT_GROUP SMALL BOT v18 (2026-12-16, 16DEC_A): = v17z + (Aly 16 Dec)
#   1. ONLY BIG-PROVEN SCRIPTS: a normal script trades here only while the BIG bot lists it as proven (SHARED\brain_BOT.json "big").
#      FORCE_REAL list emptied and tested.json no longer skips the wait. MTF scripts that prove themselves in BIG come here the same way.
#   2. BAD DAY FROM BIG: SHARED\badday_BOT.json dated today -> normal scripts stop here and only the guards trade (own 6 losers stays as backup).
#   3. GUARDS FOLLOW BIG: guards proven in BIG (SHARED\guards_BOT.json "proven") are loaded here by themselves; guards OFF in BIG
#      (or last 8 real trades here avg <= 0) are OFF here.
#   4. IMMUNE (BIG memory, read only), CROWD80, smart AFTER16 and BRAKE: code here but OFF; each switches ON by itself when the BIG
#      bot's rules brain lists it as proven (rules_BOT.json "ready_for_group"), like the other 7 rules.
#   5. Phone message for every new trade. FIX: rules_BOT.json "ready_for_group" items are dicts (the old code expected names).
# bot.py - BOT_GROUP SMALL BOT v17z (2026-12-15, 15DEC_B): = v17y + per-script stop / target (TPSL_X) for 11 scripts from the 2-year test (same as BIG 52z11).
# bot.py - BOT_GROUP SMALL BOT v17y (2026-12-15, 15DEC_A): = v17x + (Aly 15 Dec; SMALL frozen otherwise - no new scripts, no new rules by hand)
#   1. RULES FOLLOW THE BIG BOT: DAYDIR, CHOP, OPPOSITE, AFTERNEWS, ASIAIDX, SOFT20, WIN30 switch OFF here when the BIG bot's rules
#      brain has put them to SHADOW (losing there), and back ON when the BIG bot lists them as proven (LIVE 7+ days and still saving $,
#      Desktop\SHARED\rules_BOT.json "ready_for_group"). Pinned rules in BIG are ignored. State in rules_follow.json, changes in rules_follow.csv.
#   2. Gold / BTC at the min lot only if the loss at the stop is <= 1.5x the normal risk (was up to 25$) - S25 gold risked 2.6x on 15 Dec.
#   3. FORCE_REAL scripts (agreed full lot 11 Dec) no longer get the 0.5x new-graduate lot (S1057 / S1062 / S1063 showed 0.5x).
# bot.py - BOT_GROUP SMALL BOT v17x (2026-12-11, 11DEC_F): = v17w + TESTED - every script+asset in Desktop\SHARED\tested.json (passed the
#   2-year test, written by the weekly batch) that BOT_PAPER sends (graduates.json) trades here at once, FULL lot, no main-BOT wait (Aly 11 Dec).
# bot.py - BOT_GROUP SMALL BOT v17w (2026-12-11, 11DEC_C): = v17v + FORCE_REAL - 10 short scripts winning for real in the BIG bot come back here at once, full lot.
# v17v (11DEC_B): NIGHT - no new trades 20:00-24:00 Cairo (all scripts, guards too); open trades keep running.
# bot.py - BOT_GROUP SMALL BOT v17u (2026-12-10, 10DEC_B): ONE day limit (Aly) - today's closed + open of ALL bot trades, guards included;
#   at the limit every bot trade (guards too) is closed and nothing opens until 00:00 Cairo. Guards' own stop OFF.
# bot.py - BOT_GROUP v17p (2026-12-08): 4 more bad-day guards (Whale-NY + S430 on USTEC 1h, Whale-NY JP225 15m, S196 DE30 1h) - 12 guards.
# bot.py - BOT_GROUP v17o (2026-12-08): 2 more bad-day guards on US30 (S959 sandwich 15m, S8620 Whale-NY 1m) - 8 guards.
# bot.py - BOT_GROUP v17n (2026-12-08): Sunday BTC 06-21 Cairo - S428 / S101 / S310 / S102 trade without their own script hours (Aly).
# bot.py - BOT_GROUP v17m (2026-12-08): BAD-DAY GUARDS (Aly): after 6 losing trades today the normal scripts stop and only 6 guard scripts trade (all hours, HALF lot, own -40$ x balance/1000 stop).
# bot.py - BOT_GROUP v17k (2026-12-03): selected team - the 20 scripts never tested on the 2 years go to paper; back when proven in the main BOT.
# bot.py - BOT_GROUP v17j (2026-12-03): = v17i with DAY5 switched OFF (loss budget OFF too) + comeback from paper = 20 paper trades on 7+ days avg >= +0.10R, max once a week (2-year test: costs profit on top of the -40$ limit).
# bot.py - BOT_GROUP v17i (2026-12-03): + SPREAD RULE from the main BOT (skip if spread > 3.4% of ATR; not for paper promotions)
#   + DAY5 from the main BOT (no new trades after 5 losing trades of 6$+ closed today, 6$ x balance/1000)
#   + LOSS BUDGET 60$ x balance/1000 (closed today + open trades at SL + new trade) + comeback 8 paper trades on 3+ days (both from the main BOT).
# bot.py - BOT_GROUP v17e (2026-12-02): the phone screen gets lot, $ at target and $ at stop for every open trade.
# v17d (2026-12-01): + paper-promoted scripts join here ONLY after proving themselves in the main BOT
#   (main BOT 1.5x stage: 20 real trades avg >= +0.20R, slow scripts 10 trades avg >= +0.40R; read from Desktop\SHARED\brain_BOT.json).
# v17g (2026-12-02): + index trades except USTEC opened 00:00-06:00 Cairo at half lot.
# v17f (2026-12-02): + WIN30: new trades 1.5x lot once today's closed result >= +30$.
# v17c (2026-12-01): + LOCK exit (target reached -> stop to +half, run to 2x target) + day limit -40$ (was -60$).
# v17l (2026-12-08): slow scripts (< 2 real trades a week) reach the 1.5x stage after 10 trades avg >= +0.40R (main v48).
# v17b (2026-12-01): + BTC on SUNDAY only 06:00-21:00 Cairo (scripts' own hours kept) + every signal to the RULES sheet ('BOT_GROUP SIGNALS' tabs).
# v17 (2026-11-27): + refused trades of the day rules followed virtually -> separate RULES Google sheet.
# bot.py - BOT_GROUP v16 (2026-11-26): + OPPOSITE rule: no new trade while another trade is open on the same asset in the other direction.
# bot.py - BOT_GROUP v15 (2026-11-26): + 20m-2h scripts skip back-and-forth days (today's candle changed colour 5+ times)
#   + SOFT STOP: half lot for the rest of the day once today's closed result <= -20$ (the -60$ day limit stays)
# BOT_GROUP v14 (2026-11-25): no new trades for 5 hours after a US CPI / jobs (NFP) / FOMC news, all scripts and assets (60 min before block unchanged)
#   + silver stays OFF for the old scripts, but scripts PROMOTED from BOT_PAPER (20 trades / 7 days / beat baseline) may trade silver here
#   + scripts whose trades last 30 min - 2 h: no trade AGAINST today's move of the asset (> 1/10 normal day range; 2-year test against -0.24/-0.16R)
# bot.py - BOT_GROUP v12 (2026-11-19): max ONE sentiment trade open (week: -70$ on 68, batches lost); day limit counts EVERY bot trade on the account (removed scripts too); silver OFF; quiet hours 12:00-16:00 Cairo (was 15:00); fast brain rule for all scripts (5 real trades avg < -0.3R -> paper, back after 8 winning paper trades)
# bot.py - BOT_GROUP v11 (2026-11-18): no new trades 60 min before / 30 min after high-impact news + SHADOW close-before-news (paper note)
# bot.py - BOT_GROUP v10 (2026-11-18): promoted/shared scripts registered once (restart no longer resets their history or re-logs them)
# bot.py - BOT_GROUP v9 (2026-11-18): + SHADOW +60$ day target - writes down what closing at +60$ would give (closes nothing)
# bot.py - BOT_GROUP v8 (2026-11-18): + SHARED BRAIN with BOT (OFF in one bot -> OFF here; main-BOT 1.5x winners join here at 0.5x)
# bot.py - BOT_GROUP v7 (2026-11-17): + gold/BTC own stop at min lot (max 25$), slow rule, max 1 gold + 1 BTC open, promotion hours
# bot.py - BOT_GROUP v6 (2026-11-15): + the session brain's WATCH opinions also go to the BRAIN sheet (tabs '... WATCH')
# bot.py - BOT_GROUP v5 (2026-11-14): + scripts promoted by BOT_PAPER (graduates.json) start trading here by themselves (0.5x lot first 8 trades)
# bot.py - BOT_GROUP v4b (2026-11-13): fix - the -60$ day limit code was missing in v4
# bot.py - BOT_GROUP v4 (2026-11-14): BRAIN 2 - per script + asset, after 8 trades, checked after every closed trade; back ON after the last 8 paper trades win; 1.5x lot for proven winners; WATCH log; Telegram alerts; brain sheet
# bot.py - BOT_GROUP v3 (2026-11-13): + BRAIN (weekly: 15+ trades and avg R <= 0 -> paper trades only)
# bot.py - BOT_GROUP (2026-11-13): = bot v37 + whole-bot day loss limit -60$ (close all, no new trades until 00:00 Cairo),
#   no profit target, no Google sheet, must run on its OWN MT5 (mt5_path.txt) - separate demo account.
# bot.py - version 37 (2026-11-13): 21 losing scripts removed, NZD/EURGBP/USDCAD symbols out, + S165 gold, S34 JP225 (CopyAsset), optional mt5_path.txt
# v35 (2026-11-10): whole-bot pause - 3 losing trades closed within 60 min -> no new trades for 2 hours (sentiment scripts not counted, not paused); Random S43/S44 removed from plan.
# v34 (2026-11-09): fix - a sentiment / Fear & Greed signal blocked by a rule (Monday hour, news...) no longer uses up its one trade.
# v33 (2026-11-09): + 4 CNN Fear & Greed scripts (S1041-S1044, US30/USTEC, against + with).
# v32 (2026-11-09): sentiment scripts on 12 more assets (S1001-S1012 against, S1021-S1032 with the crowd); news filter knows both currencies of a pair.
# v31 (2026-11-09): sentiment scripts (sentiment.py) at 70%+ crowd: S990-S992 AGAINST the crowd, S993-S995 WITH the crowd.
# v29 (2026-11-09): Monday no new trades at 02, 03, 08, 09, 12, 20, 22 Cairo; + S916-NYMAStop-Gold-15m (stop 0.5 ATR, TP 2.5x), S959-Sandwich-Gold-15m.
# v28 (2026-11-08): Saturday no new trades at all (BTC too); Friday no new trades from 14:00 Cairo; + 5 batch-8 scripts (tv_adapter.py, b8lib.py).
# bot.py
# v14 (2026-10-29): min-lot fit (keeps every trade at 1%: SL+TP pulled in together, at most to half).
# v14 (2026-10-29): + 6 backtested scripts from tv_adapter.py (S68, S82, S87, S105 on 10m, S101 on 15m,
#   S118 on 5m), the 10-minute timeframe, and the bot sends its script list to the sheet
#   (the sheet shows only the scripts that run).
# New bot - version 12 (VPS): DEMO TRADING, 63 scripts on 5m + the same 63 on 15m = 126.
# v11 adds S49-S63 (8 indicator ideas, 4 UT Bot cousins, 3 BTC order-flow scripts from Coinbase data).
# Pulls 5m and 15m candles from MT5, runs each script, opens trades on the DEMO account only.
# 15-minute copies are named "<name>-15m" and use MAGIC + 1000.
# Each script has its own virtual $1,000 wallet, counted from its own trades in MT5 history.
#
# Rules (per script):
#   - trades 24 hours (ALL_DAY = True); every trade is tagged "main" (03-05 + 08-12 Cairo) or "rest"
#   - lot sized for 1% risk of that script's current wallet
#   - daily +3% / -3% stop: OFF on demo (DAILY_LIMITS = False); on REAL set True (counted per session)
#   - $750 wallet: on DEMO only flagged in the sheet (FLOOR_STOPS = False); on REAL it stops the script
#   - skips a trade if the spread is more than 2x that asset's normal spread
#   - no new trades 30 min before -> 30 min after high-impact news (USD; + JPY for JP225),
#     except S01-Explosion and S01-Explosion-15m (kept as the comparison for S39)
#   - Friday: no new non-BTC trades from 20:00 UTC, all non-BTC bot trades closed at 20:30 UTC
#     (BTC keeps trading on weekends)
#   - after a LOSING trade, skips that same asset for 1 hour
#   - one open trade per script per asset
#   - each round: all 5m + 15m signals are found first, then the trades open in a random order
#   - create a file named STOP.txt in this folder to block all new trades
# v12 (logging only, trading rules unchanged): every trade also saves ~18 market numbers at entry
#   (candle size, body, wicks, EMA distance, RSI, volume, H1 trend ...) in features.csv and sends them
#   to the sheet, so the "Loss reasons" tab can show which condition range loses.
# Extra per-script exits: S35 trailing stop (1 ATR behind the best price), S41 time exit (6 candles).

import csv
try:                              # 09DEC: QuickEdit OFF - a mouse click in this window no longer pauses the bot
    import ctypes as _ct, os as _os
    if _os.name == "nt":
        _k = _ct.windll.kernel32; _h = _k.GetStdHandle(-10); _m = _ct.c_uint32()
        if _k.GetConsoleMode(_h, _ct.byref(_m)):
            _k.SetConsoleMode(_h, (_m.value & ~0x0040) | 0x0080)
except Exception:
    pass
import re
import json
import math
import os
import time
import urllib.request
import statistics
import plan as PLAN_MOD
import random
import ssl

try:                                   # certificates for HTTPS (a fresh Windows Server may not have them)
    import certifi
    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except Exception:
    SSL_CTX = ssl.create_default_context()
from datetime import datetime, timedelta, timezone

# ---------------- 09DEC: Google sheet / Telegram / news requests run in a background thread.
# Trading never waits for the internet any more: a slow or dead connection only delays the sheets.
import threading as _thr
import queue as _queue
_HTTP_Q, _HTTP_DONE, _HTTP_BUSY, _HTTP_ERR = _queue.Queue(), _queue.Queue(), set(), {}
_HTTP_T = {"thread": None}


def _http_worker():
    while True:
        key, req, timeout, on_ok, on_err = _HTTP_Q.get()
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CTX) as r:
                raw = r.read()
            _HTTP_DONE.put((key, on_ok, on_err, raw, None))
        except Exception as err:
            _HTTP_DONE.put((key, on_ok, on_err, None, err))


def http_post_async(key, req, timeout, on_ok=None, on_err=None):
    """Queue one request (main thread only). The same key is not queued again while the last one is still running."""
    if key in _HTTP_BUSY:
        return False
    if _HTTP_T["thread"] is None or not _HTTP_T["thread"].is_alive():
        _HTTP_T["thread"] = _thr.Thread(target=_http_worker, daemon=True)
        _HTTP_T["thread"].start()
    _HTTP_BUSY.add(key)
    _HTTP_Q.put((key, req, timeout, on_ok, on_err))
    return True


def http_drain():
    """Main thread, every round: run the follow-up of finished requests (same thread as the rest of the bot)."""
    while True:
        try:
            key, on_ok, on_err, raw, err = _HTTP_DONE.get_nowait()
        except _queue.Empty:
            return
        _HTTP_BUSY.discard(key)
        if err is None and on_ok is not None:
            try:
                res = on_ok(raw)
                if isinstance(res, int) and not isinstance(res, bool) and res > 0:
                    print(f"{datetime.now():%H:%M}  {key}: sent {res}")
            except Exception as e:
                err = e
        if err is None:
            if _HTTP_ERR.pop(key, None):
                print(f"{datetime.now():%H:%M}  {key}: OK again")
            continue
        if on_err is not None:
            try:
                on_err()
            except Exception:
                pass
        if _HTTP_ERR.get(key) != str(err):
            _HTTP_ERR[key] = str(err)
            print(f"{datetime.now():%H:%M}  {key} not sent (will retry): {str(err)[:120]}")


import MetaTrader5 as mt5

import s01_explosion
import s02_structure
import s03_exhaustion
import s04_volume
import s05_stop_hunt
import s06_h1_structure
import s07_double_top
import s08_asset_nature
import s09_asia_hunt
import s10_silver_confirm
import s11_jp225_open_fade
import s12_rsi_divergence
import s13_vwap_reversion
import s14_ut_bot
import s15_trend_pullback
import s16_squeeze_breakout
import s17_london_range
import s18_prev_day_level
import s19_inside_bar
import s20_streak_reversal
import s21_trend_chop_flip
import s22_trend_pullback_ustec
import s23_trend_chop_ustec
import s24_h1_structure_gold
import s25_explosion_gold
import s26_rsi_div_jp225
import s27_structure_silver
import s28_squeeze_btc
import s29_explosion_mtf
import s30_explosion_history
import s31_fvg
import s32_turtle
import s33_engulf_pin
import s34_explosion_tp2
import s35_explosion_trail
import s36_round_number
import s37_daily_pivot
import s38_rsi_range
import s39_explosion_news
import s40_volume_climax
import s41_explosion_time_exit
import s42_regime_switch
import s43_random_a
import s44_random_b
import s45_random_c
import s46_random_d
import s47_consensus
import s48_hour_stats
import s49_connors_rsi2
import s50_ichimoku
import s51_keltner
import s52_heikin_ashi
import s53_ema_cross
import s54_macd
import s55_stochastic
import s56_fibonacci
import s57_supertrend
import s58_chandelier
import s59_parabolic_sar
import s60_halftrend
import s61_cvd_divergence
import s62_book_imbalance
import s63_absorption
import orderflow
import indicators
import tv_adapter
import whale                 # v26: whale scripts (1-minute box + burst)
import sentiment             # v30: against-the-crowd scripts (live Myfxbook sentiment)
from indicators import atr as calc_atr, adx as calc_adx

SCRIPTS_5M = [s01_explosion, s02_structure, s03_exhaustion, s04_volume, s05_stop_hunt,
           s06_h1_structure, s07_double_top, s08_asset_nature, s09_asia_hunt,
           s10_silver_confirm, s11_jp225_open_fade, s12_rsi_divergence, s13_vwap_reversion,
           s14_ut_bot, s15_trend_pullback, s16_squeeze_breakout, s17_london_range,
           s18_prev_day_level, s19_inside_bar, s20_streak_reversal, s21_trend_chop_flip,
           s22_trend_pullback_ustec, s23_trend_chop_ustec, s24_h1_structure_gold, s25_explosion_gold,
           s26_rsi_div_jp225, s27_structure_silver, s28_squeeze_btc,
           s29_explosion_mtf, s30_explosion_history, s31_fvg, s32_turtle, s33_engulf_pin,
           s34_explosion_tp2, s35_explosion_trail, s36_round_number, s37_daily_pivot, s38_rsi_range,
           s39_explosion_news, s40_volume_climax, s41_explosion_time_exit, s42_regime_switch,
           s43_random_a, s44_random_b, s45_random_c, s46_random_d,
           s49_connors_rsi2, s50_ichimoku, s51_keltner, s52_heikin_ashi, s53_ema_cross, s54_macd,
           s55_stochastic, s56_fibonacci, s57_supertrend, s58_chandelier, s59_parabolic_sar,
           s60_halftrend, s61_cvd_divergence, s62_book_imbalance, s63_absorption,
           s48_hour_stats, s47_consensus]   # S47 must stay after the others (it reads their signals)


class Copy15m:
    """The same script run on 15-minute candles, with its own name, number and wallet."""

    def __init__(self, sc):
        self.base = sc
        self.NAME = sc.NAME + "-15m"
        self.MAGIC = sc.MAGIC + 1000
        self.TF = "M15"
        for attr in ("SYMBOLS", "HOURS", "FAMILY"):
            if hasattr(sc, attr):
                setattr(self, attr, getattr(sc, attr))

    def check(self, bars, state, ctx):
        return self.base.check(bars, state, ctx)


class CopyAsset:
    """v37: the same script (same candles) on another asset, with its own name, number and wallet."""

    def __init__(self, sc, name, magic):
        self.base = sc
        self.NAME = name
        self.MAGIC = magic
        for attr in ("TF", "FAMILY"):
            if hasattr(sc, attr):
                setattr(self, attr, getattr(sc, attr))

    def check(self, bars, state, ctx):
        return self.base.check(bars, state, ctx)


ASSET_COPIES = [CopyAsset(s34_explosion_tp2, "S34-Explosion-TP2-JP225", 9034)]     # v37

SCRIPTS = (SCRIPTS_5M + [Copy15m(sc) for sc in SCRIPTS_5M] + tv_adapter.SCRIPTS + whale.SCRIPTS + sentiment.SCRIPTS
           + ASSET_COPIES)
PLAN = PLAN_MOD.PLAN
SL_MULT = PLAN_MOD.SL_MULT
_missing = [n for n in PLAN if n not in {sc.NAME for sc in SCRIPTS}]
if _missing:
    raise SystemExit("plan.py names a script that does not exist: " + ", ".join(_missing))
ALL_SCRIPTS = list(SCRIPTS)                               # v43: every known script (for the shared brain)
SCRIPTS = [sc for sc in SCRIPTS if sc.NAME in PLAN]      # v13: only the scripts in plan.py run
try:
    from zoneinfo import ZoneInfo
    CAIRO = ZoneInfo("Africa/Cairo")
except Exception:                                         # no tz database: fall back to this computer's clock
    CAIRO = None
TF_SECONDS = {"M1": 60, "M5": 300, "M10": 600, "M15": 900, "M30": 1800, "H1": 3600, "H2": 7200, "H4": 14400}
SYMBOLS = ["XAUUSDm", "XAGUSDm", "BTCUSDm", "USTECm", "JP225m",
           "USOILm", "EURUSDm", "US30m", "USDJPYm",          # v17: 4 new assets
           "HK50m", "STOXX50m", "UK100m", "DE30m",           # v21: 4 more indices
           "GBPUSDm", "AUDCADm", "AUDUSDm",                   # v32: sentiment assets (v37: NZD, EURGBP, USDCAD removed)
           "USDCHFm", "CADCHFm", "EURCHFm"]
TRADING_HOURS = [(3, 5), (8, 12)]  # Cairo time
BARS = 300
SLOW_SCRIPT_SEC = 20       # 09DEC: a script whose check takes longer is skipped until restart
SLOW_SKIP = set()

START_WALLET = 1000.0
RISK_PCT = 1.0
ALL_DAY = True               # trade 24 hours (False = only TRADING_HOURS)
DAILY_LIMITS = False         # DEMO: no daily +3% / -3% stop. REAL: set True (counted per session)
NEWS_BLACKOUT_MIN = 30       # no entries this many minutes before/after high-impact news
NEWS_BEFORE_MIN, NEWS_AFTER_MIN = 60, 60   # v11: BOT_GROUP 60 before / 60 after (main BOT 60/30). v45: no new trades from 60 min before until 30 min after high-impact news
NEWS_EXEMPT = {"S01-Explosion", "S01-Explosion-15m"}   # comparison scripts that ignore the news
DAILY_TARGET_PCT = 3.0       # stop the day at +3% of the day-start wallet
DAILY_LOSS_PCT = 3.0         # stop the day at -3% (closed + open risk + new trade risk)
WALLET_FLOOR = 750.0
FLOOR_STOPS = False          # DEMO: a script at $750 keeps trading (the sheet only flags it).
                             # REAL account: set True so a script stops for good at $750.
CLOSE_HOUR = 13              # old 13:00 close - not used by the bot any more (backtest only)
MAX_SPREAD_X = 2.0           # skip if spread > 2x the asset's normal spread
SPREAD_ATR_MAX = 0.05        # 31DEC_D: 5% (was 3.4%, v17i) - skip a trade when the spread is more than 5% of the 5m ATR (same as BIG 52z33)


def spread_atr(symbol, market):
    try:
        atr = float(market.get("atr") or 0)
    except (TypeError, ValueError):
        return None
    tick = mt5.symbol_info_tick(symbol)
    if atr <= 0 or tick is None:
        return None
    return (tick.ask - tick.bid) / atr


LOSS_BUDGET_ON = False       # v17j: OFF - 2-year test with ladder + Asia half + -40$: 7,792$ -> 6,523$ (both years worse), stop days 35->25
LOSS_BUDGET_USD = 60.0       # v17i: closed today + every open bot trade at its SL + the new trade must stay within 60$ (x balance/1000); main BOT 75$ at 1.25x lot


def day_closed_all():
    """Today's (Cairo) closed result of every bot trade on this account (magic != 0), in $."""
    today = _cairo_date(time.time())
    deals = all_deals()
    mine = {d.position_id for d in deals if d.magic != 0 and d.entry == mt5.DEAL_ENTRY_IN}
    by_pos = {}
    for d in deals:
        if d.position_id in mine:
            by_pos.setdefault(d.position_id, []).append(d)
    total = 0.0
    for pos_deals in by_pos.values():
        outs = [d for d in pos_deals if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs and _cairo_date(max(d.time for d in outs)) == today:
            total += sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos_deals)
    return total


def open_worst_all():
    """$ lost if every open bot trade hit its SL (a stop already in profit counts 0; no stop = 1% of the wallet)."""
    worst = 0.0
    for p in mt5.positions_get() or []:
        if p.magic == 0:
            continue
        loss = None
        if p.sl:
            otype = mt5.ORDER_TYPE_BUY if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_SELL
            loss = mt5.order_calc_profit(otype, p.symbol, p.volume, p.price_open, p.sl)
        if loss is None:
            worst += START_WALLET * RISK_PCT / 100.0
        elif loss < 0:
            worst += abs(loss)
    return worst


DAY5_ON = False              # v17j: OFF - 2-year test on top of ladder + Asia half + -40$: DAY5 -390$ (both years), stop days 35->34
DAY5_LOSERS = 5              # v17i: same as main BOT DAY5 (LIVE there, +35$ on 92 events by 3 Dec)
DAY5_BIG_LOSS = 6.0          # only losses of 6$+ count (x balance/1000, like the -40$ day limit)


def day_big_losers():
    """v17i: number of today's (Cairo) closed bot trades (magic != 0) that lost DAY5_BIG_LOSS x acct_factor or more."""
    today = _cairo_date(time.time())
    deals = all_deals()
    mine = {d.position_id for d in deals if d.magic != 0 and d.entry == mt5.DEAL_ENTRY_IN}
    by_pos = {}
    for d in deals:
        if d.position_id in mine:
            by_pos.setdefault(d.position_id, []).append(d)
    lim = DAY5_BIG_LOSS * acct_factor()
    n = 0
    for ds in by_pos.values():
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs and _cairo_date(max(d.time for d in outs)) == today:
            if sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds) <= -lim:
                n += 1
    return n
DUP_WINDOW_SEC = 300         # duplicate flag: another script, same asset + side, within 5 min
LOSS_COOLDOWN_MIN = 60
MAX_SIGNAL_AGE_SEC = 90      # skip a signal found later than this after its candle closed (v23: 60 -> 90; longer for big timeframes)
WHALE_MAX_AGE_SEC = 45       # v26: a 1-minute signal older than this is skipped
MIN_LOT_MAX_RISK_X = 1.1     # min lot allowed if its risk is at most 1.1x the 1% risk (rounding)
MIN_LOT_NO_SHRINK = ("XAUUSD", "BTCUSD")   # v42: these keep the script's own stop at the min lot ...
MIN_LOT_MAX_USD = 25.0                     # v42: ... unless the min lot would lose more than 25$ at the stop (then skip)
MIN_LOT_RISK_X_MAX = 1.5                   # 15DEC_A (Aly): ... and never more than 1.5x the normal risk
MIN_STOP_FIT = 0.5           # v14: if even the min lot risks more than 1%, the SL and TP are pulled in
                             # together (same ratio) until the risk is 1% - but never below half the
                             # script's stop (= the normal 1 ATR stop). Tighter than that -> skip.
DEVIATION = 50

FOLDER = os.path.dirname(os.path.abspath(__file__))
SIGNALS_FILE = os.path.join(FOLDER, "signals.csv")
TRADES_FILE = os.path.join(FOLDER, "trades.csv")
START_FILE = os.path.join(FOLDER, "start_time.txt")
STOP_FILE = os.path.join(FOLDER, "STOP.txt")

_SECRETS_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "SHARED", "secrets.json")   # 31DEC: no secrets in the code


def _secret(key):
    """31DEC (Aly): the sheet link + secret live only on the VPS (Desktop\\SHARED\\secrets.json, written once by make_secrets.py),
    so bot builds can go through GitHub and the UPDATER. Missing file -> sheets off, trading goes on."""
    try:
        with open(_SECRETS_FILE, encoding="utf-8") as f:
            return str(json.load(f).get(key, "") or "")
    except Exception:
        return ""


SHEET_URL_MAIN = _secret("SHEET_URL_BIG")
SHEET_URL = ""                 # BOT_GROUP: does NOT write to the main bot's Google sheet
_SU = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet_url.txt")   # v4: its OWN sheet (copy of Bot Results)
if os.path.exists(_SU):
    SHEET_URL = open(_SU, encoding="utf-8").read().strip()
SHEET_SECRET = _secret("SHEET_SECRET")
if not SHEET_SECRET:
    print("WARNING: Desktop\\SHARED\\secrets.json missing - Google sheets OFF (run make_secrets.py once)")
SHEET_EVERY_SEC = 60
SENT_FILE = os.path.join(FOLDER, "sheet_sent.txt")

SIGNAL_HEADER = ["cairo_time", "script", "symbol", "side", "candle_close",
                 "bid", "ask", "spread", "sl_dist", "tp_dist", "action"]
TRADE_HEADER = ["cairo_time", "script", "symbol", "side", "lot", "signal_close",
                "fill", "sl", "tp", "spread", "risk_usd", "wallet", "ticket",
                "atr", "adx", "normal_spread", "session", "news_30m"]
OLD_TRADES_FILE = os.path.join(FOLDER, "trades_v3.csv")
FEATURES_FILE = os.path.join(FOLDER, "features.csv")     # ticket -> JSON of market numbers at entry (v12, logging only)
MANAGED_FILE = os.path.join(FOLDER, "managed.json")     # trailing stops + time exits that survive a restart
NEWS_URL = "https://nfs.faireconomy.media/ff_calendar_thisweek.json"
NEWS_EVERY_SEC = 6 * 3600


# ---------------------------------------------------------------- helpers

def in_hours(dt, hours=None):
    return any(a <= dt.hour < b for a, b in (hours or TRADING_HOURS))


TIMEFRAMES = {"M1": mt5.TIMEFRAME_M1, "M5": mt5.TIMEFRAME_M5, "M10": mt5.TIMEFRAME_M10, "M15": mt5.TIMEFRAME_M15, "M30": mt5.TIMEFRAME_M30,
              "H1": mt5.TIMEFRAME_H1, "H2": mt5.TIMEFRAME_H2, "H4": mt5.TIMEFRAME_H4, "D1": mt5.TIMEFRAME_D1}


def session_of(ts):
    """'main' = 03-05 + 08-12 Cairo, 'rest' = any other time."""
    return "main" if in_hours(datetime.fromtimestamp(ts)) else "rest"


def weekend_block(symbol):
    """True when non-BTC assets must not open new trades (Fri 20:00 UTC -> Sun 23:00 UTC)."""
    if symbol.startswith("BTC"):
        return False
    u = datetime.now(timezone.utc)
    wd = u.weekday()            # Mon 0 ... Fri 4, Sat 5, Sun 6
    return (wd == 4 and u.hour >= 20) or wd == 5 or (wd == 6 and u.hour < 23)


def weekend_close_time():
    u = datetime.now(timezone.utc)
    return (u.weekday() == 4 and (u.hour, u.minute) >= (20, 30)) or u.weekday() in (5, 6) and not \
        (u.weekday() == 6 and u.hour >= 23)


def script_tf(sc):
    return getattr(sc, "TF", "M5")


def get_closed(symbol, tf, count):
    r = _get_closed(symbol, tf, count + (8 if tf == "D1" else 0))
    if r is None or tf != "D1" or symbol.startswith("BTC"):
        return r if r is None or tf != "D1" else r[-count:]
    keep = [k for k in range(len(r))
            if datetime.fromtimestamp(int(r[k]["time"]), tz=timezone.utc).weekday() != 6]
    return r[keep][-count:]     # Sunday's tiny daily candle is skipped (except BTC)


def _get_closed(symbol, tf, count):
    """Closed candles only (the candle still forming is dropped)."""
    r = mt5.copy_rates_from_pos(symbol, TIMEFRAMES[tf], 0, count + 1)
    if r is None or len(r) < 2:
        return None
    return r[:-1]


def day_open(symbol):
    r = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_D1, 0, 1)
    return float(r[0]["open"]) if r is not None and len(r) else None


DAYDIR_MIN = 0.0            # 26 Nov: medium scripts trade only WITH today's candle (move <= 0 -> refuse; test +47/+68R vs +42/+56R)
#           # v14: scripts with 30 min - 2 h trades: no trade AGAINST today's move of its asset (> 1/10 of a normal day range)
# typical trade length (median minutes, 2-year backtest) per script ID + asset; under 30 min / 2 h+ / unknown -> no day rule
# whale scripts W1 (gold) / W2 (oil) last < 30 min but the 2-year whale test showed trades AGAINST the day are worse both years
# (-0.47/-0.43R vs with -0.42/-0.36R) -> listed as 60 so the day-direction block covers them.
DAYDIR_MIN_LEN = 20         # day rule from 20 min (not a strict 30): e.g. S807 JP225 (27 min) is covered too
TYPICAL_MIN = {'W1|XAUUSDm': 60, 'W2|USOILm': 60, 'F7049|BTCUSDm': 545, 'F7062|BTCUSDm': 740, 'F7064|BTCUSDm': 671, 'F7067|BTCUSDm': 439, 'S101|JP225m': 159, 'S101|BTCUSDm': 130, 'S102|BTCUSDm': 777, 'S103|US30m': 228, 'S122|STOXX50m': 106, 'S136|BTCUSDm': 583, 'S139|HK50m': 581, 'S152|BTCUSDm': 654, 'S152|DE30m': 900, 'S162|JP225m': 185, 'S162|UK100m': 34, 'S165|JP225m': 73, 'S165|XAUUSDm': 83, 'S170|JP225m': 63, 'S174|BTCUSDm': 152, 'S175|STOXX50m': 360, 'S184|XAUUSDm': 352, 'S188|XAUUSDm': 81, 'S190|BTCUSDm': 836, 'S192|BTCUSDm': 594, 'S193|USTECm': 159, 'S196|JP225m': 16, 'S305|EURUSDm': 314, 'S310|BTCUSDm': 288, 'S401|BTCUSDm': 495, 'S414|UK100m': 188, 'S428|BTCUSDm': 68, 'S429|DE30m': 44, 'S437|STOXX50m': 330, 'S438|BTCUSDm': 915, 'S465|USOILm': 189, 'S466|USOILm': 155, 'S68|JP225m': 224, 'S801|US30m': 107, 'S807|JP225m': 27, 'S815|USTECm': 33, 'S88|DE30m': 416, 'S916|XAUUSDm': 330, 'S95|USDJPYm': 145, 'S96|USTECm': 156, 'S97|USTECm': 512, 'S976|BTCUSDm': 748, 'S99|BTCUSDm': 600}
_DAYDIR_SC = {}


CHOP_MAX = 5                 # v52e/v15: medium scripts skip when today's candle changed colour 5+ times (15m closes vs today's open)


def day_crosses(symbol):
    """How many times the 15-minute closes crossed today's open so far (today = the broker's D1 candle). None if < 4 candles."""
    d1 = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_D1, 0, 1)
    if d1 is None or len(d1) == 0:
        return None
    t0, op = int(d1[0]["time"]), float(d1[0]["open"])
    r = _get_closed(symbol, "M15", 120)
    if r is None:
        return None
    closes = [float(x["close"]) for x in r if int(x["time"]) >= t0]
    if len(closes) < 4:
        return None
    sg = [1 if c > op else -1 for c in closes if c != op]
    return sum(1 for a, b in zip(sg, sg[1:]) if a != b)


LOCK_ON = True               # v17c: LOCK (same as main BOT v52g) - when price reaches the script's own target, the stop moves to +half
LOCK_TP_X = 2.0              #        of the target and the trade runs to 2x the target (broker TP placed at 2x from the start)
LOCK_MIN_LEN = 20            #        only scripts whose typical trade is 20 min+ (unknown length -> yes)
LOCK_AT = 0.95               # 24DEC_A (Aly): stop to 95% of the target (was 0.5 = +half). 2-year path test (5,775 trades, 2x cap like here):
                             #   +298R -> +441R, both years better; 5 years better in all 6 years. (old 0.5: 2-year test about +17% profit)


def script_typical_min(name, symbol):
    if name in GRAD["typ"]:                                         # paper-promoted: its own paper average length
        return GRAD["typ"][name]
    return TYPICAL_MIN.get(f"{name.split('-')[0]}|{symbol}")


def day_dir_move(symbol, side):
    """v14: today's move of the asset (now - today's open, in normal day ranges), + = WITH the day, - = against."""
    key = (symbol, _cairo_date(time.time()))
    sc = _DAYDIR_SC.get(key)
    if sc is None:
        r = _get_closed(symbol, "D1", 60)
        if r is None or len(r) < 10:
            return None
        sc = float(statistics.median([float(h) - float(l) for h, l in zip(r["high"], r["low"])]))
        _DAYDIR_SC[key] = sc
    op, tick = day_open(symbol), mt5.symbol_info_tick(symbol)
    if not op or tick is None or sc <= 0:
        return None
    mv = (float(tick.bid) - op) / sc
    return mv if side == "BUY" else -mv


def script_symbols(sc):
    p = PLAN.get(sc.NAME)
    if p is not None:
        return p["assets"]
    return getattr(sc, "SYMBOLS", SYMBOLS)


SUN_BTC_FREE = {"S428-TrendTrigger-BTC-1h", "S101-Gaussian-BTC-1h", "S310-IBS-BTC-1h", "S102-ZLSMA-BTC-2h"}   # Aly 8 Dec: on Sunday 06-21 Cairo these BTC scripts ignore their own hours
                                                    # (2-year test: outside their hours on Sunday they won both years, together +12R / +8R; all BTC scripts ~0)


ALL_HOURS = {"S193-HoffmanIRB-1h"}   # 11DEC_E (Aly 11 Dec): no script hours (USTEC only in plan). 2-year test outside its hours: 164 trades +24.1R,
                                    # both years winning (+13.7 / +10.4); quiet 12-16/12-15 and the other bot rules still apply


def plan_reason(sc, sig, bar_ts, bar_sec, market):
    """None when the signal fits the script's plan (hours in Cairo time + extra entry numbers), else the reason."""
    p = PLAN.get(sc.NAME)
    if p is None:
        return "not in plan"
    ts = bar_ts + bar_sec
    dt = datetime.fromtimestamp(ts, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(ts)
    _sun_free = (dt.weekday() == 6 and 6 <= dt.hour < 21 and sc.NAME in SUN_BTC_FREE)   # Sunday BTC 06-21 Cairo: no script hours for these 4
    if p["hours"] and not _sun_free and sc.NAME not in ALL_HOURS and not any(a <= dt.hour < b for a, b in p["hours"]):
        return "plan: outside this script's hours"
    if p["cond"]:
        f = orient_features(market.get("feat") or {}, sig["side"])
        for key, op, val in p["cond"]:
            x = f.get(key)
            if x is None:
                continue                                  # number not available -> do not block
            if (op == ">=" and not x >= val) or (op == "<=" and not x <= val):
                return f"plan: {key} {x} not {op} {val}"
    return None


def write_csv(path, header, row):
    if path == SIGNALS_FILE:
        try:
            sig_note(row)          # v17b: signal -> RULES sheet too
        except Exception as err:
            print(f"signal note error: {err}")
    if os.path.exists(path) and path == TRADES_FILE:
        with open(path, encoding="utf-8") as f:
            first = f.readline().strip()
        if first != ",".join(header):
            k = 1
            while os.path.exists(os.path.join(FOLDER, f"trades_old{k}.csv")):
                k += 1
            os.replace(path, os.path.join(FOLDER, f"trades_old{k}.csv"))   # old format kept, never overwritten
    new_file = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(header)
        w.writerow(row)


def get_start_ts():
    if os.path.exists(START_FILE):
        with open(START_FILE, encoding="utf-8") as f:
            return int(f.read().strip())
    ts = int(time.time())
    with open(START_FILE, "w", encoding="utf-8") as f:
        f.write(str(ts))
    return ts


def is_demo():
    acc = mt5.account_info()
    return acc is not None and acc.trade_mode == mt5.ACCOUNT_TRADE_MODE_DEMO


DEALS = {"round": -1, "deals": []}
ROUND = {"n": 0}


def all_deals():
    """MT5 deal history, read once per round (not once per script)."""
    if DEALS["round"] != ROUND["n"]:
        DEALS["deals"] = mt5.history_deals_get(datetime(2020, 1, 1), datetime.now() + timedelta(days=2)) or []
        DEALS["round"] = ROUND["n"]
    return DEALS["deals"]


def script_stats(magic, start_ts, session=None):
    """Wallet, today's closed P&L (optionally only one session), and last losing close per symbol."""
    deals = all_deals()

    my_positions = set()
    for d in deals:
        if d.magic == magic and d.entry == mt5.DEAL_ENTRY_IN and d.time >= start_ts:
            my_positions.add(d.position_id)

    by_pos = {}
    for d in deals:
        if d.position_id in my_positions:
            by_pos.setdefault(d.position_id, []).append(d)

    total = 0.0
    today = 0.0
    last_loss = {}
    today_date = datetime.now().date()
    for pos_deals in by_pos.values():
        net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos_deals)
        total += net
        outs = [d for d in pos_deals if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs:
            continue
        close_ts = max(d.time for d in outs)
        if datetime.fromtimestamp(close_ts).date() == today_date:
            open_ts = min(d.time for d in pos_deals if d.entry == mt5.DEAL_ENTRY_IN)
            if session is None or session_of(open_ts) == session:
                today += net
        if net < 0:
            sym = pos_deals[0].symbol
            last_loss[sym] = max(last_loss.get(sym, 0), close_ts)

    return {"wallet": START_WALLET + total, "today": today, "last_loss": last_loss}


def open_risk(magic, wallet):
    """$ lost if every open trade of this script hits its SL."""
    risk = 0.0
    for p in mt5.positions_get() or []:
        if p.magic != magic:
            continue
        loss = None
        if p.sl:
            otype = mt5.ORDER_TYPE_BUY if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_SELL
            loss = mt5.order_calc_profit(otype, p.symbol, p.volume, p.price_open, p.sl)
        if loss is None:
            risk += wallet * RISK_PCT / 100.0
        elif loss < 0:
            risk += abs(loss)
    return risk


def bot_magics():
    return {sc.MAGIC for sc in SCRIPTS}


def close_position(p, comment="time close 13:00"):
    """Market-close one position. Returns (ok, message)."""
    info = mt5.symbol_info(p.symbol)
    tick = mt5.symbol_info_tick(p.symbol)
    if info is None or tick is None:
        return False, "no price"
    buy = p.type == mt5.POSITION_TYPE_BUY
    req = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": p.symbol,
        "volume": p.volume,
        "type": mt5.ORDER_TYPE_SELL if buy else mt5.ORDER_TYPE_BUY,
        "position": p.ticket,
        "price": tick.bid if buy else tick.ask,
        "deviation": DEVIATION,
        "magic": p.magic,
        "comment": comment,
        "type_time": mt5.ORDER_TIME_GTC,
    }
    res = None
    for fm in filling_modes(info):
        req["type_filling"] = fm
        res = mt5.order_send(req)
        if res is not None and res.retcode == mt5.TRADE_RETCODE_DONE:
            return True, "closed"
        if res is None or res.retcode != mt5.TRADE_RETCODE_INVALID_FILL:
            break
    code = res.retcode if res else mt5.last_error()
    return False, f"close failed {code} {res.comment if res else ''}"


def close_for_weekend(errors):
    """Friday 20:30 UTC and after: close every non-BTC bot trade still open."""
    if not weekend_close_time():
        return
    for p in mt5.positions_get() or []:
        if p.magic not in bot_magics() or p.symbol.startswith("BTC"):
            continue
        ok, msg = close_position(p, "weekend close")
        if ok:
            print(f"{datetime.now():%H:%M}  weekend close  {p.symbol}  ticket {p.ticket}  -> closed")
            errors.pop(p.ticket, None)
        elif errors.get(p.ticket) != msg:
            print(f"{datetime.now():%H:%M}  weekend close  {p.symbol}  ticket {p.ticket}  -> {msg} (will retry)")
            errors[p.ticket] = msg


GOLD_DAY_STOP_USD = -20.0    # v23: gold stops for the rest of the Cairo day once gold's net closed P&L today is -20$ (= -2R)
GOLD_MAX_OPEN = 3            # v23: at most 3 gold trades of this bot open at the same time
GOLD_SYMBOLS = ("XAUUSD",)
# v25: per-asset day rules, each tested on that asset's demo scripts together (2 years). (day stop $, max open or None)
ASSET_RULES = {"XAUUSD": (-1e9, 1), "BTCUSD": (-1e9, 1)}   # v7: max ONE gold and ONE BTC trade open (no day stop)
_ASSET_RULES_OLD = {}   # v36: DEMO collects data -> gold -20$ day stop, gold max 3 open and JP225 -20$ day stop are OFF.
# (real account later: {"XAUUSD": (GOLD_DAY_STOP_USD, GOLD_MAX_OPEN), "JP225": (-20.0, None)})


def _cairo_date(ts):
    return (datetime.fromtimestamp(ts, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(ts)).date()


def gold_guard(symbol):
    """Asset day rules (v23 gold, v25 JP225). Returns a reason to skip, or None."""
    rule = next((v for k, v in ASSET_RULES.items() if symbol.startswith(k)), None)
    if rule is None:
        return None
    day_stop, max_open = rule
    name = "gold" if symbol.startswith("XAUUSD") else symbol.rstrip("m")
    magics = {sc.MAGIC for sc in SCRIPTS}
    open_now = [p for p in (mt5.positions_get(symbol=symbol) or []) if p.magic in magics]
    if max_open is not None and len(open_now) >= max_open:
        return f"{name}: {max_open} {name} trades already open"
    deals = all_deals()
    mine = {d.position_id for d in deals if d.magic in magics and d.entry == mt5.DEAL_ENTRY_IN and d.symbol == symbol}
    by_pos = {}
    for d in deals:
        if d.position_id in mine:
            by_pos.setdefault(d.position_id, []).append(d)
    today = _cairo_date(time.time())
    net = 0.0
    for pos_deals in by_pos.values():
        outs = [d for d in pos_deals if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs and _cairo_date(max(d.time for d in outs)) == today:
            net += sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos_deals)
    if net <= day_stop:
        return f"{name}: day stop ({name} today {net:.2f}$)"
    return None


def has_open(magic, symbol):
    pos = mt5.positions_get(symbol=symbol) or []
    return any(p.magic == magic for p in pos)


BIG_OPEN_FILE = os.path.join(os.path.expanduser("~"), "Desktop", "SHARED", "open_BOT.json")   # 25DEC_A: written by the BIG bot every minute
MKTAG_MIN, MKTAG_FRAC = 2, 0.8   # 25DEC_A (Aly): no new trade AGAINST 80%+ of the 2+ trades the BIG bot has open on OTHER assets
#   (2-year test: those trades avg -0.094R / -0.090R, refusing them +8R / +10R, both years). Nothing is ever closed.
#   Also (Aly 25 Dec): 80%+ of them the SAME way as the new trade but ALL of them losing -> no trade (2-year: -0.157R / -0.163R).


def big_against(symbol, side):
    """25DEC_A MKTAG: (BIG's open trades on other assets, how many are the other way, how many the same way, True if all same-way ones are losing);
    (0, 0, 0, 0, False) if the file is old/missing."""
    try:
        with open(BIG_OPEN_FILE, encoding="utf-8") as f:
            d = json.load(f)
    except Exception:
        d = {}
    if time.time() - float(d.get("time", 0) or 0) > 300:  # older than 5 minutes -> BIG not running: BIG's trades not used
        d = {}                                           # 28DEC_D: SMALL's own trades on this asset still count
    me = str(symbol).upper()
    pall = list(d.get("open", []))
    try:                                                    # 28DEC_A (Aly): SMALL's own open trades on THIS asset count in the losing check too
        for p in (mt5.positions_get(symbol=symbol) or []):
            if p.magic != 0:
                pall.append({"symbol": me, "side": "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL", "pl": p.profit + p.swap})
    except Exception:
        pass
    ps = [x for x in pall if str(x.get("symbol", "")).upper() != me]
    other = "SELL" if side == "BUY" else "BUY"
    same = [x for x in pall if x.get("side") == side]       # 28DEC_A: this asset included (BIG's + SMALL's own)
    lose = bool(same) and all("pl" in x for x in same) and \
        sum(1 for x in same if float(x["pl"]) <= 0) >= 0.75 * len(same) - 1e-9    # 31DEC_F (Aly): 75%+ losing, was ALL
    opp = [x for x in ps if x.get("side") == other]
    if opp and all("pl" in x for x in opp):              # 31DEC_E (Aly): are the opposite BIG trades really winning?
        opp_win = sum(1 for x in opp if float(x["pl"]) > 0) / len(opp)
    else:
        opp_win = 1.0                                    # no profit data -> treat as winning (old behaviour: refuse)
    return len(ps), len(opp), len(pall), len(same), lose, opp_win


def opposite_open(symbol, side):
    """v16: how many trades are open RIGHT NOW on this symbol in the OTHER direction (any script of this account)."""
    want = mt5.POSITION_TYPE_SELL if side == "BUY" else mt5.POSITION_TYPE_BUY
    return sum(1 for p in (mt5.positions_get(symbol=symbol) or []) if p.type == want)


def step_digits(step):
    s = f"{step:.10f}".rstrip("0")
    return len(s.split(".")[1]) if "." in s else 0


def filling_modes(info):
    first = []
    if info.filling_mode & 1:
        first.append(mt5.ORDER_FILLING_FOK)
    if info.filling_mode & 2:
        first.append(mt5.ORDER_FILLING_IOC)
    rest = [m for m in (mt5.ORDER_FILLING_FOK, mt5.ORDER_FILLING_IOC, mt5.ORDER_FILLING_RETURN) if m not in first]
    return first + rest


ASIA_IDX = ("JP225", "US30", "US500", "DE30", "DE40", "UK100", "STOXX50", "HK50", "AUS200", "FR40")   # v52l/v17g: indices (NOT USTEC)
ASIA_IDX_TO = 6               # half lot for these index trades opened 00:00-06:00 Cairo (2-year test: +545$, both years better, stop days 44 -> 32)
WIN30_USD = 30.0              # v17f: new trades 1.5x lot once today's closed result >= +30$ (never above 1.5x)
WIN30_X = 2.0                 # v17h (Aly 2 Dec 18:50): same as the main BOT - 2x after +30$
AFTER_STOP_X = 1.25             # v17h (Aly 2 Dec 18:48): day after a -40$ stop day -> 1.25x (2-year test: picked x1.25 on year 1, year 2 still +70$)
WIN60_USD, WIN60_X = 60.0, 3.0  # v17h (Aly 2 Dec 18:17): ladder - 2x once today's closed result >= +60$
SOFT_HALF_USD = 20.0          # v15: half lot for the rest of the day once today's closed result <= -20$ (2-year test: same profit, ~1/3 fewer bad days)



LOT_CAP_X = 2.0       # 09DEC (Aly 9 Dec): however the boost rules stack, one trade risks at most 2x its normal size
LOTCAP_FILE = "lotcap.csv"


def lotcap_log(script_name, symbol, x_raw, x_cap):
    """09DEC: remember each trade the cap made smaller (to compare cap vs no cap after 2 weeks)."""
    print(f"{datetime.now():%H:%M}  LOT CAP: {script_name} {symbol} {x_raw:.2f}x -> {x_cap:.2f}x")
    try:
        new = not os.path.exists(LOTCAP_FILE)
        with open(LOTCAP_FILE, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if new:
                w.writerow(["time", "script", "symbol", "x_without_cap", "x_with_cap"])
            w.writerow([f"{datetime.now():%Y-%m-%d %H:%M:%S}", script_name, symbol, round(x_raw, 3), round(x_cap, 3)])
    except Exception as err:
        print(f"{datetime.now():%H:%M}  lotcap log error: {err}")


def place_trade(script, symbol, sig, wallet, max_risk, market):
    """Returns (ok, message). max_risk = most $ this trade may risk (daily loss room)."""
    info = mt5.symbol_info(symbol)
    tick = mt5.symbol_info_tick(symbol)
    if info is None or tick is None:
        return False, "no price"

    buy = sig["side"] == "BUY"
    order_type = mt5.ORDER_TYPE_BUY if buy else mt5.ORDER_TYPE_SELL
    price = tick.ask if buy else tick.bid
    sl_dist = sig["sl_dist"]
    tp_dist = sig["tp_dist"]

    stops_min = info.trade_stops_level * info.point
    if sl_dist <= stops_min or tp_dist <= stops_min:
        return False, "SL/TP too close for broker"

    sl_price = price - sl_dist if buy else price + sl_dist
    loss_1lot = mt5.order_calc_profit(order_type, symbol, 1.0, price, sl_price)
    if loss_1lot is None or loss_1lot >= 0:
        return False, "could not size lot"

    lx = lot_x_here(script.NAME, symbol)                                   # v39: 1.5x for proven winners; 17DEC_B: = the BIG bot's lot
    try:                                                                   # v17f: WIN30 - 1.5x lot once today's CLOSED result >= +30$
        _dc = day_pnl()[1]
        if _dc >= WIN30_USD and rf_on("WIN30"):                          # 15DEC_A: follows BIG
            wx_ = WIN60_X if _dc >= WIN60_USD else WIN30_X
            lx = max(lx, min(wx_, lx * wx_))
            print(f"{datetime.now():%H:%M}  WIN30: today closed {_dc:+.0f}$ -> {wx_}x lot for {script.NAME} {symbol}")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  win30 error: {err}")
    try:                                                                   # 17DEC_C: RUBBER (OFF until the BIG bot proves it)
        if rf_on("RUBBER") and script.NAME not in GUARD["names"] and "-ALY-MTF-" not in script.NAME:
            _rm = rubber_move(symbol)
            if _rm is not None and _rm * (1 if sig["side"] == "BUY" else -1) < -RUBBER_K:
                lx = max(lx, RUBBER_X)
                print(f"{datetime.now():%H:%M}  RUBBER: {symbol} ran {_rm:+.1f}x a normal 30-min move against the signal -> {RUBBER_X}x lot for {script.NAME}")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  rubber rule error: {err}")
    try:                                                                   # 22DEC_A: HOT2 - asset with 2+ wins today while the day is losing -> 1.5x
        if rf_on("HOT2") and asset_today(symbol)[1] >= HOT2_WINS and day_pnl()[0] < 0:
            lx = max(lx, HOT2_X)
            print(f"{datetime.now():%H:%M}  HOT2: {symbol} won {asset_today(symbol)[1]} trades today and the day is losing -> {HOT2_X}x lot for {script.NAME}")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  hot2 rule error: {err}")
    try:
        if lx > LOT_CAP_X + 1e-9 and script.NAME not in GUARD["names"]:     # 09DEC: never more than 2x
            lotcap_log(script.NAME, symbol, lx, LOT_CAP_X)
            lx = LOT_CAP_X
    except Exception as err:
        print(f"{datetime.now():%H:%M}  lot cap error: {err}")
    risk = (acct_balance() if ACCOUNT_SIZING else wallet) * RISK_PCT / 100.0 * lx   # v17h: account compounding
    try:                                                                   # v17g: index trades (not USTEC) 00-06 Cairo at half lot
        if rf_on("ASIAIDX") and symbol.upper().startswith(ASIA_IDX) and (datetime.now(CAIRO) if CAIRO is not None else datetime.now()).hour < ASIA_IDX_TO:
            if day_pnl()[1] > -SOFT_HALF_USD or not rf_on("SOFT20"):                              # not again if the soft stop already halved it
                risk *= 0.5
                print(f"{datetime.now():%H:%M}  ASIA INDEX: {symbol} before 06:00 Cairo -> half lot for {script.NAME}")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  asia index rule error: {err}")
    try:                                                                   # v15: soft stop - half lot once today's CLOSED result <= -20$
        if day_pnl()[1] <= -SOFT_HALF_USD and rf_on("SOFT20"):           # 15DEC_A: follows BIG
            risk *= 0.5
            print(f"{datetime.now():%H:%M}  SOFT STOP: today closed <= -{SOFT_HALF_USD:.0f}$ -> half lot for {script.NAME} {symbol}")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  soft stop error: {err}")
    try:                                                                   # 16DEC_A: BRAKE (OFF until BIG proves it)
        if script.NAME not in GUARD["names"] and rf_on("BRAKE") and same_risk_open(symbol, sig["side"]) >= 3:
            risk *= 0.5
            print(f"{datetime.now():%H:%M}  BRAKE: 3+ trades open in the same risk direction -> half lot for {script.NAME} {symbol}")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  brake error: {err}")
    if script.NAME in GUARD["names"]:                                      # v17m: guards - plain half lot, no other rule
        risk = (acct_balance() if ACCOUNT_SIZING else wallet) * RISK_PCT / 100.0 * GUARD_X
    step = info.volume_step
    lot = math.floor(risk / abs(loss_1lot) / step + 1e-9) * step
    lot = min(lot, info.volume_max)
    fitted = ""
    if lot < info.volume_min:
        min_risk = info.volume_min * abs(loss_1lot)
        if min_risk <= risk * MIN_LOT_MAX_RISK_X:
            lot = info.volume_min
        elif symbol.startswith(MIN_LOT_NO_SHRINK):              # v42: keep the script's stop, no shrinking
            _cap_usd = min(MIN_LOT_MAX_USD, MIN_LOT_RISK_X_MAX * (acct_balance() if ACCOUNT_SIZING else wallet) * RISK_PCT / 100.0)
            if min_risk > _cap_usd:                              # 15DEC_A: at most 1.5x the normal risk
                return False, f"min lot would lose {min_risk:.2f}$ at the stop (> {_cap_usd:.2f}$ = {MIN_LOT_RISK_X_MAX}x normal risk) - skipped"
            lot = info.volume_min
            fitted = f" (min lot, own stop, risk {min_risk:.2f}$)"
        else:
            f = risk / min_risk                       # shrink SL + TP so the min lot risks exactly 1%
            if f < MIN_STOP_FIT:
                return False, f"stop too wide for 1% (min lot risks {min_risk:.2f}$, would need x{f:.2f})"
            sl_dist *= f
            tp_dist *= f
            if sl_dist <= stops_min or tp_dist <= stops_min:
                return False, "SL/TP too close for broker after fitting to 1%"
            sl_price = price - sl_dist if buy else price + sl_dist
            loss_1lot = mt5.order_calc_profit(order_type, symbol, 1.0, price, sl_price)
            if loss_1lot is None or loss_1lot >= 0:
                return False, "could not size lot"
            lot = info.volume_min
            fitted = f" (stop fitted x{f:.2f} to keep 1%)"
    lot = round(lot, step_digits(step))
    if lot * abs(loss_1lot) > max_risk + 1e-6:
        return False, "daily loss room too small (open trades + this trade > -3%)"

    digits = info.digits
    try:                                                         # v17c: LOCK for 20 min+ scripts (short ones gain nothing in the test)
        _ltm = script_typical_min(script.NAME, symbol)
    except Exception:
        _ltm = None
    lock = LOCK_ON and not sig.get("trail") and (_ltm is None or _ltm >= LOCK_MIN_LEN) and script.NAME not in GUARD["names"]   # own trailing stop keeps it; 09DEC_F: guards never LOCK (2-year test: no LOCK better both years)
    tp_send = tp_dist * (LOCK_TP_X if lock else 1.0)
    _cmt = script.NAME[:24]     # v23: MT5 refused 31-character comments ("Invalid comment")
    if tp_send != tp_dist:      # 27DEC_A (Aly 27 Dec): MT5 shows the far LOCK cap as TP - write the REAL target and its 60% in the comment
        try:
            _tp_usd = abs(mt5.order_calc_profit(order_type, symbol, lot, price, price + tp_dist if buy else price - tp_dist) or 0.0)
            if _tp_usd > 0:
                _c2 = f"{script.NAME.split('-')[0]} T{_tp_usd:.1f}$"     # SMALL has no BE60 -> real target only
                if len(_c2) <= 24:
                    _cmt = _c2
        except Exception:
            pass
    req = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot,
        "type": order_type,
        "price": price,
        "sl": round(sl_price, digits),
        "tp": round(price + tp_send if buy else price - tp_send, digits),
        "deviation": DEVIATION,
        "magic": script.MAGIC,
        "comment": _cmt,
        "type_time": mt5.ORDER_TIME_GTC,
    }

    res = None
    for fm in filling_modes(info):
        req["type_filling"] = fm
        res = mt5.order_send(req)
        if res is not None and res.retcode == mt5.TRADE_RETCODE_DONE:
            break
        if res is None or res.retcode != mt5.TRADE_RETCODE_INVALID_FILL:
            break
    if res is not None and res.retcode != mt5.TRADE_RETCODE_DONE and req["comment"] != script.NAME[:24] \
            and (res.retcode == mt5.TRADE_RETCODE_INVALID or "comment" in str(res.comment).lower()):   # only a clear refusal - never after a timeout (no double trade)
        req["comment"] = script.NAME[:24]     # 27DEC_A safety: broker refused the new target comment -> send once more with the plain name
        print(f"{datetime.now():%H:%M}  {symbol}: order refused with the target comment ({res.retcode if res else mt5.last_error()}) - retry with the plain name")
        for fm in filling_modes(info):
            req["type_filling"] = fm
            res = mt5.order_send(req)
            if res is not None and res.retcode == mt5.TRADE_RETCODE_DONE:
                break
            if res is None or res.retcode != mt5.TRADE_RETCODE_INVALID_FILL:
                break
    if res is None or res.retcode != mt5.TRADE_RETCODE_DONE:
        code = res.retcode if res else mt5.last_error()
        comment = res.comment if res else ""
        return False, f"order failed {code} {comment}"

    # rebase SL/TP on the actual fill price (same distances)
    fill = res.price if res.price else price
    new_sl = round(fill - sl_dist if buy else fill + sl_dist, digits)
    new_tp = round(fill + tp_send if buy else fill - tp_send, digits)
    if abs(fill - price) > info.point / 2:
        mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": symbol,
                        "position": res.order, "sl": new_sl, "tp": new_tp})

    write_csv(TRADES_FILE, TRADE_HEADER, [
        f"{datetime.now():%Y-%m-%d %H:%M:%S}", script.NAME, symbol, sig["side"], lot,
        sig["close"], fill, new_sl, new_tp, round(tick.ask - tick.bid, digits),
        round(lot * abs(loss_1lot), 2), round(wallet, 2), res.order,
        market.get("atr", ""), market.get("adx", ""), market.get("normal_spread", ""),
        session_of(int(time.time())), "YES" if news_near(symbol, time.time(), NEWS_BLACKOUT_MIN) else ""])
    try:
        feat = orient_features(market.get("feat") or {}, sig["side"])
        if isinstance(sig.get("detail"), dict):
            feat.update({str(k): v for k, v in sig["detail"].items()})
        if feat:
            save_features(res.order, feat)
    except Exception as err:
        print("features error:", err)
    extra = {}
    if sig.get("trail"):
        extra["trail"] = sl_dist
    if sig.get("max_bars"):
        extra["close_at"] = int(time.time()) + int(sig["max_bars"]) * sig.get("bar_seconds", TF_SECONDS.get(script_tf(script), 300))   # v43: 1-minute scripts count minutes (was 5)
    if lock:                                                     # v17c: LOCK job (stop -> +half target once the target is reached)
        extra["lock"] = {"entry": fill, "tpd": tp_dist, "t0": int(time.time()), "armed": False}
    if extra:
        extra.update({"symbol": symbol, "buy": buy})
        managed = load_managed()
        managed[str(res.order)] = extra
        save_managed(managed)
    try:                                                         # 16DEC_A (Aly): a phone message for every new trade
        tg(f"صفقة جديدة: {symbol[:-1] if symbol.endswith('m') else symbol} {'شراء' if buy else 'بيع'} - {script.NAME} - لوت {lot}")
    except Exception:
        pass
    return True, f"OPENED lot {lot} @ {fill}{fitted}"


MONDAY_BAD_HOURS = set()      # 28DEC_F (Aly 28 Dec): Monday block REMOVED (was {2, 3, 8, 9, 12, 20, 22} from v29). Re-test on SMALL's 5 scripts:
                              # Monday 02-03 trades 2-year +29.7R (216, avg +0.14R), 5-year +19.6R; 08-09 outside their hours, 12/20/22 closed anyway
SUN_BTC_FROM, SUN_BTC_TO = 6, 21                 # v17b: BTC on Sunday only 06:00-21:00 Cairo (2-year test: 00-06 and 21-24 lose)
NIGHT_FROM = 20                # 11DEC_B (Aly 11 Dec): no new trades 20:00-24:00 Cairo (guards too); open trades keep running. Full 2-year sim with all rules +222$/+111$, all 4 half-years better; live 20-24 here: 40 trades, 14 wins, -60$
QUIET_FROM, QUIET_TO = 12, 16   # v12: until 16:00 (US data at 15:30 Cairo: 15:00-16:00 opens lost -45$ on 15 trades this week). was 12, 15
TP_1R = {"S25-Explosion-Gold"}                    # v36: S25 gold 5m takes profit at 1x the stop (~10$) instead of 2x                     # v36: no new trades 12:00-15:00 Cairo (slow lunch hours, trades sit for hours)

# 15DEC_D (Aly 15 Dec): per-script stop / target from the 2-year test (both years better and still winning in both years, the
# neighbouring settings better too). (stop x, target x): stop x scales the stop distance (the $ risk stays the same - the lot
# follows the stop); target x scales the target in R of the NEW stop. LOCK and everything else unchanged. Matched by name + asset.
TPSL_X = {
    ("S916-NYMAStop-Gold-15m", "XAUUSDm"):      (1.25, 2.0),   # 2y R +29/-1  -> +73/+14
    ("S162-MLSuperTrend-15m", "JP225m"):        (1.25, 1.5),   # +5/-6   -> +29/+14
    ("S801-MomExplosion-US30-15m", "US30m"):    (0.75, 2.0),   # -2/-10  -> +8/+15
    ("S165-VolSTAI-10m", "JP225m"):             (1.0, 1.5),    # +13/+5  -> +26/+15
    ("S101-Gaussian-BTC-1h", "BTCUSDm"):        (1.25, 2.0),   # +15/+12 -> +25/+23
    ("S8845", "XAUUSDm"):                       (0.75, 1.0),   # +42/+5  -> +51/+14 (2-year-tested KeltnerMomo, matched by number)
    ("S96-TrendMagic-1h", "USTECm"):            (1.5, 2.0),    # +7/0    -> +12/+13
    ("S88-STC-DE-2h", "DE30m"):                 (0.75, 1.5),   # +7/+8   -> +12/+20
    ("S807-FanBlast-JP225-10m", "JP225m"):      (1.25, 2.0),   # 0/+6    -> +12/+10
    ("S436-RSIDirectional", "US30m"):           (1.25, 1.5),   # +1/-6   -> +8/+2
    ("S815-WhaleSignal-USTEC-15m", "USTECm"):   (1.0, 2.0),    # 0/-2    -> +7/+5
}


def tpsl_x(name, sym):
    """15DEC_D: (stop x, target x) for this script + asset, or None."""
    x = TPSL_X.get((name, sym))
    if x is None:
        x = TPSL_X.get((str(name).split("-")[0], sym))
    return x

DAY_SEC = 86400
BURST_LOSSES = 3          # v35: this many losing trades closed ...
BURST_WINDOW_MIN = 60     # ... within this many minutes ...
BURST_PAUSE_MIN = 120     # ... -> no new trades (whole bot, sentiment scripts excluded) for this long. 2-year test: profit -8%, days < -100$ 13 -> 7
BURST = {"round": -1, "until": 0}


def burst_pause_until():
    """End time of the whole-bot pause (0 = none). Counts closed losing positions of the bot's scripts, sentiment excluded."""
    if BURST["round"] == ROUND["n"]:
        return BURST["until"]
    skip = {sc.MAGIC for sc in SCRIPTS if getattr(sc, "FAMILY", "") == "sentiment"}
    magics = {sc.MAGIC for sc in SCRIPTS} - skip
    nowt = time.time()
    by_pos = {}
    for d in all_deals():
        if d.time >= nowt - 2 * DAY_SEC:
            by_pos.setdefault(d.position_id, []).append(d)
    losses = []
    for pos in by_pos.values():
        ins = [d for d in pos if d.entry == mt5.DEAL_ENTRY_IN]
        outs = [d for d in pos if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not ins or not outs or ins[0].magic not in magics:
            continue
        net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos)
        if net < 0:
            losses.append(max(d.time for d in outs))
    losses.sort()
    until = 0
    for i, c in enumerate(losses):
        n = sum(1 for x in losses[:i + 1] if x > c - BURST_WINDOW_MIN * 60)
        if n >= BURST_LOSSES:
            until = max(until, c + BURST_PAUSE_MIN * 60)
    BURST.update(round=ROUND["n"], until=until)
    return until


# ---------------------------------------------------------------- v38: the BRAIN (MOKH1 test: weekly, drop losers)
# Every 7 days it checks every script: 15+ finished trades (real + paper) and average R <= 0 -> OFF.
# An OFF script keeps trading ON PAPER (no money): same signal, same stop/target, checked on 1-minute prices.
# If its average comes back above 0 at a later weekly check -> ON again (real trades). Never moved to other assets.
BRAIN_FILE = os.path.join(FOLDER, "brain.json")
BRAIN_LOG = os.path.join(FOLDER, "brain_log.csv")
WATCH_LOG = os.path.join(FOLDER, "watch_log.csv")
BRAIN_MIN_TRADES = 8          # v39: judged after 8 real trades of this script ON THIS ASSET
COMEBACK_N, COMEBACK_DAYS, COMEBACK_AVG = 20, 7, 0.10   # v17j (3 Dec): back from paper only like a promotion: 20 paper trades on 7+ days, avg >= +0.10R
COMEBACK_GAP_SEC = 7 * 86400  # and at most one comeback per script+asset per week (S1041 flipped OFF/ON 6 times)
BACK_MIN_DAYS = 3            # v17i: comeback needs the last 8 paper trades on 3+ different Cairo days (same as main BOT)
BRAIN_BACK_TRADES = 8         # v39: back ON when the last 8 paper trades average > 0
BRAIN_EVERY_SEC = 60          # v39: checked every minute (only does work when a trade closed)
BRAIN_PAPER_MAX_SEC = 2 * 86400
BRAIN_BIG_TRADES, BRAIN_BIG_AVG, BRAIN_BIG_X = 20, 0.20, 1.5    # v39: proven winner -> 1.5x lot
SLOW_BIG_TRADES, SLOW_BIG_AVG, SLOW_BIG_PER_WEEK = 10, 0.40, 2.0   # v17l (Aly 4 Dec): slow scripts reach the 1.5x stage earlier, same as main v48
WATCH_MIN_TRADES = 5          # v39 watch mode: opinion only when this script+asset has 5+ trades in this session
# v39: scripts whose settings changed -> only trades AFTER the change count (Cairo date)
BRAIN_CHANGED = {"S25-Explosion-Gold": "2026-11-12",
                 "S1041-FearGreed-US30-15m": "2026-11-12", "S1042-FearGreed-USTEC-15m": "2026-11-12",
                 "S1043-FGWith-US30-15m": "2026-11-12", "S1044-FGWith-USTEC-15m": "2026-11-12",
                 "S122-BBStrategy-EU50-1h": "2026-11-13", "S162-MLSuperTrend-UK-30m": "2026-11-13",
                 "S192-cRSI-BTC-4h": "2026-11-13", "S438-ReversalSignals-BTC-2h": "2026-11-13",
                 "S466-AutoLenMA-Oil-1h": "2026-11-13"}
BRAIN = {"off": {}, "since": {}, "last_eval": 0, "paper": [], "seen": ""}
BRAIN_REAL = {}               # key -> [(open_ts, close_ts, R)] (refreshed by brain_check)
BOT_NAME = os.path.basename(FOLDER)


def bkey(name, symbol):
    return f"{name}|{symbol}"


def _changed_ts(name):
    d = BRAIN_CHANGED.get(name)
    if not d:
        return 0
    return int(datetime.strptime(d, "%Y-%m-%d").replace(tzinfo=CAIRO).timestamp()) if CAIRO is not None else \
        int(datetime.strptime(d, "%Y-%m-%d").timestamp())


# ---------------- Telegram (optional): telegram.txt = line 1 the token from @BotFather (line 2 chat id is found by itself)
TG_FILE = os.path.join(FOLDER, "telegram.txt")
TG = {"token": "", "chat": "", "tried": 0}


def tg_load():
    try:
        lines = [x.strip() for x in open(TG_FILE, encoding="utf-8").read().splitlines() if x.strip()]
    except Exception:
        return
    TG["token"] = lines[0] if lines else ""
    TG["chat"] = lines[1] if len(lines) > 1 else ""
    if TG["token"] and not TG["chat"] and time.time() - TG["tried"] > 300:
        TG["tried"] = time.time()
        try:
            url = f"https://api.telegram.org/bot{TG['token']}/getUpdates"
            with urllib.request.urlopen(url, timeout=15, context=SSL_CTX) as r:
                res = json.loads(r.read().decode("utf-8")).get("result", [])
            chats = [m.get("message", {}).get("chat", {}).get("id") for m in res if m.get("message")]
            chats = [c for c in chats if c]
            if chats:
                TG["chat"] = str(chats[-1])
                with open(TG_FILE, "w", encoding="utf-8") as f:
                    f.write(TG["token"] + "\n" + TG["chat"] + "\n")
                print(f"{datetime.now():%H:%M}  Telegram connected")
            else:
                print(f"{datetime.now():%H:%M}  Telegram: send any message to your new bot first, then it connects")
        except Exception as err:
            print(f"{datetime.now():%H:%M}  Telegram error: {err}")


def tg(msg):
    if not TG["token"]:
        return
    if not TG["chat"]:
        tg_load()
        if not TG["chat"]:
            return
    try:
        body = json.dumps({"chat_id": TG["chat"], "text": f"[{BOT_NAME}] {msg}"[:4000]}).encode("utf-8")
        req = urllib.request.Request(f"https://api.telegram.org/bot{TG['token']}/sendMessage", data=body,
                                     headers={"Content-Type": "application/json"})
        http_post_async(f"telegram {time.time():.3f}", req, 15, None)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  Telegram send error: {err}")


# ---------------- brain status sheet (optional): brain_sheet.txt = the web-app URL of the BRAIN sheet
BRAIN_SHEET_FILE = os.path.join(FOLDER, "brain_sheet.txt")
BRAIN_SHEET = {"url": "", "last": 0, "changes": [], "dirty": True}


def brain_load():
    try:
        with open(BRAIN_FILE, encoding="utf-8") as f:
            BRAIN.update(json.load(f))
    except Exception:
        pass
    BRAIN["off"] = {k: v for k, v in BRAIN.get("off", {}).items() if "|" in k}     # v38 used script names only
    BRAIN.setdefault("since", {})
    fd = BRAIN.setdefault("force_done", {})
    for k, tag in FORCE_PAPER.items():                     # v17g: hand moves to paper, applied once
        if fd.get(k) != tag:
            BRAIN["off"][k] = int(time.time()); fd[k] = tag
            print(f"FORCE PAPER: {k} moved to paper by hand ({tag})")
    try:
        BRAIN_SHEET["url"] = open(BRAIN_SHEET_FILE, encoding="utf-8").read().strip()
    except Exception:
        pass
    tg_load()


def brain_save():
    try:
        with open(BRAIN_FILE, "w", encoding="utf-8") as f:
            json.dump(BRAIN, f)
    except Exception as err:
        print("brain save error:", err)


def brain_real_r(start_ts):
    """(name|symbol) -> [(open_ts, close_ts, R)] of this bot's finished real trades (1R = 1% of 1000$ = 10$)."""
    deals = all_deals()
    by_magic = {sc.MAGIC: sc.NAME for sc in SCRIPTS}
    pos = {}
    for d in deals:
        if d.magic in by_magic and d.entry == mt5.DEAL_ENTRY_IN and d.time >= start_ts:
            pos[d.position_id] = {"name": by_magic[d.magic], "symbol": d.symbol, "open": int(d.time), "ds": []}
    for d in deals:
        if d.position_id in pos:
            pos[d.position_id]["ds"].append(d)
    out = {}
    for p in pos.values():
        outs = [d for d in p["ds"] if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs:
            continue
        net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in p["ds"])
        out.setdefault(bkey(p["name"], p["symbol"]), []).append(
            (p["open"], int(max(d.time for d in outs)), net / (START_WALLET * RISK_PCT / 100.0)))
    return out


def brain_counted(k, start_ts):
    """Real trades that count for this script+asset now: after the bot start, the settings change and the last ON."""
    name = k.split("|")[0]
    since = max(start_ts, _changed_ts(name), int(BRAIN["since"].get(k, 0)))
    return [x for x in BRAIN_REAL.get(k, []) if x[0] >= since]


# ---------------- v40: scripts promoted by BOT_PAPER (Desktop\SHARED\graduates.json) are added automatically
import importlib as _importlib
import sys as _sys
_DESK = os.path.join(os.path.expanduser("~"), "Desktop")
GRAD_FILE = os.path.join(_DESK, "SHARED", "graduates.json")
LIB_DIR = os.path.join(_DESK, "SCRIPTS_LIB")
GRAD = {"last": 0, "done": set(), "names": set(), "typ": {}, "waiting": set()}
FORCE_PAPER = {"S19-InsideBar|JP225m": "2026-12-02"}
FORCE_PAPER.update({k: "2026-12-03-team" for k in ['S09-AsiaHunt|JP225m', 'S25-Explosion-Gold|XAUUSDm', 'S34-Explosion-TP2|USTECm', 'S25-Explosion-Gold-15m|XAUUSDm', 'S51-Keltner-15m|JP225m', 'S436-RSIDirectional|US30m', 'F7217-ADX-UK100-1h|UK100m', 'W1-Whale-Gold-0200|XAUUSDm', 'W2-Whale-Oil-1630|USOILm', 'S993-SentWith-Gold-15m|XAUUSDm', 'S1032-SentWith-BTCUSD-15m|BTCUSDm', 'S1041-FearGreed-US30-15m|US30m', 'S1055-FLWith-US30-15m|US30m', 'S1056-FLWith-USTEC-15m|USTECm', 'S1058-FLWith-HK50-15m|HK50m', 'S1013-Sentiment-XAGUSD-15m|XAGUSDm', 'S1064-FLWith-Oil-15m|USOILm', 'S34-Explosion-TP2-JP225|JP225m', 'S1042-FearGreed-USTEC-15m|USTECm']})   # v17k (Aly 3 Dec): "selected team" - scripts never tested on the 2 years go to paper here;
                                                        # they come back as soon as the main BOT lists them as proven (15 trades on 5+ days, +0.25R)   # v17g: Aly 2 Dec - moved to paper by hand (-48$ in 5 trades here); comes back only
                                                        # when its paper trades win (normal rule) AND the main BOT lists it as a proven winner
GRAD_MAIN_FIRST = True     # v17d: a paper promotion trades here only once the main BOT lists it as a proven winner
TRIAL_ALL_UNTIL = "2027-03-01"   # 01JAN_B (Aly 1 Jan 23:13): TRIAL - every BIG script trades here too (no BIG proof / small_ok wait) to test the
                                 #   day / week / month limits on many trades. Ends BY ITSELF at 00:00 Cairo on this date (before real money).
TRIAL_OFF_NUM = {("S9416", "USTECM"), ("S9418", "JP225M"), ("S9425", "XAUUSDM"), ("S9426", "XAUUSDM"), ("S9428", "USTECM"), ("S9433", "JP225M"),
                 ("S9439", "XAUUSDM"), ("S9444", "BTCUSDM"), ("S9447", "JP225M"), ("S9450", "USTECM"), ("S9453", "USTECM"), ("S9454", "USTECM"),
                 ("S9457", "JP225M"), ("S9458", "BTCUSDM")}   # 02JAN_C: SPREAD scripts = BIG lab only (02JAN_E: S9456 joins the trial team)   # 01JAN_B: off for good (unseen data)


SMALL_OFF_EXACT = {   # 02JAN_A (Aly 2 Jan 00:38): off for good here, exact name + asset - BIG REMOVED_31DEC (failed the 6-year test / losing sentiment)
                     #   (BIG only marked them off on their next signal, so the TRIAL could still trade them here) + 4 that lose in BIG AND fail the strict 2y/6y test.
    ("S101-Gaussian-15m", "JP225m"),
    ("S1012-Sentiment-BTCUSD-15m", "BTCUSDm"),
    ("S103-McGinley-US30-15m", "US30m"),
    ("S1032-SentWith-BTCUSD-15m", "BTCUSDm"),
    ("S1042-FearGreed-USTEC-15m", "USTECm"),
    ("S1051-FLSent-US30-15m", "US30m"),
    ("S152-RVI-DE-2h", "DE30m"),
    ("S152-RVI-MIRROR-BTCUSD-P15", "BTCUSDm"),
    ("S165-VolSTAI-Gold-10m", "XAUUSDm"),
    ("S170-BBBreakoutOsc-10m", "JP225m"),
    ("S174-TRAMA-15m", "BTCUSDm"),
    ("S184-ADXBreakout-Gold-1h", "XAUUSDm"),
    ("S188-MLMI-10m", "XAUUSDm"),
    ("S192-cRSI-BTC-4h", "BTCUSDm"),
    ("S196-Ichimoku-JP-15m", "JP225m"),
    ("S305-VWAPPullback-EU-15m", "EURUSDm"),
    ("S428-TrendTrigger-BTC-1h", "BTCUSDm"),
    ("S429-TrendCont-DE-45m", "DE30m"),
    ("S436-RSIDirectional", "US30m"),
    ("S438-ReversalSignals-BTC-2h", "BTCUSDm"),
    ("S68-SupertrendBreak-10m", "JP225m"),
    ("S801-MomExplosion-US30-15m", "US30m"),
    ("S8803-VPFade-PrevDay-tp1.5-XAGUSD-P15", "XAGUSDm"),
    ("S8841-VPBreakPD-H4-XAUUSD-P15", "XAUUSDm"),
    ("S8843-DonchDay80-H4-JP225-P15", "JP225m"),
    ("S8844-ORB-US30-H2-BTCUSD-P15", "BTCUSDm"),
    ("S8845-KeltnerMomo-H4-XAUUSD-P15", "XAUUSDm"),
    ("S8846-TrendDayPull-H4-USTEC-P15", "USTECm"),
    ("S8853-KeltnerJP-2h-H4-JP225-P15", "JP225m"),
    ("S8854-KeltnerUS30-1h-H4-US30-P15", "US30m"),
    ("S8855-MavWGold-H4-XAUUSD-P15", "XAUUSDm"),
    ("S9012-FastRSITREND-4-T15-XAUUSD-P15", "XAUUSDm"),
    ("S9022-FastBBBRK-2-T15-MIRROR-BTCUSD-P15", "BTCUSDm"),
    ("S9039-FastCCI-3-T15-MIRROR-XAUUSD-P15", "XAUUSDm"),
    ("S9041-FastWILLR-1-T15-MIRROR-USTEC-P15", "USTECm"),
    ("S9042-FastWILLR-2-T15-MIRROR-USTEC-P15", "USTECm"),
    ("S9062-FastTHREE-3-T15-XAGUSD-P15", "XAGUSDm"),
    ("S935-ORBSpy-BTC-15m", "BTCUSDm"),
    ("S9368-BDG-S8620-US30", "US30m"),
    ("S9369-BDG-S8620-USTEC", "USTECm"),
    ("S9371-BDG-S8620-JP225", "JP225m"),
    ("S9376-BDG-S196-JP225", "JP225m"),
    ("S9377-BDG-S96-USTEC", "USTECm"),
    ("S9406-KMomo-USTEC-Asia-USTEC-P15", "USTECm"),
    ("S9407-VPBreak-BTC-BTCUSD-P15", "BTCUSDm"),
    ("S9409-DonchVol-Gold-Morning-XAUUSD-P15", "XAUUSDm"),
    ("S9413-Squeeze-JP225-Day-JP225-P15", "JP225m"),
    ("S9422-IBS-USTEC-Slow-USTEC-P15", "USTECm"),
    ("S9424-TDPull-DE30-Slow-DE30-P15", "DE30m"),
    ("S9427-OBVLead-Gold-Slow-XAUUSD-P15", "XAUUSDm"),
    ("S9429-RSIRegime-BTC-Europe-BTCUSD-P15", "BTCUSDm"),
    ("S97-MavilimW-USTEC-1h", "USTECm"),
    ("S99-HullSuite-BTC-2h", "BTCUSDm"),
    ("S96-TrendMagic-1h", "USTECm"), ("S401-Strategy001-BTC-45m", "BTCUSDm"), ("S88-STC-DE-2h", "DE30m"), ("S916-NYMAStop-Gold-15m", "XAUUSDm"),
}


def trial_all():
    """01JAN_B: True until TRIAL_ALL_UNTIL (Cairo date)."""
    try:
        return str(_cairo_date(time.time())) < TRIAL_ALL_UNTIL
    except Exception:
        return False


TRIAL_KEEP = {("S9432", "USTECM"), ("S9434", "XAUUSDM"), ("S9436", "JP225M"), ("S9438", "XAUUSDM"), ("S9440", "XAUUSDM"),
              ("S9441", "US30M"), ("S9442", "BTCUSDM"), ("S9445", "US30M"), ("S9449", "US30M"), ("S9452", "BTCUSDM"),
              ("S9455", "USTECM"), ("S9459", "US500M"), ("S9460", "JP225M"), ("S9461", "DE30M"),
              ("S9456", "USTECM"), ("S9462", "BTCUSDM")}   # 02JAN_E (Aly 16:55): S9456 passes all 3 tests at the REAL cost; S9462 new passer
# 02JAN_D (Aly 2 Jan 02:05): TRIAL TEAM = only the 14 scripts that pass the new test (real cost + 2y + 6y + unseen 2016-20;
#   US30 ones 2y + 6y, no unseen data exists). Everyone else stays in the BIG lab only. New passers (S9462+) join the normal way.
TRIAL_NEW_FROM = 9462


def trial_keep(name, sym):
    return (str(name).split("-")[0].upper(), str(sym).upper()) in TRIAL_KEEP


def trial_new(name):
    try:
        return int(str(name).split("-")[0].upper().lstrip("SF")) >= TRIAL_NEW_FROM and str(name).upper().startswith("S")
    except Exception:
        return False


def trial_off(name, sym):
    """01JAN_B: the 12 scripts that lose on the unseen 2016-2020 data never trade here."""
    return ((str(name).split("-")[0].upper(), str(sym).upper()) in TRIAL_OFF_NUM
            or (str(name), str(sym)) in SMALL_OFF_EXACT)       # 02JAN_A
GRAD_NEW_X, GRAD_NEW_TRADES = 0.5, 8
GRAD_SESSIONS = [(0, 9), (9, 15), (15, 23), (23, 24)]      # v42: Cairo sessions ASIA / LONDON / US / LATE           # first 8 real trades of a promoted script: half lot


FORCE_REAL_TAG = "2026-12-11-real"
FORCE_REAL = {}       # 16DEC_A (Aly 16 Dec): emptied - only BIG-proven scripts trade here (was 10 scripts added by hand on 11 Dec)
for _k in FORCE_REAL:
    FORCE_PAPER.pop(_k, None)

TESTED_FILE = os.path.join(_DESK, "SHARED", "tested.json")   # 11DEC_D: BOT_PAPER copies it from GitHub every hour
TESTED = {"t": 0, "items": []}


def is_tested(name, sym):
    """11DEC_D: True if script+asset passed the 2-year test (tested.json, matched by S/F-number + asset, like BOT_PAPER). Mirrors never."""
    if "MIRROR" in str(name).upper():
        return False
    if time.time() - TESTED["t"] > 300:
        TESTED["t"] = time.time()
        try:
            with open(TESTED_FILE, encoding="utf-8") as f:
                TESTED["items"] = json.load(f).get("items", [])
        except Exception:
            pass                                          # keep the last good list
    num = re.match(r"([SF]\d+)", str(name))
    num = num.group(1) if num else str(name)
    for it in TESTED["items"]:
        n2 = re.match(r"([SF]\d+)", str(it.get("name", "")))
        if n2 and n2.group(1) == num and str(it.get("asset", "")) in (sym, ""):
            return True
    return False


def full_lot_key(name, sym):
    """11DEC_D: FORCE_REAL or 2-year tested -> joins at once, full lot."""
    return bkey(name, sym) in FORCE_REAL or is_tested(name, sym)


RF_FOLLOW = ("DAYDIR", "CHOP", "OPPOSITE", "AFTERNEWS", "ASIAIDX", "SOFT20", "WIN30",   # 15DEC_A: rules that follow the BIG bot
             "IMMUNE", "CROWD80", "AFTER16", "BRAKE", "RUBBER",                           # 16DEC_A
             "ASSET3", "HOT2")                                                             # 22DEC_A: start ON (LIVE in BIG), OFF if BIG's brain shadows them: start OFF, ON when BIG proves them
RF_START_OFF = ("IMMUNE", "CROWD80", "AFTER16", "BRAKE", "RUBBER")                 # 17DEC_C: + RUBBER
RF_BIG_FILE = os.path.join(_DESK, "SHARED", "rules_BOT.json")
RF_STATE_FILE = os.path.join(FOLDER, "rules_follow.json")
RF_LOG = os.path.join(FOLDER, "rules_follow.csv")
RF_MAX_AGE = 3 * 3600                      # the BIG file must be fresh (BIG writes it every hour)
RFS = {"t": 0, "on": None}


RF_PIN_OFF = ("WIN30",)   # 31DEC_G (Aly 31 Dec): WIN30 cancelled for good
RF_PIN_ON = ("OPPOSITE", "DAYDIR", "CHOP", "AFTERNEWS", "SOFT20", "ASSET3")   # 28DEC_B (Aly): protection rules ALWAYS ON here -
                                                                             # SMALL trades little, BIG's many trades must not switch them off


def rf_on(rule):
    """15DEC_A: is this rule ON in the SMALL bot? (all ON until the BIG bot's brain says otherwise; 28DEC_B: RF_PIN_ON always ON)"""
    if rule in RF_PIN_ON:
        return True
    if rule in RF_PIN_OFF:                                    # 31DEC_G (Aly): cancelled rules, never ON here
        return False
    rules_follow_update()
    return (RFS["on"] or {}).get(rule, True)


def rules_follow_update():
    """15DEC_A: at most once a minute - follow the BIG bot's rules brain (SHADOW there -> OFF here, proven there -> ON here)."""
    now = time.time()
    if RFS["on"] is not None and now - RFS["t"] < 60:
        return
    RFS["t"] = now
    if RFS["on"] is None:
        try:
            with open(RF_STATE_FILE, encoding="utf-8") as f:
                RFS["on"] = {k: bool(v) for k, v in json.load(f).items() if k in RF_FOLLOW}
        except Exception:
            RFS["on"] = {}
        for r in RF_FOLLOW:
            RFS["on"].setdefault(r, r not in RF_START_OFF)
    try:
        with open(RF_BIG_FILE, encoding="utf-8") as f:
            big = json.load(f)
    except Exception:
        return                                             # no BIG file -> keep what we have
    ts = big.get("updated_ts")
    if not ts or now - float(ts) > RF_MAX_AGE:
        return                                             # old BIG file (BIG stopped?) -> change nothing
    ready = {(x.get("rule") if isinstance(x, dict) else x) for x in big.get("ready_for_group", [])}   # 16DEC_A FIX: BIG writes dicts
    mode, pinned = big.get("mode", {}), set(big.get("pinned", []))
    changed = []
    for r in RF_FOLLOW:
        if r in pinned or r not in mode or r in RF_PIN_ON:   # 28DEC_B: always-ON rules never switch (no false phone message)
            continue
        if RFS["on"][r] and mode[r] == "SHADOW":
            RFS["on"][r] = False
            changed.append((r, "OFF", "the BIG bot's rules brain switched it to SHADOW (losing there)"))
        elif not RFS["on"][r] and r in ready:
            RFS["on"][r] = True
            changed.append((r, "ON", "LIVE in the BIG bot 7+ days and still saving $"))
    if changed:
        try:
            with open(RF_STATE_FILE + ".tmp", "w", encoding="utf-8") as f:
                json.dump(RFS["on"], f)
            os.replace(RF_STATE_FILE + ".tmp", RF_STATE_FILE)
        except Exception as err:
            print(f"{datetime.now():%H:%M}  rules follow save error: {err}")
        for r, st, why in changed:
            print(f"{datetime.now():%H:%M}  *** RULE {r} -> {st} here ({why})")
            try:
                write_csv(RF_LOG, ["time", "rule", "now", "why"], [f"{datetime.now():%Y-%m-%d %H:%M}", r, st, why])
                tg(f"SMALL BOT: rule {r} -> {st} ({why})")
            except Exception:
                pass


# ---------------- 16DEC_A (Aly 16 Dec): SMALL FOLLOWS BIG - proven scripts, bad day, guards, and 4 rules that start OFF
BIGP = {"t": 0, "keys": None, "lot": {}}


def big_proven(name, sym):
    """16DEC_A: True while the BIG bot lists this script+asset as proven (brain_BOT.json "big"). Last good list kept if the file can't be read."""
    if time.time() - BIGP["t"] > 60:
        BIGP["t"] = time.time()
        try:
            with open(_shared_path(SHARED_OTHER), encoding="utf-8") as f:
                o = json.load(f)
            new = {bkey(b.get("name", ""), b.get("symbol", "")) for b in o.get("big", [])}
            BIGP["lot"] = {bkey(b.get("name", ""), b.get("symbol", "")): float(b["lotx"]) for b in o.get("big", []) if "lotx" in b}   # 17DEC_B
            old = BIGP["keys"]
            BIGP["keys"] = new
            if old != new:
                BRAIN_SHEET["dirty"] = True                # 16DEC_B: BRAIN sheet / BOT Matrix show what really runs
            if old is not None and old != new:             # 16DEC_B: log who comes in / goes out (not on the first read)
                mine = {bkey(sc.NAME, s_) for sc in SCRIPTS if sc.NAME not in GUARD["names"] for s_ in script_symbols(sc)}
                for k in sorted((new ^ old) & mine):
                    if time.time() - int(BRAIN["since"].get(k, 0)) < 300:
                        continue                           # just added from BIG - already logged as NEW REAL
                    rs = [x[2] for x in brain_counted(k, BRAIN.get("start_ts", 0))]
                    _log_change(k, "REAL (proven in BIG)" if k in new else "OFF here (not proven in BIG any more)", len(rs),
                                (sum(rs) / len(rs)) if rs else 0.0, "follows the BIG bot (brain_BOT.json)")
        except Exception as err:
            print(f"{datetime.now():%H:%M}  BIG proven list error: {err}")
    return BIGP["keys"] is not None and bkey(name, sym) in BIGP["keys"]


SMALL_OK_FILE = os.path.join(_DESK, "SHARED", "small_ok.json")   # 17DEC_D: scripts that passed the 2-year test (GitHub, copied by PAPER)
SOK = {"t": 0, "items": None, "keep": set(), "told": False, "rep": [], "allh": set()}   # 23DEC_A: "rep" = (old S-number, asset or "", new name)


def _sok_key(name, sym):
    return (str(name).split("-")[0].upper(), str(sym).upper())


def small_ok(name, sym):
    """17DEC_D (Aly): a BIG-proven script joins here only if it passed the 2-year test (small_ok.json).
    Scripts that were here before 17 Dec ("keep") stay - the brain judges them. MIRROR variants need their own exact entry."""
    if time.time() - SOK["t"] > 300:
        SOK["t"] = time.time()
        try:
            with open(SMALL_OK_FILE, encoding="utf-8") as f:
                d = json.load(f)
            SOK["items"] = [(str(x.get("name", "")), str(x.get("asset", ""))) for x in d.get("items", [])]
            SOK["keep"] = {(str(x.get("name", "")), str(x.get("asset", "")).upper()) for x in d.get("keep", [])}
            _rep = []                                                    # 23DEC_A (Aly): fixed version replaces the old script
            for x in d.get("items", []):
                for old in (x.get("replaces") if isinstance(x.get("replaces"), list) else [x.get("replaces")]):
                    if old:
                        _rep.append((str(old).split("-")[0].upper(), str(x.get("replaces_asset", "") or "").upper(), str(x.get("name", ""))))
            SOK["rep"] = _rep
            SOK["allh"] = {_sok_key(x.get("name", ""), x.get("asset", "")) for x in d.get("items", []) if x.get("all_hours") is True}   # 31DEC_B
        except Exception:
            if not SOK["told"]:
                SOK["told"] = True
                print(f"{datetime.now():%H:%M}  small_ok.json not found yet - only the scripts kept from before 17 Dec trade here")
    if (str(name), str(sym).upper()) in SOK["keep"] or (str(name), str(sym).upper()) in KEEP_17DEC:
        return True
    if not SOK["items"]:
        return False
    k = _sok_key(name, sym)
    for n2, a2 in SOK["items"]:
        if _sok_key(n2, a2) == k and (("MIRROR" in str(name).upper()) == ("MIRROR" in n2.upper())):
            return True
    return False


def all_hours_ok(name, sym):
    """31DEC_B (Aly 31 Dec): HOURS PASS - small_ok.json item with "all_hours": true may open in the quiet (12-16) and NIGHT (20-24)
    hours too. Only for scripts whose closed-hours trades win on Exness 6 years and 2025-26. MIRROR never."""
    small_ok("S0", "")
    return "MIRROR" not in str(name).upper() and _sok_key(name, sym) in SOK.get("allh", set())


def replaced_by(name, sym):
    """23DEC_A (Aly): small_ok.json item with "replaces": "<old NAME>" -> the old script never trades here again
    (refused before paper too, so the comeback rule can never bring it back). Matched by S/F-number (+ asset if given)."""
    small_ok("S0", "")                                       # refreshes SOK every 5 min
    num = str(name).split("-")[0].upper()
    for old, asset, new in SOK.get("rep", []):
        if old == num and (not asset or asset == str(sym).upper()):
            return new or "a fixed version"
    return None


KEEP_17DEC = {("S25-Explosion-Gold", "XAUUSDM"), ("S34-Explosion-TP2", "USTECM"), ("S51-Keltner-15m", "JP225M"), ("S188-MLMI-10m", "XAUUSDM")}


BADDAY_BIG_FILE = os.path.join(_DESK, "SHARED", "badday_BOT.json")
BADB = {"t": 0, "date": "", "losers": 0}


def big_badday():
    """16DEC_A: True when the BIG bot wrote today's date (Cairo) to badday_BOT.json (= BIG has 4+ losers today)."""
    if time.time() - BADB["t"] > 30:
        BADB["t"] = time.time()
        try:
            with open(BADDAY_BIG_FILE, encoding="utf-8") as f:
                d = json.load(f)
            BADB["date"] = str(d.get("date"))
            BADB["losers"] = int(d.get("losers", 0))
        except Exception:
            BADB["date"] = ""
    return BADB["date"] == str(_cairo_date(time.time()))   # 17DEC_A FIX: compared every call - never yesterday's bad day after 00:00


GUARDS_BIG_JUDGE = os.path.join(_DESK, "SHARED", "guards_BOT.json")
GJS = {"t": 0, "proven": [], "big_off": set(), "own_off": set(), "own_t": 0, "told": set()}
GJ_N = 8


def guards_follow_read():
    """16DEC_A: proven / OFF guards from the BIG bot's guard judge (every 5 min)."""
    if time.time() - GJS["t"] < 300:
        return
    GJS["t"] = time.time()
    try:
        with open(GUARDS_BIG_JUDGE, encoding="utf-8") as f:
            d = json.load(f)
        GJS["proven"] = [it for it in d.get("proven", []) if isinstance(it, dict)]
        GJS["big_off"] = set(d.get("off", []))
    except Exception:
        pass


def guard_own_judge():
    """16DEC_A: a guard whose last 8 real trades HERE average <= 0 is OFF here (every 10 min)."""
    if time.time() - GJS["own_t"] < 600 or not GUARD["names"]:
        return
    GJS["own_t"] = time.time()
    gm = {sc.MAGIC: sc.NAME for sc in SCRIPTS if sc.NAME in GUARD["names"]}
    deals = all_deals()
    ins = {d.position_id: d.magic for d in deals if d.magic in gm and d.entry == mt5.DEAL_ENTRY_IN}
    pos = {}
    for d in deals:
        if d.position_id in ins:
            pos.setdefault(d.position_id, []).append(d)
    res = {}
    for pid, ds in pos.items():
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs:
            res.setdefault(ins[pid], []).append((max(d.time for d in outs), sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds)))
    off = set()
    for m, rows in res.items():
        rs = [x for _, x in sorted(rows)]
        if len(rs) >= GJ_N and sum(rs[-GJ_N:]) <= 0:
            off.add(gm[m])
    GJS["own_off"] = off


def guard_off_why(name):
    guards_follow_read()
    if name in GJS["big_off"]:
        return "GUARD OFF - losing in the BIG bot (guard judge)"
    if name in GJS["own_off"]:
        return f"GUARD OFF - its last {GJ_N} real trades here lost"
    return None


# smart AFTER16 (same as BIG 52z13)
_A16 = {"round": -1, "val": {}}


def after16_ok(magic):
    """16DEC_A smart AFTER16: True when this script's last 10 REAL trades here opened 16:00-24:00 Cairo average a profit."""
    if _A16["round"] != ROUND["n"]:
        _A16["round"], _A16["val"] = ROUND["n"], {}
    if magic in _A16["val"]:
        return _A16["val"][magic]
    deals = all_deals()
    opens = {}
    for d in deals:
        if d.magic == magic and d.entry == mt5.DEAL_ENTRY_IN:
            h = (datetime.fromtimestamp(d.time, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(d.time)).hour
            if h >= 16:
                opens[d.position_id] = d.time
    res = []
    for pid, t_in in opens.items():
        pd_ = [d for d in deals if d.position_id == pid]
        outs = [d for d in pd_ if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs:
            res.append((t_in, sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pd_)))
    res.sort()
    last = [x[1] for x in res[-10:]]
    ok = len(last) >= 10 and sum(last) / len(last) > 0
    _A16["val"][magic] = ok
    return ok


# CROWD80 (same as BIG 52z13)
CROWD_MIN = 80.0
_CROWD = {"t": 0.0, "val": {}}
_CROWD_FILES = (("my", os.path.join(_DESK, "SENTIMENT", "sentiment.csv")),
                ("fl", os.path.join(_DESK, "SENTIMENT", "finlogix.csv")))
_CROWD_FL = {"US30": "DJ30", "USTEC": "NAS100", "USOIL": "USWTI", "US500": "SP500", "DE30": "GER40"}


def _crowd_refresh():
    if time.time() - _CROWD["t"] < 300:
        return
    _CROWD["t"] = time.time()
    val = {}
    for src, path in _CROWD_FILES:
        d = {}
        try:
            with open(path, "rb") as f:
                f.seek(0, 2)
                size = f.tell()
                f.seek(max(0, size - 400000))
                lines = f.read().decode("utf-8", "ignore").splitlines()[1:]
            for ln in lines:
                c = ln.split(",")
                if len(c) < 3:
                    continue
                try:
                    ts = datetime.strptime(c[0].strip(), "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc).timestamp()
                    d[c[1].strip().upper()] = (ts, float(c[2]))
                except Exception:
                    continue
        except Exception:
            pass
        val[src] = d
    _CROWD["val"] = val


def crowd_long_pct(symbol):
    _crowd_refresh()
    a = symbol[:-1] if symbol.endswith("m") else symbol
    a = a.upper()
    for src, key in (("my", a), ("fl", _CROWD_FL.get(a, a))):
        v = _CROWD["val"].get(src, {}).get(key)
        if v and time.time() - v[0] <= 3600:
            return v[1]
    return None


def same_risk_open(symbol, side):
    """16DEC_A BRAKE: normal trades open now in the same RISK direction (gold / silver buy = risk-off)."""
    def rdir(sym, buy):
        s_ = 1 if buy else -1
        return -s_ if str(sym).upper().startswith(("XAU", "XAG")) else s_
    me = rdir(symbol, side == "BUY")
    return sum(1 for p in (mt5.positions_get() or [])
               if p.magic != 0 and p.magic not in GUARD["magics"] and rdir(p.symbol, p.type == mt5.POSITION_TYPE_BUY) == me)


IMMUNE_ON = False   # 31DEC_A (Aly 31 Dec): IMMUNE off for good in SMALL - Exness test on its 6 scripts: no skill, cost winners in 2025-26
IMMUNE_SKIP = ("S25-Explosion-Gold", "S188-MLMI-10m")   # 28DEC_E (Aly 28 Dec): SMALL's 2 gold scripts never refused by IMMUNE - it refused
                                                         # S25 gold 7 times 21-28 Dec: 4 would win, 1 lose, 2 open (gold got no trades here)
# IMMUNE - the BIG bot's memory, read only (Desktop\BOT\immune_seed.csv + immune_live.json, reloaded every hour)
IMM_DIR = os.path.join(_DESK, "BOT")
IMM_COLS = ["same_dir", "opp_dir", "same_asset_30", "opp_asset", "open_total", "day_closed_R", "day_best_R", "giveback_R",
            "day_losers", "day_trades", "script_last5", "asset_last10", "hour", "weekday", "hrs_after_news", "news_today"]
IMM_K, IMM_TH = 100, -0.1
IMM = {"t": 0, "ok": False, "X": None, "R": None, "mu": None, "sd": None}
_RISK_ON_BUY = ("US30", "USTEC", "US500", "DE30", "UK100", "JP225", "HK50", "BTC", "ETH", "USOIL", "UKOIL", "AUS200", "STOXX50", "FR40")


def imm_load():
    if time.time() - IMM["t"] < 3600:
        return
    IMM["t"] = time.time()
    try:
        import numpy as np
        rows = []
        with open(os.path.join(IMM_DIR, "immune_seed.csv"), encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rows.append([float(r[c]) for c in IMM_COLS] + [float(r["R"])])
        seed = np.array(rows, dtype=float)
        mu = seed[:, :-1].mean(0)
        sd = seed[:, :-1].std(0)
        sd[sd == 0] = 1.0
        live = []
        try:
            with open(os.path.join(IMM_DIR, "immune_live.json"), encoding="utf-8") as f:
                live = json.load(f).get("live", [])
        except Exception:
            pass
        allr = np.vstack([seed] + ([np.array(live, dtype=float)] if live else []))
        IMM.update({"X": (allr[:, :-1] - mu) / sd, "R": allr[:, -1], "mu": mu, "sd": sd, "ok": True})
    except Exception as err:
        if IMM["ok"] is False:
            print(f"{datetime.now():%H:%M}  IMMUNE (BIG memory) not loaded: {str(err)[:80]}")


def _risk_dir(symbol, side):
    s_ = symbol.upper()[:-1] if symbol.upper().endswith("M") else symbol.upper()
    d = 1 if side == "BUY" else -1
    if s_.startswith(_RISK_ON_BUY):
        return d
    if len(s_) >= 6 and s_[:6].isalpha():
        if s_[:3] == "USD":
            return d
        if s_[3:6] == "USD":
            return -d
    return None


def imm_score_now(script, symbol, sig):
    """16DEC_A: average R of the 100 most similar past trades in the BIG bot's memory (None = not available)."""
    imm_load()
    if not IMM["ok"]:
        return None
    import numpy as np
    now = time.time()
    unit = START_WALLET * RISK_PCT / 100.0 * acct_factor()
    me = _risk_dir(symbol, sig["side"])
    side = 0 if sig["side"] == "BUY" else 1
    same_c, opp_dir, same30, opp_asset, total = {}, 0, 0, 0, 0
    for p in mt5.positions_get() or []:
        if p.magic == 0 or p.magic in GUARD["magics"]:
            continue
        total += 1
        d = _risk_dir(p.symbol, "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL")
        if me is not None and d == me:
            same_c[p.symbol] = same_c.get(p.symbol, 0) + 1
        elif me is not None and d == -me:
            opp_dir += 1
        if p.symbol == symbol:
            if p.type == side and now - p.time >= 1800:
                same30 += 1
            elif p.type != side:
                opp_asset += 1
    same_dir = sum(min(2, v) for v in same_c.values())
    today = _cairo_date(now)
    deals = all_deals()
    ins = {d.position_id: (d.magic, d.symbol) for d in deals if d.magic != 0 and d.magic not in GUARD["magics"] and d.entry == mt5.DEAL_ENTRY_IN}
    pos = {}
    for d in deals:
        if d.position_id in ins:
            pos.setdefault(d.position_id, []).append(d)
    closed = []
    for pid, ds in pos.items():
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs:
            closed.append((max(d.time for d in outs), ins[pid][0], ins[pid][1],
                           sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds) / unit))
    closed.sort()
    day = [r for t, m, sy, r in closed if _cairo_date(t) == today]
    cum = np.cumsum(day) if day else np.array([0.0])
    mine = [r for t, m, sy, r in closed if m == script.MAGIC and sy == symbol][-5:]
    aset = [r for t, m, sy, r in closed if sy == symbol][-10:]
    c = datetime.now(CAIRO) if CAIRO is not None else datetime.now()
    usd = [et for et, cur in (NEWS.get("events") or []) if cur == "USD"]
    past = [et for et in usd if et <= now]
    hrs = min(24.0, (now - max(past)) / 3600.0) if past and now - max(past) < 86400 else 24.0
    news_today = float(any(int(et // 86400) == int(now // 86400) for et in usd))
    f = [float(same_dir), float(opp_dir), float(same30), float(opp_asset), float(total), float(cum[-1]),
         float(max(0.0, cum.max())), float(max(0.0, cum.max()) - cum[-1]), float(sum(1 for x in day if x < 0)),
         float(len(day)), float(np.mean(mine)) if mine else 0.0, float(np.mean(aset)) if aset else 0.0,
         float(c.hour), float(datetime.utcfromtimestamp(now).weekday()), float(hrs), news_today]
    z = (np.asarray(f, float) - IMM["mu"]) / IMM["sd"]
    dist = ((IMM["X"] - z) ** 2).sum(1)
    k = min(IMM_K, len(dist))
    idx = np.argpartition(dist, k - 1)[:k]
    return float(IMM["R"][idx].mean())


def force_real_apply(states):
    """11DEC_C: once per tag - switch the FORCE_REAL scripts ON here (out of paper) and add the ones this bot does not run yet."""
    fd = BRAIN.setdefault("force_done", {})
    added = BRAIN.setdefault("shared_added", {})
    changed = False
    for k, hours in FORCE_REAL.items():
        name, sym = k.split("|", 1)
        if fd.get(k) == FORCE_REAL_TAG and (k in added or any(sc.NAME == name and sym in script_symbols(sc) for sc in SCRIPTS)):
            continue
        if not any(sc.NAME == name and sym in script_symbols(sc) for sc in SCRIPTS):
            if name.startswith("S9065"):
                continue                                  # paper graduate: loaded by load_graduates (FORCE_REAL skips the main-first wait)
            it = {"name": name, "symbol": sym, "n": 0, "avg": 0.0, "hours": hours, "cond": []}
            try:
                if not _add_shared_winner(it, states, 0, 0.0):
                    if fd.get(k) != "missing":
                        fd[k] = "missing"
                        print(f"{datetime.now():%H:%M}  FORCE REAL {k}: this bot has no code for it - skipped")
                    continue
                added[k] = it
                GRAD["names"].discard(name)               # full lot (not the 0.5x first-8-trades stage)
                changed = True
            except Exception as err:
                print(f"{datetime.now():%H:%M}  FORCE REAL {k} could not be added: {err}")
                continue
        if fd.get(k) != FORCE_REAL_TAG:
            fd[k] = FORCE_REAL_TAG
            BRAIN["off"].pop(k, None)
            BRAIN["since"][k] = int(time.time())
            _log_change(k, "ON (real)", 0, 0.0, "back here by hand (winning short script in the BIG bot, full lot)")
            print(f"FORCE REAL: {k} ON here (full lot)")
            changed = True
    if changed:
        brain_save()
        BRAIN_SHEET["dirty"] = True


def load_graduates(states):
    if time.time() - GRAD["last"] < 60:
        return
    GRAD["last"] = time.time()
    try:
        with open(GRAD_FILE, encoding="utf-8") as f:
            gdata = json.load(f)
        items = gdata.get("items", [])
    except Exception:
        return
    gone = BRAIN.setdefault("grad_removed", {})              # v45: taken back by BOT_PAPER -> OFF for good
    for it in gdata.get("removed", []):
        k = bkey(it.get("name", ""), it.get("symbol", ""))
        if k in gone:
            continue
        gone[k] = int(time.time())
        if any(sc.NAME == it.get("name") for sc in SCRIPTS) and k not in BRAIN["off"]:
            BRAIN["off"][k] = int(time.time())
            _log_change(k, "OFF (removed)", 0, 0.0, "taken back by BOT_PAPER: " + str(it.get("why", ""))[:60])
            brain_save()
    items = [it for it in items if bkey(it.get("name", ""), it.get("symbol", "")) not in gone]
    items = [it for it in items if not any(w in str(it.get("name", "")).lower() for w in ("always", "random"))]  # baseline scripts never trade real
    magics = {sc.MAGIC for sc in SCRIPTS}
    proven = None
    if GRAD_MAIN_FIRST and not trial_all():                        # v17d: main BOT first; 01JAN_B: TRIAL - everyone joins at once
        try:
            with open(_shared_path(SHARED_OTHER), encoding="utf-8") as f:
                proven = {bkey(b.get("name", ""), b.get("symbol", "")) for b in json.load(f).get("big", [])}
        except Exception:
            proven = set()                                         # no main-BOT file -> nobody joins yet
    for it in items:
        name = it.get("name")
        if name and it.get("typ_min") is not None:                 # 26 Nov: typical paper trade length -> day rules (DAYDIR / CHOP)
            GRAD["typ"][name] = float(it["typ_min"])
        if not name or name in GRAD["done"]:
            continue
        if proven is not None and bkey(name, it.get("symbol", "")) not in proven:   # 16DEC_A: everyone waits for the BIG bot (tested ones too)
            if name not in GRAD["waiting"]:
                GRAD["waiting"].add(name)
                print(f"{datetime.now():%H:%M}  promoted script {name} {it.get('symbol', '')}: waits - must prove itself in the main BOT first")
            continue
        GRAD["done"].add(name)
        if any(sc.NAME == name for sc in SCRIPTS):
            if not full_lot_key(name, it.get("symbol", "")):  # 11DEC_D: tested ones keep full lot
                GRAD["names"].add(name)
            continue
        try:
            if LIB_DIR not in _sys.path:
                _sys.path.append(LIB_DIR)
            mod = _importlib.import_module(it["mod"])
            magic = int(it["magic"])
            if magic in magics:
                raise RuntimeError(f"magic {magic} already used")
            sc = tv_adapter.TVScript(mod, name, magic, it.get("tf", "M15"), sl_x=float(it.get("sl_x", 1.0)))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  promoted script {name} could not be loaded: {err}")
            continue
        sym = it["symbol"]
        if sym not in SYMBOLS:
            SYMBOLS.append(sym)
        mt5.symbol_select(sym, True)
        blocked = {tuple(b) for b in it.get("blocked_sessions", [])}            # v42: losing Cairo sessions on paper
        hours = [h for h in GRAD_SESSIONS if h not in blocked] or [(0, 24)]
        PLAN[name] = {"assets": [sym], "hours": hours, "cond": []}
        SCRIPTS.append(sc)
        states[(name, sym)] = {}
        full = full_lot_key(name, sym)
        if not full:                                      # 11DEC_C: forced ones trade full lot; 11DEC_D: 2-year tested ones too
            GRAD["names"].add(name)
        k = bkey(name, sym)
        if k not in BRAIN["since"]:                       # v44: only the first time (a restart keeps its history)
            BRAIN["since"][k] = int(time.time())
            _log_change(k, "NEW REAL (2-year tested, full lot)" if full else "NEW REAL (from paper, 0.5x lot)", int(it.get("paper_trades", 0)),
                        float(it.get("paper_avg", 0.0)), "passed the 2-year test - at once, full lot" if full else "promoted by BOT_PAPER")
            if full:
                print(f"TESTED: {k} ON here at once (2-year tested, full lot)")


RUBBER_K, RUBBER_MIN, RUBBER_X = 1.5, 30, 1.5     # 17DEC_C: same as BIG 52z14


def rubber_move(symbol):
    """17DEC_C: last-30-minute move in units of a normal 30-minute move (closed 1-minute candles, last 600 minutes) - same as BIG."""
    r = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M1, 1, 631)
    if r is None or len(r) < 631:
        return None
    c = [float(x) for x in r["close"]]
    tail = c[-601:]
    norm = sum(abs(tail[i] - tail[i - 1]) for i in range(1, len(tail))) / 600.0 * math.sqrt(RUBBER_MIN)
    if not norm > 0:
        return None
    return (c[-1] - c[-1 - RUBBER_MIN]) / norm


def lot_x_here(name, symbol):
    """17DEC_B (Aly): the lot here follows the BIG bot's proof - a script at 1.5x in BIG is 1.5x here, 1x there = 1x here
    (no 8-trade half lot, no waiting for 20 trades here). Falls back to this bot's own count if BIG sent no lot (old BIG)."""
    big_proven(name, symbol)
    k = bkey(name, symbol)
    if k in BIGP["lot"]:
        return max(1.0, min(BRAIN_BIG_X, BIGP["lot"][k]))
    if trial_all() and trial_keep(name, symbol):           # 01JAN_B/02JAN_D: the trial team trades the normal lot (no half-lot start)
        return max(1.0, brain_lot_x(name, symbol))
    return brain_lot_x(name, symbol)


def brain_lot_x(name, symbol):
    rs = [x[2] for x in brain_counted(bkey(name, symbol), BRAIN.get("start_ts", 0))]
    if name in GRAD["names"] and len(rs) < GRAD_NEW_TRADES and not full_lot_key(name, symbol):   # 15DEC_A: FORCE_REAL / tested = full lot
        return GRAD_NEW_X
    if len(rs) >= BRAIN_BIG_TRADES and sum(rs) / len(rs) >= BRAIN_BIG_AVG:
        return BRAIN_BIG_X
    if len(rs) >= SLOW_BIG_TRADES and sum(rs) / len(rs) >= SLOW_BIG_AVG:     # v17l: slow script (< 2 real trades a week) -> 1.5x after 10 trades
        cnt = brain_counted(bkey(name, symbol), BRAIN.get("start_ts", 0))
        weeks = (time.time() - min(x[0] for x in cnt)) / 604800.0
        if weeks >= 1.0 and len(cnt) / weeks < SLOW_BIG_PER_WEEK:
            return BRAIN_BIG_X
    return 1.0


def brain_paper_open(script, symbol, sig):
    k = bkey(script.NAME, symbol)
    for p in BRAIN["paper"]:
        if not p.get("done") and p.get("key") == k:
            return "BRAIN OFF - paper trade already open"
    tick = mt5.symbol_info_tick(symbol)
    if tick is None:
        return "BRAIN OFF - no price for paper trade"
    buy = sig["side"] == "BUY"
    entry = tick.ask if buy else tick.bid
    sl_d, tp_d = float(sig["sl_dist"]), float(sig["tp_dist"])
    BRAIN["paper"].append({"key": k, "name": script.NAME, "symbol": symbol, "buy": buy, "entry": entry, "sl_d": sl_d,
                           "tp_d": tp_d, "t0": int(time.time()), "last": int(time.time()), "done": False})
    brain_save()
    return f"BRAIN OFF - PAPER {sig['side']} @ {entry} (no money)"


def brain_paper_update():
    changed = False
    now = int(time.time())
    for p in BRAIN["paper"]:
        if p.get("done"):
            continue
        info = mt5.symbol_info(p["symbol"])
        r = mt5.copy_rates_range(p["symbol"], mt5.TIMEFRAME_M1, utc(p["last"] - 60), utc(now))
        if info is None or r is None:
            continue
        res = None
        for x in r:
            if int(x["time"]) < p["t0"] - 60:
                continue
            spr = float(x["spread"]) * info.point
            if p["buy"]:
                lo, hi = float(x["low"]), float(x["high"])
                hit_sl, hit_tp = lo <= p["entry"] - p["sl_d"], hi >= p["entry"] + p["tp_d"]
            else:
                lo, hi = float(x["low"]) + spr, float(x["high"]) + spr
                hit_sl, hit_tp = hi >= p["entry"] + p["sl_d"], lo <= p["entry"] - p["tp_d"]
            if hit_sl:                               # both in the same minute -> the stop first (careful)
                res = -1.0; break
            if hit_tp:
                res = p["tp_d"] / p["sl_d"]; break
        if res is None and now - p["t0"] > BRAIN_PAPER_MAX_SEC:
            tick = mt5.symbol_info_tick(p["symbol"])
            if tick is not None:
                px = tick.bid if p["buy"] else tick.ask
                res = (px - p["entry"]) / p["sl_d"] * (1 if p["buy"] else -1)
        p["last"] = now
        if res is not None:
            p["done"], p["R"], p["t1"] = True, round(res - 0.05, 3), now
            print(f"{datetime.now():%H:%M}  brain paper closed  {p['name']}  {p['symbol']}  {p['R']:+.2f}R")
        changed = True
    if changed:
        BRAIN["paper"] = [p for p in BRAIN["paper"] if not p.get("done") or now - p.get("t1", now) < 400 * 86400]
        brain_save()


def _log_change(k, now_txt, n, avg, why):
    name, sym = k.split("|")
    row = [f"{datetime.now():%Y-%m-%d %H:%M}", name, sym, now_txt, n, round(avg, 3) if n else "", why]
    write_csv(BRAIN_LOG, ["time", "script", "asset", "now", "trades", "avg_R", "why"], row)
    BRAIN_SHEET["changes"].append(row)
    BRAIN_SHEET["dirty"] = True
    print(f"{datetime.now():%H:%M}  BRAIN: {name} on {sym} -> {now_txt} ({why})")
    tg(f"BRAIN: {name} on {sym} -> {now_txt}\n{why}")


SLOW_PER_WEEK, SLOW_MIN_TRADES, SLOW_MAX_AVG = 999.0, 5, -0.3    # v12: FAST rule for ALL scripts here (5 trades avg < -0.3R -> paper). v42 slow rule
PAIR_RULE = False                                       # v42: main BOT only
PAIR_MIN_TRADES = 5
PAIR_FAMILIES = (("-Sentiment-", "-SentWith-"), ("-FLSent-", "-FLWith-"), ("-FearGreed-", "-FGWith-"))


def pair_keys(keys):
    """(against, with) twins on the same asset, e.g. S990-Sentiment-Gold-15m|XAUUSDm + S993-SentWith-Gold-15m|XAUUSDm."""
    out = []
    for fa, fw in PAIR_FAMILIES:
        ag = [k for k in keys if fa in k.split("|")[0]]
        wi = [k for k in keys if fw in k.split("|")[0]]
        for a in ag:
            for w in wi:
                if a.split("|")[1] == w.split("|")[1]:
                    out.append((a, w))
    return out


TEAM_OFF_TS = 1796342400          # 22DEC_B: 2026-12-04 00:00 UTC - paper moves before this = the 3 Dec "selected team" (hand moves)


def brain_check(start_ts):
    """v39: every minute; does the work only when a real or paper trade closed since last time."""
    now = int(time.time())
    if now - int(BRAIN.get("last_eval", 0)) < BRAIN_EVERY_SEC:
        return
    BRAIN["last_eval"] = now
    BRAIN["start_ts"] = start_ts
    real = brain_real_r(start_ts)
    n_paper = sum(1 for p in BRAIN["paper"] if p.get("done"))
    seen = f"{sum(len(v) for v in real.values())}/{n_paper}"
    BRAIN_REAL.clear(); BRAIN_REAL.update(real)
    if seen == BRAIN.get("seen") and BRAIN.get("checked_once"):
        return
    BRAIN["seen"], BRAIN["checked_once"] = seen, True
    keys = {bkey(sc.NAME, s) for sc in SCRIPTS for s in script_symbols(sc)}
    for k in sorted(keys):
        if k in BRAIN["off"]:
            if k in BRAIN.get("grad_removed", {}):
                continue                                     # v45: taken back by BOT_PAPER - never comes back here
            off_t = int(BRAIN["off"][k])
            pr = [p["R"] for p in sorted(BRAIN["paper"], key=lambda p: p.get("t1", 0))
                  if p.get("done") and p.get("key") == k and p.get("t0", 0) >= off_t]
            _own_off = off_t > max(int(BRAIN.get("last_back", {}).get(k, 0)), TEAM_OFF_TS)   # 22DEC_B: sent to paper by THIS bot's brain
            if k in FORCE_PAPER and not _own_off:        # v17k: hand-moved / untested scripts come back only when the main BOT lists them as proven
                                                         # 22DEC_B (Aly): NOT when this bot's own brain sent it to paper (S51 21 Dec, S34 22 Dec came straight back)
                                                         #   -> then it needs the normal comeback below (20 paper trades on 7+ days, +0.10R, max 1 a week)
                try:
                    with open(_shared_path(SHARED_OTHER), encoding="utf-8") as f:
                        okm = k in {bkey(b.get("name", ""), b.get("symbol", "")) for b in json.load(f).get("big", [])}
                except Exception:
                    okm = False
                if okm and (now - int(BRAIN.get("last_back", {}).get(k, 0))) >= COMEBACK_GAP_SEC:
                    BRAIN.setdefault("last_back", {})[k] = now
                    del BRAIN["off"][k]
                    BRAIN["since"][k] = now
                    _log_change(k, "ON (real)", 0, 0, "proven winner in the main BOT (selected team)")
                continue
            last = pr[-COMEBACK_N:]
            _lastp = [p for p in sorted(BRAIN["paper"], key=lambda p: p.get("t1", 0))
                      if p.get("done") and p.get("key") == k and p.get("t0", 0) >= off_t][-COMEBACK_N:]
            if len({_cairo_date(p["t0"]) for p in _lastp}) < COMEBACK_DAYS:
                continue                                     # v17j: like a promotion - 20 paper trades from 7+ different days
            if (now - int(BRAIN.get("last_back", {}).get(k, 0))) < COMEBACK_GAP_SEC:
                continue                                     # v17j: max one comeback per script+asset per week
            if len(last) >= COMEBACK_N and sum(last) / len(last) >= COMEBACK_AVG and k in FORCE_PAPER:
                try:                                         # v17g: hand-moved script needs the main BOT's "proven winner" list too
                    with open(_shared_path(SHARED_OTHER), encoding="utf-8") as f:
                        okm = k in {bkey(b.get("name", ""), b.get("symbol", "")) for b in json.load(f).get("big", [])}
                except Exception:
                    okm = False
                if not okm:
                    continue
            if len(last) >= COMEBACK_N and sum(last) / len(last) >= COMEBACK_AVG:
                BRAIN.setdefault("last_back", {})[k] = now
                del BRAIN["off"][k]
                BRAIN["since"][k] = now          # from now on only NEW real trades count
                _log_change(k, "ON (real)", len(last), sum(last) / len(last), f"last {len(last)} paper trades won")
        else:
            cnt = brain_counted(k, start_ts)
            rs = [x[2] for x in cnt]
            if len(rs) >= BRAIN_MIN_TRADES and sum(rs) / len(rs) <= 0:
                BRAIN["off"][k] = now
                _log_change(k, "OFF (paper)", len(rs), sum(rs) / len(rs), f"{len(rs)} real trades, avg <= 0")
            elif len(rs) >= SLOW_MIN_TRADES and sum(rs) / len(rs) < SLOW_MAX_AVG:      # v42: slow rule
                since = max(start_ts, _changed_ts(k.split("|")[0]), int(BRAIN["since"].get(k, 0)))
                weeks = max(1.0, (now - since) / 604800.0)
                if len(rs) / weeks < SLOW_PER_WEEK:
                    BRAIN["off"][k] = now
                    _log_change(k, "OFF (paper)", len(rs), sum(rs) / len(rs),
                                f"fast rule: {len(rs)} trades, avg < {SLOW_MAX_AVG}")
    if PAIR_RULE:                                                    # v42: crowd-sentiment twins, keep the better one
        for k1, k2 in pair_keys(keys):
            if k1 in BRAIN["off"] or k2 in BRAIN["off"]:
                continue
            r1 = [x[2] for x in brain_counted(k1, start_ts)]
            r2 = [x[2] for x in brain_counted(k2, start_ts)]
            if len(r1) >= PAIR_MIN_TRADES and len(r2) >= PAIR_MIN_TRADES:
                a1, a2 = sum(r1) / len(r1), sum(r2) / len(r2)
                if a1 == a2:
                    continue
                worse, rw, aw, other = (k1, r1, a1, k2) if a1 < a2 else (k2, r2, a2, k1)
                BRAIN["off"][worse] = now
                _log_change(worse, "OFF (paper)", len(rw), aw, f"pair rule: worse than its twin {other.split('|')[0]}")
    brain_save()
    BRAIN_SHEET["dirty"] = True


# ---------------- v43: SHARED BRAIN (BOT <-> BOT_GROUP) through Desktop\SHARED\brain_<bot>.json
SHARED_DIR = os.path.join(_DESK, "SHARED")
SHARED_ME, SHARED_OTHER = "BOT_GROUP", "BOT"
SHARED_TAKE_WINNERS = True          # only BOT_GROUP adds the main BOT's proven winners
SHARED = {"last": 0}


def _shared_path(who):
    return os.path.join(SHARED_DIR, f"brain_{who}.json")


def shared_write():
    big = []
    for sc in SCRIPTS:
        for sym in script_symbols(sc):
            k = bkey(sc.NAME, sym)
            if k in BRAIN["off"] or brain_lot_x(sc.NAME, sym) < BRAIN_BIG_X:
                continue
            p = PLAN.get(sc.NAME, {})
            rs = [x[2] for x in brain_counted(k, BRAIN.get("start_ts", 0))]
            big.append({"name": sc.NAME, "symbol": sym, "n": len(rs), "avg": round(sum(rs) / len(rs), 3) if rs else 0.0, "hours": [list(h) for h in p.get("hours", [(0, 24)])],
                        "cond": p.get("cond", [])})
    data = {"bot": SHARED_ME, "time": int(time.time()), "off": {k: int(t) for k, t in BRAIN["off"].items()}, "big": big}
    os.makedirs(SHARED_DIR, exist_ok=True)
    tmp = _shared_path(SHARED_ME) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f)
    os.replace(tmp, _shared_path(SHARED_ME))


def _add_shared_winner(it, states, n, avg):
    name, sym = it["name"], it["symbol"]
    sc = next((x for x in SCRIPTS if x.NAME == name), None)
    if sc is not None and sym in script_symbols(sc):
        return False
    if sc is None:
        sc = next((x for x in ALL_SCRIPTS if x.NAME == name), None)
        if sc is None:
            return False                                  # this bot does not have that script's code
        PLAN[name] = {"assets": [sym], "hours": [tuple(h) for h in it.get("hours", [[0, 24]])], "cond": it.get("cond", [])}
        SCRIPTS.append(sc)
    else:
        PLAN[name]["assets"] = list(PLAN[name].get("assets", [])) + [sym]
    if sym not in SYMBOLS:
        SYMBOLS.append(sym)
    mt5.symbol_select(sym, True)
    states[(name, sym)] = {}
    GRAD["names"].add(name)                               # 0.5x lot for its first 8 trades here
    k = bkey(name, sym)
    if k in BRAIN["since"]:                               # v44: re-added after a restart -> keep its history, no new log
        return True
    BRAIN["since"][k] = int(time.time())
    _log_change(k, "NEW REAL (from " + SHARED_OTHER + ", 0.5x lot)", n, avg, f"proven winner in {SHARED_OTHER} (1.5x stage)")
    return True


def shared_sync(states, start_ts):
    if time.time() - SHARED["last"] < 60:
        return
    SHARED["last"] = time.time()
    try:
        shared_write()
    except Exception as err:
        print(f"{datetime.now():%H:%M}  shared brain write error: {err}")
    try:
        with open(_shared_path(SHARED_OTHER), encoding="utf-8") as f:
            o = json.load(f)
    except Exception:
        return
    now = int(time.time())
    seen = BRAIN.setdefault("shared_seen", {})
    keys = {bkey(sc.NAME, sym) for sc in SCRIPTS for sym in script_symbols(sc)}
    changed = False
    for k, t in o.get("off", {}).items():                 # OFF in the other bot -> OFF here too (once per OFF event)
        if k in keys and k not in BRAIN["off"] and seen.get(k) != int(t):
            seen[k] = int(t)
            BRAIN["off"][k] = now
            rs = [x[2] for x in brain_counted(k, start_ts)]
            _log_change(k, "OFF (paper)", len(rs), (sum(rs) / len(rs)) if rs else 0.0, f"OFF in {SHARED_OTHER}")
            changed = True
    if SHARED_TAKE_WINNERS:
        added = BRAIN.setdefault("shared_added", {})
        items = list(added.values()) + list(o.get("big", []))
        for it in items:
            k = bkey(it["name"], it["symbol"])
            if k in BRAIN["off"]:
                continue
            try:
                if _add_shared_winner(it, states, int(it.get("n", 0)), float(it.get("avg", 0.0))):
                    added[k] = it
                    changed = True
            except Exception as err:
                print(f"{datetime.now():%H:%M}  shared winner {k} could not be added: {err}")
    if changed:
        brain_save()
        BRAIN_SHEET["dirty"] = True


def brain_status_rows(start_ts):
    rows = []
    for sc in SCRIPTS:
        for s in script_symbols(sc):
            k = bkey(sc.NAME, s)
            rs = [x[2] for x in brain_counted(k, start_ts)]
            pr = [p["R"] for p in BRAIN["paper"] if p.get("done") and p.get("key") == k]
            st = "PAPER" if k in BRAIN["off"] else "REAL"
            if st == "REAL":                               # 16DEC_B: show what really trades here
                if sc.NAME in GUARD["names"]:
                    st = "OFF" if guard_off_why(sc.NAME) else "REAL"
                elif trial_off(sc.NAME, s):
                    st = "OFF"                                 # 01JAN_B: unseen-data losers
                elif trial_all() and trial_keep(sc.NAME, s):
                    st = "TRIAL"                               # 01JAN_B/02JAN_D: trial team, trades here until 1 Mar
                elif trial_all() and not trial_new(sc.NAME):
                    st = "BIG ONLY"                            # 02JAN_D: not in the trial team - trades in the BIG lab only
                elif not big_proven(sc.NAME, s):
                    st = "WAIT BIG"
                elif not small_ok(sc.NAME, s):
                    st = "WAIT TEST"                           # 17DEC_D: proven in BIG, 2-year test missing
            rows.append([sc.NAME, s, st, len(rs), round(sum(rs) / len(rs), 3) if rs else "",
                         round(sum(rs), 2), len(pr), round(sum(pr) / len(pr), 3) if pr else "",
                         lot_x_here(sc.NAME, s) if st == "REAL" else "",
                         datetime.fromtimestamp(int(BRAIN["off"][k])).strftime("%Y-%m-%d %H:%M") if k in BRAIN["off"] else ""])
    return rows


def brain_sheet_sync(start_ts):
    if not BRAIN_SHEET["url"] or not BRAIN_SHEET["dirty"] or time.time() - BRAIN_SHEET["last"] < 120:
        return
    BRAIN_SHEET["last"] = time.time()
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME,
                       "status_header": ["script", "asset", "now", "real trades", "real avg R", "real R total",
                                         "paper trades", "paper avg R", "lot x", "on paper since"],
                       "status": brain_status_rows(start_ts),
                       "changes_header": ["time", "script", "asset", "now", "trades", "avg R", "why"],
                       "changes": BRAIN_SHEET["changes"]}).encode("utf-8")
    _n_ch = len(BRAIN_SHEET["changes"])
    req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "brain sheet refused"))
        del BRAIN_SHEET["changes"][:_n_ch]
    def _fail():
        BRAIN_SHEET["dirty"] = True
    if http_post_async("brain_sheet_sync", req, 30, _after, _fail):
        BRAIN_SHEET["dirty"] = False


def watch_opinion(script, symbol, sig):
    """v39 WATCH mode: writes what the brain WOULD do - changes nothing."""
    now = int(time.time())
    hr = (datetime.fromtimestamp(now, tz=CAIRO) if CAIRO is not None else datetime.now()).hour
    sess = "ASIA" if hr < 9 else "LONDON" if hr < 15 else "US" if hr < 23 else "LATE"
    k = bkey(script.NAME, symbol)
    def s_of(ts):
        h = (datetime.fromtimestamp(ts, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(ts)).hour
        return "ASIA" if h < 9 else "LONDON" if h < 15 else "US" if h < 23 else "LATE"
    rs = [x[2] for x in BRAIN_REAL.get(k, []) if s_of(x[0]) == sess]
    if len(rs) >= WATCH_MIN_TRADES and sum(rs) / len(rs) < 0:
        op = "WOULD BLOCK"
    elif len(rs) >= WATCH_MIN_TRADES:
        op = "OK"
    else:
        op = "not enough data"
    write_csv(WATCH_LOG, ["time", "script", "asset", "side", "session", "opinion", "past trades in session",
                          "past avg R in session"],
              [f"{datetime.now():%Y-%m-%d %H:%M}", script.NAME, symbol, sig["side"], sess, op, len(rs),
               round(sum(rs) / len(rs), 3) if rs else ""])
    if op != "not enough data":                                # v41: also to the BRAIN sheet
        WATCH_SHEET["rows"].append([f"{datetime.now():%Y-%m-%d %H:%M}", script.NAME, symbol, str(sig["side"]), sess, op,
                                    len(rs), round(sum(rs) / len(rs), 3) if rs else ""])


WATCH_SHEET = {"rows": [], "last": 0}


def watch_status_rows():
    cnt = {}
    try:
        with open(WATCH_LOG, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                op = r.get("opinion", "")
                if op not in ("WOULD BLOCK", "OK"):
                    continue
                k = (r.get("script", ""), r.get("asset", ""), r.get("session", ""))
                c = cnt.setdefault(k, [0, 0, ""])
                c[0 if op == "WOULD BLOCK" else 1] += 1
                c[2] = op
    except FileNotFoundError:
        pass
    rows = [[k[0], k[1], k[2], v[0], v[1], v[2]] for k, v in cnt.items()]
    rows.sort(key=lambda x: -x[3])
    return rows


def watch_sheet_sync():
    """v41: every 5 min, new WATCH opinions -> BRAIN sheet tabs '<bot> WATCH - changes' / '- status'."""
    if not BRAIN_SHEET["url"] or not WATCH_SHEET["rows"] or time.time() - WATCH_SHEET["last"] < 300:
        return
    WATCH_SHEET["last"] = time.time()
    rows = WATCH_SHEET["rows"][:200]
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " WATCH",
                       "status_header": ["script", "asset", "session", "WOULD BLOCK", "OK", "last opinion"],
                       "status": watch_status_rows() or [["-", "-", "-", 0, 0, "-"]],
                       "changes_header": ["time", "script", "asset", "side", "session", "opinion",
                                          "past trades in session", "past avg R in session"],
                       "changes": rows}).encode("utf-8")
    req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "brain sheet refused"))
        del WATCH_SHEET["rows"][:len(rows)]
    http_post_async("watch_sheet_sync", req, 30, _after)


GOOD_DAY_USD = 20.0           # 17DEC_F (Aly): best of the day >= +20$ per 1000$ of balance ...
GOOD_DAY_BACK = 0.5           #   ... then back to half of that best -> close all, stop for today (2-year test, 27 tested scripts: +5$ / +119$)
DAY_PEAK = {"date": None, "peak": 0.0}
DAY_LOSS_USD = -40.0          # v17c: was -60$. whole bot (closed today + open trades) at -40$ -> close all, stop until 00:00 Cairo (2-year test: days worse than -50$ 12 -> 1, profit -5%)
DAY_TARGET_USD = None         # BOT_GROUP: no profit target (DAY_TARGET_60 test: best month with no target)
DAY_STOP = {"date": None, "why": ""}
DAY_LOG = os.path.join(FOLDER, "day_results.csv")
WEEK_TARGET_USD = 100.0       # 30DEC_A (Aly): week (Mon 00:00 Cairo) closed + open >= +100$ per 1000$ (~90$ at 911$) -> close all, no new trades till next Monday
MONTH_TARGET_USD = 400.0      # 30DEC_A (Aly): month closed + open >= +400$ per 1000$ (~360$ at 911$) -> close all, no new trades till the 1st. 2-year test: ~0 cost
PERIOD_FILE = os.path.join(FOLDER, "period_stop.json")
PERIOD_STOP = {"until": None, "why": ""}


ASSET3_N = 3                       # 22DEC_A: 3 losing trades on an asset today -> that asset off till 00:00 Cairo (2-year test +12R / +15R)
HOT2_WINS, HOT2_X = 2, 1.5         # 22DEC_A: asset with 2+ wins today while the day (closed + open) is below 0 -> 1.5x (2-year test +21$ / +8$)
_ASSET_T = {"t": 0, "d": None, "val": {}}


def asset_today(symbol):
    """22DEC_A: (losing, winning) trades of this bot closed today (Cairo) on this symbol. Cached 20 s."""
    today = _cairo_date(time.time())
    if time.time() - _ASSET_T["t"] > 20 or _ASSET_T["d"] != today:
        deals = all_deals()
        ins = {d.position_id: d.symbol for d in deals if d.magic != 0 and d.magic not in GUARD["magics"] and d.entry == mt5.DEAL_ENTRY_IN}
        by_pos = {}
        for d in deals:
            if d.position_id in ins:
                by_pos.setdefault(d.position_id, []).append(d)
        val = {}
        for pid, pd_ in by_pos.items():
            outs = [d for d in pd_ if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
            if not outs or _cairo_date(max(d.time for d in outs)) != today:
                continue
            net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pd_)
            lw = val.setdefault(ins[pid], [0, 0])
            if net < 0:
                lw[0] += 1
            elif net > 0:
                lw[1] += 1
        _ASSET_T.update(t=time.time(), d=today, val=val)
    lw = _ASSET_T["val"].get(symbol, [0, 0])
    return lw[0], lw[1]


TURN2_N, TURN2_H = 2, 4   # 31DEC_H (Aly): MARKET TURNED - 2+ trades of this bot in the SAME direction (any asset) closed in loss in the last
                          # 4 hours -> no new trade that way (other direction + open trades untouched). Same as BIG TURN2 (+355$ there).
                          # 2-year test on SMALL's scripts: +176.2R -> +186.6R (122 trades refused), better in 2025 and 2026.
_TURN2 = {"round": -1, "val": {}}


def turn_losers(side):
    """31DEC_H TURN2: how many normal trades of this bot opened as `side` closed in loss in the last TURN2_H hours."""
    if _TURN2["round"] != ROUND["n"]:
        _TURN2["round"], _TURN2["val"] = ROUND["n"], {}
    if side in _TURN2["val"]:
        return _TURN2["val"][side]
    want = mt5.DEAL_TYPE_BUY if side == "BUY" else mt5.DEAL_TYPE_SELL
    since = time.time() - TURN2_H * 3600
    deals = all_deals()
    ins = {d.position_id for d in deals if d.magic != 0 and d.magic not in GUARD["magics"] and d.entry == mt5.DEAL_ENTRY_IN
           and d.type == want}
    by_pos = {}
    for d in deals:
        if d.position_id in ins:
            by_pos.setdefault(d.position_id, []).append(d)
    n = 0
    for pd_ in by_pos.values():
        outs = [d for d in pd_ if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs or max(d.time for d in outs) < since:
            continue
        if sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pd_) < 0:
            n += 1
    _TURN2["val"][side] = n
    return n


def day_pnl():
    """Today's (Cairo) result of this bot: closed trades today + open trades now, in $."""
    today = _cairo_date(time.time())
    deals = all_deals()
    mine = {d.position_id for d in deals if d.magic != 0 and d.entry == mt5.DEAL_ENTRY_IN}   # v12: EVERY bot trade on this account (removed scripts too)
    by_pos = {}
    for d in deals:
        if d.position_id in mine:
            by_pos.setdefault(d.position_id, []).append(d)
    closed = 0.0
    for pos_deals in by_pos.values():
        outs = [d for d in pos_deals if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs and _cairo_date(max(d.time for d in outs)) == today:
            closed += sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos_deals)
    opened = 0.0
    for p in mt5.positions_get() or []:
        if p.magic != 0:
            opened += p.profit + p.swap
    return closed + opened, closed, opened


SHADOW_TARGET = 60.0                                   # v9: shadow day target (nothing is closed)
SHADOW_FILE = os.path.join(FOLDER, "shadow60_state.json")
SHADOW_LOG = os.path.join(FOLDER, "shadow60.csv")
SHADOW = {"date": None, "hit_time": "", "hit_total": None, "last_total": 0.0, "max": None, "min": None,
          "days": [], "t": 0, "sheet_t": 0}


def _shadow_load():
    try:
        with open(SHADOW_FILE, encoding="utf-8") as f:
            SHADOW.update(json.load(f))
    except Exception:
        pass


def _shadow_save():
    tmp = SHADOW_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(SHADOW, f)
    os.replace(tmp, SHADOW_FILE)


def _shadow_row(date, hit_time, hit_total, real, mx, mn):
    shadow = hit_total if hit_total is not None else real
    return [str(date), hit_time or "not reached", round(shadow, 2), round(real, 2), round(shadow - real, 2),
            round(mx or 0, 2), round(mn or 0, 2)]


def shadow_check():
    """v9: shadow +60$ day target - writes down what closing everything at +60$ would have given. Closes nothing."""
    if time.time() - SHADOW["t"] < 30:
        return
    SHADOW["t"] = time.time()
    if SHADOW["date"] is None:
        _shadow_load()
    today = str(_cairo_date(time.time()))
    if SHADOW["date"] not in (None, today):                # the day changed -> finish the old day
        row = _shadow_row(SHADOW["date"], SHADOW["hit_time"], SHADOW["hit_total"], SHADOW["last_total"],
                          SHADOW["max"], SHADOW["min"])
        write_csv(SHADOW_LOG, ["date", "+60$ reached at", "shadow day $", "real day $", "shadow - real $",
                               "best of day $", "worst of day $"], row)
        SHADOW["days"] = (SHADOW["days"] + [row])[-60:]
        print(f"{datetime.now():%H:%M}  SHADOW +60$: {row[0]} shadow {row[2]:+.2f}$ vs real {row[3]:+.2f}$ "
              f"(difference {row[4]:+.2f}$)")
        SHADOW.update({"hit_time": "", "hit_total": None, "max": None, "min": None})
        SHADOW["sheet_t"] = 0
    SHADOW["date"] = today
    total, _, _ = day_pnl()
    SHADOW["last_total"] = total
    SHADOW["max"] = total if SHADOW["max"] is None else max(SHADOW["max"], total)
    SHADOW["min"] = total if SHADOW["min"] is None else min(SHADOW["min"], total)
    if SHADOW["hit_total"] is None and total >= SHADOW_TARGET and DAY_STOP["date"] != _cairo_date(time.time()):
        SHADOW["hit_total"], SHADOW["hit_time"] = round(total, 2), f"{datetime.now():%H:%M}"
        print(f"{datetime.now():%H:%M}  SHADOW +60$ reached: today {total:+.2f}$ (paper note only - nothing closed)")
    _shadow_save()
    shadow_sheet_sync()


def shadow_sheet_sync():
    if not BRAIN_SHEET["url"] or time.time() - SHADOW["sheet_t"] < 1800:
        return
    SHADOW["sheet_t"] = time.time()
    now_row = _shadow_row(SHADOW["date"] + " (today, so far)", SHADOW["hit_time"], SHADOW["hit_total"],
                          SHADOW["last_total"], SHADOW["max"], SHADOW["min"])
    days = SHADOW["days"]
    tot_s = sum(r[2] for r in days); tot_r = sum(r[3] for r in days)
    summary = ["TOTAL " + str(len(days)) + " days", f"{sum(1 for r in days if r[1] != 'not reached')} days reached +60",
               round(tot_s, 2), round(tot_r, 2), round(tot_s - tot_r, 2), "", ""]
    head = ["date", "+60$ reached at", "shadow day $ (close at +60)", "real day $", "shadow - real $",
            "best of day $", "worst of day $"]
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " SHADOW60",
                       "status_header": head, "status": [summary, now_row] + list(reversed(days)),
                       "changes_header": head, "changes": []}).encode("utf-8")
    try:
        req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
        http_post_async("shadow_sheet_sync", req, 30, None)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  shadow sheet error: {err}")


ACCOUNT_SIZING = True          # v17h (Aly 2 Dec 19:37): lot follows the ACCOUNT balance (compounding): risk = 1% of the day-start balance,
START_ACCOUNT = 1000.0         # day limit scaled the same way (-40$ at 1,000$ -> -36$ at 900$, -60$ at 1,500$)
_ACCT = {"date": None, "bal": START_ACCOUNT}
def acct_balance():
    """Day-start account balance (read once per Cairo day from MT5)."""
    today = _cairo_date(time.time())
    if _ACCT["date"] != today:
        try:
            ai = mt5.account_info()
            if ai is not None and ai.balance > 0:
                _ACCT["bal"] = float(ai.balance)
                _ACCT["date"] = today
                print(f"{datetime.now():%H:%M}  ACCOUNT SIZING: day-start balance {ai.balance:.2f}$ -> trade risk {ai.balance * RISK_PCT / 100:.2f}$, day limit {DAY_LOSS_USD * ai.balance / START_ACCOUNT:.2f}$")
        except Exception as err:
            print(f"{datetime.now():%H:%M}  account sizing error: {err}")
    return _ACCT["bal"]


def period_pnl(start):
    """30DEC_A: this bot's result since a Cairo date (closed trades since then + open trades now), in $."""
    deals = all_deals()
    mine = {d.position_id for d in deals if d.magic != 0 and d.entry == mt5.DEAL_ENTRY_IN}
    by_pos = {}
    for d in deals:
        if d.position_id in mine:
            by_pos.setdefault(d.position_id, []).append(d)
    closed = 0.0
    for pos_deals in by_pos.values():
        outs = [d for d in pos_deals if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs and _cairo_date(max(d.time for d in outs)) >= start:
            closed += sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos_deals)
    opened = sum(p.profit + p.swap for p in (mt5.positions_get() or []) if p.magic != 0)
    return closed + opened


def period_check(today):
    """30DEC_A (Aly): week / month profit target reached -> stop till next Monday / the 1st. Returns the reason or None."""
    if PERIOD_STOP["until"] is None:
        try:
            with open(PERIOD_FILE, encoding="utf-8") as f:
                PERIOD_STOP.update(json.load(f))
        except Exception:
            PERIOD_STOP["until"] = ""
    if PERIOD_STOP["until"] and str(today) < PERIOD_STOP["until"]:
        return PERIOD_STOP["why"]
    wk0 = today - timedelta(days=today.weekday())
    mo0 = today.replace(day=1)
    wk, mo = period_pnl(wk0), period_pnl(mo0)
    why = until = None
    if mo >= MONTH_TARGET_USD * acct_factor():
        nxt = (mo0 + timedelta(days=32)).replace(day=1)
        why, until = f"MONTH TARGET +{MONTH_TARGET_USD * acct_factor():.0f}$ reached (month {mo:+.0f}$)", str(nxt)
    elif wk >= WEEK_TARGET_USD * acct_factor():
        why, until = f"WEEK TARGET +{WEEK_TARGET_USD * acct_factor():.0f}$ reached (week {wk:+.0f}$)", str(wk0 + timedelta(days=7))
    if why is None:
        return None
    PERIOD_STOP.update(until=until, why=why)
    try:
        with open(PERIOD_FILE, "w", encoding="utf-8") as f:
            json.dump(PERIOD_STOP, f)
    except Exception:
        pass
    print(f"{datetime.now():%H:%M}  *** {why} -> closing all, no new trades until {until}")
    write_csv(DAY_LOG, ["date", "time", "rule", "today_$", "closed_$", "open_$"], [str(today), f"{datetime.now():%H:%M}", why, round(wk, 2), round(mo, 2), 0])
    return why


def acct_factor():
    return max(0.5, min(3.0, acct_balance() / START_ACCOUNT)) if ACCOUNT_SIZING else 1.0


_AFTSTOP = {"date": None, "yes": False}
def after_stop_day():
    """v17h: True when the previous weekday (Mon -> Fri) hit the day loss limit (read from day_results.csv)."""
    today = _cairo_date(time.time())
    if _AFTSTOP["date"] == today:
        return _AFTSTOP["yes"]
    yes = False
    if today.weekday() < 5:
        prev = today - timedelta(days=3 if today.weekday() == 0 else 1)
        try:
            with open(DAY_LOG, encoding="utf-8") as f:
                yes = any(r.get("date") == str(prev) and "loss" in (r.get("rule") or "") for r in csv.DictReader(f))
        except Exception:
            yes = False
    _AFTSTOP["date"], _AFTSTOP["yes"] = today, yes
    if yes:
        print(f"{datetime.now():%H:%M}  AFTER STOP DAY: {prev} hit the day loss limit -> {AFTER_STOP_X}x lot today")
    return yes


def day_guard():
    """Every round: if the day hit the loss limit (or target), close every open trade of this bot and keep them closed."""
    try:
        guard_check()                                     # v17m: bad-day guards (switch-on note + their own stop)
        try:
            bigbad_update()                               # 17DEC_E
        except Exception as err:
            print(f"{datetime.now():%H:%M}  bigbad update error: {err}")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard check error: {err}")
    today = _cairo_date(time.time())
    if DAY_STOP["date"] != today:
        try:
            _pw = period_check(today)                     # 30DEC_A: week / month target
        except Exception as err:
            _pw = None
            print(f"{datetime.now():%H:%M}  period check error: {err}")
        if _pw:
            DAY_STOP["date"], DAY_STOP["why"] = today, _pw
    if DAY_STOP["date"] != today:
        if DAY_STOP["date"] is not None:
            DAY_STOP["date"], DAY_STOP["why"] = None, ""
        total, closed, opened = day_pnl()
        # 10DEC_B (Aly): ONE day limit - guard trades counted too (was: left out since v17m)
        hit = None
        if DAY_PEAK["date"] != today:                     # 17DEC_F: best result of today (closed + open)
            DAY_PEAK["date"], DAY_PEAK["peak"] = today, 0.0
        DAY_PEAK["peak"] = max(DAY_PEAK["peak"], total)
        _gd = GOOD_DAY_USD * acct_factor()
        if total <= DAY_LOSS_USD * acct_factor():
            hit = f"day loss limit {DAY_LOSS_USD * acct_factor():.0f}$"
        elif DAY_PEAK["peak"] >= _gd and total <= DAY_PEAK["peak"] * GOOD_DAY_BACK:
            hit = f"PROTECT GOOD DAY (best +{DAY_PEAK['peak']:.0f}$, back to half)"
        elif DAY_TARGET_USD is not None and total >= DAY_TARGET_USD:
            hit = f"day target +{DAY_TARGET_USD:.0f}$"
        if hit is None:
            return
        DAY_STOP["date"], DAY_STOP["why"] = today, hit
        print(f"{datetime.now():%H:%M}  *** {hit}: today {total:+.2f}$ (closed {closed:+.2f}, open {opened:+.2f}) -> closing all, no new trades until 00:00 Cairo")
        write_csv(DAY_LOG, ["date", "time", "rule", "today_$", "closed_$", "open_$"],
                  [str(today), f"{datetime.now():%H:%M}", hit, round(total, 2), round(closed, 2), round(opened, 2)])
    for p in mt5.positions_get() or []:
        if p.magic != 0:                                  # v12: every bot trade (removed scripts too); 10DEC_B: guards closed too
            ok, msg = close_position(p, "day limit")
            print(f"{datetime.now():%H:%M}  day limit close  {p.symbol}  ticket {p.ticket}  -> {msg}")





# ===== BAD-DAY GUARDS (Aly 8 Dec 2026) =====
# After GUARD_LOSERS losing trades closed today (normal scripts), the day is BAD: normal scripts open nothing new,
# and only the guard scripts trade (all hours, own stop GUARD_STOP_USD). The -40$ day limit stays for the normal scripts;
# guard trades are not counted in it and are not closed by it. 2-year test (guards picked on one year, tested on the
# other): after 4 losers -> guards y1 +3,072$ / y2 +2,271$ vs now +701$ / +8$ (worst day -69$; half lot -52$).
GUARD_ON = True
GUARD_LOSERS = 5                 # 29DEC_A (Aly): 6 -> 5 (2-year test with ~6 trades/day: profit -4%, days <= -5R 25 -> 16). v17m: BOT_GROUP 6 (Aly 8 Dec: 4 losers happen almost every day; Asia half-lot losers count too)
GUARD_STOP_USD = 40.0
GUARD_OWN_STOP = False           # 10DEC_B (Aly 10 Dec): ONE day limit for normal + guards (same as the BIG bot)
GUARD_X = 0.5
GUARD_LIST = [   # module in Desktop\SCRIPTS_LIB (pulled from GitHub by BOT_PAPER), name, magic, asset
    ("s9361_bdguard_f7042_btcusd", "S9361-BDG-F7042-BTC", 990361, "BTCUSDm"),
    # 09DEC: F7033 guard removed - takes minutes on the VPS and froze the bot: ("s9362_bdguard_f7033_btcusd", "S9362-BDG-F7033-BTC", 990362, "BTCUSDm"),
    # 09DEC: F7033 guard removed - takes minutes on the VPS and froze the bot: ("s9363_bdguard_f7033_de30", "S9363-BDG-F7033-DE30", 990363, "DE30m"),
    # 09DEC: F7033 guard removed - takes minutes on the VPS and froze the bot: ("s9364_bdguard_f7033_gbpusd", "S9364-BDG-F7033-GBPUSD", 990364, "GBPUSDm"),
    ("s9365_bdguard_f7042_usoil", "S9365-BDG-F7042-USOIL", 990365, "USOILm"),
    ("s9366_bdguard_s70_jp225", "S9366-BDG-S70-JP225", 990366, "JP225m"),
    ("s9367_bdguard_s959_us30", "S9367-BDG-S959-US30", 990367, "US30m"),
    ("s9368_bdguard_s8620_us30", "S9368-BDG-S8620-US30", 990368, "US30m", "M1"),
    ("s9369_bdguard_s8620_ustec", "S9369-BDG-S8620-USTEC", 990369, "USTECm", "H1"),
    ("s9370_bdguard_s430_ustec", "S9370-BDG-S430-USTEC", 990370, "USTECm", "H1"),
    ("s9371_bdguard_s8620_jp225", "S9371-BDG-S8620-JP225", 990371, "JP225m"),
    ("s9372_bdguard_s196_de30", "S9372-BDG-S196-DE30", 990372, "DE30m", "H1"),
    # 10DEC: removed - signal changes after it appears (live sees ~2x the test signals; live-signal test: GBP -25R, BTC -9R, DE30 -26R on the last 4000 bars): ("s9373_bdguard_f7034_btcusd", "S9373-BDG-F7034-BTC", 990373, "BTCUSDm"),
    # 10DEC: removed - signal changes after it appears (live sees ~2x the test signals; live-signal test: GBP -25R, BTC -9R, DE30 -26R on the last 4000 bars): ("s9374_bdguard_f7034_de30", "S9374-BDG-F7034-DE30", 990374, "DE30m"),
    # 10DEC: removed - signal changes after it appears (live sees ~2x the test signals; live-signal test: GBP -25R, BTC -9R, DE30 -26R on the last 4000 bars): ("s9375_bdguard_f7034_gbpusd", "S9375-BDG-F7034-GBPUSD", 990375, "GBPUSDm"),
]
GUARD_RETIRED_MAGICS = {990362, 990363, 990364, 990373, 990374, 990375}   # 10DEC: removed guards stay counted as guard trades (today's losses not counted as normal losers)
GUARD = {"names": set(), "magics": set(GUARD_RETIRED_MAGICS), "tried": set(), "last": 0, "st_t": 0, "st": None,
         "date": None, "on_told": False, "stop_told": False}
GUARD_LOG = os.path.join(FOLDER, "guards.csv")


GUARDS_OFF = True                # 22DEC_A (Aly 22 Dec): no guards in the SMALL bot at all (live: 18 guard trades, 27% wins, -32.6$);
#   guard scripts stay in the BIG bot as normal test scripts. The own 6-loser bad day still stops the normal scripts.


def guard_load(states):
    """Load the guard scripts once (retry every 10 min for a missing one)."""
    if GUARDS_OFF:                                         # 22DEC_A: nothing loads - not the built-in list, not the BIG-proven guards
        return
    if not GUARD_ON or time.time() - GUARD["last"] < 600:
        return
    GUARD["last"] = time.time()
    if LIB_DIR not in _sys.path:
        _sys.path.append(LIB_DIR)
    _importlib.invalidate_caches()
    used = {sc.MAGIC for sc in SCRIPTS}
    extra = []
    try:                                                   # 16DEC_A: guards proven in the BIG bot join here by themselves
        guards_follow_read()
        have = {g[1] for g in GUARD_LIST}
        for it in GJS["proven"]:
            if it.get("name") not in have:
                extra.append((str(it["mod"]), str(it["name"]), int(it["magic"]), str(it["asset"]), str(it.get("tf", "M15"))))
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guards from BIG error: {err}")
    for g in GUARD_LIST + extra:
        mod_name, name, magic, sym = g[:4]
        gtf = g[4] if len(g) > 4 else "M15"
        if name in GUARD["names"]:
            continue
        try:
            mod = _importlib.import_module(mod_name)
            if not getattr(mod, "ORIGINAL_FOUND", True):
                if name not in GUARD["tried"]:
                    print(f"{datetime.now():%H:%M}  GUARD {name}: original script not found in SCRIPTS_LIB - not loaded")
                GUARD["tried"].add(name)
                continue
            if magic in used:
                raise RuntimeError(f"magic {magic} already used")
            sc = tv_adapter.TVScript(mod, name, magic, gtf, sl_x=1.0)
        except Exception as err:
            if name not in GUARD["tried"]:
                print(f"{datetime.now():%H:%M}  GUARD {name} not loaded yet: {str(err)[:80]}")
            GUARD["tried"].add(name)
            continue
        if sym not in SYMBOLS:
            SYMBOLS.append(sym)
        mt5.symbol_select(sym, True)
        PLAN[name] = {"assets": [sym], "hours": [(0, 24)], "cond": []}
        SCRIPTS.append(sc)
        states[(name, sym)] = {}
        GUARD["names"].add(name)
        GUARD["magics"].add(magic)
        print(f"{datetime.now():%H:%M}  GUARD loaded: {name} on {sym} (trades only on a bad day)" + ("  [proven in the BIG bot]" if g in extra else ""))
        if g in extra:
            try:
                tg(f"SMALL BOT: حارس جديد من الكبير {name} على {sym}")
            except Exception:
                pass


def guard_state():
    """(losers today of normal scripts, guard closed $ today, guard open $ now). Cached 20 s."""
    today = _cairo_date(time.time())
    if GUARD["st"] is not None and time.time() - GUARD["st_t"] < 20 and GUARD.get("st_d") == today:   # 11DEC_D FIX: never reuse yesterday's numbers after 00:00
        return GUARD["st"]
    deals = all_deals()
    ins = {d.position_id: d.magic for d in deals if d.magic != 0 and d.entry == mt5.DEAL_ENTRY_IN}
    by_pos = {}
    for d in deals:
        if d.position_id in ins:
            by_pos.setdefault(d.position_id, []).append(d)
    losers, gclosed = 0, 0.0
    for pid, pos_deals in by_pos.items():
        outs = [d for d in pos_deals if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs or _cairo_date(max(d.time for d in outs)) != today:
            continue
        net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos_deals)
        if ins[pid] in GUARD["magics"]:
            gclosed += net
        elif net < 0:
            losers += 1
    gopen = sum(p.profit + p.swap for p in (mt5.positions_get() or []) if p.magic in GUARD["magics"])
    GUARD["st"], GUARD["st_t"], GUARD["st_d"] = (losers, gclosed, gopen), time.time(), today
    return GUARD["st"]


def guard_stop_usd():
    try:
        return GUARD_STOP_USD * acct_factor()
    except Exception:
        return GUARD_STOP_USD


BIGBAD_SHADOW_FILE = os.path.join(FOLDER, "bigbad_shadow.json")   # 17DEC_E
BIGBAD = {"items": None, "t": 0}


def _bigbad_load():
    if BIGBAD["items"] is None:
        try:
            with open(BIGBAD_SHADOW_FILE, encoding="utf-8") as f:
                BIGBAD["items"] = json.load(f).get("items", [])
        except Exception:
            BIGBAD["items"] = []
    return BIGBAD["items"]


def _bigbad_save():
    try:
        tmp = BIGBAD_SHADOW_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"items": BIGBAD["items"]}, f)
        os.replace(tmp, BIGBAD_SHADOW_FILE)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  bigbad shadow save error: {err}")


def bigbad_mark(script, symbol):
    """17DEC_E: a normal trade just opened while the BIG bot says today is a bad day -> remember its ticket."""
    try:
        ps = [p for p in (mt5.positions_get(symbol=symbol) or []) if p.magic == script.MAGIC]
        if not ps:
            return
        p = max(ps, key=lambda x: x.time)
        items = _bigbad_load()
        if any(it.get("ticket") == int(p.ticket) for it in items):
            return
        items.append({"ticket": int(p.ticket), "script": script.NAME, "symbol": symbol, "date": str(_cairo_date(time.time())),
                      "time": f"{datetime.now():%Y-%m-%d %H:%M}", "net": None})
        _bigbad_save()
        print(f"{datetime.now():%H:%M}  BIG BAD DAY (shadow): {script.NAME} {symbol} opened anyway - result will be logged")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  bigbad mark error: {err}")


def bigbad_update():
    """17DEC_E: every 10 min fill the result ($) of logged trades once they are closed."""
    if time.time() - BIGBAD["t"] < 600:
        return
    BIGBAD["t"] = time.time()
    items = _bigbad_load()
    todo = [it for it in items if it.get("net") is None]
    if not todo:
        return
    by_pos = {}
    for d in all_deals():
        by_pos.setdefault(d.position_id, []).append(d)
    ch = False
    for it in todo:
        ds = by_pos.get(it["ticket"], [])
        if any(d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY) for d in ds):
            it["net"] = round(sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds), 2)
            ch = True
    if ch:
        _bigbad_save()
        done = [it["net"] for it in items if it.get("net") is not None]
        print(f"{datetime.now():%H:%M}  BIG BAD DAY shadow so far: {len(done)} trades, {sum(done):+.2f}$ (stopping them would have saved {-sum(done):+.2f}$)")


def own_bad_day():
    """17DEC_E: this bot's OWN bad day (GUARD_LOSERS losers today) - stops the normal scripts. BIG's bad day does not.
    22DEC_A: works without any guard loaded (guards are gone from this bot)."""
    if not GUARD_ON:
        return False
    try:
        return guard_state()[0] >= GUARD_LOSERS
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard state error: {err}")
        return False


def guard_mode_on():
    """True when today is a BAD day: GUARD_LOSERS losers today, or the -40$ day limit was hit today."""
    if not GUARD_ON or not GUARD["names"]:
        return False
    try:
        if big_badday():                                   # 16DEC_A: the BIG bot says today is a bad day
            return True
        return guard_state()[0] >= GUARD_LOSERS           # 10DEC_B: the day limit now ends the day for guards too
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard state error: {err}")
        return False


def guard_check():
    """Every round: phone/log note when guards switch on; guards' own stop closes the guard trades."""
    if not GUARD_ON or not GUARD["names"]:
        return
    try:
        guard_own_judge()                                  # 16DEC_A
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard judge error: {err}")
    today = _cairo_date(time.time())
    if GUARD["date"] != today:
        GUARD["date"], GUARD["on_told"], GUARD["stop_told"] = today, False, False
    if not guard_mode_on():
        return
    losers, gc, go = guard_state()
    if not GUARD["on_told"]:
        GUARD["on_told"] = True
        _bigonly = big_badday() and losers < GUARD_LOSERS   # 17DEC_E: BIG's bad day -> guards on, normal scripts keep trading here
        if _bigonly:
            losers = f"BIG {BADB['losers']}"
        print(f"{datetime.now():%H:%M}  *** BAD DAY: {losers} losing trades today -> guards on" + (" (normal scripts keep trading - BIG bad day is shadow here)" if _bigonly else ", normal scripts stop"))
        write_csv(GUARD_LOG, ["date", "time", "event", "losers", "guards_closed_$", "guards_open_$"],
                  [str(today), f"{datetime.now():%H:%M}", "GUARDS ON", losers, round(gc, 2), round(go, 2)])
        try:
            tg(f"BOT_GROUP: يوم وحش في الكبير ({losers} صفقات خسرانة) - الحراس شغالين والسكريبتات العادية مكملة هنا (تجربة صامتة)" if _bigonly
               else f"BOT_GROUP: يوم وحش ({losers} صفقات خسرانة) - السكريبتات العادية وقفت والحراس بس شغالين")
        except Exception:
            pass
    if GUARD_OWN_STOP and gc + go <= -guard_stop_usd():
        if not GUARD["stop_told"]:
            GUARD["stop_told"] = True
            print(f"{datetime.now():%H:%M}  *** GUARD STOP: guards today {gc + go:+.2f}$ -> closing guard trades, no more guards today")
            write_csv(GUARD_LOG, ["date", "time", "event", "losers", "guards_closed_$", "guards_open_$"],
                      [str(today), f"{datetime.now():%H:%M}", "GUARD STOP", losers, round(gc, 2), round(go, 2)])
        for p in mt5.positions_get() or []:
            if p.magic in GUARD["magics"]:
                ok, msg = close_position(p, "guard stop")
                print(f"{datetime.now():%H:%M}  guard stop close  {p.symbol}  ticket {p.ticket}  -> {msg}")


def guard_decide(script, symbol, sig, bar_ts, bar_close_ts, start_ts, market):
    """Rules for a guard script: only on a bad day, own stop, the basic safety checks, then the trade."""
    now = time.time()
    if DAY_STOP["date"] == _cairo_date(now):               # 10DEC_B: one day limit for normal scripts + guards
        return f"{DAY_STOP['why']} hit today (guards counted) - no new trades until 00:00 Cairo"
    _gw = guard_off_why(script.NAME)                       # 16DEC_A
    if _gw:
        return _gw
    if not guard_mode_on():
        return f"GUARD waits - trades only on a bad day ({GUARD_LOSERS} losers here or a bad day in the BIG bot)"
    if GUARD_OWN_STOP and (GUARD["stop_told"] or sum(guard_state()[1:]) <= -guard_stop_usd()):
        return f"GUARD STOP - guards lost {guard_stop_usd():.0f}$ today"
    if weekend_block(symbol):
        return "weekend - market closing/closed"
    _c = datetime.fromtimestamp(now, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(now)
    if _c.weekday() == 5:
        return "Saturday - no trading"
    if _c.weekday() == 4 and _c.hour >= 14:                 # 18DEC (Aly): guards stop on Friday from 14:00 Cairo too, like the normal scripts
        return "Friday after 14:00 - no new guard trades"     # (2-year test: guards on bad Fridays after 14:00 = 69 trades +0.04R, rest +0.23R; live 18 Dec SMALL 3 losses -14$)
    if news_block(symbol, now):
        return "high-impact news"
    bar_len = max(60, bar_close_ts - bar_ts)
    max_age = max(MAX_SIGNAL_AGE_SEC, min(bar_len * 0.25, 600))
    if 900 <= bar_len < 3600:
        max_age = max(max_age, 420)
    if bar_len <= 60:
        max_age = WHALE_MAX_AGE_SEC                    # 1-minute guard signals must be fresh
    if now - bar_close_ts > max_age:
        return "too late"
    if os.path.exists(STOP_FILE):
        return "STOP file"
    if not is_demo():
        return "NOT DEMO - blocked"
    if has_open(script.MAGIC, symbol):
        return "already open"
    normal = normal_spread(symbol, market)
    tick = mt5.symbol_info_tick(symbol)
    if normal > 0 and tick is not None and (tick.ask - tick.bid) > normal * MAX_SPREAD_X:
        return f"spread too wide ({tick.ask - tick.bid:.5g} vs normal {normal:.5g})"
    st = script_stats(script.MAGIC, start_ts)
    ok, msg = place_trade(script, symbol, sig, st["wallet"], 1e12, market)
    GUARD["st"] = None
    return ("GUARD " + msg) if not str(msg).startswith("OPENED") else msg
# ===== end BAD-DAY GUARDS =====


def decide(script, symbol, sig, bar_ts, bar_close_ts, start_ts, market):
    """Returns the action text. Opens the trade when all rules pass."""
    now = time.time()
    _rep = replaced_by(script.NAME, symbol)                  # 23DEC_A (Aly): fixed version replaces the old one - never both
    if _rep:
        return f"REPLACED by {_rep} (fixed version) - the old one is off for good"
    _cn = datetime.fromtimestamp(now, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(now)
    if NIGHT_FROM is not None and _cn.hour >= NIGHT_FROM and not all_hours_ok(script.NAME, symbol):   # 11DEC_B: NIGHT; 31DEC_B: HOURS PASS scripts skip it
        return f"NIGHT {NIGHT_FROM}:00-24:00 Cairo - no new trades"
    if script.NAME in GUARD["names"]:                     # v17m: bad-day guards have their own rules
        return guard_decide(script, symbol, sig, bar_ts, bar_close_ts, start_ts, market)
    if own_bad_day():                                     # 17DEC_E: only this bot's own bad day stops normal scripts
        return f"BAD DAY - {GUARD_LOSERS}+ losing trades today: normal scripts stop, only the guards trade"
    if trial_off(script.NAME, symbol):                     # 01JAN_B (Aly): loses on the unseen 2016-2020 data -> never here
        return "OFF for good (01JAN_B, Aly): loses on the unseen 2016-2020 data"
    if trial_all() and not trial_keep(script.NAME, symbol) and not trial_new(script.NAME):   # 02JAN_D (Aly): trial team only
        return "TRIAL TEAM (02JAN_D, Aly): only the 14 scripts that pass the new test trade here until 1 Mar - this one stays in BIG"
    if not (trial_all() and trial_keep(script.NAME, symbol)):   # 01JAN_B/02JAN_D: the 14 need no BIG proof until 1 Mar; new ones the normal way
        if not big_proven(script.NAME, symbol):            # 16DEC_A: only scripts proven in the BIG bot
            return "NOT PROVEN in the BIG bot - only BIG-proven scripts trade here"
        if not small_ok(script.NAME, symbol):              # 17DEC_D: and only 2-year-tested ones
            return "NOT 2-YEAR TESTED - proven in BIG, but joins here only after passing the 2-year test (small_ok.json)"
    if DAY_STOP["date"] == _cairo_date(now):
        return f"{DAY_STOP['why']} hit today - no new trades until 00:00 Cairo"
    if not ALL_DAY and not in_hours(datetime.fromtimestamp(bar_ts), getattr(script, "HOURS", None)):
        return "outside hours"
    if weekend_block(symbol):
        return "weekend - market closing/closed"
    _c = datetime.fromtimestamp(now, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(now)
    if _c.weekday() == 5:                                   # v28: Saturday - no trading at all (BTC too)
        return "Saturday - no trading"
    if _c.weekday() == 4 and _c.hour >= 14:                 # v28: Friday - no new trades from 14:00 Cairo
        return "Friday after 14:00 - no new trades"
    if _c.weekday() == 0 and _c.hour in MONDAY_BAD_HOURS:     # v29: Monday hours that lose / ~zero in the 2-year test
        return f"Monday {_c.hour:02d}:00 - blocked hour"
    if _c.weekday() == 6 and str(symbol).upper().startswith("BTC") and not (SUN_BTC_FROM <= _c.hour < SUN_BTC_TO):
        return f"Sunday BTC {_c.hour:02d}:00 - only {SUN_BTC_FROM:02d}:00-{SUN_BTC_TO:02d}:00 Cairo"   # v17b
    if QUIET_FROM <= _c.hour < QUIET_TO and not all_hours_ok(script.NAME, symbol):   # v36 quiet hours; 31DEC_B: HOURS PASS scripts skip it
        return f"quiet hours {QUIET_FROM}:00-{QUIET_TO}:00 - no new trades"
    if getattr(script, "FAMILY", "") != "sentiment":         # v35: whole-bot pause after 3 losses in 60 min
        _bu = burst_pause_until()
        if now < _bu:
            return f"bot pause after {BURST_LOSSES} losses in {BURST_WINDOW_MIN} min (until {datetime.fromtimestamp(_bu):%H:%M})"
    if script.NAME not in NEWS_EXEMPT and news_block(symbol, now):
        return f"high-impact news (no new trades {NEWS_BEFORE_MIN} min before / {NEWS_AFTER_MIN} min after)"
    if _cn.hour >= 16 and rf_on("AFTER16") and not after16_ok(script.MAGIC):   # 16DEC_A: smart AFTER16 (OFF until BIG proves it)
        return "AFTER 16:00 Cairo - this script is not proven after 16:00 (smart AFTER16)"
    try:
        if rf_on("CROWD80"):                                   # 16DEC_A: CROWD80 (OFF until BIG proves it)
            _cl = crowd_long_pct(symbol)
            if _cl is not None and ((sig["side"] == "BUY" and _cl >= CROWD_MIN) or (sig["side"] == "SELL" and _cl <= 100 - CROWD_MIN)):
                return f"CROWD {_cl:.0f}% long on {symbol} - no trade WITH the crowd"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  crowd rule error: {err}")
    _abn = after_big_news(now) if rf_on("AFTERNEWS") else None   # v14: 5 hours after a big US news; 15DEC_A: follows BIG
    if _abn is not None:
        return f"AFTER big US news ({_abn / 3600:.1f}h ago) - no new trades for {AFTER_BIG_NEWS_H}h"
    try:                                                      # v17i: DAY5 from the main BOT - 5 losing trades of 6$+ closed today -> no new trades
        _n5 = day_big_losers() if DAY5_ON else 0
        if DAY5_ON and _n5 >= DAY5_LOSERS:
            return f"DAY STOP - {_n5} losing trades of {DAY5_BIG_LOSS * acct_factor():.1f}$+ today (limit {DAY5_LOSERS})"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  day5 rule error: {err}")
    try:                                                      # 22DEC_A: ASSET3 - 3 losers on this asset today -> off till 00:00 (follows BIG)
        if rf_on("ASSET3") and asset_today(symbol)[0] >= ASSET3_N:
            return f"ASSET OFF - {asset_today(symbol)[0]} losing trades on {symbol} today (3 losers -> off till 00:00 Cairo)"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  asset3 rule error: {err}")
    try:                                                      # 31DEC_H (Aly): MARKET TURNED (TURN2) - always ON here
        _tn = turn_losers(sig["side"])
        if _tn >= TURN2_N:
            return f"MARKET TURNED - {_tn} {sig['side']} trades closed in loss in the last {TURN2_H}h - no new {sig['side']} for now"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  turn2 rule error: {err}")
    try:                                                      # 25DEC_A (Aly): MKTAG - against most of the BIG bot's open trades on other assets
        _mn, _ma, _mnall, _ms, _mlose, _mwin = big_against(symbol, sig["side"])
        if _mn >= MKTAG_MIN and _ma >= MKTAG_FRAC * _mn - 1e-9 and _mwin >= 0.5:   # 31DEC_E: only when those trades are winning
            return f"MKTAG - {_ma} of {_mn} BIG trades open on other assets are the other way and {_mwin:.0%} of them winning - no trade against the market"
        if _mnall >= MKTAG_MIN and _ms >= MKTAG_FRAC * _mnall - 1e-9 and _mlose:   # Aly 25 Dec: trades this way all losing; 28DEC_A: this asset counts too
            return f"MKTAG - 75%+ of the {_ms} open trades this way (this asset included) are losing - no trade with a failing market"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  mktag rule error: {err}")
    try:                                                      # v16: opposite trade already open on this asset
        _op = opposite_open(symbol, sig["side"]) if rf_on("OPPOSITE") else 0   # 15DEC_A: follows BIG
        if _op:
            return f"OPPOSITE trade open on {symbol} ({_op}) - no trade against it"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  opposite rule error: {err}")
    try:                                                      # v14: 30 min - 2 h scripts - no trade against today's move
        _tm = script_typical_min(script.NAME, symbol)
        if _tm is not None and DAYDIR_MIN_LEN <= _tm < 120:
            _dd = day_dir_move(symbol, sig["side"]) if rf_on("DAYDIR") else None   # 15DEC_A: follows BIG
            if _dd is not None and _dd <= -DAYDIR_MIN:
                return f"AGAINST today's move of {symbol} ({_dd:+.2f} day ranges) - 30m-2h script, no trade"
            _cx = day_crosses(symbol) if rf_on("CHOP") else None   # v15: back-and-forth day; 15DEC_A: follows BIG
            if _cx is not None and _cx >= CHOP_MAX:
                return f"BACK-AND-FORTH day on {symbol} (crossed today's open {_cx} times) - 20m-2h script, no trade"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  day direction error: {err}")
    try:
        if IMMUNE_ON and rf_on("IMMUNE") and not (script.NAME in IMMUNE_SKIP and str(symbol).upper().startswith("XAU")):   # 28DEC_E: the 2 gold scripts skip IMMUNE; 31DEC_A: IMMUNE_ON False = off for good
            _im = imm_score_now(script, symbol, sig)
            if _im is not None and _im < IMM_TH:
                return f"IMMUNE - the 100 most similar past trades averaged {_im:+.2f}R"
    except Exception as err:
        print(f"{datetime.now():%H:%M}  immune error: {err}")
    bar_len = max(60, bar_close_ts - bar_ts)
    max_age = max(MAX_SIGNAL_AGE_SEC, min(bar_len * 0.25, 600))   # v23: 5m 90s, 15m 225s, 1h+ 10 min (round got slower with 92 scripts)
    if 900 <= bar_len < 3600:
        max_age = max(max_age, 420)                                  # v36: 15m/30m signals may be up to 7 min late (round is slow)
    if bar_len <= 60:
        max_age = WHALE_MAX_AGE_SEC                                  # v26: 1-minute whale signals must be fresh
    if now - bar_close_ts > max_age:
        return "too late"
    if os.path.exists(STOP_FILE):
        return "STOP file"
    if not is_demo():
        return "NOT DEMO - blocked"
    if symbol.startswith(OFF_ASSETS) and script.NAME not in GRAD["names"] and not full_lot_key(script.NAME, symbol):   # 11DEC_D: tested too   # v12: silver OFF here; v14: scripts promoted from paper (20 trades / 7 days) may trade it
        return "asset OFF in BOT_GROUP (silver)"
    if has_open(script.MAGIC, symbol):
        return "already open"
    if getattr(script, "FAMILY", "") == "sentiment":          # v11: max SENT_MAX_OPEN sentiment trades open at once
        _sm = {sc.MAGIC for sc in SCRIPTS if getattr(sc, "FAMILY", "") == "sentiment"}
        if sum(1 for p in (mt5.positions_get() or []) if p.magic in _sm) >= SENT_MAX_OPEN:
            return f"max {SENT_MAX_OPEN} sentiment trades open"
    g = gold_guard(symbol)
    if g:
        return g

    st = script_stats(script.MAGIC, start_ts)
    if FLOOR_STOPS and st["wallet"] <= WALLET_FLOOR:
        return "wallet at 750 - stopped"
    room = 1e12
    if DAILY_LIMITS:
        sess = session_of(int(now)) if ALL_DAY else None
        if sess is not None:
            st_s = script_stats(script.MAGIC, start_ts, sess)
            today = st_s["today"]
        else:
            today = st["today"]
        day_start = st["wallet"] - today
        if today >= day_start * DAILY_TARGET_PCT / 100.0:
            return "daily target hit (+3%)"
        room = day_start * DAILY_LOSS_PCT / 100.0 + today - open_risk(script.MAGIC, st["wallet"])
        if room <= 0:
            return "daily loss hit (-3%)"
    last_loss = st["last_loss"].get(symbol)
    if last_loss and now - last_loss < LOSS_COOLDOWN_MIN * 60:
        return "cooldown after loss"

    normal = normal_spread(symbol, market)
    tick = mt5.symbol_info_tick(symbol)
    if normal > 0 and tick is not None and (tick.ask - tick.bid) > normal * MAX_SPREAD_X:
        return f"spread too wide ({tick.ask - tick.bid:.5g} vs normal {normal:.5g})"

    sp_atr = spread_atr(symbol, market)                       # v17i: spread rule from the main BOT (live there since 21 Nov); not for paper promotions
    _from_main = {it.get("name") for it in BRAIN.get("shared_added", {}).values()}     # main-BOT winners keep the rule (as in the main BOT)
    if sp_atr is not None and sp_atr > SPREAD_ATR_MAX and (script.NAME not in GRAD["names"] or script.NAME in _from_main):
        return f"SPREAD RULE - spread {sp_atr * 100:.1f}% of ATR (> {SPREAD_ATR_MAX * 100:.1f}%)"

    if bkey(script.NAME, symbol) in BRAIN["off"]:            # v39: the brain switched this script ON THIS ASSET to paper
        return brain_paper_open(script, symbol, sig)
    try:
        watch_opinion(script, symbol, sig)                     # v39: watch mode - only writes, changes nothing
    except Exception as err:
        print("watch error:", err)
    _lb = LOSS_BUDGET_USD * acct_factor()
    budget = (_lb + day_closed_all() - open_worst_all()) if LOSS_BUDGET_ON else room   # v17j: OFF (2-year test: -1,270$)
    if LOSS_BUDGET_ON and budget <= 0:
        return f"LOSS BUDGET - day used up (room {budget:.2f}$ of {_lb:.0f}$)"
    ok, msg = place_trade(script, symbol, sig, st["wallet"], min(room, budget), market)
    if ok:
        try:
            if big_badday():                              # 17DEC_E: BIG bad day = shadow only here
                bigbad_mark(script, symbol)
        except Exception:
            pass
    return msg


def normal_spread(symbol, market):
    """Normal spread = the larger of: median spread of the last 300 candles, and median live
    spread from 75 to 15 minutes ago (so a rollover spike right now doesn't count as normal)."""
    if "normal_spread" in market:
        return market["normal_spread"]
    normal = market.get("bar_spread", 0.0)
    try:
        now = time.time()
        ticks = mt5.copy_ticks_range(symbol, utc(now - 75 * 60), utc(now - 15 * 60), mt5.COPY_TICKS_INFO)
        if ticks is not None and len(ticks) >= 20:
            sp = [float(a - b) for a, b in zip(ticks["ask"], ticks["bid"]) if a > 0 and b > 0 and a >= b]
            if sp:
                normal = max(normal, statistics.median(sp))
    except Exception:
        pass
    market["normal_spread"] = normal
    return normal


_H1_CACHE = {}


def h1_trend_raw(symbol):
    """(H1 close - H1 EMA50) / H1 ATR, cached for 10 minutes. None if not available."""
    now = time.time()
    hit = _H1_CACHE.get(symbol)
    if hit and now - hit[0] < 600:
        return hit[1]
    val = None
    try:
        r = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_H1, 1, 120)
        if r is not None and len(r) > 60:
            h = [float(x) for x in r["high"]]
            l = [float(x) for x in r["low"]]
            c = [float(x) for x in r["close"]]
            e = indicators.ema(c, 50)[-1]
            a = calc_atr(h, l, c, 14)[-1]
            if e is not None and a:
                val = (c[-1] - e) / a
    except Exception:
        val = None
    _H1_CACHE[symbol] = (now, val)
    return val


def raw_features(symbol, closed, atr_now, normal):
    """Market numbers of the last closed candle, not yet turned toward the trade side (logging only)."""
    try:
        n = min(len(closed), 300)
        o = [float(x) for x in closed["open"][-n:]]
        h = [float(x) for x in closed["high"][-n:]]
        l = [float(x) for x in closed["low"][-n:]]
        c = [float(x) for x in closed["close"][-n:]]
        v = [float(x) for x in closed["tick_volume"][-n:]]
        if not atr_now or len(c) < 60:
            return {}
        rng = h[-1] - l[-1]
        body = abs(c[-1] - o[-1])
        e20 = indicators.ema(c, 20)
        e50 = indicators.ema(c, 50)
        r14 = indicators.rsi(c, 14)[-1]
        r2 = indicators.rsi(c, 2)[-1]
        f = {}
        f["candle_size"] = rng / atr_now
        f["body_ratio"] = body / rng if rng > 0 else 0.0
        f["body_atr"] = body / atr_now
        f["up_wick"] = (h[-1] - max(o[-1], c[-1])) / rng if rng > 0 else 0.0
        f["dn_wick"] = (min(o[-1], c[-1]) - l[-1]) / rng if rng > 0 else 0.0
        f["candle_up"] = 1.0 if c[-1] >= o[-1] else -1.0
        if e20[-1] is not None and e20[-3] is not None and e20[-3] != 0:
            f["ema20_dist"] = (c[-1] - e20[-1]) / atr_now
            f["ema20_slope"] = (e20[-1] - e20[-3]) / e20[-3] * 100
        if e50[-1] is not None:
            f["ema50_dist"] = (c[-1] - e50[-1]) / atr_now
        if r14 is not None:
            f["rsi14"] = r14
        if r2 is not None:
            f["rsi2"] = r2
        avg_v = sum(v[-21:-1]) / 20.0
        f["vol_ratio"] = v[-1] / avg_v if avg_v > 0 else 0.0
        f["chop"] = (sum(h[-k] - l[-k] for k in range(2, 8)) / 6.0) / atr_now
        hi20, lo20 = max(h[-21:-1]), min(l[-21:-1])
        f["dist_hi20"] = (hi20 - c[-1]) / atr_now
        f["dist_lo20"] = (c[-1] - lo20) / atr_now
        streak = 0
        for k in range(1, 8):
            d = 1 if c[-k] >= o[-k] else -1
            if k == 1:
                streak = d
            elif d == (1 if streak > 0 else -1):
                streak += d
            else:
                break
        f["streak"] = float(streak)
        f["atr_pct"] = atr_now / c[-1] * 100
        info = mt5.symbol_info(symbol)
        if info is not None and normal:
            f["spread_x"] = int(closed["spread"][-1]) * info.point / normal
        t1 = h1_trend_raw(symbol)
        if t1 is not None:
            f["h1_trend"] = t1
        return f
    except Exception:
        return {}


def orient_features(f, side):
    """Turn the raw numbers toward the trade: positive = with the trade direction."""
    s = 1.0 if side == "BUY" else -1.0
    out = {}
    for k, v in f.items():
        if k in ("ema20_dist", "ema20_slope", "ema50_dist", "streak", "h1_trend", "candle_up"):
            out[k] = v * s
        elif k == "up_wick":
            out["wick_against" if s > 0 else "wick_with"] = v
        elif k == "dn_wick":
            out["wick_against" if s < 0 else "wick_with"] = v
        elif k in ("rsi14", "rsi2"):
            out[k] = v if s > 0 else 100.0 - v
        elif k == "dist_hi20":
            out["room_ahead" if s > 0 else "room_behind"] = v
        elif k == "dist_lo20":
            out["room_ahead" if s < 0 else "room_behind"] = v
        else:
            out[k] = v
    return {k: round(v, 3) for k, v in out.items()}


def save_features(ticket, f):
    try:
        new_file = not os.path.exists(FEATURES_FILE)
        with open(FEATURES_FILE, "a", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            if new_file:
                w.writerow(["ticket", "features"])
            w.writerow([ticket, json.dumps(f, separators=(",", ":"))])
    except Exception as err:
        print("features not saved:", err)


def load_features():
    out = {}
    try:
        if os.path.exists(FEATURES_FILE):
            with open(FEATURES_FILE, encoding="utf-8") as fh:
                for row in csv.DictReader(fh):
                    out[str(row.get("ticket", ""))] = row.get("features", "")
    except Exception:
        pass
    return out


def market_state(symbol, closed):
    """ATR14 + ADX14 of the last closed 5m candle, and the asset's normal spread
    (median spread of the last 300 candles, in price)."""
    h = [float(x) for x in closed["high"]]
    l = [float(x) for x in closed["low"]]
    c = [float(x) for x in closed["close"]]
    a = calc_atr(h, l, c, 14)[-1]
    d = calc_adx(h, l, c, 14)[-1]
    info = mt5.symbol_info(symbol)
    normal = 0.0
    if info is not None:
        sp = [int(x) for x in closed["spread"] if int(x) > 0]
        if sp:
            normal = statistics.median(sp) * info.point
    feat = raw_features(symbol, closed, a, normal)
    if feat and d is not None:
        feat["adx"] = d
    return {"atr": round(a, 5) if a is not None else "", "adx": round(d, 1) if d is not None else "",
            "bar_spread": normal, "feat": feat}


# ---------------------------------------------------------------- trailing stop / time exit

def load_managed():
    try:
        with open(MANAGED_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_managed(m):
    try:
        with open(MANAGED_FILE, "w", encoding="utf-8") as f:
            json.dump(m, f)
    except Exception as err:
        print("could not save managed.json:", err)


def lock_check(p, lk):
    """v17c LOCK (copied from main BOT v52g): once price has touched the script's own target (entry +- tpd), move the stop to entry +- LOCK_AT*tpd.
    If price is already back below that level, close at market (same as the backtest: exit at +half).
    Returns True when the job changed."""
    info = mt5.symbol_info(p.symbol)
    tick = mt5.symbol_info_tick(p.symbol)
    if info is None or tick is None:
        return False
    buy = p.type == mt5.POSITION_TYPE_BUY
    target = lk["entry"] + lk["tpd"] if buy else lk["entry"] - lk["tpd"]
    touched = (tick.bid >= target) if buy else (tick.ask <= target)
    if not touched:                                        # also look at 1-minute candles since the open (check runs every few seconds)
        r = mt5.copy_rates_range(p.symbol, mt5.TIMEFRAME_M1, utc(lk["t0"] - 60), utc(time.time()))
        if r is not None and len(r):
            if buy:
                touched = max((float(x["high"]) for x in r if int(x["time"]) >= lk["t0"] - 60), default=-1e18) >= target
            else:
                touched = min((float(x["low"]) + float(x["spread"]) * info.point for x in r if int(x["time"]) >= lk["t0"] - 60), default=1e18) <= target
    if not touched:
        return False
    lock_px = round(lk["entry"] + LOCK_AT * lk["tpd"] if buy else lk["entry"] - LOCK_AT * lk["tpd"], info.digits)
    gap = info.trade_stops_level * info.point
    room = (tick.bid - lock_px) if buy else (lock_px - tick.ask)
    if room > gap:
        res = mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": p.symbol, "position": p.ticket, "sl": lock_px, "tp": p.tp})
        ok = res is not None and res.retcode == mt5.TRADE_RETCODE_DONE
        print(f"{datetime.now():%H:%M}  LOCK {p.symbol} ticket {p.ticket}: target reached -> stop to {lock_px} ({int(LOCK_AT*100)}% of target), target {p.tp}  {'ok' if ok else 'FAILED ' + str(res.retcode if res else mt5.last_error())}")
        if ok:
            lk["armed"] = True
        return ok
    ok, msg = close_position(p, f"lock {int(LOCK_AT*100)}%")
    print(f"{datetime.now():%H:%M}  LOCK {p.symbol} ticket {p.ticket}: target reached but price already back -> close at market: {msg}")
    if ok:
        lk["armed"] = True
    return ok


def manage_open_trades():
    """S35: move the SL behind price. S41: close after its time is up."""
    m = load_managed()
    if not m:
        return
    open_pos = {str(p.ticket): p for p in (mt5.positions_get() or [])}
    changed = False
    for ticket in list(m):
        p = open_pos.get(ticket)
        if p is None:
            del m[ticket]          # trade already closed
            changed = True
            continue
        job = m[ticket]
        if job.get("close_at") and time.time() >= job["close_at"]:
            ok, msg = close_position(p, "time exit")
            print(f"{datetime.now():%H:%M}  time exit  {p.symbol}  ticket {ticket}  -> {msg}")
            if ok:
                del m[ticket]
                changed = True
            continue
        lk = job.get("lock")
        if lk and not lk.get("armed"):
            try:
                if lock_check(p, lk):
                    changed = True
            except Exception as err:
                print(f"{datetime.now():%H:%M}  lock error {p.symbol} {ticket}: {err}")
        dist = job.get("trail")
        if dist:
            info = mt5.symbol_info(p.symbol)
            tick = mt5.symbol_info_tick(p.symbol)
            if info is None or tick is None:
                continue
            buy = p.type == mt5.POSITION_TYPE_BUY
            new_sl = round((tick.bid - dist) if buy else (tick.ask + dist), info.digits)
            step = max(info.point, 0.1 * dist)      # move only in steps of 0.1 ATR (not every tick)
            better = (new_sl >= p.sl + step) if buy else (p.sl == 0 or new_sl <= p.sl - step)
            if better:
                mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": p.symbol,
                                "position": p.ticket, "sl": new_sl, "tp": p.tp})
    if changed:
        save_managed(m)


BTC_MAX_HOLD_SEC = 2 * 24 * 3600     # v20: a BTC trade still open after 2 days is closed (same rule as the backtest)


def close_old_btc():
    """v20: close any BTC trade of this bot that has been open for 2 days without hitting its SL or TP."""
    magics = {getattr(sc, "MAGIC", None) for sc in SCRIPTS}
    now = time.time()
    for p in (mt5.positions_get() or []):
        if not p.symbol.startswith("BTC") or p.magic not in magics:
            continue
        if now - int(p.time) >= BTC_MAX_HOLD_SEC:
            ok, msg = close_position(p, "2-day limit")
            print(f"{datetime.now():%H:%M}  2-day limit  {p.symbol}  ticket {p.ticket}  -> {msg}")


# ---------------------------------------------------------------- news calendar (S39)

NEWS = {"events": None, "loaded": 0, "error": "", "big": []}


NSH_FILE = os.path.join(FOLDER, "news_shadow_state.json")
NSH_LOG = os.path.join(FOLDER, "news_shadow.csv")
NSH_BEFORE_SEC = 300                                   # v11: the shadow "close" is 5 min before the news
NSH = {"done": [], "snap": {}, "rows": [], "t": 0, "sheet_t": 0, "loaded": False,
       "seen": [], "after": {}, "arows": [], "asheet_t": 0, "first": True}
OFF_ASSETS = ("XAGUSD",)                                 # v12: silver OFF here (7 trades -48$ in the first week)
SENT_MAX_OPEN = 1                                        # v11: max sentiment trades open together (best record first)
NAF_LOG = os.path.join(FOLDER, "news_after.csv")


def sent_score(sc, sym, start_ts):
    if getattr(sc, "FAMILY", "") != "sentiment":
        return 0.0
    rs = [x[2] for x in brain_counted(bkey(sc.NAME, sym), start_ts)]
    return -(sum(rs) / len(rs)) if rs else 0.0


# ---------------- v17: REFUSED trades -> separate RULES sheet ('<bot> RULES - status' / '- changes') ----------------
# ---------------- v52g / v17: OPEN trades -> BRAIN sheet tab '<bot> OPEN - status' (for the live phone screen) ----------------
OPS = {"last": 0, "path": {}}
OPEN_SYNC_SEC = 60
OPEN_PATH_MAX = 240                       # last 240 prices (one a minute = 4 hours) per open trade


def _money_at(p, price):
    """v17e: profit in account $ if this position closed at 'price' (MT5 own calculator); '' when no price."""
    if not price:
        return ""
    try:
        t = mt5.ORDER_TYPE_BUY if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_SELL
        v = mt5.order_calc_profit(t, p.symbol, float(p.volume), float(p.price_open), float(price))
        return "" if v is None else round(float(v), 2)
    except Exception:
        return ""


def _near_target(p, mg):
    """27DEC_A (Aly 27 Dec): $ at the script's REAL target and at 60% of it (LOCK trades only; MT5's TP is the far 2x / 10x cap)."""
    try:
        lk = (mg.get(str(p.ticket)) or {}).get("lock")
        if not lk or not lk.get("tpd"):
            return ["", ""]
        buy = p.type == mt5.POSITION_TYPE_BUY
        e, d = float(lk["entry"]), float(lk["tpd"])
        return [_money_at(p, e + d if buy else e - d), ""]     # SMALL has no BE60 -> no 60% line
    except Exception:
        return ["", ""]


def open_sheet_sync():
    """Every minute: every open trade of this account with entry, stop, target, price now, P/L and its price path."""
    now = int(time.time())
    if not BRAIN_SHEET["url"] or now - OPS["last"] < OPEN_SYNC_SEC:
        return
    OPS["last"] = now
    names = {sc.MAGIC: sc.NAME for sc in SCRIPTS}
    rows, alive = [], set()
    try:
        _mg = load_managed()     # 27DEC_A: the REAL target (LOCK job) for BOT Matrix - MT5's TP is the far cap
    except Exception:
        _mg = {}
    for p in (mt5.positions_get() or []):
        if not p.magic:
            continue
        info = mt5.symbol_info(p.symbol)
        dg = info.digits if info else 5
        buy = p.type == mt5.POSITION_TYPE_BUY
        px = round(float(p.price_current), dg)
        path = OPS["path"].setdefault(p.ticket, [])
        path.append(px)
        del path[:-OPEN_PATH_MAX]
        alive.add(p.ticket)
        t0 = datetime.fromtimestamp(int(p.time), tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(int(p.time))
        rows.append([str(p.ticket), names.get(p.magic, p.comment), p.symbol, "BUY" if buy else "SELL", f"{t0:%Y-%m-%d %H:%M}",
                     round(float(p.price_open), dg), round(float(p.sl), dg), round(float(p.tp), dg), px,
                     round(float(p.profit), 2), round((now - int(p.time)) / 60, 1), ";".join(str(x) for x in path),
                     round(float(p.volume), 2), _money_at(p, p.tp), _money_at(p, p.sl)] + _near_target(p, _mg))     # v17e: lot, $ at target, $ at stop; 27DEC_A: $ at the real target + 60%
    for t in list(OPS["path"]):
        if t not in alive:
            del OPS["path"][t]
    acc = mt5.account_info()                  # account line first: balance / equity exactly as MT5 / Exness shows them
    if acc is not None:
        tn = datetime.now(tz=CAIRO) if CAIRO is not None else datetime.now()
        rows.insert(0, ["ACCOUNT", str(acc.login), acc.currency, "", f"{tn:%Y-%m-%d %H:%M}", round(float(acc.balance), 2),
                        round(float(acc.equity), 2), round(float(acc.margin_free), 2), "", round(float(acc.profit), 2), "", "", "", "", "", "", ""])
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " OPEN",
                       "status_header": ["ticket", "script", "asset", "side", "opened (Cairo)", "entry", "stop", "target",
                                         "price now", "P/L $", "minutes", "price path (1/min)", "lot", "$ at target", "$ at stop", "$ at real target", "-"],
                       "status": rows, "changes_header": ["-"], "changes": []}).encode("utf-8")
    req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "open sheet refused"))
    http_post_async("open_sheet_sync", req, 30, _after)


RF_FILE = os.path.join(FOLDER, "refused_trades.json")
RF_RULES = [("AFTERNEWS", "AFTER big US news", "no new trades 5h after US CPI / NFP / FOMC"),
            ("OPPOSITE", "OPPOSITE trade open", "no new trade while a trade in the other direction is open on the same asset"),
            ("DAYDIR", "AGAINST today", "20m-2h scripts: no trade against today's daily candle"),
            ("CHOP", "BACK-AND-FORTH", "20m-2h scripts: no trade when price crossed today's open 5+ times"),
            ("SPREAD", "SPREAD RULE", "no trade when the spread is more than 5% of the 5m ATR"),
            ("TURN2", "MARKET TURNED", "2+ trades the same way closed in loss in the last 4h -> no new trade that way")]
RF_MAX_SEC = 3 * 86400
RF = {"items": [], "last_upd": 0, "last_sync": 0, "loaded": False}


def rf_load():
    if RF["loaded"]:
        return
    RF["loaded"] = True
    try:
        with open(RF_FILE, encoding="utf-8") as f:
            RF["items"] = json.load(f)
    except Exception:
        RF["items"] = []


def rf_save():
    try:
        with open(RF_FILE + ".tmp", "w", encoding="utf-8") as f:
            json.dump(RF["items"][-3000:], f)
        os.replace(RF_FILE + ".tmp", RF_FILE)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  refused file error: {err}")


def rf_rule_of(action):
    a = str(action)
    for rule, prefix, _ in RF_RULES:
        if a.startswith(prefix):
            return rule
    return None


def rf_note(sc_name, symbol, sig, action):
    """A signal refused by one of the day rules -> follow it as a virtual trade (same signal within 60 min counts once)."""
    rule = rf_rule_of(action)
    if rule is None:
        return
    rf_load()
    now = int(time.time())
    key = f"{sc_name}|{symbol}|{sig['side']}"
    for it in reversed(RF["items"][-300:]):
        if it["key"] == key and it["rule"] == rule and now - it["t0"] < 3600:
            return
    tick = mt5.symbol_info_tick(symbol)
    if tick is None:
        return
    buy = sig["side"] == "BUY"
    RF["items"].append({"rule": rule, "key": key, "buy": buy, "symbol": symbol, "entry": tick.ask if buy else tick.bid,
                        "sl_d": float(sig["sl_dist"]), "tp_d": float(sig["tp_dist"]), "t0": now, "last": now,
                        "day": str(_cairo_date(now)), "done": False, "R": None, "sent": False})
    rf_save()


def _rf_sim(v, now):
    info = mt5.symbol_info(v["symbol"])
    r = mt5.copy_rates_range(v["symbol"], mt5.TIMEFRAME_M1, utc(v["last"] - 60), utc(now))
    if info is None or r is None:
        return None
    for x in r:
        if int(x["time"]) < v["t0"] - 60:
            continue
        spr = float(x["spread"]) * info.point
        if v["buy"]:
            hit_sl, hit_tp = float(x["low"]) <= v["entry"] - v["sl_d"], float(x["high"]) >= v["entry"] + v["tp_d"]
        else:
            hit_sl = float(x["high"]) + spr >= v["entry"] + v["sl_d"]
            hit_tp = float(x["low"]) + spr <= v["entry"] - v["tp_d"]
        if hit_sl:
            return -1.05
        if hit_tp:
            return v["tp_d"] / v["sl_d"] - 0.05
    v["last"] = now
    if now - v["t0"] > RF_MAX_SEC:
        tick = mt5.symbol_info_tick(v["symbol"])
        if tick is not None:
            px = tick.bid if v["buy"] else tick.ask
            return (px - v["entry"]) / v["sl_d"] * (1 if v["buy"] else -1) - 0.05
    return None


def rf_update():
    now = int(time.time())
    if now - RF["last_upd"] < 60:
        return
    RF["last_upd"] = now
    rf_load()
    ch = False
    for it in RF["items"]:
        if it["done"]:
            continue
        R = _rf_sim(it, now)
        if R is not None:
            it["R"], it["done"], it["t1"] = round(R, 2), True, now
            ch = True
    if ch:
        rf_save()


RULES_SHEET_FILE = os.path.join(os.path.expanduser("~"), "Desktop", "SHARED", "rules_sheet.txt")   # web-app URL of the separate RULES sheet
RULES_SHEET = {"url": "", "checked": 0}



# ---------------- v17b: SIGNALS -> separate RULES sheet ('<bot> SIGNALS - status' / '- changes') ----------------
SIG_BUF = []                       # signal rows waiting to be sent (same columns as signals.csv)
SIGS = {"last": 0, "day": "", "counts": {}}


def _sig_reason(action):
    a = str(action)
    if a.startswith("OPENED"):
        return "OPENED"
    a = re.sub(r"[0-9]+(\.[0-9]+)?", "#", a)
    return a[:60]


def sig_note(row):
    """v17b: called for every new signals.csv row."""
    SIG_BUF.append([str(v) for v in row])
    if len(SIG_BUF) > 3000:
        del SIG_BUF[:len(SIG_BUF) - 3000]
    today = str(_cairo_date(time.time()))
    if SIGS["day"] != today:
        SIGS["day"], SIGS["counts"] = today, {}
    k = _sig_reason(row[-1])
    SIGS["counts"][k] = SIGS["counts"].get(k, 0) + 1


def sig_sheet_sync():
    """v17b: every 5 min -> new signals appended to '<bot> SIGNALS - changes'; today's count per result in '- status'."""
    now = int(time.time())
    if not rules_sheet_url() or now - SIGS["last"] < 300:
        return
    SIGS["last"] = now
    rows = SIG_BUF[:500]
    status = [[k, v, SIGS["day"]] for k, v in sorted(SIGS["counts"].items(), key=lambda kv: -kv[1])][:80]
    if not status:
        status = [["no signals yet today", 0, SIGS["day"]]]
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " SIGNALS",
                       "status_header": ["result (today)", "signals", "day (Cairo)"],
                       "status": status,
                       "changes_header": list(SIGNAL_HEADER),
                       "changes": rows}).encode("utf-8")
    req = urllib.request.Request(rules_sheet_url(), data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "rules sheet refused"))
        del SIG_BUF[:len(rows)]
    http_post_async("sig_sheet_sync", req, 30, _after)


def rules_sheet_url():
    """URL of the separate RULES Google sheet (one line in Desktop\\SHARED\\rules_sheet.txt); re-read every 10 min until found."""
    if not RULES_SHEET["url"] and time.time() - RULES_SHEET["checked"] > 600:
        RULES_SHEET["checked"] = time.time()
        try:
            RULES_SHEET["url"] = open(RULES_SHEET_FILE, encoding="utf-8").read().strip()
            if RULES_SHEET["url"]:
                print(f"{datetime.now():%H:%M}  RULES sheet found -> rule results go there every 5 min")
        except FileNotFoundError:
            pass
    return RULES_SHEET["url"]


def rf_sheet_sync():
    now = int(time.time())
    if not rules_sheet_url() or now - RF["last_sync"] < 300:
        return
    RF["last_sync"] = now
    rf_load()
    usd = START_WALLET * RISK_PCT / 100.0
    today = str(_cairo_date(now))
    status = []
    for rule, _, what in RF_RULES:
        ev = [i for i in RF["items"] if i["rule"] == rule]
        dn = [i for i in ev if i["done"]]
        wk = [i for i in dn if now - i["t0"] <= 7 * 86400]
        td = [i for i in ev if i["day"] == today]
        status.append([rule, "LIVE", "refuse", len(dn), round(-sum(i["R"] for i in dn) * usd, 2),
                       round(-sum(i["R"] for i in wk) * usd, 2), len(td),
                       round(-sum(i["R"] for i in td if i["done"]) * usd, 2), len(ev) - len(dn), what])
    rows, sent = [], []
    for i in RF["items"]:
        if i["done"] and not i.get("sent"):
            sc, asset, side = (i["key"].split("|") + ["", "", ""])[:3]
            t0 = datetime.fromtimestamp(i["t0"], tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(i["t0"])
            rows.append([f"{t0:%Y-%m-%d %H:%M}", i["rule"], "REFUSED (rule LIVE)", sc, asset, side,
                         "WOULD WIN" if i["R"] > 0 else "WOULD LOSE", i["R"], round(-i["R"] * usd, 2)])
            sent.append(i)
            if len(rows) >= 300:
                break
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " RULES",
                       "status_header": ["rule", "now", "kind", "events finished", "saved $ total (+ helped / - cost)",
                                         "saved $ last 7 days", "events today", "saved $ today", "still running", "what it does"],
                       "status": status,
                       "changes_header": ["time (Cairo)", "rule", "what happened", "script", "asset", "side", "result",
                                          "trade R", "rule saved $ (+ helped / - cost)"],
                       "changes": rows}).encode("utf-8")
    req = urllib.request.Request(rules_sheet_url(), data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "rules sheet refused"))
        for i in sent:
            i["sent"] = True
        if sent:
            rf_save()
    http_post_async("rf_sheet_sync", req, 30, _after)


def _sheet_tab(tab, head, rows):
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " " + tab, "status_header": head,
                       "status": rows, "changes_header": head, "changes": []}).encode("utf-8")
    req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
    http_post_async("sheet " + tab, req, 30, None)


def after_news_shadow(mine, now):
    """v11: SHADOW - trades opened after the news block ended, until the end of that Cairo day (note only)."""
    changed = False
    seen = set(NSH["seen"])
    for p in mine:
        t = str(p.ticket)
        if t in seen:
            continue
        seen.add(t)
        if NSH["first"]:
            continue                                      # trades already open at start are not tagged
        cur = news_cur(p.symbol)
        day = _cairo_date(now)
        ev = [et for et, c in (NEWS["events"] or []) if c in cur and _cairo_date(et) == day and now > et + NEWS_AFTER_MIN * 60]
        if ev:
            NSH["after"][t] = {"news": datetime.fromtimestamp(max(ev)).strftime("%Y-%m-%d %H:%M"),
                               "open": datetime.fromtimestamp(now).strftime("%H:%M"), "symbol": p.symbol, "magic": p.magic}
            changed = True
    NSH["first"] = False
    NSH["seen"] = list(seen)[-3000:]
    open_t = {str(p.ticket) for p in mine}
    for t, sn in list(NSH["after"].items()):
        if t in open_t:
            continue
        deals = [d for d in all_deals() if str(d.position_id) == t]
        if not any(d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY) for d in deals):
            continue
        real = round(sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in deals), 2)
        sc = next((x.NAME for x in SCRIPTS if getattr(x, "MAGIC", None) == sn["magic"]), str(sn["magic"]))
        row = [sn["news"], sn["open"], sc, sn["symbol"], real]
        write_csv(NAF_LOG, ["news time", "opened", "script", "asset", "real $"], row)
        NSH["arows"] = (NSH["arows"] + [row])[-500:]
        del NSH["after"][t]
        changed = True
    if BRAIN_SHEET["url"] and NSH["arows"] and time.time() - NSH["asheet_t"] > 1800:
        NSH["asheet_t"] = time.time()
        rows = NSH["arows"]
        wins = sum(1 for r in rows if r[4] > 0)
        tot = ["TOTAL", f"{len(rows)} trades", f"{wins} won", "", round(sum(r[4] for r in rows), 2)]
        try:
            _sheet_tab("AFTERNEWS", ["news time", "opened", "script", "asset", "real $"], [tot] + list(reversed(rows)))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  after-news sheet error: {err}")
    return changed


def _nsh_save():
    tmp = NSH_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({k: NSH[k] for k in ("done", "snap", "rows", "seen", "after", "arows")}, f)
    os.replace(tmp, NSH_FILE)


def news_shadow():
    """v11: SHADOW close-before-news (paper note only, closes nothing)."""
    if time.time() - NSH["t"] < 20:
        return
    NSH["t"] = time.time()
    if not NSH["loaded"]:
        NSH["loaded"] = True
        try:
            with open(NSH_FILE, encoding="utf-8") as f:
                NSH.update(json.load(f))
        except Exception:
            pass
    now = time.time()
    changed = False
    mine = [p for p in (mt5.positions_get() or []) if p.magic in bot_magics()]
    for et, c in (NEWS["events"] or []):                   # 5 min before a news: note the open trades it can move
        tag = f"{int(et)}|{c}"
        if 0 < et - now <= NSH_BEFORE_SEC and tag not in NSH["done"]:
            NSH["done"] = (NSH["done"] + [tag])[-300:]
            for p in mine:
                if c in news_cur(p.symbol) and str(p.ticket) not in NSH["snap"]:
                    NSH["snap"][str(p.ticket)] = {"news": datetime.fromtimestamp(et).strftime("%Y-%m-%d %H:%M"), "cur": c,
                                                  "symbol": p.symbol, "magic": p.magic, "pl": round(p.profit + p.swap, 2)}
            changed = True
    changed = after_news_shadow(mine, now) or changed       # v11: after-news shadow
    open_t = {str(p.ticket) for p in mine}
    for t, sn in list(NSH["snap"].items()):               # trade closed -> compare
        if t in open_t:
            continue
        deals = [d for d in all_deals() if str(d.position_id) == t]
        if not any(d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY) for d in deals):
            continue
        real = round(sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in deals), 2)
        sc = next((x.NAME for x in SCRIPTS if getattr(x, "MAGIC", None) == sn["magic"]), str(sn["magic"]))
        row = [sn["news"], sn["cur"], sc, sn["symbol"], sn["pl"], real, round(sn["pl"] - real, 2)]
        write_csv(NSH_LOG, ["news time", "currency", "script", "asset", "close 5 min before $", "real $",
                            "better by closing $"], row)
        NSH["rows"] = (NSH["rows"] + [row])[-500:]
        del NSH["snap"][t]
        print(f"{datetime.now():%H:%M}  NEWS SHADOW {sc} {sn['symbol']}: close before news {sn['pl']:+.2f}$ vs real {real:+.2f}$")
        changed = True
    if changed:
        _nsh_save()
    if BRAIN_SHEET["url"] and NSH["rows"] and time.time() - NSH["sheet_t"] > 1800:
        NSH["sheet_t"] = time.time()
        rows = NSH["rows"]
        tot = ["TOTAL", f"{len(rows)} trades", "", "", round(sum(r[4] for r in rows), 2), round(sum(r[5] for r in rows), 2),
               round(sum(r[6] for r in rows), 2)]
        head = ["news time", "currency", "script", "asset", "close 5 min before $", "real $", "better by closing $"]
        body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " NEWS", "status_header": head,
                           "status": [tot] + list(reversed(rows)), "changes_header": head, "changes": []}).encode("utf-8")
        try:
            req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
            http_post_async("news_shadow", req, 30, None)
        except Exception as err:
            print(f"{datetime.now():%H:%M}  news shadow sheet error: {err}")


def refresh_news():
    if time.time() - NEWS["loaded"] < NEWS_EVERY_SEC:
        return
    NEWS["loaded"] = time.time()
    def _fail_news():
        NEWS["loaded"] = time.time() - NEWS_EVERY_SEC + 1800     # try again in 30 min
    req = urllib.request.Request(NEWS_URL, headers={"User-Agent": "Mozilla/5.0"})
    http_post_async("news calendar", req, 20, _news_parse, _fail_news)     # 09DEC: in the background


def _news_parse(raw):
    if True:
        data = json.loads(raw.decode("utf-8"))
        events, big = [], []
        for ev in data:
            if str(ev.get("impact", "")).lower() != "high":
                continue
            try:
                ts = datetime.fromisoformat(ev["date"]).timestamp()
            except Exception:
                continue
            events.append((ts, ev.get("country", "")))
            if is_big_us_news(ev):
                big.append(ts)
        NEWS["events"] = events
        NEWS["big"] = sorted(big)
        NEWS["error"] = ""
        print(f"{datetime.now():%H:%M}  news calendar: {len(events)} high-impact events this week")
        for ts, c in sorted(events):                     # v12: show them (check that the important ones are there)
            if ts > time.time() - 86400:
                print(f"      {datetime.fromtimestamp(ts):%a %d %H:%M}  {c}")



AFTER_BIG_NEWS_H = 5        # v14: no new trades 5 hours after a US CPI / jobs (NFP) / FOMC news (2-year test: 3-6h all better, 5h even both years)


def is_big_us_news(ev):
    """v14: US CPI, jobs report (Non-Farm) or FOMC decision (not minutes / press conference / speeches)."""
    if str(ev.get("country", "")) != "USD":
        return False
    t = str(ev.get("title", "")).lower()
    if "minutes" in t or "press conference" in t or "speaks" in t or "adp" in t:   # ADP is not the government jobs report
        return False
    return "cpi" in t or "non-farm" in t or "fomc statement" in t or "federal funds rate" in t


def after_big_news(ts):
    """v14: seconds since the last big US news if it was 0..AFTER_BIG_NEWS_H hours ago, else None."""
    for et in reversed(NEWS.get("big") or []):
        if 0 <= ts - et <= AFTER_BIG_NEWS_H * 3600:
            return ts - et
    return None


def news_cur(symbol):
    return {"USD"} | ({"JPY"} if symbol.startswith(("JP225", "USDJPY")) else set()) \
        | ({"EUR"} if symbol.startswith(("EURUSD", "DE30", "STOXX50")) else set()) \
        | ({"GBP"} if symbol.startswith("UK100") else set()) \
        | ({"CNY"} if symbol.startswith("HK50") else set()) \
        | ({symbol[:3], symbol[3:6]} if len(symbol) >= 6 and symbol[:6].isalpha() and symbol[:6].isupper() else set())


def news_block(symbol, ts):
    """v45: True from NEWS_BEFORE_MIN before until NEWS_AFTER_MIN after a high-impact news of this asset."""
    if not NEWS["events"]:
        return False
    cur = news_cur(symbol)
    return any(c in cur and -NEWS_AFTER_MIN * 60 <= et - ts <= NEWS_BEFORE_MIN * 60 for et, c in NEWS["events"])


def news_near(symbol, ts, minutes):
    if not NEWS["events"]:
        return False
    cur = {"USD"} | ({"JPY"} if symbol.startswith(("JP225", "USDJPY")) else set()) \
        | ({"EUR"} if symbol.startswith(("EURUSD", "DE30", "STOXX50")) else set()) \
        | ({"GBP"} if symbol.startswith("UK100") else set()) \
        | ({"CNY"} if symbol.startswith("HK50") else set()) \
        | ({symbol[:3], symbol[3:6]} if len(symbol) >= 6 and symbol[:6].isalpha() and symbol[:6].isupper() else set())   # v32: both currencies of a pair
    return any(c in cur and abs(ts - et) <= minutes * 60 for et, c in NEWS["events"])


# ---------------------------------------------------------------- Google Sheet

def closed_positions(start_ts):
    """All closed bot positions since start, oldest first."""
    names = {sc.MAGIC: sc.NAME for sc in SCRIPTS}
    deals = mt5.history_deals_get(datetime(2020, 1, 1), datetime.now() + timedelta(days=2)) or []
    by_pos = {}
    for d in deals:
        by_pos.setdefault(d.position_id, []).append(d)
    out = []
    for pid, ds in by_pos.items():
        ins = [d for d in ds if d.entry == mt5.DEAL_ENTRY_IN]
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not ins or not outs:
            continue
        first = ins[0]
        if first.magic not in names or first.time < start_ts:
            continue
        out.append({
            "position_id": pid,
            "script": names[first.magic],
            "magic": first.magic,
            "symbol": first.symbol,
            "side": "BUY" if first.type == mt5.DEAL_TYPE_BUY else "SELL",
            "lot": first.volume,
            "entry": first.price,
            "exit": outs[-1].price,
            "open_ts": first.time,
            "close_ts": max(d.time for d in outs),
            "reason": exit_reason(outs[-1]),
            "net": round(sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds), 2),
        })
    out.sort(key=lambda x: x["close_ts"])
    return out


def exit_reason(d):
    if d.reason == mt5.DEAL_REASON_SL:
        return "SL"
    if d.reason == mt5.DEAL_REASON_TP:
        return "TP"
    if "time exit" in (d.comment or ""):
        return "time exit"
    if "weekend" in (d.comment or ""):
        return "weekend close"
    if "13:00" in (d.comment or ""):
        return "13:00 time close"
    if d.reason == mt5.DEAL_REASON_EXPERT:
        return "bot close"
    if d.reason == mt5.DEAL_REASON_SO:
        return "stop out"
    return "manual/other"


def trades_info():
    """ticket -> row dict from trades.csv (and the old trades_v3.csv)"""
    info = {}
    for path in (OLD_TRADES_FILE, TRADES_FILE):
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    info[str(row.get("ticket", ""))] = row
    return info


def utc(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc)


def excursions(p):
    """Furthest price went against (MAE) and in favour (MFE) of the trade while open.
    Uses ticks (bid for BUY, ask for SELL = the price the trade closes at); falls back to 1m candles."""
    buy = p["side"] == "BUY"
    entry = p["entry"]
    lo = hi = None
    ticks = mt5.copy_ticks_range(p["symbol"], utc(p["open_ts"]), utc(p["close_ts"] + 1), mt5.COPY_TICKS_ALL)
    if ticks is not None and len(ticks):
        px = [float(x) for x in (ticks["bid"] if buy else ticks["ask"]) if x > 0]
        if px:
            lo, hi = min(px), max(px)
    if lo is None:
        r = mt5.copy_rates_range(p["symbol"], mt5.TIMEFRAME_M1, utc(p["open_ts"] - 59), utc(p["close_ts"]))
        if r is None or not len(r):
            return None
        lo, hi = float(min(r["low"])), float(max(r["high"]))
    against = max(0.0, entry - lo) if buy else max(0.0, hi - entry)
    favour = max(0.0, hi - entry) if buy else max(0.0, entry - lo)
    otype = mt5.ORDER_TYPE_BUY if buy else mt5.ORDER_TYPE_SELL

    def usd(dist):
        if dist <= 0:
            return 0.0
        target = entry + dist if buy else entry - dist
        v = mt5.order_calc_profit(otype, p["symbol"], p["lot"], entry, target)
        return abs(v) if v is not None else None

    return usd(against), usd(favour)


def duplicates(start_ts):
    """position_id -> names of other scripts that opened the same asset + side within 5 min."""
    names = {sc.MAGIC: sc.NAME for sc in SCRIPTS}
    deals = mt5.history_deals_get(datetime(2020, 1, 1), datetime.now() + timedelta(days=2)) or []
    ins = [d for d in deals if d.entry == mt5.DEAL_ENTRY_IN and d.magic in names and d.time >= start_ts]
    out = {}
    for a in ins:
        others = sorted({names[b.magic] for b in ins
                         if b.magic != a.magic and b.symbol == a.symbol and b.type == a.type
                         and abs(b.time - a.time) <= DUP_WINDOW_SEC})
        if others:
            out[a.position_id] = others
    return out


def sync_sheet(start_ts, force=False):
    sent = set()
    if os.path.exists(SENT_FILE):
        with open(SENT_FILE, encoding="utf-8") as f:
            sent = set(line.strip() for line in f if line.strip())
    closed = closed_positions(start_ts)
    new = [p for p in closed if str(p["position_id"]) not in sent]
    if not new and not force:
        return 0
    info = trades_info()
    feats = load_features()
    dups = duplicates(start_ts) if new else {}
    rows = []
    for p in new:
        after_win = any(q["magic"] == p["magic"] and q["symbol"] == p["symbol"] and q["net"] > 0
                        and 0 <= p["open_ts"] - q["close_ts"] <= 3600 for q in closed)
        row = info.get(str(p["position_id"]), {})
        sig, spread, risk = row.get("signal_close", ""), row.get("spread", ""), row.get("risk_usd", "")
        risk_f = float(risk) if risk else 0.0
        try:
            exc = excursions(p)
        except Exception:
            exc = None
        mae, mfe = exc if exc else (None, None)
        rows.append({
            "position_id": p["position_id"], "script": p["script"], "symbol": p["symbol"],
            "side": p["side"], "lot": p["lot"], "entry": p["entry"], "exit": p["exit"],
            "open_time": f"{datetime.fromtimestamp(p['open_ts']):%Y-%m-%d %H:%M:%S}",
            "close_time": f"{datetime.fromtimestamp(p['close_ts']):%Y-%m-%d %H:%M:%S}",
            "net": p["net"], "risk": float(risk) if risk else "", "spread": spread,
            "signal_price": sig, "after_win": after_win,
            "duration_min": round((p["close_ts"] - p["open_ts"]) / 60, 1),
            "exit_reason": p["reason"],
            "mae_usd": round(mae, 2) if mae is not None else "",
            "mae_r": round(mae / risk_f, 2) if mae is not None and risk_f else "",
            "mfe_usd": round(mfe, 2) if mfe is not None else "",
            "mfe_r": round(mfe / risk_f, 2) if mfe is not None and risk_f else "",
            "atr": row.get("atr", ""), "adx": row.get("adx", ""),
            "duplicate": ", ".join(dups.get(p["position_id"], [])),
            "session": session_of(p["open_ts"]), "news": row.get("news_30m", ""),
            "features": feats.get(str(p["position_id"]), "")})
    acc = mt5.account_info()
    body = json.dumps({"secret": SHEET_SECRET, "balance": acc.balance if acc else None,
                       "trades": rows, "scripts": [sc.NAME for sc in SCRIPTS]}).encode("utf-8")
    req = urllib.request.Request(SHEET_URL, data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "sheet refused"))
        with open(SENT_FILE, "a", encoding="utf-8") as f:
            for p in new:
                f.write(f"{p['position_id']}\n")
        return len(new)
    http_post_async("sync_sheet", req, 30, _after)


# ---------------------------------------------------------------- main
# v37: if mt5_path.txt is in the bot folder, the bot connects ONLY to that MT5 (needed when 2 MT5 run on one VPS)
_MT5_FILE = os.path.join(FOLDER, "mt5_path.txt")
MT5_PATH = open(_MT5_FILE, encoding="utf-8").read().strip().strip('"') if os.path.exists(_MT5_FILE) else ""

def main():
    if not MT5_PATH:
        print("STOP: BOT_GROUP needs mt5_path.txt in its folder (the path of the SECOND MT5 terminal64.exe), so it never")
        print("      trades on the main bot's account.")
        input("Press Enter to close...")
        return
    # Wait for MT5 (it may still be opening after the laptop starts)
    while True:
        if (mt5.initialize(path=MT5_PATH) if MT5_PATH else mt5.initialize()):
            acc = mt5.account_info()
            if acc is not None:
                break
            mt5.shutdown()
        print(f"{datetime.now():%H:%M:%S}  waiting for MT5 to open and log in...")
        time.sleep(30)

    acc = mt5.account_info()
    if acc is None or acc.trade_mode != mt5.ACCOUNT_TRADE_MODE_DEMO:
        print("STOP: this is not a DEMO account. Bot will not run.")
        mt5.shutdown()
        input("Press Enter to close...")
        return
    print(f"Connected: {acc.login} | {acc.server} | balance {acc.balance:,.2f}")

    term = mt5.terminal_info()
    if term is not None and not term.trade_allowed:
        print("WARNING: 'Algo Trading' is OFF in MT5 - press it so it turns green.")

    for s in SYMBOLS:
        if not mt5.symbol_select(s, True):
            print("Symbol not found:", s)

    start_ts = get_start_ts()
    brain_load()                           # v39
    BRAIN["start_ts"] = start_ts
    orderflow.start()            # v11: Coinbase BTC trades for S61-S63 (runs in the background)
    print(f"BOT_GROUP SMALL BOT v19h (trial team of 16) v19g (trial team of 14) v19f (SPREAD scripts BIG only) v19e (57 more off for good) v19d (TRIAL: all BIG scripts here until 1 Mar) v19c (MARKET TURNED rule) v19b (WIN30 off) v19a (MKTAG: 75%+ same-way losing -> stop) v18z (MKTAG against only winning BIG trades) v18y (spread rule 5%) v18x (no secrets in code) v18w (HOURS PASS: all_hours scripts trade 12-16 / 20-24 too) v18v (IMMUNE off) v18u (week +100$/month +400$ per 1000$ target stop) v18t (bad day after 5 losers, was 6) v18s (no Monday hour block) v18r (gold S25 + S188 skip IMMUNE) v18q (MKTAG losing check counts this asset too) v18p (OPPOSITE/DAYDIR/CHOP/AFTERNEWS/SOFT20/ASSET3 always ON) v18o (comment shows the real target) v18n (MKTAG: no trade against the BIG bot's open trades) v18m (LOCK stop at 95% of target) v18l (fixed scripts replace the old ones) v18k (own paper verdict sticks) v18j (no guards, ASSET3, HOT2) v18i (guards stop Friday 14:00) v18h (PROTECT GOOD DAY: +20$ per 1000$ then back to half -> close all) v18g (BIG bad day = shadow only here, own bad day still stops) v18f (2-year test needed to join) v18e (RUBBER follows BIG) v18d (lot follows BIG) v18c (midnight bad-day fix) v18b (sheet shows WAIT BIG) v18 (only BIG-proven scripts, bad day from BIG, guards follow BIG, IMMUNE/CROWD80/AFTER16/BRAKE follow BIG, phone message per trade) v17z (11 scripts own stop/target from the 2-year test) v17y (rules DAYDIR/CHOP/OPPOSITE/AFTERNEWS/ASIAIDX/SOFT20/WIN30 follow the BIG bot's rules brain; gold/BTC min lot max 1.5x risk; FORCE_REAL full lot) v17x (2-year-tested scripts from tested.json join here at once, full lot) v17w (10 winning short scripts from the BIG bot back here at full lot: S09, S25 gold, S993, S1055, S1057, S1058, S1062, S1063 silver, S1064, S9065) v17v (NIGHT: no new trades 20:00-24:00 Cairo, guards too; open trades keep running) v17u (ONE day limit: normal scripts + guards together, then everything closes) v17t (F7034 guards S9373-S9375 removed: their signal repaints) v17s (guards exit at their own target/stop, no LOCK) v17r (LOT CAP 2x, lotcap.csv) v17q (F7033 guards replaced by the fast F7034 copy + slow scripts skipped, sheets/news in the background, wakes 0.5 s after each minute closes, slow-round note, QuickEdit off) v17p (12 bad-day guards) v17o (8 bad-day guards, +2 on US30) v17n (Sunday BTC: 4 scripts without hours 06-21) v17m (BAD-DAY GUARDS after 6 losers, half lot) v17l (slow scripts 1.5x after 10 trades +0.40R, same as main) v17k (selected team: 48 tested scripts, untested ones back when proven in main) v17j (DAY5 off, loss budget off, comeback 20 paper/7 days/+0.10R max 1 a week) v17i (spread rule > 3.4% of ATR + comeback on 3+ days, same as main) v17h (lot follows the account balance; WIN ladder 2x after +30$ / 3x after +60$, same as main) v17g (S19 InsideBar JP225 to paper by hand; index trades except USTEC 00-06 Cairo half lot) v17f (WIN30: 1.5x lot once today closed >= +30$) v17e (screen shows lot/$ at TP/SL) v17d (paper promotions join only after proving themselves in the main BOT) v17c (LOCK: at the target the stop moves to +half and the trade runs to 2x + day limit -40$ close all) v17b (BTC Sunday only 06:00-21:00 Cairo + signals to RULES sheet) v17 (every refused trade + would-win/lose + $ saved -> separate RULES sheet) v16 (no new trade while a trade in the other direction is open on the same asset) v15 (back-and-forth day block for 20m-2h scripts + half lot after -20$ closed today) v14 (no new trades 5h after US CPI / NFP / FOMC + 30m-2h scripts no trade against today's move + paper-promoted silver scripts allowed) v12 (silver OFF; no new trades 12:00-16:00 Cairo; FAST brain: 5 trades avg < -0.3R -> paper) v11 (news: no new trades 60 min before / 60 after + SHADOW close-before-news + SHADOW after-news; max 1 sentiment open; no Always/Random graduates) v10 (promoted scripts keep their history on restart) v9 (+ SHADOW +60$ day target, paper note only) v8 (shared brain with BOT: OFF in both, main-BOT winners join here) (second account) + paper graduates + BRAIN 2 (per script + asset, 8 trades, losers on paper, 1.5x winners, watch log, Telegram): DAY LOSS LIMIT -60$ for the whole bot, no profit target, only 12 winning sentiment scripts | DEMO TRADING mode (version 37 - 21 losing scripts removed (NZD/EURGBP/USDCAD out), 5 scripts 24h, + S165 gold, S34 JP225. v36: gold/JP225 day stops and gold max-3-open OFF (demo); no new trades 12-15 Cairo; S25 gold target 1:1; 15m signals up to 7 min late; CNN 35/65; + silver/oil/gold sentiment. Before: 3 losses in 60 min -> 2h pause; Random removed; Finlogix index sentiment (US30/USTEC/JP225/HK50); sentiment scripts on 15 assets (Myfxbook) + CNN Fear & Greed on US30/USTEC, against + with; Monday hours 02 03 08 09 12 20 22 off; S916 gold ORB, S959 gold Sandwich; 5 batch-8 scripts; Saturday off, Friday no new trades from 14:00 Cairo; gold/JP225/USTEC hours; JP225/gold day stop -20$, gold max 3 open, BTC 2-day limit). {len(SCRIPTS)} scripts, stops x{SL_MULT}. Cairo time now: "
          f"{(datetime.now(CAIRO) if CAIRO is not None else datetime.now()):%H:%M} {'(zoneinfo)' if CAIRO is not None else '(computer clock - install tzdata)'}. "
          f"{'24 hours' if ALL_DAY else 'Hours 03-05 + 08-12 Cairo'} | "
          f"daily +-3% {'ON' if DAILY_LIMITS else 'OFF (demo)'} | $750 = {'stop' if FLOOR_STOPS else 'flag only (demo)'} | "
          f"news blackout +-{NEWS_BLACKOUT_MIN} min | Friday 20:30 UTC close (not BTC)")
    for sc in SCRIPTS:
        st = script_stats(sc.MAGIC, start_ts)
        print(f"  {sc.NAME:<28} wallet {st['wallet']:>9,.2f} | today {st['today']:+7.2f}")
    print("-" * 60)

    last_sync = 0
    last_sync_ok = None
    sheet_error = ""
    last_seen = {}
    close_errors = {}
    states = {(sc.NAME, s): {} for sc in SCRIPTS for s in script_symbols(sc)}

    tg(f"started ({len(SCRIPTS)} scripts, {len(BRAIN['off'])} script+asset on paper)")
    ALERT = {"mt5": False, "last_open": time.time(), "quiet_sent": False}
    try:
        _RT = {"alive": time.time(), "last": 0.0}
        while True:
            _t_round = time.time()
            try:
                http_drain()                           # 09DEC: follow-up of finished sheet / news requests
            except Exception as err:
                print(f"{datetime.now():%H:%M}  background request error: {err}")
            if time.time() - _RT["alive"] >= 600:      # 09DEC: one line every 10 min = the bot is running
                _RT["alive"] = time.time()
                print(f"{datetime.now():%H:%M}  alive - last round {_RT['last']:.1f}s")
            try:
                load_graduates(states)                 # v40: promoted scripts from BOT_PAPER
                guard_load(states)                     # v17m: bad-day guards
                shared_sync(states, start_ts)          # v43: shared brain with the other bot
                force_real_apply(states)               # 11DEC_C
            except Exception as err:
                print(f"{datetime.now():%H:%M}  graduates error: {err}")
            if mt5.account_info() is None:                      # v39: MT5 lost -> alert once, try to reconnect
                if not ALERT["mt5"]:
                    ALERT["mt5"] = True
                    tg("MT5 disconnected - trying to reconnect")
                mt5.shutdown(); time.sleep(20)
                (mt5.initialize(path=MT5_PATH) if MT5_PATH else mt5.initialize())
                continue
            if ALERT["mt5"]:
                ALERT["mt5"] = False
                tg("MT5 connected again")
            _cn = datetime.now(CAIRO) if CAIRO is not None else datetime.now()
            if time.time() - ALERT["last_open"] > 12 * 3600 and _cn.weekday() < 5 and not ALERT["quiet_sent"]:
                ALERT["quiet_sent"] = True
                tg("no new real trade for 12 hours - please check the bot")
            refresh_news()
            ROUND["n"] += 1
            if ROUND["n"] % 720 == 2:        # about once an hour
                print(f"{datetime.now():%H:%M}  order flow (Coinbase): {orderflow.status()}")
            pending = []            # every signal of this round (5m + 15m), opened after all are found
            for tf in ("M1", "M5", "M10", "M15", "M30", "H1", "H2", "H4"):
                bar_sec = TF_SECONDS[tf]
                tf_scripts = [sc for sc in SCRIPTS if script_tf(sc) == tf]
                if not tf_scripts:
                    continue
                tf_syms = {x for sc in tf_scripts for x in script_symbols(sc)}
                for s in SYMBOLS:
                    if s not in tf_syms:              # v17: only read candles some script needs
                        continue
                    rates = mt5.copy_rates_from_pos(s, TIMEFRAMES[tf], 0, BARS + 1)
                    if rates is None or len(rates) < BARS:
                        continue
                    closed = rates[:-1]
                    t = int(closed[-1]["time"])

                    key = (tf, s)
                    if key not in last_seen:
                        last_seen[key] = t
                        print(f"{s} {tf}: last closed candle {datetime.fromtimestamp(t):%Y-%m-%d %H:%M}")
                        continue
                    if t <= last_seen[key]:
                        continue
                    last_seen[key] = t

                    bar_dt = datetime.fromtimestamp(t)
                    ctx = {"symbol": s, "get": get_closed, "day_open": day_open, "tf": tf,
                           "bar_seconds": bar_sec, "news_near": news_near, "bar_signals": [],
                           "news_loaded": NEWS["events"] is not None}
                    market = market_state(s, closed)
                    indicators.BAR_SECONDS = bar_sec
                    for sc in tf_scripts:           # S47 consensus is last in the list on purpose
                        if s not in script_symbols(sc):
                            continue
                        if sc.NAME in SLOW_SKIP:
                            continue
                        _tc = time.time()
                        try:
                            sig = sc.check(closed, states[(sc.NAME, s)], ctx)
                        except Exception as err:
                            print(f"{bar_dt:%H:%M}  {sc.NAME}  {s}  ERROR: {err}")
                            continue
                        finally:
                            if time.time() - _tc > SLOW_SCRIPT_SEC:      # 09DEC: a script that freezes the bot is dropped
                                SLOW_SKIP.add(sc.NAME)
                                print(f"{datetime.now():%H:%M}  SLOW SCRIPT {sc.NAME} took {time.time() - _tc:.0f}s - skipped until restart")
                        if not sig:
                            continue
                        ctx["bar_signals"].append((sig.get("family") or getattr(sc, "FAMILY", sc.NAME), sig["side"]))
                        sig = dict(sig)
                        sig["bar_seconds"] = bar_sec
                        sig["sl_dist"] = sig["sl_dist"] * SL_MULT
                        if sig.get("tp_dist"):
                            sig["tp_dist"] = sig["tp_dist"] * SL_MULT
                        if sc.NAME in TP_1R:                # v36: target = 1x stop for these scripts
                            sig["tp_dist"] = sig["sl_dist"]
                        _tx = tpsl_x(sc.NAME, s)            # 15DEC_D: per-script stop / target from the 2-year test
                        if _tx and sig.get("tp_dist") and sig.get("sl_dist"):
                            _r = sig["tp_dist"] / sig["sl_dist"]
                            sig["sl_dist"] = sig["sl_dist"] * _tx[0]
                            sig["tp_dist"] = sig["sl_dist"] * _r * _tx[1]
                        pending.append((sc, s, sig, t, bar_sec, market, bar_dt, plan_reason(sc, sig, t, bar_sec, market)))
                    indicators.BAR_SECONDS = 300
            _t_sig = time.time()

            try:
                day_guard()                # BOT_GROUP: -60$ day loss limit
            except Exception as err:
                print(f"{datetime.now():%H:%M}  day limit check error: {err}")
            try:
                news_shadow()              # v11: shadow close-before-news (paper note only)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  news shadow error: {err}")
            try:
                shadow_check()             # v9: shadow +60$ day target (paper note only)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  shadow +60 check error: {err}")
            try:
                brain_paper_update()       # v38: brain paper trades
                brain_check(start_ts)      # v39: ON/OFF check per script + asset after every closed trade
                brain_sheet_sync(start_ts)
                watch_sheet_sync()         # v41: WATCH opinions -> BRAIN sheet
            except Exception as err:
                print(f"{datetime.now():%H:%M}  brain error: {err}")
            try:
                rf_update()            # v17: refused trades -> result
                rf_sheet_sync()        # v17: rules results -> separate RULES sheet
            except Exception as err:
                print(f"{datetime.now():%H:%M}  rules sheet error: {err}")
            try:
                open_sheet_sync()      # live open trades -> BRAIN sheet (phone screen)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  open sheet error: {err}")
            try:
                sig_sheet_sync()       # v17b: signals -> RULES sheet (no need to open signals.csv on the VPS)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  signals sheet error: {err}")
            _t_dec = time.time()
            random.shuffle(pending)        # no script is always first or last
            pending.sort(key=lambda x: sent_score(x[0], x[1], start_ts))   # v11: sentiment with the best record first
            for sc, s, sig, t, bar_sec, market, bar_dt, why in pending:
                tick = mt5.symbol_info_tick(s)
                bid = tick.bid if tick else 0
                ask = tick.ask if tick else 0
                try:
                    action = why or decide(sc, s, sig, t, t + bar_sec, start_ts, market)
                except Exception as err:
                    action = f"ERROR {err}"
                try:
                    rf_note(sc.NAME, s, sig, action)        # v17: refused by a day rule -> follow it virtually
                except Exception as err:
                    print(f"{datetime.now():%H:%M}  refused-note error: {err}")
                if not str(action).startswith("OPENED") and hasattr(sc, "not_opened"):
                    sc.not_opened(states[(sc.NAME, s)])     # v34: blocked signal does not use up the sentiment extreme
                write_csv(SIGNALS_FILE, SIGNAL_HEADER, [
                    f"{bar_dt:%Y-%m-%d %H:%M}", sc.NAME, s, sig["side"], sig["close"],
                    bid, ask, round(ask - bid, 5), round(sig["sl_dist"], 5),
                    round(sig["tp_dist"], 5), action])
                print(f"{bar_dt:%H:%M}  {sc.NAME}  {s}  {sig['side']}  -> {action}")
                if str(action).startswith("OPENED"):
                    ALERT["last_open"], ALERT["quiet_sent"] = time.time(), False
            try:
                day_guard()
            except Exception as err:
                print(f"{datetime.now():%H:%M}  day limit check error: {err}")
            try:
                manage_open_trades()
                close_old_btc()
            except Exception as err:
                print(f"{datetime.now():%H:%M}  trailing/time exit error: {err}")
            close_for_weekend(close_errors)
            if SHEET_URL and time.time() - last_sync >= SHEET_EVERY_SEC:
                last_sync = time.time()
                try:
                    first = sheet_error == "" and last_sync_ok is None
                    n = sync_sheet(start_ts, force=first)
                    if first:
                        print(f"{datetime.now():%H:%M}  sheet: connected OK")
                    if n:
                        print(f"{datetime.now():%H:%M}  sheet: sent {n} closed trade(s)")
                    last_sync_ok = True
                    sheet_error = ""
                except Exception as err:
                    if str(err) != sheet_error:
                        print(f"{datetime.now():%H:%M}  sheet not updated (will retry): {err}")
                        sheet_error = str(err)
            _RT["last"] = time.time() - _t_round
            if _RT["last"] > 20:                       # 09DEC: tells where a slow round spent its time
                print(f"{datetime.now():%H:%M}  slow round {_RT['last']:.0f}s: candles+signals {_t_sig - _t_round:.0f}s, "
                      f"brain+sheets+day checks {_t_dec - _t_sig:.0f}s, trades+rest {time.time() - _t_dec:.0f}s")
            time.sleep(max(0.3, min(5.0, 60.5 - (time.time() % 60))))   # 09DEC: wake 0.5 s after each minute closes
    except KeyboardInterrupt:
        print("Stopped.")
    except Exception as err:
        tg(f"CRASHED: {err} - restarting in 30 s (run_bot.bat)")
        raise
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    main()
