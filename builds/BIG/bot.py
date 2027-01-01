# re-push 01JAN_B2 (1 Jan 23:29): same code as 01JAN_B, new sha so the UPDATER picks it up again
# bot.py - BIG 52z35 (2026-12-31, 31DEC_F): = 52z34 + BOOST and WIN30 OFF for good (Aly 31 Dec 21:51 - cancelled rules). RULES sheet:
#   BOOST 18 events -12.5$, WIN30 20 events -5.5$.
# bot.py - BIG 52z34 (2026-12-31, 31DEC_E): = 52z33 + MKTAG like SMALL v19a (Aly 31 Dec 21:32): 'against' part only when at least half of
#   those opposite trades are WINNING; 'same way' part when 75%+ of them are losing (was: all). 2-year test: refused against losing trades
#   avg -0.01R (nothing saved), same-way 75-99% losing rare (n2, -0.05R).
# bot.py - BIG 52z33 (2026-12-31, 31DEC_D): = 52z32 + SPREAD RULE 3.4% -> 5% of the 5m ATR (Aly 31 Dec 21:09). 2-year test on the current
#   assets (5m ATR like the bot): trades with spread 3.4-5% avg +0.055R (n714) vs +0.035R under 3.4%; above 5% still refused.
# bot.py - BIG 52z32 (2026-12-31, 31DEC_C): = 52z31 + ALERT15 LIVE (Aly 31 Dec 20:51 "no paper, real"): a 2-year-tested script's trade
#   that opens within 60 min after a MARKET ALERT candle on its asset (15m candle with range > 3.5x ATR14 AND tick volume > 3.5x its
#   20-candle average) gets 1.5x lot. Exness 6y on the S94xx scripts: those trades avg +0.091R vs +0.003R for the rest (24/25/26 all +).
# bot.py - BIG 52z31 (2026-12-31, 31DEC_B): = 52z30 + NO SECRETS IN THE CODE - sheet link/secret read from Desktop\SHARED\secrets.json
#   (made once by make_secrets.py) so this file can go through GitHub + the UPDATER.
# bot.py - BIG BOT version 52z30 (2026-12-31, 31DEC_A = 30DEC_A + MKTAG also for guards (BDG) - Aly 31 Dec 07:12; MTF stays free of it (Aly 07:15: MTF is the direction sensor);
#   + BASKET SHADOW (Aly 07:19, paper only - closes nothing): when 2+ open bot trades (not MTF) together reach +24$, it writes what closing
#   them all then would have made vs what they really make, to the BRAIN sheet tab 'BOT BASKET - status'. Reviewed with Aly on 8 Jan).
# bot.py - BIG BOT version 52z29 (2026-12-30, 30DEC_A = 29DEC_A + candles to the BRAIN sheet every 15 min for Claude's hourly look, no orders, Aly).
# bot.py - BIG BOT version 52z41 (2027-01-02, 02JAN_B, Aly 00:55): the removed-for-good scripts (31DEC_G + 01JAN_B) go OFF at start, so the sheet / Matrix count is real.
# bot.py - BIG BOT version 52z40 (2027-01-01, 01JAN_C, Aly 23:35): FAST PROOF to SMALL now needs 8 real trades on 4+ days, avg > 0 (was 4 on 3+ days).
# bot.py - BIG BOT version 52z39 (2027-01-01, 01JAN_B, Aly 23:07): + 12 S94xx off for good (lose or ~0 on the unseen 2016-2020 data: S9416 S9418 S9425 S9426 S9428 S9433 S9439 S9444 S9447 S9450 S9453 S9454).
# bot.py - BIG BOT version 52z38 (2027-01-01, 01JAN_A, Aly 14:05): + 8 S94xx off for good (lose on the Exness 6-year test: S9406 S9407 S9409 S9413 S9422 S9424 S9427 S9429).
# bot.py - BIG BOT version 52z37 (2026-12-31, 31DEC_H): + 4 more off for good (S935 BTC failed 2y+6y, S152 MIRROR fast, 2 silver graduates).
# bot.py - BIG BOT version 52z36 (2026-12-31, 31DEC_G, Aly 23:47): REMOVED_31DEC - 41 script+asset pairs off for good (37 failed the Exness 6-year test, 4 losing sentiment).
# bot.py - BIG BOT version 52z28 (2026-12-29, 29DEC_A = 28DEC_E + Monday hour block removed for all scripts, Aly). 52z27 (28DEC_E = 28DEC_D + fast-proof scripts free of ASSETCUT / ASSET3 / Monday block, Aly). 52z26 (28DEC_D = 28DEC_C + S25 gold target 1.5x the stop instead of 1x, Aly). 52z25 (28DEC_C = 28DEC_B + TURN2 LIVE: 2 same-direction losers in 4h -> no new trade that way, Aly). 52z24 (28DEC_B = 28DEC_A + minute log of open trades in open_log\open_YYYY-MM-DD.csv, Aly): = 52z23 + MKTAG 'all same-way trades losing -> no trade' now counts the open trades on THIS asset too
#   (was other assets only; 28 Dec a 2nd US30 sell opened next to a losing US30 sell). 2-year test: refused trades -0.09R / -0.16R, both years (was ~0).
# bot.py - BIG BOT version 52z22 (2026-12-26, 26DEC_A; + 27 Dec comment shows the real target $ and its 60% when MT5's TP is the far LOCK/RUNNER cap): = 52z21 + MTF S9403-Medium paper only (out of the sensor; Long/Swing stay)
#   + FAST PROOF: tested_big.json "proof": "fast" (2-year + 5-year passed) -> offered to SMALL after 4 trades on 3+ days, avg > 0.
# 52z21 (2026-12-25, 25DEC_A): = 52z20 + MKTDIR SHADOW (trade with 80%+ of the other assets' 4h move; normal lot, only recorded)
#   + MKTAG LIVE (no new trade against 80%+ of 2+ trades open on other assets, or with them when they are all losing; nothing is closed)
#   + S9035 FastMACD MIRROR on BTC off for good (Aly 24 Dec) (MTF Medium/Long/Swing stay in BIG as sensor, Aly 25 Dec)
#   + MTF scripts are never sent to paper by the brain (they are the direction sensor, Aly 25 Dec)
#   + writes Desktop\\SHARED\\open_BOT.json (open normal trades, every minute) for the SMALL bot's MKTAG.
# 52z20 (2026-12-24, 24DEC_A): = 52z19 + LOCK stop at 95% of the target instead of +half (LOCK_AT 0.95;
#   runner keeps its 3x -> 2x step) + PROTECT70 for S9417 only (at 70% of target, stop to +40%)
#   + BE60 for every LOCK trade (at 60% of target, stop to entry +3% of target). SMALL unchanged (moves there only after BIG proves it).
# 52z19 (2026-12-23, 23DEC_C): + REPLACED: a tested_big.json item with "replaces" (fixed script from the Loss reasons
#   review) stops the old script for good (refused, OFF in the shared brain so SMALL drops it too).
#   = 52z18 + ASSETCUT LIVE (2 losers on an asset - closed, or open at -0.7R ->
#   close its open trades, asset off till 00:00 Cairo) + HOT2 SHADOW. SMALL unchanged (keeps ASSET3; HOT2 turns off there by itself).
# 52z18 (2026-12-23, 23DEC_A): = 52z17 + LAB MODE (Aly 23 Dec): -40$ day limit, GIVEBACK CLOSE, 4-loser BAD DAY,
#   PROTECT GOOD DAY and the 3-losses-in-60-min pause are SHADOW rules in BIG (DAY40 / GBCLOSE / BADDAY4 / GOODDAY / BURST in the RULES sheet),
#   scripts keep trading for real; only ASSET3 still stops (one asset till 00:00). SMALL keeps all its day stops.
# 52z17 (2026-12-22, 22DEC_A): = 52z16e + no guard mode (guards = test scripts every day, stop on a bad day),
#   ASSET3 (3 losers on an asset -> asset off till 00:00, LIVE), HOT2 (asset with 2 wins while the day is losing -> 1.5x, LIVE).
# bot.py - BIG BOT version 52z16e (2026-12-18, 18DEC_C): = 52z16d + guards stop on Friday from 14:00 Cairo (like the normal scripts).
# bot.py - BIG BOT version 52z16d (2026-12-18, 18DEC_B): = 52z16b + HK50, STOXX50, XAGUSD, USOIL, UK100 off. 52z16b (17DEC_B): = 52z15 + NO CURRENCIES except EURUSD: no trades on other FX pairs (NO_FX / is_fx). 52z15 (16DEC_E): = 52z14 + brain_BOT.json "big" items carry "lotx" (this bot's lot for the
#   script: 1.0 or 1.5) so the SMALL bot uses the same lot (Aly 17 Dec: SMALL follows BIG's proof for the lot too).
# bot.py - BIG BOT version 52z14 (2026-12-16, 16DEC_D): = 52z13 + RUBBER (Aly 16 Dec, SHADOW first): a signal AGAINST its asset's sharp
#   last-30-minute move (> 1.5x a normal 30-min move) -> 1.5x lot when the rules brain makes it LIVE. 2-year test on the plan scripts:
#   those trades +0.16R / +0.16R per trade (other trades ~+0.02R), 10 of 12 assets positive, neighbour settings positive.
# bot.py - BIG BOT version 52z13 (2026-12-16, 16DEC_C): = 52z12 + smart AFTER16 (unpinned) + SOFT20 pinned SHADOW + CROWD80 / DAYDIR24 / BRAKE shadow + bad-day flag for SMALL (16DEC_C: NO phone message per trade here - only the SMALL bot sends them)
#   + GUARD JUDGE: guard 8+ real trades avg >= +0.25R -> SHARED\guards_BOT.json -> the SMALL bot loads it; last 8 avg <= 0 -> OFF in both bots.
# bot.py - BIG BOT version 52z12 (2026-12-16, 16DEC_A): = 52z11 + MTF Scalp (S9401) and Short (S9402) OFF in BIG (paper only).
# bot.py - BIG BOT version 52z11 (2026-12-15, 15DEC_D): = 52z10 + per-script stop / target (TPSL_X) for 11 scripts from the 2-year test.
# bot.py - BIG BOT version 52z10 (2026-12-15, 15DEC_B): = 52z9 + MTF BAG (Aly 15 Dec): the 5 MTF scripts (S9401-S9405 "-ALY-MTF-")
#   trade in this account but as a SEPARATE BAG:
#   - their own day limit: MTF closed + open <= -250$ -> only the MTF trades close and no new MTF trades until 00:00 Cairo;
#   - they are NOT counted anywhere in the BIG bot's day: -40$ day limit, GIVEBACK CLOSE, 4-loser BAD DAY, WIN30 / SOFT20 / good-day /
#     DAY30 / DAY5, bot pause after 3 losses, OPPOSITE / BOOST / IMMUNE / ASSETPAUSE / IDXSAME - and those BIG day rules don't stop them;
#   - plain lot (the brain's per-script lot only, no WIN30 / SOFT20 / boosts), no rules brain events; LOCK exits like normal scripts;
#   - the brain still sends a losing MTF script+asset to paper; winners move to SMALL only by the normal share rule.
#   Log: mtf_bag.csv.
# bot.py - BIG BOT version 52z9 (2026-12-15, 15DEC_A): = 52z8 + (Aly 15 Dec, one combined update)
#   1. tested_big.json (Desktop\SHARED, copied by BOT_PAPER from GitHub): new scripts (daily batch + MTF family) trade FULL lot here
#      from the first trade; they never go to the SMALL bot directly (SMALL reads only tested.json).
#   2. guards_big.json (Desktop\SHARED): new bad-day guards load by themselves (no install needed).
#   3. GIVEBACK CLOSE (LIVE trial): once today's closed + open of all bot trades has reached +40$ and falls back to half of that
#      peak -> every bot trade closes and no new trades until 00:00 Cairo. Every trigger logged in giveback_close.csv.
#   4. S1042-FearGreed-USTEC: no trade AGAINST the H1 trend (H1 close vs EMA50 <= -1 ATR against the trade).
#   5. Gold / BTC at the min lot: only if the loss at the stop is <= 1.5x the normal risk (was up to 25$), else skipped.
#   6. Rules brain: ASSETPAUSE (1st loser on an asset -> that asset paused 1 h, 2nd loser -> off till 00:00) and IDXSAME
#      (no index trade against other indices that all already reached their target) as SHADOW - the brain decides.
#      PROBE shows OFF (it is off). rules_BOT.json (for the SMALL bot) written every hour, with pinned rules listed.
# bot.py - BIG BOT version 52z8 (2026-12-11, 11DEC_F): = 52z7 + AFTER16 pinned to SHADOW again (Aly 11 Dec: the BIG bot is the lab, it must
#   keep collecting trades after 16:00) + TESTED: scripts in Desktop\SHARED\tested.json (passed the 2-year test) trade FULL lot from the first trade.
# bot.py - BIG BOT version 52z7 (2026-12-11, 11DEC_C): = 52z6 + AFTER16 unpinned (the rules brain may switch it LIVE by its live results).
# 52z6 (11DEC_B): rules-brain rule NIGHT20 (no new trades 20:00-24:00 Cairo) as SHADOW, pinned. Full 2-year sim with all rules: +222$/+111$, all 4 half-years better; runner not in the sim.
# bot.py - BIG BOT version 52z5 (2026-12-10, 10DEC_D): ONE -40$ day limit (Aly) - today's closed + open of ALL bot trades, guards included;
#   at the limit every bot trade (guards too) is closed and nothing opens until 00:00 Cairo. Guards' own -40$ stop OFF.
# bot.py - version 52w (2026-12-08): 4 more bad-day guards from the full hunt (Whale-NY + S430 on USTEC 1h, Whale-NY JP225 15m, S196 DE30 1h) - 12 guards.
# bot.py - version 52v (2026-12-08): 2 more bad-day guards on US30 (S959 sandwich 15m, S8620 Whale-NY 1m) - 8 guards.
# bot.py - version 52u (2026-12-08): Sunday BTC 06-21 Cairo - S428 / S101 / S310 / S102 trade without their own script hours (Aly).
# bot.py - version 52t (2026-12-08): BAD-DAY GUARDS (Aly): after 4 losing trades today the normal scripts stop and only 6 guard scripts trade (all hours, full lot, own -40$ stop);
#   PROBE OFF (2-year test: cost > saved); PROTECT GOOD DAY: today's closed best >= +40$ then back to half of it -> no new trades; SOFT20 back to full lot only above -10$.
# bot.py - version 52s (2026-12-08): AFTERSTOP pinned to SHADOW (Aly) + BTC on Sunday only 06:00-21:00 Cairo (same as BOT_GROUP; 2-year test: 00-06 and 21-24 lose).
# bot.py - version 52r (2026-12-05): + PROBE (Aly's idea, LIVE): the first 3 trades of each Cairo day are followed on PAPER inside the bot (no money);
#   if 2+ of them win -> normal trading, if not -> bad day, no new trades today. Signals before the verdict are paper too.
# bot.py - version 52q (2026-12-03): DAY5 + GIVEBACK40 pinned to SHADOW; 52p: loss budget OFF; 52o: comeback from paper = 20 paper trades on 7+ days avg >= +0.10R, max once a week; scripts offered to BOT_GROUP after 15 real trades on 5+ days avg >= +0.25R (slow: 8 on 4+ days, +0.45R); 1.5x lot here unchanged.
# v52h (2026-12-01): + every signal also sent to the RULES Google sheet ('BOT SIGNALS' tabs) - no need to open signals.csv.
# v52j (2026-12-02): the phone screen gets lot, $ at target and $ at stop for every open trade.
# v52i (2026-12-01): lot x1.25 (RISK_PCT 1.25, experiment) + DAY LIMIT -40$ close-all (closed today + open trades <= -40$ -> close every bot trade,
#   no new trades until 00:00 Cairo) + DAY30 now SHADOW (2-year test with LOCK: -30$ stop 18 bad days vs -40$ close-all 2; x1.25 +21% profit, 3 bad days).
# v52h (2026-12-01): every signal also sent to the RULES Google sheet.
# v52l (2026-12-02): + ASIAIDX (rules brain, LIVE): index trades except USTEC opened 00:00-06:00 Cairo at half lot.
# v52k (2026-12-02): + WIN30 (rules brain, LIVE): new trades 1.5x lot once today's closed result >= +30$.
# v52g (2026-11-27): + LOCK exit (target reached -> stop to +half, run to 2x target) + DAY30 rule LIVE (no new trades at -30$ closed today) + rules results to a separate RULES Google sheet (URL in Desktop\SHARED\rules_sheet.txt).
# v52f (2026-11-26): + OPPOSITE rule (LIVE, rules brain): no new trade while another trade is open on the same asset in the other direction.
# bot.py - version 52e (2026-11-26): + CHOP (LIVE, rules brain): 20m-2h scripts skip when today's candle changed colour 5+ times
#   + SOFT20 (LIVE, rules brain): half lot for the rest of the day once today's closed result <= -20$
#   (15m closes crossing today's open; 2-year test after the day rule: saves +11/+14R; 4/5/6 crossings all positive both years).
# version 52d (2026-11-25): AFTERNEWS changed + LIVE - no new trades for 5 hours after a US CPI / jobs (NFP) / FOMC news, all assets
#   + DAY DIRECTION (LIVE, judged by the rules brain): scripts whose trades last 30 min-2 h refuse trades AGAINST today's move of the asset
#   (2-year: against -0.21/-0.09R, with +0.05/+0.07R) = DAYDIR; scripts with 2 h+ trades get 1.5x WITH today's move (+0.15..+0.18R vs +0.08..+0.12R) = DAYBOOST, starts SHADOW (review: with the server-day open it was not better than the rest, so the brain must prove it first).
#   Under 30 min / unknown scripts: no day rule.
#   + FIX: scripts promoted from BOT_PAPER skip the 3.4%-of-ATR spread rule (their paper record already includes the spread; 1-minute and
#     silver promotions were blocked almost always: silver spread ~20% of a 15m ATR). The 2x-normal-spread rule still applies to them.
#   (2-year test: plan trades 0-4h after these news -0.14/-0.12R vs +0.11/+0.02R same hours on other days; 5h block saves +10R / +10R a year).
# bot.py - version 52c (2026-11-25): IMMUNE SYSTEM rule (LIVE, judged by the rules brain): every trade's entry "fingerprint"
#   (16 signs: same-direction / same-asset / opposite open trades, open total, today's closed R / best / give-back / losers
#   / trades, script's last 5 and asset's last 10 results, Cairo hour, weekday, hours since USD news, news today) is kept
#   with its result. A new signal is REFUSED when its 100 most similar past trades averaged below -0.1R. Memory starts with
#   5,729 backtest trades (immune_seed.csv) and grows with every real trade (immune_live.json). Backtest (learn one year,
#   test the other): +217 -> +232R and +252 -> +267R, refused trades -0.11 to -0.13R.
# bot.py - version 52 (2026-11-25): RULES BRAIN - like the script brain, but it judges the bot's RULES by their own real
#   results and switches each rule LIVE / SHADOW by itself: DAY5 (stop after 5 losers of 6$+), GIVEBACK40, BOOST (trend
#   1.5x) start LIVE; AFTER16 (no new trades from 16:00 Cairo), WILD2 (half lot on a wild night >= 2x) and v52b AFTERNEWS
#   (no new trades for the rest of the day after the asset's high-impact news) start SHADOW.
#   Each time a rule fires it is an EVENT: a refused trade is followed as a virtual trade (M1 candles), an opened trade by
#   its real result. Value of an event in $: refuse rule = -(trade result), half-lot rule = -half of the full result,
#   boost = the extra part. Judged on the last 30 events (rare day stops: last 8 event-days), only after 7+ days of
#   events; sum > 0 -> LIVE, else SHADOW; at most one change per rule every 3 days. Log rules_brain_changes.csv,
#   state rules_brain.json, rules proven 7+ days LIVE written to Desktop\SHARED\rules_BOT.json (for BOT_GROUP later).
# bot.py - version 51 (2026-11-25): TREND BOOST (live): a new trade gets 1.5x lot when 3+ bot trades are already open in
#   the same RISK direction (indices/BTC/oil/USDxxx BUY = risk-on; gold/silver/EURUSD/GBPUSD/AUDUSD/NZDUSD SELL = risk-on)
#   (max 2 counted per asset) AND all of them are in profit right now. Total lot multiplier capped at 1.5x (with the brain's 1.5x). Every boosted
#   trade is written to trend_boost.csv; the brain counts a boosted trade's R at 1x (boosted_tickets.json). Backtest (2 years, plan scripts): trades opened with 3+ same-direction trades open
#   +0.13/+0.12R vs alone +0.06/-0.01R. Day stops (5 big losers / give back 40$) and the 60$ loss budget still apply.
# bot.py - version 50b (2026-11-25): the 5-losers stop counts only BIG losers (loss of 6$ or more) - small 0.5x-lot trades
#   (e.g. BTC promotions losing 2-4$) are not counted. Give back 40$ unchanged.
# bot.py - version 50 (2026-11-25): 2 new DAY STOPS (LIVE): (1) 5 LOSERS - after the 5th losing bot trade closed today
#   (Cairo), no new trades for the rest of the day; (2) GIVE BACK 40$ - if today's closed result fell 40$ below its best
#   point of the day (best counted from 0), no new trades for the rest of the day. Every refused signal and every opened
#   trade is written to shadow_v50.csv (to see later what the stops cost or saved). Backtest on the
#   main-bot scripts (2 years): stopping after 4-5 losers kept the total and halved the worst day. Compared after ~2 weeks.
# bot.py - version 49 (2026-11-24): 2 more SHADOWS (write shadow_v49.csv, change nothing): (1) AFTER 16:00 Cairo - the
#   bad-day test (OUR_BAD_DAY) found plan trades opened after 16:00 Cairo lost in both backtest years (-109R), the demo is
#   mixed -> log "WOULD REFUSE" for every trade opened 16:00-24:00 Cairo; (2) WILD NIGHT - this asset's range 00:00-08:00
#   Cairo today vs the median of its last 20 nights (>= 2x / >= 3x = "wild night" -> would half lot). Compared after ~2 weeks.
# bot.py - version 48 (2026-11-24): + SHADOW "bad day -> half lot" (writes shadow_badday.csv, changes nothing): VIX >= 25
#   (Cboe daily close), CANARY (today's closed bot trades much worse than normal), STOP SPEED (today's losers die within 10 min
#   much more than normal), DAY AFTER A BAD DAY (yesterday in the worst 10% of the last 60 days); + phone alerts with the free
#   ntfy app (Desktop\SHARED\ntfy.txt = your secret topic name): whale trades, bad-day warning, start / crash / brain changes.
#   + SLOW scripts (< 2 real trades a week) reach the 1.5x stage (-> offered to BOT_GROUP) after 10 real trades avg >= +0.40R.
# bot.py - version 46 (2026-11-21): LOSS BUDGET (live: closed today + every open trade at its SL + the new trade must stay within 60$, else smaller lot / skip); SPREAD RULE (skip if spread > 3.4% of ATR); contrarian FLSent + Myfxbook FX-pair sentiment OFF for real (paper/shadow, back after 20 paper trades on 7+ days avg > 0); comeback needs the 8 paper trades on 3+ different days; shared OFF one-way (BOT_GROUP's OFF no longer copied here); SHADOW only (write, change nothing): expected-value check, direction cap, spread > 15% of stop, morning 06-09, 4-hour close
# bot.py - version 45 (2026-11-18): no new trades 60 min before / 30 min after high-impact news (was +-30 min)
# bot.py - version 44 (2026-11-18): promoted/shared scripts registered once (restart no longer resets their history or re-logs them)
# bot.py - version 43 (2026-11-18): + SHARED BRAIN with BOT_GROUP (OFF in one bot -> OFF in both; 1.5x winners offered to BOT_GROUP)
# bot.py - version 42 (2026-11-17): + gold/BTC own stop at min lot (max 25$), slow rule, pair rule for sentiment twins, promotion hours
# bot.py - version 41 (2026-11-15): + the session brain's WATCH opinions also go to the BRAIN sheet (tabs '... WATCH')
# bot.py - version 40 (2026-11-14): + scripts promoted by BOT_PAPER (graduates.json) start trading here by themselves (0.5x lot first 8 trades)
# bot.py - version 39 (2026-11-14): BRAIN 2 - per script + asset, after 8 trades, checked after every closed trade; back ON after the last 8 paper trades win; 1.5x lot for proven winners; WATCH log; Telegram alerts; brain sheet
# bot.py - version 38 (2026-11-13): + BRAIN (weekly: 15+ trades and avg R <= 0 -> paper trades only, back ON when it recovers)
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
import numpy as np                  # v52c: immune system (numpy comes with the MetaTrader5 package)
import json
import math
import os
import time
import threading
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
NO_FX = ("GBPUSD", "USDJPY", "AUDUSD", "AUDCAD", "USDCHF", "CADCHF", "EURCHF",
         "NZDUSD", "EURGBP", "USDCAD", "GBPJPY", "EURJPY", "AUDJPY",   # 17DEC_A (Aly): no currency trading; 17DEC_B: EURUSD kept (+5R live)
         "HK50", "STOXX50",   # 18DEC_A
         "XAGUSD", "USOIL", "UK100")   # 18DEC_B (Aly): silver, oil, UK100 off too (5-year test: 0 steady winners; live oil -58$, silver -28$)
         # 18DEC_A (Aly): Hong Kong + Europe 50 off too (live -134$ / -56$, weakest in the 2-year test)


def is_fx(sym):
    return str(sym).upper().startswith(NO_FX)


SYMBOLS[:] = [s for s in SYMBOLS if not is_fx(s)]
TRADING_HOURS = [(3, 5), (8, 12)]  # Cairo time
BARS = 300
SLOW_SCRIPT_SEC = 20       # 09DEC: a script whose check takes longer is skipped until restart
SLOW_SKIP = set()

START_WALLET = 1000.0
RISK_PCT = 1.25                # v52i: was 1.0 - lot x1.25 experiment (agreed 1 Dec)
ALL_DAY = True               # trade 24 hours (False = only TRADING_HOURS)
DAILY_LIMITS = False         # DEMO: no daily +3% / -3% stop. REAL: set True (counted per session)
NEWS_BLACKOUT_MIN = 30       # no entries this many minutes before/after high-impact news
NEWS_BEFORE_MIN, NEWS_AFTER_MIN = 60, 30   # v45: no new trades from 60 min before until 30 min after high-impact news
NEWS_EXEMPT = {"S01-Explosion", "S01-Explosion-15m"}   # comparison scripts that ignore the news
DAILY_TARGET_PCT = 3.0       # stop the day at +3% of the day-start wallet
DAILY_LOSS_PCT = 3.0         # stop the day at -3% (closed + open risk + new trade risk)
WALLET_FLOOR = 750.0
FLOOR_STOPS = False          # DEMO: a script at $750 keeps trading (the sheet only flags it).
                             # REAL account: set True so a script stops for good at $750.
CLOSE_HOUR = 13              # old 13:00 close - not used by the bot any more (backtest only)
MAX_SPREAD_X = 2.0           # skip if spread > 2x the asset's normal spread
DUP_WINDOW_SEC = 300         # duplicate flag: another script, same asset + side, within 5 min
LOSS_COOLDOWN_MIN = 60
MAX_SIGNAL_AGE_SEC = 90      # skip a signal found later than this after its candle closed (v23: 60 -> 90; longer for big timeframes)
WHALE_MAX_AGE_SEC = 45       # v26: a 1-minute signal older than this is skipped
MIN_LOT_MAX_RISK_X = 1.1     # min lot allowed if its risk is at most 1.1x the 1% risk (rounding)
MIN_LOT_NO_SHRINK = ("XAUUSD", "BTCUSD")   # v42: these keep the script's own stop at the min lot ...
MIN_LOT_MAX_USD = 25.0                     # v42: ... unless the min lot would lose more than 25$ at the stop (then skip)
MIN_LOT_RISK_X_MAX = 1.5                   # 15DEC_A (Aly): ... and never more than 1.5x the normal risk (S25 gold min lot risked 2.6x)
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


SHEET_URL = _secret("SHEET_URL_BIG")
if not SHEET_URL:
    print("WARNING: Desktop\\SHARED\\secrets.json missing - Google sheets OFF (run make_secrets.py once)")
SHEET_SECRET = _secret("SHEET_SECRET")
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
#           # v52d: "with / against today's move" = more than 1/10 of a normal day range
DAYBOOST_MIN = 0.10
# v52d: typical trade length (median minutes, 2-year backtest) per script ID + asset. 30-120 min -> DAYDIR (refuse against the day),
# 120+ min -> DAYBOOST (1.5x with the day), under 30 min or unknown -> no day-direction rule.
# whale scripts W1 (gold) / W2 (oil) last < 30 min but the 2-year whale test showed trades AGAINST the day are worse both years
# (-0.47/-0.43R vs with -0.42/-0.36R) -> listed as 60 so the day-direction block covers them.
DAYDIR_MIN_LEN = 20         # day rule from 20 min (not a strict 30): e.g. S807 JP225 (27 min) is covered too
TYPICAL_MIN = {'W1|XAUUSDm': 60, 'W2|USOILm': 60, 'F7049|BTCUSDm': 545, 'F7062|BTCUSDm': 740, 'F7064|BTCUSDm': 671, 'F7067|BTCUSDm': 439, 'S101|JP225m': 159, 'S101|BTCUSDm': 130, 'S102|BTCUSDm': 777, 'S103|US30m': 228, 'S122|STOXX50m': 106, 'S136|BTCUSDm': 583, 'S139|HK50m': 581, 'S152|BTCUSDm': 654, 'S152|DE30m': 900, 'S162|JP225m': 185, 'S162|UK100m': 34, 'S165|JP225m': 73, 'S165|XAUUSDm': 83, 'S170|JP225m': 63, 'S174|BTCUSDm': 152, 'S175|STOXX50m': 360, 'S184|XAUUSDm': 352, 'S188|XAUUSDm': 81, 'S190|BTCUSDm': 836, 'S192|BTCUSDm': 594, 'S193|USTECm': 159, 'S196|JP225m': 16, 'S305|EURUSDm': 314, 'S310|BTCUSDm': 288, 'S401|BTCUSDm': 495, 'S414|UK100m': 188, 'S428|BTCUSDm': 68, 'S429|DE30m': 44, 'S437|STOXX50m': 330, 'S438|BTCUSDm': 915, 'S465|USOILm': 189, 'S466|USOILm': 155, 'S68|JP225m': 224, 'S801|US30m': 107, 'S807|JP225m': 27, 'S815|USTECm': 33, 'S88|DE30m': 416, 'S916|XAUUSDm': 330, 'S95|USDJPYm': 145, 'S96|USTECm': 156, 'S97|USTECm': 512, 'S976|BTCUSDm': 748, 'S99|BTCUSDm': 600}
_DAYDIR_SC = {}


LOCK_ON = True               # v52g: LOCK - when price reaches the script's own target, the stop moves to +half of the target
LOCK_TP_X = 2.0              #        and the trade runs to 2x the target (broker TP is placed at 2x from the start)
LOCK_MIN_LEN = 20            #        only scripts whose typical trade is 20 min+ (unknown length -> yes); test by length: long +85R, medium +13R, short ~0
RUNNER_ON = True             # 09DEC (Aly 8 Dec): BTC / JP225 / gold - after the target the trade has no 2x cap,
RUNNER_ASSETS = ("BTCUSD", "JP225", "XAUUSD")   # the stop stays at +half; at 3x the target the stop moves to +2x the target
RUNNER_TP_X, RUNNER_STEP_AT, RUNNER_STEP_TO = 10.0, 3.0, 2.0   # 2-year test (live-like, no time exit): +3,601$ -> +4,440$, both years better
LOCK_AT = 0.95               # 24DEC_A (Aly): stop goes to 95% of the target (was 0.5 = +half). Most trades come back after the target:
                             #   2-year path test (5,775 trades): +298R -> +441R, both years (+70R / +74R); 5 years (~920k family trades,
                             #   targets 1R and 2R): better in all 6 years. Runner (BTC/JP225/gold): +125R -> +289R on 2 years.
PROTECT70 = {"S9417": (0.7, 0.4)}   # 24DEC_A (Aly): far-target script - at 70% of its target the stop moves to +40% of the target (once).
                             #   5-year test: S9417 +121R -> +131R, no year worse. S9419 / S9415 / S9421 tested too and stay as they are.
BE60 = (0.6, 0.03)           # 24DEC_A (Aly 24 Dec): every LOCK trade - at 60% of its target the stop goes to entry (+3% of target to cover costs), once.
                             #   2-year test, all scripts (5,775 trades) with LOCK 95%: +441R -> +444R, both years a bit better; closer levels
                             #   (30-50%) were worse. A trade that reached 60% can no longer close in loss.
LOCK_AT_OLD = 0.5            #   old value (v52g: 2-year test with all rules: +571 -> +669R)
DAY_STOP_USD = 30.0          # v52g: DAY30 - no new trades once today's CLOSED result <= -30$ (2-year test, 11 levels: -30$ best; bad days 29 -> 16, profit +469 -> +481R)
ASIA_IDX = ("JP225", "US30", "US500", "DE30", "DE40", "UK100", "STOXX50", "HK50", "AUS200", "FR40")   # v52l/v17g: indices (NOT USTEC)
ASIA_IDX_TO = 6               # half lot for these index trades opened 00:00-06:00 Cairo (2-year test: +545$, both years better, stop days 44 -> 32)
WIN30_USD = 30.0             # v52k: WIN30 - once today's closed result >= +30$, new trades 1.5x lot (year-1 pick, year-2 unseen test: still wins)
WEEKAFTER_X = 1.25               # v52m (Aly 2 Dec 19:21): week after a losing week -> 1.25x (2-year test: +230$ y1 / +112$ y2; after a losing week the next week wins 88%)
WIN60_USD, WIN60_X = 60.0, 3.0   # v52m (Aly 2 Dec 18:17): ladder - 3x once today's closed result >= +60$ (2-year test: +340$ more, worst day same)
WIN30_X = 2.0                # v52l (Aly 2 Dec 13:48): main BOT tries 2x (2-year test: +690$ vs +400$ at 1.5x, worst day same)
SOFT_HALF_USD = 20.0         # v52e: SOFT20 threshold (2-year test: same profit, worst day -6.4 -> -5.5R, fewer bad days)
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


def script_typical_min(name, symbol):
    if name in GRAD["typ"]:                                         # paper-promoted: its own paper average length
        return GRAD["typ"][name]
    sid = name.split("-")[0]
    return TYPICAL_MIN.get(f"{sid}|{symbol}")


def day_dir_move(symbol, side):
    """v52d: today's move of the asset (now - today's open, in normal day ranges), + = the trade goes WITH the day, - = against."""
    key = (symbol, _cairo_date(time.time()))
    sc = _DAYDIR_SC.get(key)
    if sc is None:
        r = _get_closed(symbol, "D1", 60)
        if r is None or len(r) < 10:
            return None
        sc = float(np.median(r["high"] - r["low"]))
        _DAYDIR_SC[key] = sc
    op, tick = day_open(symbol), mt5.symbol_info_tick(symbol)
    if not op or tick is None or sc <= 0:
        return None
    mv = (float(tick.bid) - op) / sc
    return mv if side == "BUY" else -mv


def script_symbols(sc):
    p = PLAN.get(sc.NAME)
    if p is not None:
        return [x for x in p["assets"] if not is_fx(x)]          # 17DEC_A: currencies off
    return [x for x in getattr(sc, "SYMBOLS", SYMBOLS) if not is_fx(x)]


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
            sig_note(row)          # v52h: signal -> RULES sheet too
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
ASSET_RULES = {}   # v36: DEMO collects data -> gold -20$ day stop, gold max 3 open and JP225 -20$ day stop are OFF.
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


def opposite_open(symbol, side):
    """v52f: how many trades are open RIGHT NOW on this symbol in the OTHER direction (any script of this account)."""
    want = mt5.POSITION_TYPE_SELL if side == "BUY" else mt5.POSITION_TYPE_BUY
    return sum(1 for p in (mt5.positions_get(symbol=symbol) or [])
               if p.type == want and not _sep(p.magic))   # 09DEC: guards don't block normal scripts; 15DEC_B: MTF neither


MKTAG_MIN, MKTAG_FRAC = 2, 0.8   # 25DEC_A (Aly 25 Dec 00:56) also: 80%+ of them the SAME way but ALL losing -> no trade (2-year: those trades
#   avg -0.157R / -0.163R, both years; same-way and winning -0.05 / -0.10R). 25DEC_A (Aly 24 Dec): MKTAG - 2+ normal trades open on OTHER assets, 80%+ of them the other way
#   -> no new trade against them (open trades are never closed). 2-year test (44 plan scripts): those trades avg -0.094R / -0.090R
#   (all trades ~0), refusing them +8R / +10R, both years; 3+ open also negative.


def mkt_against(symbol, side):
    """25DEC_A MKTAG: (open bot trades on other assets, how many of them are the OTHER way,
    28DEC_A: ALL open bot trades incl. this asset - how many, how many the SAME way, True if all same-way ones are losing)."""
    me = str(symbol).upper()
    pall = [p for p in (mt5.positions_get() or []) if p.magic != 0]                     # all bot trades incl. MTF = the sensor (Aly 25 Dec)
    ps = [p for p in pall if str(p.symbol).upper() != me]
    want = mt5.POSITION_TYPE_SELL if side == "BUY" else mt5.POSITION_TYPE_BUY
    same = [p for p in pall if p.type != want]                                         # 28DEC_A (Aly): the losing check counts this asset too
    opp = [p for p in ps if p.type == want]
    opp_win = (sum(1 for p in opp if p.profit + p.swap > 0) / len(opp)) if opp else 0.0   # 31DEC_E: share of the opposite trades in profit
    lose = bool(same) and sum(1 for p in same if p.profit + p.swap <= 0) >= 0.75 * len(same) - 1e-9   # 31DEC_E (Aly): 75%+ losing, was ALL
    return len(ps), len(opp), len(pall), len(same), lose, opp_win



def mktag_block(symbol, side):
    """31DEC_A (Aly 31 Dec 07:12): the MKTAG check as one function, so guards (BDG) follow it too (MTF stays free - it is the direction sensor).
    Returns the refusal text, or None when the trade may go."""
    _mn, _ma, _mnall, _ms, _mlose, _mwin = mkt_against(symbol, side)
    if _mn >= MKTAG_MIN and _ma >= MKTAG_FRAC * _mn - 1e-9 and _mwin >= 0.5:          # 31DEC_E: only when those trades are winning
        return f"MKTAG - {_ma} of {_mn} open trades on other assets are the other way and {_mwin:.0%} of them winning - no trade against the market"
    if _mnall >= MKTAG_MIN and _ms >= MKTAG_FRAC * _mnall - 1e-9 and _mlose:
        return f"MKTAG - 75%+ of the {_ms} open trades this way (this asset included) are losing - no trade with a failing market"
    return None

S1042_H1_MIN = 1.0   # 15DEC_A: S1042 refused when the H1 close is 1 ATR or more beyond the H1 EMA50 AGAINST the trade
IDX_PREFIX = ("JP225", "US30", "US500", "USTEC", "DE30", "DE40", "UK100", "STOXX50", "HK50", "AUS200", "FR40")   # 15DEC_A: IDXSAME
_ASSETL = {"round": -1, "val": {}}
MTF_TAG = "-ALY-MTF-"                  # 15DEC_B: MTF bag scripts (names S9401-...-ALY-MTF-...)
MTF_DAY_LOSS = 250.0                   # 15DEC_B: the MTF bag's own day limit ($, closed + open of MTF trades)
MTFB = {"date": None, "round": -1, "magics": set()}
MTF_LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mtf_bag.csv")


MTF_OFF = ("S9401-", "S9402-", "S9403-")   # 26DEC_A (Aly 26 Dec 08:22): S9403-Medium back to paper only - 2-year test BTC -133R, US30 -33R, gold ~0, trades ~35 min. 25DEC_A: Medium / Long / Swing STAY in BIG (Aly 25 Dec 00:48) as part of the direction sensor for the SMALL bot (MKTAG);
#   they never move to SMALL (not in small_ok.json: 1,198 variants tried, none held up 2024-26). Review in ~3 weeks: sensor with vs without MTF.
# 16DEC_A: 16 Dec 00:00-05:00 Scalp ~-241$, Short ~-83$ (tiny stops, spread ~20-30% of the stop, trades stopped in 0-2 min); Medium/Long/Swing +50$


def is_mtf(name):
    return MTF_TAG in str(name)


def mtf_magics():
    """15DEC_B: magics of the MTF bag scripts loaded now (cached per round)."""
    if MTFB["round"] != ROUND["n"]:
        MTFB["round"] = ROUND["n"]
        MTFB["magics"] = {sc.MAGIC for sc in SCRIPTS if is_mtf(sc.NAME)}
    return MTFB["magics"]


def mtf_today():
    """15DEC_B: (closed $ today, open $ now) of the MTF bag."""
    mm = mtf_magics()
    if not mm:
        return 0.0, 0.0
    today = _cairo_date(time.time())
    deals = all_deals()
    ins = {d.position_id for d in deals if d.magic in mm and d.entry == mt5.DEAL_ENTRY_IN}
    by_pos = {}
    for d in deals:
        if d.position_id in ins:
            by_pos.setdefault(d.position_id, []).append(d)
    closed = 0.0
    for pd_ in by_pos.values():
        outs = [d for d in pd_ if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs and _cairo_date(max(d.time for d in outs)) == today:
            closed += sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pd_)
    opened = sum(p.profit + p.swap for p in (mt5.positions_get() or []) if p.magic in mm)
    return closed, opened


def mtf_bag_check():
    """15DEC_B: every round - the MTF bag's own -40$ day limit (closes only MTF trades)."""
    mm = mtf_magics()
    if not mm:
        return
    today = _cairo_date(time.time())
    if MTFB["date"] != today:
        c, o = mtf_today()
        if c + o > -MTF_DAY_LOSS:
            return
        MTFB["date"] = today
        print(f"{datetime.now():%H:%M}  *** MTF BAG: today {c + o:+.2f}$ (closed {c:+.2f}, open {o:+.2f}) <= -{MTF_DAY_LOSS:.0f}$ -> MTF trades closed, no new MTF trades until 00:00 Cairo (the rest of the bot carries on)")
        try:
            write_csv(MTF_LOG, ["date", "time", "event", "closed_$", "open_$"],
                      [str(today), f"{datetime.now():%H:%M}", "MTF DAY LIMIT", round(c, 2), round(o, 2)])
        except Exception:
            pass
    for p in mt5.positions_get() or []:
        if p.magic in mm:
            ok, msg = close_position(p, "MTF bag limit")
            print(f"{datetime.now():%H:%M}  MTF bag close  {p.symbol}  ticket {p.ticket}  -> {msg}")


def _sep(magic):
    """15DEC_B: guard or MTF trade = not part of the normal scripts' day."""
    return magic in GUARD["magics"] or magic in mtf_magics()


CROWD_MIN = 80.0                       # 16DEC_B: CROWD80
_CROWD = {"t": 0.0, "val": {}}
_CROWD_FILES = (("my", os.path.join(os.path.expanduser("~"), "Desktop", "SENTIMENT", "sentiment.csv")),
                ("fl", os.path.join(os.path.expanduser("~"), "Desktop", "SENTIMENT", "finlogix.csv")))
_CROWD_FL = {"US30": "DJ30", "USTEC": "NAS100", "USOIL": "USWTI", "US500": "SP500", "DE30": "GER40"}


def _crowd_refresh():
    """16DEC_B: latest long % per symbol from the two sentiment logs (only the end of each file is read), every 5 min."""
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
    """16DEC_B: crowd long % for this asset (Myfxbook first, then Finlogix), None when no reading under 60 min old."""
    _crowd_refresh()
    a = symbol[:-1] if symbol.endswith("m") else symbol
    a = a.upper()
    for src, key in (("my", a), ("fl", _CROWD_FL.get(a, a))):
        v = _CROWD["val"].get(src, {}).get(key)
        if v and time.time() - v[0] <= 3600:
            return v[1]
    return None


def day24_move(symbol, side):
    """16DEC_B DAYDIR24: the asset's last-24h move in normal day ranges (+ = WITH the trade, - = against)."""
    if day_dir_move(symbol, side) is None:                 # fills the day-range scale
        return None
    sc = _DAYDIR_SC.get((symbol, _cairo_date(time.time())))
    r = _get_closed(symbol, "H1", 30)
    tick = mt5.symbol_info_tick(symbol)
    if not sc or r is None or len(r) < 25 or tick is None:
        return None
    mv = (float(tick.bid) - float(r["close"][-24])) / sc
    return mv if side == "BUY" else -mv


_A16 = {"round": -1, "val": {}}


def after16_ok(magic):
    """16DEC_B smart AFTER16: True when this script's last 10 REAL trades opened 16:00-24:00 Cairo average a profit."""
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


def same_risk_open(symbol, side):
    """16DEC_B BRAKE: normal trades open now in the same RISK direction (index / BTC / oil / FX buy = risk-on, gold / silver buy = risk-off)."""
    def rdir(sym, buy):
        s_ = 1 if buy else -1
        return -s_ if str(sym).upper().startswith(("XAU", "XAG")) else s_
    me = rdir(symbol, side == "BUY")
    return sum(1 for p in (mt5.positions_get() or [])
               if p.magic != 0 and not _sep(p.magic) and rdir(p.symbol, p.type == mt5.POSITION_TYPE_BUY) == me)


BADDAY_SHARED = os.path.join(os.path.expanduser("~"), "Desktop", "SHARED", "badday_BOT.json")   # 16DEC_B: read by the SMALL bot


TURN2_N, TURN2_H = 2, 4   # 28DEC_C TURN2 (Aly 28 Dec): 2+ normal trades in the SAME direction (BUY or SELL, any asset) closed in loss in the
                          # last 4 hours -> no new trade in that direction (the other direction and open trades are not touched). 2-year test:
                          # refused trades avg -0.146R / -0.092R (n 221 / 354), saves ~+32R each year; 3h / 6h / 3 losers also positive.
_TURN2 = {"round": -1, "val": {}}


def turn_losers(side):
    """28DEC_C TURN2: (how many normal trades opened as `side` closed in loss in the last TURN2_H hours, close time of the last one)."""
    if _TURN2["round"] != ROUND["n"]:
        _TURN2["round"], _TURN2["val"] = ROUND["n"], {}
    if side in _TURN2["val"]:
        return _TURN2["val"][side]
    want = mt5.DEAL_TYPE_BUY if side == "BUY" else mt5.DEAL_TYPE_SELL
    since = time.time() - TURN2_H * 3600
    deals = all_deals()
    ins = {d.position_id for d in deals if d.magic != 0 and not _sep(d.magic) and d.entry == mt5.DEAL_ENTRY_IN
           and d.type == want}
    by_pos = {}
    for d in deals:
        if d.position_id in ins:
            by_pos.setdefault(d.position_id, []).append(d)
    n, last = 0, 0
    for pd_ in by_pos.values():
        outs = [d for d in pd_ if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs:
            continue
        t1 = max(d.time for d in outs)
        if t1 < since:
            continue
        if sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pd_) < 0:
            n += 1
            last = max(last, t1)
    _TURN2["val"][side] = (n, last)
    return n, last


def asset_losers_today(symbol):
    """15DEC_A ASSETPAUSE: (losing normal trades closed today on this symbol, close time of the last one). Guards not counted."""
    if _ASSETL["round"] != ROUND["n"]:
        _ASSETL["round"], _ASSETL["val"], _ASSETL["wins"] = ROUND["n"], {}, {}
    if symbol in _ASSETL["val"]:
        return _ASSETL["val"][symbol]
    today = _cairo_date(time.time())
    deals = all_deals()
    ins = {d.position_id for d in deals if d.magic != 0 and not _sep(d.magic) and d.entry == mt5.DEAL_ENTRY_IN
           and d.symbol == symbol}
    by_pos = {}
    for d in deals:
        if d.position_id in ins:
            by_pos.setdefault(d.position_id, []).append(d)
    n, last, w = 0, 0, 0
    for pd_ in by_pos.values():
        outs = [d for d in pd_ if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs:
            continue
        t1 = max(d.time for d in outs)
        if _cairo_date(t1) != today:
            continue
        _pl = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pd_)
        if _pl < 0:
            n += 1
            last = max(last, t1)
        elif _pl > 0:
            w += 1
    _ASSETL["val"][symbol] = (n, last)
    _ASSETL.setdefault("wins", {})[symbol] = w
    return n, last


def asset_winners_today(symbol):
    """22DEC_A HOT2: winning normal trades closed today on this symbol (guards / MTF not counted)."""
    asset_losers_today(symbol)
    return int(_ASSETL.get("wins", {}).get(symbol, 0))


def day_open_normal():
    """22DEC_A HOT2: open P/L ($) of the normal scripts' trades (no guards, no MTF)."""
    return sum(p.profit for p in (mt5.positions_get() or []) if p.magic != 0 and not _sep(p.magic))


def idx_same_against(symbol, side):
    """15DEC_A IDXSAME: other INDEX trades open (not guards, not this symbol), all the same side, all already at their target
    (LOCK armed = reached +1R), and this new index trade is AGAINST them -> how many; else 0."""
    if not str(symbol).upper().startswith(IDX_PREFIX):
        return 0
    others = [p for p in (mt5.positions_get() or []) if p.magic != 0 and not _sep(p.magic)
              and p.symbol != symbol and str(p.symbol).upper().startswith(IDX_PREFIX)]
    if not others:
        return 0
    sides = {"BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL" for p in others}
    if len(sides) != 1 or side in sides:
        return 0
    m = load_managed()
    if not all(m.get(str(p.ticket), {}).get("armed") for p in others):
        return 0
    return len(others)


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


BOOST_LOG = os.path.join(FOLDER, "trend_boost.csv")
BOOST_MIN_OPEN = 3                # v51: this many open bot trades in the same risk direction ...
BOOST_X = 1.5                     # ... (all in profit) -> new trade lot x1.5
BOOST_CAP = 1.5                   # v51: brain 1.5x and boost together never above 1.5x
BOOST = {"x": 1.0, "n": 0, "note": ""}
BOOSTED_FILE = os.path.join(FOLDER, "boosted_tickets.json")   # v51: boosted positions -> the brain divides their R by 1.5


def _load_boosted():
    try:
        with open(BOOSTED_FILE, encoding="utf-8") as f:
            return {int(k): float(v) for k, v in json.load(f).items()}
    except Exception:
        return {}


BOOSTED = _load_boosted()


def remember_boost(ticket, x):
    if not ticket or abs(x - 1.0) < 1e-9:
        return
    BOOSTED[int(ticket)] = float(x)
    try:
        with open(BOOSTED_FILE, "w", encoding="utf-8") as f:
            json.dump({str(k): v for k, v in BOOSTED.items()}, f)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  boosted file error: {err}")
_RISK_ON_BUY = ("US30", "USTEC", "US500", "DE30", "UK100", "STOXX50", "JP225", "HK50", "AUS200", "FR40", "BTC", "ETH", "USOIL", "UKOIL")


def risk_dir(symbol, side):
    """v51: +1 = risk-on bet, -1 = risk-off bet, None = not counted (crosses etc.)."""
    s = symbol.upper().rstrip("M") if symbol.upper().endswith("M") else symbol.upper()
    d = 1 if side == "BUY" else -1
    if s.startswith(_RISK_ON_BUY):
        return d
    if len(s) >= 6 and s[:6].isalpha():
        base, quote = s[:3], s[3:6]
        if base == "USD":
            return d                          # USDJPY, USDCHF, USDCAD up = USD strong ~ risk-on in our group
        if quote == "USD":
            return -d                         # EURUSD, GBPUSD, AUDUSD, NZDUSD, XAUUSD, XAGUSD down = USD strong
    return None


def trend_boost_x(symbol, side):
    """v51: 1.5 if 3+ open bot trades share this trade's risk direction and all are in profit, else 1.0."""
    BOOST.update(x=1.0, n=0, note="")
    me = risk_dir(symbol, side)
    if me is None:
        return 1.0
    same, per_asset = [], {}
    for p in mt5.positions_get() or []:
        if p.magic == 0 or _sep(p.magic):     # 09DEC: guard trades don't make a boost for normal scripts; 15DEC_B: MTF neither
            continue
        d = risk_dir(p.symbol, "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL")
        if d == me:
            per_asset[p.symbol] = per_asset.get(p.symbol, 0) + 1
            if per_asset[p.symbol] <= 2:                 # v51: max 2 trades per asset count (BTC twins don't fake a trend)
                same.append(p.profit + getattr(p, "swap", 0.0))
    BOOST["n"] = len(same)
    if len(same) >= BOOST_MIN_OPEN and all(x > 0 for x in same):
        BOOST.update(x=BOOST_X, note=f"{len(same)} same-direction trades open, all in profit")
        return BOOST_X
    if len(same) >= BOOST_MIN_OPEN:
        BOOST["note"] = f"{len(same)} same-direction open but not all in profit - normal lot"
    return 1.0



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


ASSET3_N = 3                       # 22DEC_A: ASSET3 - 3 losing normal trades on an asset today -> that asset off till 00:00 Cairo
#   (2-year test: trades after the 3rd loser on the same asset avg -0.09R year 1 / -0.11R year 2, rest ~0 -> saves +12R / +15R)
HOT2_WINS, HOT2_X = 2, 1.5         # 22DEC_A: HOT2 - asset with 2+ winning trades today while the day (closed + open) is below 0 -> 1.5x
                                   # 23DEC_B: HOT2 now SHADOW (Aly): on 2 years trades after 2 wins on an asset were no better (-0.03R)
ASSETCUT_N, ASSETCUT_R = 2, -0.7   # 23DEC_B: ASSETCUT (Aly, LIVE in BIG) - an asset gets 2 "losers" today -> close ALL its open normal trades
                                   # and no new trades on it till 00:00 Cairo. A loser = a trade closed today in loss, OR an open trade now at
                                   # -0.7R or worse (its $ now vs its $ at the stop). 2-year test: +844$ vs +481$ (3 closed losers), both years
                                   # positive, worst day -79$ vs -102$; -0.6R / -0.8R also much better. Guards / MTF not counted or closed.
_ACUT = {"date": None, "off": {}}  # symbol -> time it was cut today
ASSETCUT_LOG = os.path.join(FOLDER, "assetcut.csv")


def _open_r(p):
    """23DEC_B: open trade's result in R = profit now / loss at its stop. None if no stop or the stop is already on the profit side."""
    try:
        if not p.sl:
            return None
        otype = mt5.ORDER_TYPE_BUY if p.type == mt5.POSITION_TYPE_BUY else mt5.ORDER_TYPE_SELL
        at_sl = mt5.order_calc_profit(otype, p.symbol, p.volume, p.price_open, p.sl)
        if at_sl is None or at_sl >= 0:
            return None
        return (p.profit + p.swap) / abs(at_sl)
    except Exception:
        return None


def assetcut_off(symbol):
    today = _cairo_date(time.time())
    if _ACUT["date"] != today:
        _ACUT.update(date=today, off={})
    return symbol in _ACUT["off"]


def assetcut_check():
    """23DEC_B ASSETCUT: count each asset's losers (closed today in loss + open at -0.7R or worse); at 2 -> close its open normal
    trades now and keep it off till 00:00 Cairo. Only acts while the rule is LIVE in the rules brain (pinned LIVE in BIG)."""
    today = _cairo_date(time.time())
    if _ACUT["date"] != today:
        _ACUT.update(date=today, off={})
    pos = [p for p in (mt5.positions_get() or []) if p.magic != 0 and not _sep(p.magic)]
    syms = {p.symbol for p in pos}
    for sym in syms:
        mine = [p for p in pos if p.symbol == sym]
        keep = [p for p in mine if _fast_pos(p)]          # 28DEC_E: fast-proof scripts' trades stay open (they still count as losers)
        if sym in _ACUT["off"]:                      # cut earlier today: a trade still open here = a close that failed -> try again
            if rb_live("ASSETCUT"):
                for p in mine:
                    if p in keep:
                        continue
                    ok, msg = close_position(p, "ASSETCUT retry")
                    print(f"{datetime.now():%H:%M}    ASSETCUT retry close {p.ticket} {sym} -> {msg}")
            continue
        deep = [p for p in mine if (_open_r(p) is not None and _open_r(p) <= ASSETCUT_R)]
        closed_l, _ = asset_losers_today(sym)
        n = closed_l + len(deep)
        if n < ASSETCUT_N:
            continue
        if not rb_live("ASSETCUT"):
            continue
        _ACUT["off"][sym] = int(time.time())
        tot = sum(p.profit + p.swap for p in mine)
        print(f"{datetime.now():%H:%M}  *** ASSETCUT {sym}: {closed_l} closed losers + {len(deep)} open at <= {ASSETCUT_R}R -> "
              f"closing its {len(mine)} open trades ({tot:+.2f}$), no new {sym} trades till 00:00 Cairo")
        for p in mine:
            if p in keep:
                print(f"{datetime.now():%H:%M}    keep {p.ticket} {sym} (fast-proof script, free of ASSETCUT - 28DEC_E)")
                continue
            ok, msg = close_position(p, "ASSETCUT 2 losers")
            print(f"{datetime.now():%H:%M}    close {p.ticket} {sym} {p.profit:+.2f}$ -> {msg}")
        try:
            write_csv(ASSETCUT_LOG, ["date", "time", "symbol", "closed_losers", "open_deep", "open_closed", "open_$"],
                      [str(today), f"{datetime.now():%H:%M}", sym, closed_l, len(deep), len(mine), round(tot, 2)])
            tg(f"الكبير: {sym} اتقفل لحد 12 بالليل (خسارتين) - قفلت {len(mine)} صفقة مفتوحة ({tot:+.0f}$)")
        except Exception:
            pass
#   (2-year test vs now: +21$ year 1, +8$ year 2, 3 of 4 half-years +, worst day the same; always-on version lost -> only while losing)
RUBBER_K, RUBBER_MIN = 1.5, 30     # 16DEC_D: move of the last 30 closed 1-min candles vs a normal 30-min move (last 600 minutes)


MKTDIR_ASSETS = ("USTECm", "US30m", "JP225m", "DE30m", "XAUUSDm", "BTCUSDm")
MKTDIR_MIN, MKTDIR_FRAC, MKTDIR_X = 240, 0.8, 1.5   # 25DEC_A (Aly 24 Dec): trade WITH the whole market -> would be 1.5x. SHADOW, pinned:
#   Aly keeps the normal lot (1.5x made bad days 27 -> 38 and the worst day -11.7R -> -14R in the 2-year test). Judge after ~2 weeks.
#   = 80%+ of the OTHER assets moved the trade's way over the last 4 hours. 2-year test (5,775 plan trades): those trades
#   avg +0.090R / +0.035R vs all trades +0.014R / -0.013R; 1.5x adds +28R / +16R; 2h / 6h and 67% / 100% neighbours positive.
_MKT = {"t": 0, "mv": {}}


def mkt_dir_frac(symbol, side):
    """Share (0..1) of the other MKTDIR assets whose last-4h move is in the trade's direction; None if fewer than 3 have prices."""
    now = time.time()
    if now - _MKT["t"] > 60:                              # one price read per minute for all assets
        mv = {}
        for a in MKTDIR_ASSETS:
            try:
                r = mt5.copy_rates_from_pos(a, mt5.TIMEFRAME_M1, 1, MKTDIR_MIN + 1)
                if r is not None and len(r) >= MKTDIR_MIN + 1 and now - float(r["time"][-1]) < 900:
                    mv[a] = float(r["close"][-1]) - float(r["close"][0])
            except Exception:
                pass
        _MKT.update(t=now, mv=mv)
    sgn = 1 if side == "BUY" else -1
    me = str(symbol).upper().rstrip("M")
    others = [v for a, v in _MKT["mv"].items() if not a.upper().rstrip("M").startswith(me[:5]) and v != 0]
    if len(others) < 3:
        return None
    return sum(1 for v in others if v * sgn > 0) / len(others)


def rubber_move(symbol):
    """16DEC_D: last-30-minute move of the asset in units of its normal 30-minute move (closed 1-minute candles only)."""
    r = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M1, 1, 631)
    if r is None or len(r) < 631:
        return None
    c = np.asarray(r["close"], float)
    norm = float(np.mean(np.abs(np.diff(c[-601:])))) * math.sqrt(RUBBER_MIN)
    if not norm > 0:
        return None
    return float(c[-1] - c[-1 - RUBBER_MIN]) / norm


ALERT15_K, ALERT15_BARS, ALERT15_X = 3.5, 4, 1.5   # 31DEC_C: alert candle = range > 3.5x ATR14 and volume > 3.5x avg20; last 4 closed 15m candles = 60 min


def alert15_recent(symbol):
    """31DEC_C ALERT15: True if one of the last 4 CLOSED 15-minute candles was a market alert
    (true range > 3.5x the ATR14 before it AND tick volume > 3.5x the 20-candle average before it)."""
    r = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M15, 1, 80)
    if r is None or len(r) < 60:
        return False
    h = np.asarray(r["high"], float)
    lo = np.asarray(r["low"], float)
    c = np.asarray(r["close"], float)
    v = np.asarray(r["tick_volume"], float)
    pc = np.r_[c[0], c[:-1]]
    tr = np.maximum(h - lo, np.maximum(np.abs(h - pc), np.abs(lo - pc)))
    atr = np.full(len(tr), np.nan)
    atr[13] = tr[:14].mean()
    for i in range(14, len(tr)):
        atr[i] = (atr[i - 1] * 13 + tr[i]) / 14
    for j in range(len(tr) - ALERT15_BARS, len(tr)):
        pa = atr[j - 1]
        va = v[j - 20:j].mean()
        if np.isfinite(pa) and pa > 0 and va > 0 and tr[j] > ALERT15_K * pa and v[j] > ALERT15_K * va:
            return True
    return False


def place_trade(script, symbol, sig, wallet, max_risk, market):
    """Returns (ok, message). max_risk = most $ this trade may risk (daily loss room)."""
    if is_fx(symbol):                                     # 17DEC_A: safety - never open a currency trade
        return False, "NO FX (17DEC_A)"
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

    bx, wx = 1.0, 1.0
    try:
        if trend_boost_x(symbol, sig["side"]) > 1.0:                     # v51 trend boost, v52 LIVE/SHADOW by the rules brain
            bx = BOOST_X if rb_live("BOOST") else 1.0
            RB_PENDING.append(("BOOST", bx))
        else:
            BOOST["x"] = 1.0
    except Exception as err:
        print(f"{datetime.now():%H:%M}  trend boost error: {err}")
    try:                                                                 # v52d: DAYBOOST - 2h+ scripts, trade WITH today's move
        _tm = script_typical_min(script.NAME, symbol)
        if _tm is not None and _tm >= 120:
            _dd = day_dir_move(symbol, sig["side"])
            if _dd is not None and _dd >= DAYBOOST_MIN:
                dbx = BOOST_X if rb_live("DAYBOOST") else 1.0
                RB_PENDING.append(("DAYBOOST", dbx))
                bx = max(bx, dbx)                                        # never more than 1.5x together with the trend boost
    except Exception as err:
        print(f"{datetime.now():%H:%M}  day boost error: {err}")
    try:
        w = wild_night(symbol)                                           # v52: WILD2 half lot (rules brain)
        if w is not None and w >= 2:
            wx = 0.5 if rb_live("WILD2") else 1.0
            RB_PENDING.append(("WILD2", wx))
    except Exception as err:
        print(f"{datetime.now():%H:%M}  wild-night rule error: {err}")
    try:                                                                 # v52e: SOFT20 - half lot once today's closed result <= -20$
        if soft_active():                                            # v52t: back to full only above -10$
            sx = 0.5 if rb_live("SOFT20") else 1.0
            RB_PENDING.append(("SOFT20", sx))
            wx = min(wx, sx)                                             # never a quarter lot together with WILD2
    except Exception as err:
        print(f"{datetime.now():%H:%M}  soft stop error: {err}")
    try:                                                                 # v52m: WEEKAFTER - week after a losing week, 1.25x (rules brain, LIVE)
        if week_after_loss():
            wax = WEEKAFTER_X if rb_live("WEEKAFTER") else 1.0
            RB_PENDING.append(("WEEKAFTER", wax))
            bx = max(bx, wax)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  week-after rule error: {err}")
    try:                                                                 # v52m: AFTERSTOP (SHADOW first) - day after a -40$ stop day, 1.5x
        if after_stop_day():
            asx = BOOST_X if rb_live("AFTERSTOP") else 1.0
            RB_PENDING.append(("AFTERSTOP", asx))
            bx = max(bx, asx)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  after-stop rule error: {err}")
    try:                                                                 # 16DEC_D: RUBBER - against a sharp 30-min move, 1.5x (SHADOW first)
        _rm = rubber_move(symbol)
        if _rm is not None and _rm * (1 if sig["side"] == "BUY" else -1) < -RUBBER_K:
            rbx = BOOST_X if rb_live("RUBBER") else 1.0
            RB_PENDING.append(("RUBBER", rbx))
            bx = max(bx, rbx)                                            # never more than 1.5x together with the other boosts
    except Exception as err:
        print(f"{datetime.now():%H:%M}  rubber rule error: {err}")
    try:                                                                 # 25DEC_A: MKTDIR (Aly, SHADOW) - with 80%+ of the other assets' 4h move -> 1.5x
        _mf = mkt_dir_frac(symbol, sig["side"])
        if _mf is not None and _mf >= MKTDIR_FRAC - 1e-9:
            mkx = MKTDIR_X if rb_live("MKTDIR") else 1.0
            RB_PENDING.append(("MKTDIR", mkx))
            bx = max(bx, mkx)                                            # never more than 1.5x together with the other boosts (WIN30 may still give 2x)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  mktdir rule error: {err}")
    try:                                                                 # 22DEC_A: HOT2 (Aly, LIVE) - asset with 2+ wins today while the day is still losing -> 1.5x
        if asset_winners_today(symbol) >= HOT2_WINS and day_closed_normal() + day_open_normal() < 0:
            hx = HOT2_X if rb_live("HOT2") else 1.0
            RB_PENDING.append(("HOT2", hx))
            bx = max(bx, hx)                                             # never more than 1.5x together with the other boosts
    except Exception as err:
        print(f"{datetime.now():%H:%M}  hot2 rule error: {err}")
    try:                                                                 # 31DEC_C: ALERT15 (Aly, LIVE) - tested script within 60 min after a market alert candle -> 1.5x
        if is_tested(script.NAME, symbol) and not is_mtf(script.NAME) and alert15_recent(symbol):
            alx = ALERT15_X if rb_live("ALERT15") else 1.0
            RB_PENDING.append(("ALERT15", alx))
            bx = max(bx, alx)                                            # never more than 1.5x together with the other boosts
    except Exception as err:
        print(f"{datetime.now():%H:%M}  alert15 rule error: {err}")
    cap = BOOST_CAP
    try:                                                                 # v52k: WIN30 - 1.5x lot once today's closed result >= +30$ (v52l: 2x)
        _dc = day_closed_normal()
        if _dc >= WIN30_USD:
            ux = (WIN60_X if _dc >= WIN60_USD else WIN30_X) if rb_live("WIN30") else 1.0
            RB_PENDING.append(("WIN30", ux))
            bx = max(bx, ux)
            cap = max(cap, ux)                                           # v52l: WIN30 may go to 2x; other boosts never add on top
    except Exception as err:
        print(f"{datetime.now():%H:%M}  win30 error: {err}")
    try:                                                                 # v52l: ASIAIDX - index trades (not USTEC) 00-06 Cairo at half lot
        if symbol.upper().startswith(ASIA_IDX) and (datetime.now(CAIRO) if CAIRO is not None else datetime.now()).hour < ASIA_IDX_TO:
            ax = 0.5 if rb_live("ASIAIDX") else 1.0
            RB_PENDING.append(("ASIAIDX", ax))
            wx = min(wx, ax)                                             # never a quarter lot together with SOFT20 / WILD2
    except Exception as err:
        print(f"{datetime.now():%H:%M}  asia index rule error: {err}")
    try:                                                                 # 16DEC_B: BRAKE - 4th+ trade on the same risk bet at half lot (shadow)
        if same_risk_open(symbol, sig["side"]) >= 3:
            brx = 0.5 if rb_live("BRAKE") else 1.0
            RB_PENDING.append(("BRAKE", brx))
            wx = min(wx, brx)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  brake rule error: {err}")
    if script.NAME in GUARD["names"]:                                    # v52t: guards - plain lot x GUARD_X, no other rule
        bx, wx, cap = 1.0, GUARD_X, 1.0
        RB_PENDING.clear()
    elif is_mtf(script.NAME):                                            # 15DEC_B: MTF bag - only the brain's per-script lot
        bx, wx, cap = 1.0, 1.0, LOT_CAP_X
        RB_PENDING.clear()
    BOOST["lotx"] = bx * wx
    BOOST["x"] = bx
    RB_PENDING[:] = [(r, bx * wx) for r, _ in RB_PENDING]                 # every event judged at 1x lot
    _x_raw = min(cap, (1.0 if script.NAME in GUARD["names"] else brain_lot_x(script.NAME, symbol)) * bx)
    _x = min(_x_raw, LOT_CAP_X)                                          # 09DEC: never more than 2x
    if _x < _x_raw - 1e-9:
        lotcap_log(script.NAME, symbol, _x_raw * wx, _x * wx)
    risk = wallet * RISK_PCT / 100.0 * _x * wx   # brain / boost / wild
    step = info.volume_step
    lot = math.floor(risk / abs(loss_1lot) / step + 1e-9) * step
    lot = min(lot, info.volume_max)
    fitted = ""
    if lot < info.volume_min:
        min_risk = info.volume_min * abs(loss_1lot)
        if min_risk <= risk * MIN_LOT_MAX_RISK_X:
            lot = info.volume_min
        elif symbol.startswith(MIN_LOT_NO_SHRINK):              # v42: keep the script's stop, no shrinking
            _cap_usd = min(MIN_LOT_MAX_USD, MIN_LOT_RISK_X_MAX * wallet * RISK_PCT / 100.0)   # 15DEC_A: at most 1.5x the normal risk
            if min_risk > _cap_usd:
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
    if lot * abs(loss_1lot) > max_risk + 1e-6:                  # v46: loss budget -> smaller lot, skip only below the min lot
        cut = math.floor(max(0.0, max_risk) / abs(loss_1lot) / step + 1e-9) * step
        if cut < info.volume_min - 1e-9:
            return False, f"LOSS BUDGET - room {max(0.0, max_risk):.2f}$ < min lot risk {info.volume_min * abs(loss_1lot):.2f}$ - skipped"
        lot = round(cut, step_digits(step))
        fitted += f" (lot cut by loss budget, room {max_risk:.2f}$)"

    digits = info.digits
    try:                                                         # v52g: LOCK for 20 min+ scripts (short ones gain nothing in the test)
        _ltm = script_typical_min(script.NAME, symbol)
    except Exception:
        _ltm = None
    lock = LOCK_ON and not sig.get("trail") and (_ltm is None or _ltm >= LOCK_MIN_LEN) and script.NAME not in GUARD["names"]   # own trailing stop keeps it; 09DEC_H: guards never LOCK (2-year test: no LOCK better both years)
    runner = lock and RUNNER_ON and str(symbol).upper().startswith(RUNNER_ASSETS) and script.NAME not in GUARD["names"]   # guards keep the tested exit
    tp_send = tp_dist * ((RUNNER_TP_X if runner else LOCK_TP_X) if lock else 1.0)
    _cmt = script.NAME[:24]     # v23: MT5 refused 31-character comments ("Invalid comment")
    if tp_send != tp_dist:      # 27DEC_A (Aly 27 Dec): MT5 shows the far LOCK/RUNNER cap as TP - write the REAL target and its 60% in the comment
        try:
            _tp_usd = abs(mt5.order_calc_profit(order_type, symbol, lot, price, price + tp_dist if buy else price - tp_dist) or 0.0)
            if _tp_usd > 0:
                _c2 = f"{script.NAME.split('-')[0]} T{_tp_usd:.0f}$ 60%{0.6 * _tp_usd:.0f}$"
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
    LAST_TICKET["t"] = res.order                                  # v46
    try:
        feat = orient_features(market.get("feat") or {}, sig["side"])
        feat.update(market.get("shadow") or {})                  # v46: shadow opinions go with the entry numbers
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
    if lock:                                                     # v52g: LOCK job (stop -> +half target once the target is reached)
        extra["lock"] = {"entry": fill, "tpd": tp_dist, "t0": int(time.time()), "armed": False, "runner": bool(runner)}
        extra["lock"]["be"] = list(BE60)
        _p70 = PROTECT70.get(str(script.NAME).split("-")[0])
        if _p70:
            extra["lock"]["p70"] = list(_p70)
    if extra:
        extra.update({"symbol": symbol, "buy": buy})
        managed = load_managed()
        managed[str(res.order)] = extra
        save_managed(managed)
    return True, f"OPENED lot {lot} @ {fill}{fitted}"


MONDAY_BAD_HOURS = set()      # 29DEC_A (Aly 29 Dec): Monday block REMOVED in BIG (was {2, 3, 8, 9, 12, 20, 22} from v29). 2-year re-test on BIG's
                              # plan trades: Monday 02-03 / 08-09 not worse than other days at the same hours (about +9R); same as SMALL 28DEC_F
QUIET_FROM, QUIET_TO = 12, 15
TP_1R = {"S25-Explosion-Gold"}                    # 28DEC_D: target x TP_1R_X below (was 1x stop since v36)
TP_1R_X = {"S25-Explosion-Gold": 1.5}            # 28DEC_D (Aly 28 Dec, BIG first): S25 gold target 1.5x the stop. Engine 02-08 Cairo with LOCK:
                                                 # 1.0 -> 1.5 = 2y +71R -> +121R, 5y -168R -> -99R, better in EVERY year 2021-2026
# old v36 note:                    # v36: S25 gold 5m takes profit at 1x the stop (~10$) instead of 2x                     # v36: no new trades 12:00-15:00 Cairo (slow lunch hours, trades sit for hours)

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
    magics = {sc.MAGIC for sc in SCRIPTS} - skip - mtf_magics()     # 15DEC_B: MTF losses don't pause the bot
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
BRAIN_BACK_TRADES = 8         # v39: back ON when the last 8 paper trades average > 0
BRAIN_EVERY_SEC = 60          # v39: checked every minute (only does work when a trade closed)
BRAIN_PAPER_MAX_SEC = 2 * 86400
BRAIN_BIG_TRADES, BRAIN_BIG_AVG, BRAIN_BIG_X = 20, 0.20, 1.5    # v39: proven winner -> 1.5x lot
SLOW_BIG_TRADES, SLOW_BIG_AVG = 10, 0.40   # v48: slow script (< 2 real trades a week): 1.5x stage (and BOT_GROUP) after 10 trades avg >= +0.40R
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
    try:
        ntfy("BOT", msg, 3)                                   # v48: same messages to the phone (ntfy)
    except Exception:
        pass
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
    for pid, p in pos.items():
        outs = [d for d in p["ds"] if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs:
            continue
        net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in p["ds"])
        out.setdefault(bkey(p["name"], p["symbol"]), []).append(
            (p["open"], int(max(d.time for d in outs)), net / (START_WALLET * RISK_PCT / 100.0) / BOOSTED.get(pid, 1.0)))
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
GRAD = {"last": 0, "done": set(), "names": set(), "typ": {}}
GRAD_NEW_X, GRAD_NEW_TRADES = 0.5, 8
TESTED_FILE = os.path.join(_DESK, "SHARED", "tested.json")   # 11DEC_D: BOT_PAPER copies it from GitHub every hour
TESTED_BIG_FILE = os.path.join(_DESK, "SHARED", "tested_big.json")   # 15DEC_A: new scripts for the BIG bot only (full lot here)
TESTED = {"t": 0, "items": []}


def is_tested(name, sym):
    """11DEC_D: True if script+asset passed the 2-year test (tested.json, matched by S/F-number + asset, like BOT_PAPER). Mirrors never."""
    if "MIRROR" in str(name).upper():
        return False
    if time.time() - TESTED["t"] > 300:
        TESTED["t"] = time.time()
        items, ok = [], False
        for _tf in (TESTED_FILE, TESTED_BIG_FILE):       # 15DEC_A: tested_big.json counts too (full lot here)
            try:
                with open(_tf, encoding="utf-8") as f:
                    items += json.load(f).get("items", [])
                ok = True
            except Exception:
                pass
        if ok:
            TESTED["items"] = items                       # keep the last good list if both files fail
    num = re.match(r"([SF]\d+)", str(name))
    num = num.group(1) if num else str(name)
    for it in TESTED["items"]:
        n2 = re.match(r"([SF]\d+)", str(it.get("name", "")))
        if n2 and n2.group(1) == num and str(it.get("asset", "")) in (sym, ""):
            return True
    return False
HAND_OFF = ("S9035", "BTCUSD", "MIRROR")   # 25DEC_A (Aly 24 Dec): this script+asset never trades again in BIG
REMOVED_31DEC = {   # 31DEC_G (Aly 31 Dec 23:47): off for good in BIG (and SMALL via the shared brain) - exact script name + asset.
                    # 37 failed the Exness 6-year test (2y = cache_live, 6y = 2021-2026 at today's spread, the bot's own hours / stop / target),
                    # 4 sentiment scripts losing live (S1012 -29$, S1032 -36$, S1042 -21$, S1051 -9$).
    ("S68-SupertrendBreak-10m", "JP225m"),
    ("S101-Gaussian-15m", "JP225m"),
    ("S174-TRAMA-15m", "BTCUSDm"),
    ("S170-BBBreakoutOsc-10m", "JP225m"),
    ("S196-Ichimoku-JP-15m", "JP225m"),
    ("S188-MLMI-10m", "XAUUSDm"),
    ("S305-VWAPPullback-EU-15m", "EURUSDm"),
    ("S103-McGinley-US30-15m", "US30m"),
    ("S436-RSIDirectional", "US30m"),
    ("S428-TrendTrigger-BTC-1h", "BTCUSDm"),
    ("S192-cRSI-BTC-4h", "BTCUSDm"),
    ("S438-ReversalSignals-BTC-2h", "BTCUSDm"),
    ("S99-HullSuite-BTC-2h", "BTCUSDm"),
    ("S152-RVI-DE-2h", "DE30m"),
    ("S801-MomExplosion-US30-15m", "US30m"),
    ("S184-ADXBreakout-Gold-1h", "XAUUSDm"),
    ("S97-MavilimW-USTEC-1h", "USTECm"),
    ("S165-VolSTAI-Gold-10m", "XAUUSDm"),
    ("S429-TrendCont-DE-45m", "DE30m"),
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
    ("S9368-BDG-S8620-US30", "US30m"),
    ("S9369-BDG-S8620-USTEC", "USTECm"),
    ("S9371-BDG-S8620-JP225", "JP225m"),
    ("S9376-BDG-S196-JP225", "JP225m"),
    ("S9377-BDG-S96-USTEC", "USTECm"),
    ("S1012-Sentiment-BTCUSD-15m", "BTCUSDm"),
    ("S1032-SentWith-BTCUSD-15m", "BTCUSDm"),
    ("S1042-FearGreed-USTEC-15m", "USTECm"),
    ("S1051-FLSent-US30-15m", "US30m"),
    ("S935-ORBSpy-BTC-15m", "BTCUSDm"),                     # 31DEC_H: 2y -11R, 6y -17R
    ("S152-RVI-MIRROR-BTCUSD-P15", "BTCUSDm"),              # 31DEC_H: fast mirror, 2y -793R
    ("S8803-VPFade-PrevDay-tp1.5-XAGUSD-P15", "XAGUSDm"),   # 31DEC_H: silver is off since 18 Dec (graduates slipped through)
    ("S9062-FastTHREE-3-T15-XAGUSD-P15", "XAGUSDm"),        # 31DEC_H: silver + fast script
    ("S9406-KMomo-USTEC-Asia-USTEC-P15", "USTECm"),   # 01JAN_A: Exness 6-year test loses
    ("S9407-VPBreak-BTC-BTCUSD-P15", "BTCUSDm"),   # 01JAN_A: Exness 6-year test loses
    ("S9409-DonchVol-Gold-Morning-XAUUSD-P15", "XAUUSDm"),   # 01JAN_A: Exness 6-year test loses
    ("S9413-Squeeze-JP225-Day-JP225-P15", "JP225m"),   # 01JAN_A: Exness 6-year test loses
    ("S9422-IBS-USTEC-Slow-USTEC-P15", "USTECm"),   # 01JAN_A: Exness 6-year test loses
    ("S9424-TDPull-DE30-Slow-DE30-P15", "DE30m"),   # 01JAN_A: Exness 6-year test loses
    ("S9427-OBVLead-Gold-Slow-XAUUSD-P15", "XAUUSDm"),   # 01JAN_A: Exness 6-year test loses
    ("S9429-RSIRegime-BTC-Europe-BTCUSD-P15", "BTCUSDm"),   # 01JAN_A: Exness 6-year test loses
}
REMOVED_01JAN_B = {   # 01JAN_B (Aly 1 Jan 23:07): off for good in BIG (and SMALL via the shared brain) - matched by S-number + asset.
                      # These 12 lose or make ~0 on the UNSEEN 2016-2020 data (histdata / Binance, never used by any search).
    ("S9416", "USTECm"), ("S9418", "JP225m"), ("S9425", "XAUUSDm"), ("S9426", "XAUUSDm"), ("S9428", "USTECm"), ("S9433", "JP225m"),
    ("S9439", "XAUUSDm"), ("S9444", "BTCUSDm"), ("S9447", "JP225m"), ("S9450", "USTECm"), ("S9453", "USTECm"), ("S9454", "USTECm"),
}


def replaced_by(name, sym):
    """23DEC_B (Aly): a fixed script REPLACES the old one. tested_big.json item {"name": new, "asset": ..., "replaces": "S19-InsideBar"}
    (or a list) -> the old script (matched by S/F-number; same asset, or any asset if the old name has no asset) stops for good here.
    Returns the new script's name, or None."""
    is_tested("S0", "")                                   # refreshes TESTED["items"] every 5 min
    num = re.match(r"([SF]\d+)", str(name))
    num = num.group(1) if num else str(name)
    for it in TESTED["items"]:
        reps = it.get("replaces")
        if not reps:
            continue
        for old in (reps if isinstance(reps, list) else [reps]):
            o = re.match(r"([SF]\d+)", str(old))
            if o and o.group(1) == num and (not it.get("replaces_asset") or str(it.get("replaces_asset")) == sym):
                return str(it.get("name", "a fixed version"))
    return None


GRAD_SESSIONS = [(0, 9), (9, 15), (15, 23), (23, 24)]      # v42: Cairo sessions ASIA / LONDON / US / LATE           # first 8 real trades of a promoted script: half lot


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
    for it in items:
        name = it.get("name")
        if name and it.get("typ_min") is not None:                 # 26 Nov: typical paper trade length -> day rules (DAYDIR / CHOP)
            GRAD["typ"][name] = float(it["typ_min"])
        if not name or name in GRAD["done"]:
            continue
        GRAD["done"].add(name)
        if any(sc.NAME == name for sc in SCRIPTS):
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
        if is_fx(sym):                                                          # 17DEC_A: currencies off
            continue
        if sym not in SYMBOLS:
            SYMBOLS.append(sym)
        mt5.symbol_select(sym, True)
        blocked = {tuple(b) for b in it.get("blocked_sessions", [])}            # v42: losing Cairo sessions on paper
        hours = [h for h in GRAD_SESSIONS if h not in blocked] or [(0, 24)]
        PLAN[name] = {"assets": [sym], "hours": hours, "cond": []}
        SCRIPTS.append(sc)
        states[(name, sym)] = {}
        GRAD["names"].add(name)
        k = bkey(name, sym)
        if k not in BRAIN["since"]:                       # v44: only the first time (a restart keeps its history)
            BRAIN["since"][k] = int(time.time())
            full = is_tested(name, sym)                   # 11DEC_D
            _log_change(k, "NEW REAL (2-year tested, full lot)" if full else "NEW REAL (from paper, 0.5x lot)", int(it.get("paper_trades", 0)),
                        float(it.get("paper_avg", 0.0)), "passed the 2-year test - full lot" if full else "promoted by BOT_PAPER")


def brain_lot_x(name, symbol):
    rs = [x[2] for x in brain_counted(bkey(name, symbol), BRAIN.get("start_ts", 0))]
    if name in GRAD["names"] and len(rs) < GRAD_NEW_TRADES and not is_tested(name, symbol):   # 11DEC_D: 2-year tested -> full lot at once
        return GRAD_NEW_X
    if len(rs) >= BRAIN_BIG_TRADES and sum(rs) / len(rs) >= BRAIN_BIG_AVG:
        return BRAIN_BIG_X
    if len(rs) >= SLOW_BIG_TRADES and sum(rs) / len(rs) >= SLOW_BIG_AVG:      # v48: slow scripts reach the 1.5x stage earlier
        cnt = brain_counted(bkey(name, symbol), BRAIN.get("start_ts", 0))
        weeks = (time.time() - min(x[0] for x in cnt)) / 604800.0
        if weeks >= 1.0 and len(cnt) / weeks < SLOW_PER_WEEK:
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


SLOW_PER_WEEK, SLOW_MIN_TRADES, SLOW_MAX_AVG = 2.0, 5, -0.3      # v42 slow rule
PAIR_RULE = True                                       # v42: main BOT only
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
    for k in sorted(k for k in keys if is_mtf(k.split("|")[0]) and not k.startswith(MTF_OFF)):   # 25DEC_A (Aly): MTF scripts are the direction sensor - never sent to paper
        if k in BRAIN["off"]:
            del BRAIN["off"][k]
            BRAIN.get("shadow_off", {}).pop(k, None)
            _log_change(k, "ON (MTF sensor)", 0, 0.0, "MTF scripts stay real in BIG as the direction sensor for MKTAG (Aly 25 Dec)")
    keys = {k for k in keys if not is_mtf(k.split("|")[0])}
    shadow_off_apply(keys, now)                                  # v46
    for k in sorted(keys):
        if k in BRAIN["off"]:
            if k in BRAIN.get("grad_removed", {}):
                continue                                     # v45: taken back by BOT_PAPER - never comes back here
            off_t = int(BRAIN["off"][k])
            pr = [p["R"] for p in sorted(BRAIN["paper"], key=lambda p: p.get("t1", 0))
                  if p.get("done") and p.get("key") == k and p.get("t0", 0) >= off_t]
            prs = [p for p in sorted(BRAIN["paper"], key=lambda p: p.get("t1", 0))
                   if p.get("done") and p.get("key") == k and p.get("t0", 0) >= off_t]
            need_n, need_d = (SHADOW_BACK_TRADES, SHADOW_BACK_DAYS) if k in BRAIN.get("shadow_off", {}) else (COMEBACK_N, COMEBACK_DAYS)   # v52o: 20 on 7+ days (was 8 on 3)
            lastp = prs[-need_n:]
            last = [p["R"] for p in lastp]
            days = len({_cairo_date(p["t0"]) for p in lastp})
            if (now - int(BRAIN.get("last_back", {}).get(k, 0))) < COMEBACK_GAP_SEC:
                continue                                     # v52o: max one comeback per script+asset per week
            if len(last) >= need_n and days >= need_d and sum(last) / len(last) >= COMEBACK_AVG:   # v52o: like a promotion
                BRAIN.setdefault("last_back", {})[k] = now
                del BRAIN["off"][k]
                if k in BRAIN.get("shadow_off", {}):
                    BRAIN["shadow_off"].pop(k, None)
                    BRAIN.setdefault("shadow_back", {})[k] = now                     # came back - never forced OFF again
                BRAIN["since"][k] = now          # from now on only NEW real trades count
                _log_change(k, "ON (real)", len(last), sum(last) / len(last), f"last {len(last)} paper trades won on {days} different days")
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
                                f"slow rule: {len(rs) / weeks:.1f} trades/week, {len(rs)} trades, avg < {SLOW_MAX_AVG}")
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
SHARED_ME, SHARED_OTHER = "BOT", "BOT_GROUP"
OPEN_SHARED = os.path.join(SHARED_DIR, "open_BOT.json")   # 25DEC_A: BIG's open normal trades, read by the SMALL bot (MKTAG)
SHARED_TAKE_WINNERS = False          # only BOT_GROUP adds the main BOT's proven winners
SHARED_FOLLOW_OFF = False            # v46: OFF in BOT_GROUP (fast 5-trade rule) is NOT copied to the main BOT
SHARED = {"last": 0}


def _shared_path(who):
    return os.path.join(SHARED_DIR, f"brain_{who}.json")


SHARE_N, SHARE_DAYS, SHARE_AVG = 15, 5, 0.25              # v52o (Aly 3 Dec): offered to BOT_GROUP after 15 real trades on 5+ Cairo days, avg >= +0.25R
SHARE_SLOW_N, SHARE_SLOW_DAYS, SHARE_SLOW_AVG = 8, 4, 0.45   # slow scripts: 8 trades on 4+ days, avg >= +0.45R (the 1.5x lot here is unchanged)
SHARE_SLOW_PER_WEEK = 3.0   # 10DEC (Aly): 'slow' for the move to BOT_GROUP = under 3 trades a week (was 2; the brain's own slow rule keeps SLOW_PER_WEEK = 2)


SHARE_FAST_N, SHARE_FAST_DAYS = 8, 4   # 01JAN_C (Aly 1 Jan 23:35): 8 real trades on 4+ days, avg > 0 (was 4 on 3+). 26DEC_A (Aly 26 Dec 15:49): scripts that passed the 2-year AND 5-year tests + all luck checks
#   (tested_big.json item "proof": "fast") go to SMALL after 4 real trades on 3+ days that are not losing in total (avg > 0) - slow gold
#   scripts make ~1 trade a week, so the old 8-trade rule took about 2 months. SMALL's own safety (5 trades avg < -0.3R / 8 avg < 0 -> paper) stays.


def is_fast_proof(name, sym):
    """26DEC_A: tested_big.json item with "proof": "fast" (2-year + 5-year passed). Uses the list is_tested() already loads."""
    is_tested(name, sym)                                  # refreshes TESTED["items"] every 5 min
    num = re.match(r"([SF]\d+)", str(name))
    num = num.group(1) if num else str(name)
    for it in TESTED["items"]:
        n2 = re.match(r"([SF]\d+)", str(it.get("name", "")))
        if n2 and n2.group(1) == num and str(it.get("asset", "")) in (sym, "") and str(it.get("proof", "")) == "fast":
            return True
    return False


def fast_free(name, sym):
    """28DEC_E (Aly 29 Dec): new 2-year + 5-year tested scripts ("proof": "fast") are free of ASSETCUT, ASSET3 and the Monday block
    in BIG (the lab), so they get real trades and are judged fast - other gold scripts' losses kept cutting gold before they traded."""
    try:
        return bool(name) and is_fast_proof(name, sym)
    except Exception:
        return False


def _fast_pos(p):
    """28DEC_E: open position of a fast-proof script (kept open by ASSETCUT)."""
    nm = {sc.MAGIC: sc.NAME for sc in SCRIPTS}.get(p.magic)
    return fast_free(nm, p.symbol)


def share_ok(k):
    """v52o: is this script+asset proven enough to be offered to BOT_GROUP? (separate from the 1.5x lot stage)"""
    cnt = brain_counted(k, BRAIN.get("start_ts", 0))
    if not cnt:
        return False
    rs = [x[2] for x in cnt]
    avg = sum(rs) / len(rs)
    days = len({_cairo_date(x[0]) for x in cnt})
    _nm, _sy = (k.split("|") + [""])[:2]
    if not is_mtf(_nm) and len(rs) >= SHARE_FAST_N and days >= SHARE_FAST_DAYS and avg > 0 and is_fast_proof(_nm, _sy):
        return True                                       # 26DEC_A: fast proof for 2-year + 5-year tested scripts
    if len(rs) >= SHARE_N and days >= SHARE_DAYS and avg >= SHARE_AVG:
        return True
    weeks = (time.time() - min(x[0] for x in cnt)) / 604800.0
    if weeks >= 1.0 and len(cnt) / weeks < SHARE_SLOW_PER_WEEK and len(rs) >= SHARE_SLOW_N and days >= SHARE_SLOW_DAYS and avg >= SHARE_SLOW_AVG:
        return True
    return False


def shared_write():
    big = []
    for sc in SCRIPTS:
        for sym in script_symbols(sc):
            k = bkey(sc.NAME, sym)
            if k in BRAIN["off"] or not (brain_lot_x(sc.NAME, sym) >= BRAIN_BIG_X or share_ok(k)):
                continue
            p = PLAN.get(sc.NAME, {})
            rs = [x[2] for x in brain_counted(k, BRAIN.get("start_ts", 0))]
            big.append({"name": sc.NAME, "symbol": sym, "n": len(rs), "avg": round(sum(rs) / len(rs), 3) if rs else 0.0, "hours": [list(h) for h in p.get("hours", [(0, 24)])],
                        "cond": p.get("cond", []), "lotx": round(float(brain_lot_x(sc.NAME, sym)), 2)})   # 16DEC_E: the SMALL bot copies this lot
    data = {"bot": SHARED_ME, "time": int(time.time()), "off": {k: int(t) for k, t in BRAIN["off"].items()}, "big": big}
    os.makedirs(SHARED_DIR, exist_ok=True)
    tmp = _shared_path(SHARED_ME) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f)
    os.replace(tmp, _shared_path(SHARED_ME))
    try:                                                  # 25DEC_A (Aly): open normal trades for the SMALL bot's MKTAG (no trade against BIG's open trades)
        ops = [{"symbol": p.symbol, "side": "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL", "pl": round(float(p.profit), 2)}
               for p in (mt5.positions_get() or []) if p.magic != 0]   # all bot trades incl. MTF / guard-test scripts = the direction sensor
        tmp2 = OPEN_SHARED + ".tmp"
        with open(tmp2, "w", encoding="utf-8") as f:
            json.dump({"time": int(time.time()), "open": ops}, f)
        os.replace(tmp2, OPEN_SHARED)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  open-trades share error: {err}")


def _add_shared_winner(it, states, n, avg):
    name, sym = it["name"], it["symbol"]
    if is_fx(sym):                                        # 17DEC_A: currencies off
        return False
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
    for k, t in (o.get("off", {}).items() if SHARED_FOLLOW_OFF else ()):   # v46: one-way - the main BOT ignores BOT_GROUP's OFF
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
            rows.append([sc.NAME, s, st, len(rs), round(sum(rs) / len(rs), 3) if rs else "",
                         round(sum(rs), 2), len(pr), round(sum(pr) / len(pr), 3) if pr else "",
                         brain_lot_x(sc.NAME, s) if st == "REAL" else "",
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


# ---------------- v46 (2026-11-21): loss budget, spread rule, sentiment shadow-off, shadow opinions, 4-hour shadow
LOSS_BUDGET_ON = False       # v52p (Aly 3 Dec): OFF - 2-year test with ladder + Asia half + -40$: the budget cuts profit (7,792$ -> 6,523$ at 6R); the -40$ close-all protects
LOSS_BUDGET_USD = 75.0       # v52i: was 60$ - scaled with lot x1.25 so the same number of trades fit; closed today (Cairo) + every open bot trade at its SL + the new trade's risk must stay within this
SPREAD_ATR_MAX = 0.05        # 31DEC_D: 5% (was 3.4%) - skip a trade when the spread is more than 5% of the 5m ATR
COMEBACK_N, COMEBACK_DAYS, COMEBACK_AVG = 20, 7, 0.10   # v52o (3 Dec): back from paper only like a promotion: 20 paper trades on 7+ days, avg >= +0.10R
COMEBACK_GAP_SEC = 7 * 86400  # and at most one comeback per script+asset per week (S1041 flipped OFF/ON 6 times in 2 weeks)
BACK_MIN_DAYS = 3            # comeback: the last 8 paper trades must come from 3+ different Cairo days
SHADOW_BACK_TRADES, SHADOW_BACK_DAYS = 20, 7      # sentiment scripts switched off on 21 Nov come back after 20 paper trades on 7+ days avg > 0
FX_CCY = {"USD", "EUR", "GBP", "JPY", "AUD", "NZD", "CAD", "CHF"}
EV_PRIOR_N = 20              # expected-value shadow: few trades -> pulled toward the average of all scripts
DIR_GROUP = {"USTEC": 1, "US30": 1, "XAUUSD": 1, "EURUSD": 1, "GBPUSD": 1, "AUDUSD": 1, "USDJPY": -1, "USDCHF": -1}
DIR_CAP = 2                  # shadow: would refuse when 2+ trades are already open the same way in that group
SPREAD_STOP_MAX = 0.15       # shadow: would refuse when the spread is more than 15% of the stop
MORNING = (6, 9)             # shadow: Cairo 06:00-09:00
SHADOW_LOG = os.path.join(FOLDER, "shadow_log.csv")
# ---------------- v48: phone alerts (ntfy) + bad-day shadow
NTFY_PATH = os.path.join(_DESK, "SHARED", "ntfy.txt")
NTFY = {"topic": None, "t": 0}
BADDAY_LOG = os.path.join(FOLDER, "shadow_badday.csv")
VIX_URL = "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
VIX_HIGH = 25.0
CANARY_MIN_TRADES, CANARY_GAP_USD = 5, -1.0      # today's avg closed trade at least 1$ (~0.1R) worse than the 40-day median
SPEED_MIN_LOSSES, SPEED_X, FAST_MIN = 4, 1.3, 10  # share of losers closed within 10 min >= 1.3x the 40-day median
BAD = {"t": 0, "vix_t": 0, "vix": None, "flags": [], "alert_day": ""}


def ntfy(title, msg, prio=3, tags=""):
    """v48: phone alert through ntfy.sh (free app, no account). Never blocks or crashes the bot."""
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
            req = urllib.request.Request("https://ntfy.sh/" + topic, data=f"[{BOT_NAME}] {msg}".encode("utf-8"),
                                         headers={"Title": str(title).encode("ascii", "ignore").decode(), "Priority": str(prio), "Tags": tags})
            urllib.request.urlopen(req, timeout=10, context=SSL_CTX).read()
        except Exception as err:
            print(f"{datetime.now():%H:%M}  ntfy error: {err}")
    threading.Thread(target=_send, daemon=True).start()


def vix_close():
    """Last VIX close from Cboe (read every 6 hours)."""
    if time.time() - BAD["vix_t"] > 6 * 3600:
        BAD["vix_t"] = time.time()
        try:
            req = urllib.request.Request(VIX_URL, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20, context=SSL_CTX) as r:
                lines = [x for x in r.read().decode("utf-8", "ignore").strip().splitlines() if x.strip()]
            BAD["vix"] = float(lines[-1].split(",")[4])
        except Exception as err:
            print(f"{datetime.now():%H:%M}  VIX read error: {err}")
    return BAD["vix"]


def bot_days():
    """Closed bot trades (magic != 0) per Cairo day -> {date: [(seconds_open, profit$)]}."""
    deals = all_deals()
    pos = {}
    for d in deals:
        if d.magic != 0:
            pos.setdefault(d.position_id, []).append(d)
    days = {}
    for ds in pos.values():
        ins = [d for d in ds if d.entry == mt5.DEAL_ENTRY_IN]
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not ins or not outs:
            continue
        t_in, t_out = min(d.time for d in ins), max(d.time for d in outs)
        prof = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds)
        days.setdefault(_cairo_date(t_out), []).append((t_out - t_in, prof))
    return days


def _median(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else None


def bad_day_flags():
    """v48 SHADOW: which bad-day signs are ON right now (checked every 5 minutes)."""
    if time.time() - BAD["t"] < 300:
        return BAD["flags"]
    BAD["t"] = time.time()
    flags = []
    try:
        v = vix_close()
        if v is not None and v >= VIX_HIGH:
            flags.append(f"VIX {v:.1f}")
        days = bot_days()
        today = _cairo_date(time.time())
        past = sorted(d for d in days if d < today)
        last40 = past[-40:]
        t = days.get(today, [])
        if len(t) >= CANARY_MIN_TRADES and len(last40) >= 10:
            avg_t = sum(p for _, p in t) / len(t)
            med = _median([sum(p for _, p in days[d]) / len(days[d]) for d in last40])
            if med is not None and avg_t - med <= CANARY_GAP_USD:
                flags.append(f"CANARY {avg_t:+.1f}$/trade vs normal {med:+.1f}$")
        losers = [s for s, p in t if p < 0]
        if len(losers) >= SPEED_MIN_LOSSES and len(last40) >= 10:
            share = sum(1 for s in losers if s <= FAST_MIN * 60) / len(losers)
            hist = []
            for d in last40:
                ls = [s for s, p in days[d] if p < 0]
                if len(ls) >= 2:
                    hist.append(sum(1 for s in ls if s <= FAST_MIN * 60) / len(ls))
            med = _median(hist)
            if med is not None and med > 0 and share >= SPEED_X * med:
                flags.append(f"STOP SPEED {share * 100:.0f}% fast losses vs normal {med * 100:.0f}%")
        last60 = past[-60:]
        if len(last60) >= 20:
            tot = sorted(sum(p for _, p in days[d]) for d in last60)
            q10 = tot[max(0, int(len(tot) * 0.10) - 1)]
            y = sum(p for _, p in days[past[-1]])
            if y <= q10 and y < 0:                         # worst 10% AND a losing day
                flags.append(f"DAY AFTER BAD DAY (yesterday {y:+.0f}$)")
    except Exception as err:
        print(f"{datetime.now():%H:%M}  bad-day shadow error: {err}")
    BAD["flags"] = flags
    day = str(_cairo_date(time.time()))
    if flags and BAD["alert_day"] != day:
        BAD["alert_day"] = day
        ntfy("BAD DAY?", "يوم وحش محتمل (ظل بس، البوت مكمل عادي): " + " | ".join(flags), 4, "warning")
    return flags


V49_LOG = os.path.join(FOLDER, "shadow_v49.csv")
LATE_FROM = 16                    # v49 shadow: Cairo hour from which new trades would be refused
WILD = {}                         # v49: (symbol, cairo date) -> night range / median of last 20 nights


def wild_night(symbol):
    """v49: today's 00:00-08:00 Cairo range of this asset / median of the previous 20 nights (None before 08:00)."""
    now = datetime.now(CAIRO) if CAIRO is not None else datetime.now()
    if now.hour < 8:
        return None
    key = (symbol, now.date())
    if key in WILD:
        return WILD[key]
    val = None
    try:
        r = _get_closed(symbol, "M15", 96 * 32)
        if r is not None and len(r):
            nights = {}
            for b in r:
                ct = datetime.fromtimestamp(int(b["time"]), tz=timezone.utc)
                ct = ct.astimezone(CAIRO) if CAIRO is not None else ct + timedelta(hours=2)
                if ct.hour < 8:
                    hi, lo = nights.get(ct.date(), (-1e18, 1e18))
                    nights[ct.date()] = (max(hi, float(b["high"])), min(lo, float(b["low"])))
            today = nights.get(now.date())
            past = [h - l for d, (h, l) in sorted(nights.items()) if d < now.date()][-20:]
            med = _median(past)
            if today and med and med > 0 and len(past) >= 10:
                val = (today[0] - today[1]) / med
    except Exception as err:
        print(f"{datetime.now():%H:%M}  wild-night shadow error ({symbol}): {err}")
    for k in [k for k in WILD if k[1] != now.date()]:
        del WILD[k]
    WILD[key] = val
    return val


def v49_write(script, symbol, sig):
    hr = (datetime.now(CAIRO) if CAIRO is not None else datetime.now()).hour
    w = wild_night(symbol)
    write_csv(V49_LOG, ["time", "ticket", "script", "asset", "side", "after16_opinion", "wild_night_x", "wild_night_opinion"],
              [f"{datetime.now():%Y-%m-%d %H:%M:%S}", LAST_TICKET.get("t") or "", script.NAME, symbol, sig["side"],
               "WOULD REFUSE" if hr >= LATE_FROM else "OK", "" if w is None else round(w, 2),
               "" if w is None else ("WILD 3x - WOULD HALF LOT" if w >= 3 else ("WILD 2x - WOULD HALF LOT" if w >= 2 else "normal"))])


V50_LOG = os.path.join(FOLDER, "shadow_v50.csv")
V50_LOSERS = 5                    # v50 shadow: refuse new trades after this many losing trades closed today
V50_GIVEBACK = 40.0               # v50 shadow: refuse new trades once today fell this many $ below its best point
V50_BIG_LOSS = 6.0                # v50b: only losses of this many $ or more count toward the 5 losers


def day_closed_list():
    """v50: today's (Cairo) closed bot trades (magic != 0) in close order -> [(close_time, profit$)]."""
    today = _cairo_date(time.time())
    deals = all_deals()
    _mm = mtf_magics()
    mine = {d.position_id for d in deals if d.magic != 0 and d.magic not in _mm and d.entry == mt5.DEAL_ENTRY_IN}   # 15DEC_B: no MTF
    by_pos = {}
    for d in deals:
        if d.position_id in mine:
            by_pos.setdefault(d.position_id, []).append(d)
    out = []
    for ds in by_pos.values():
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if outs:
            t_out = max(d.time for d in outs)
            if _cairo_date(t_out) == today:
                out.append((t_out, sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds)))
    return sorted(out)


def v50_state():
    """v50: (big losers today (<= -6$), closed $ today, best point $ today, given back $)."""
    lst = day_closed_list()
    cum, best = 0.0, 0.0
    for _, p in lst:
        cum += p
        best = max(best, cum)
    return sum(1 for _, p in lst if p <= -V50_BIG_LOSS), cum, best, best - cum


def v50_write(script, symbol, sig, refused=""):
    n, cum, best, back = v50_state()
    write_csv(V50_LOG, ["time", "action", "ticket", "script", "asset", "side", "losers_today", "day_closed_usd",
                        "day_best_usd", "given_back_usd", "rule_5_losers", "rule_giveback_40", "reason"],
              [f"{datetime.now():%Y-%m-%d %H:%M:%S}", "REFUSED" if refused else "OPENED",
               "" if refused else (LAST_TICKET.get("t") or ""), script.NAME, symbol, sig["side"], n,
               round(cum, 2), round(best, 2), round(back, 2), "STOP" if n >= V50_LOSERS else "OK",
               "STOP" if back >= V50_GIVEBACK else "OK", refused])


def badday_write(script, symbol, sig):
    flags = bad_day_flags()
    write_csv(BADDAY_LOG, ["time", "ticket", "script", "asset", "side", "vix", "bad_day_signs", "opinion"],
              [f"{datetime.now():%Y-%m-%d %H:%M:%S}", LAST_TICKET.get("t") or "", script.NAME, symbol, sig["side"],
               "" if BAD["vix"] is None else round(BAD["vix"], 2), " | ".join(flags), "WOULD HALF LOT" if flags else "normal"])


SHADOW4H_LOG = os.path.join(FOLDER, "shadow4h.csv")
SHADOW4H_FILE = os.path.join(FOLDER, "shadow4h_seen.json")
HOLD_4H = 4 * 3600
LAST_TICKET = {"t": None}


def is_shadow_off_name(name, symbol):
    if "-FLSent-" in name:
        return True
    if "-Sentiment-" in name or "-SentWith-" in name:
        s6 = symbol[:6].upper()
        return len(s6) == 6 and s6[:3] in FX_CCY and s6[3:] in FX_CCY
    return False


def shadow_off_apply(keys, now):
    """v46: contrarian FLSent + Myfxbook FX-pair sentiment -> OFF for real (paper trades keep their record)."""
    so = BRAIN.setdefault("shadow_off", {})
    back = BRAIN.setdefault("shadow_back", {})
    for k in sorted(keys):
        name, sym = k.split("|")
        if k in so or k in back or not is_shadow_off_name(name, sym):
            continue
        so[k] = now
        if k not in BRAIN["off"]:
            BRAIN["off"][k] = now
        _log_change(k, "OFF (shadow)", 0, 0.0, "21 Nov review: contrarian / FX-pair sentiment - real trades OFF, back after 20 paper trades on 7+ days avg > 0")


def spread_atr(symbol, market):
    try:
        atr = float(market.get("atr") or 0)
    except (TypeError, ValueError):
        return None
    tick = mt5.symbol_info_tick(symbol)
    if atr <= 0 or tick is None:
        return None
    return (tick.ask - tick.bid) / atr


DAY_LOSS_USD = -40.0           # v52i: closed today + open bot trades <= -40$ -> close all, no new trades until 00:00 Cairo
DAY_GUARD = {"date": None, "why": ""}
LAB_MODE = True                # 23DEC_A (Aly 23 Dec): BIG = the lab -> the day stops no longer stop anything here, they are SHADOW rules
                               # (measured in the RULES sheet): -40$ day limit (DAY40), GIVEBACK CLOSE (GBCLOSE), 4-loser BAD DAY (BADDAY4),
                               # PROTECT GOOD DAY (GOODDAY), 3-losses-in-60-min pause (BURST). Only ASSET3 still stops (an asset, not the day).
                               # The SMALL bot keeps all its day stops. False = back to the old behaviour.
LAB = {"date": None, "d40": False, "gbc": False}
GBC_PEAK, GBC_BACK = 40.0, 0.5   # 15DEC_A GIVEBACK CLOSE (Aly, LIVE trial): today's closed+open peak >= +40$, then back to half -> close all
GBC = {"date": None, "peak": 0.0}
GBC_LOG = os.path.join(FOLDER, "giveback_close.csv")
DAY_GUARD_LOG = os.path.join(FOLDER, "day_limit.csv")


def day_guard():
    """v52i: every round - if today (closed + open bot trades) is at the loss limit, close every bot trade and keep them closed."""
    try:
        guard_check()                                     # v52t: bad-day guards (switch-on note + their own stop)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard check error: {err}")
    try:
        mtf_bag_check()                                   # 15DEC_B: the MTF bag's own -40$ day limit
    except Exception as err:
        print(f"{datetime.now():%H:%M}  MTF bag check error: {err}")
    try:
        goodday_block()                                   # v52t: keep today's best closed result up to date every round
        soft_active()                                     # v52t: SOFT20 on/off state every round
    except Exception as err:
        print(f"{datetime.now():%H:%M}  good-day / soft state error: {err}")
    today = _cairo_date(time.time())
    if DAY_GUARD["date"] != today:
        closed = day_closed_all()                         # 10DEC_D (Aly): ONE day limit - guard trades counted too
        _mmx = mtf_magics()
        _pos = [p for p in (mt5.positions_get() or []) if p.magic != 0 and p.magic not in _mmx]   # 15DEC_B: MTF bag apart
        opened = sum(p.profit + p.swap for p in _pos)
        total = closed + opened
        if GBC["date"] != today:                          # 15DEC_A: give-back close - track today's peak
            GBC["date"], GBC["peak"] = today, 0.0
        GBC["peak"] = max(GBC["peak"], total)
        if LAB["date"] != today:                          # 23DEC_A: lab mode - today's shadow day-stop flags
            LAB.update(date=today, d40=False, gbc=False)
        if LAB_MODE:
            if GBC["peak"] >= GBC_PEAK and total <= GBC["peak"] * GBC_BACK and not LAB["gbc"]:
                LAB["gbc"] = True
                print(f"{datetime.now():%H:%M}  (shadow) GIVEBACK CLOSE would close all now: peak {GBC['peak']:+.2f}$ -> {total:+.2f}$ - LAB MODE, trading on")
            if total <= DAY_LOSS_USD and not LAB["d40"]:
                LAB["d40"] = True
                print(f"{datetime.now():%H:%M}  (shadow) day loss limit {DAY_LOSS_USD:.0f}$ reached: today {total:+.2f}$ (closed {closed:+.2f}, open {opened:+.2f}) - LAB MODE, trading on")
                write_csv(DAY_GUARD_LOG, ["date", "time", "today_$", "closed_$", "open_$"],    # AFTERSTOP (shadow) still reads it
                          [str(today), f"{datetime.now():%H:%M}", round(total, 2), round(closed, 2), round(opened, 2)])
                try:
                    tg(f"الكبير: اليوم وصل {total:+.0f}$ (حد -40 ظل بس) - السكريبتات مكملة عادي")
                except Exception:
                    pass
            return
        if GBC["peak"] >= GBC_PEAK and total <= GBC["peak"] * GBC_BACK and _pos:
            DAY_GUARD["date"], DAY_GUARD["why"] = today, f"GIVEBACK CLOSE (peak {GBC['peak']:+.0f}$ -> {total:+.0f}$)"
            print(f"{datetime.now():%H:%M}  *** GIVEBACK CLOSE: today peaked {GBC['peak']:+.2f}$, now {total:+.2f}$ (closed {closed:+.2f}, open {opened:+.2f}) -> closing all, no new trades until 00:00 Cairo")
            for p in _pos:
                try:
                    write_csv(GBC_LOG, ["date", "time", "peak_$", "today_$", "ticket", "script_magic", "symbol", "side", "lot",
                                        "entry", "sl", "tp", "price_at_close", "pl_at_close_$"],
                              [str(today), f"{datetime.now():%H:%M:%S}", round(GBC["peak"], 2), round(total, 2), p.ticket, p.magic,
                               p.symbol, "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL", p.volume, p.price_open, p.sl, p.tp,
                               p.price_current, round(p.profit + p.swap, 2)])
                except Exception as err:
                    print(f"{datetime.now():%H:%M}  giveback log error: {err}")
            try:
                tg(f"GIVEBACK CLOSE: today peaked {GBC['peak']:+.0f}$ and fell to {total:+.0f}$ - all trades closed")
            except Exception:
                pass
        elif total > DAY_LOSS_USD:
            return
        if DAY_GUARD["date"] == today:                    # 15DEC_A: give-back close already set the day
            pass
        else:
            DAY_GUARD["date"], DAY_GUARD["why"] = today, f"day loss limit {DAY_LOSS_USD:.0f}$"
            print(f"{datetime.now():%H:%M}  *** day loss limit {DAY_LOSS_USD:.0f}$: today {total:+.2f}$ (closed {closed:+.2f}, open {opened:+.2f}) -> closing all, no new trades until 00:00 Cairo")
            write_csv(DAY_GUARD_LOG, ["date", "time", "today_$", "closed_$", "open_$"],    # only real -40$ days (AFTERSTOP reads it)
                      [str(today), f"{datetime.now():%H:%M}", round(total, 2), round(closed, 2), round(opened, 2)])
    _mmy = mtf_magics()
    for p in mt5.positions_get() or []:
        if p.magic != 0 and p.magic not in _mmy:                 # 10DEC_D: guards are closed too; 15DEC_B: the MTF bag is not
            ok, msg = close_position(p, "day limit")
            print(f"{datetime.now():%H:%M}  day limit close  {p.symbol}  ticket {p.ticket}  -> {msg}")


_AFTSTOP = {"date": None, "yes": False}
def after_stop_day():
    """v52m: True when the previous weekday (Mon -> Fri) hit the -40$ day limit (read from day_limit.csv)."""
    today = _cairo_date(time.time())
    if _AFTSTOP["date"] == today:
        return _AFTSTOP["yes"]
    yes = False
    if today.weekday() < 5:
        prev = today - timedelta(days=3 if today.weekday() == 0 else 1)
        try:
            with open(DAY_GUARD_LOG, encoding="utf-8") as f:
                yes = any(r.get("date") == str(prev) for r in csv.DictReader(f))
        except Exception:
            yes = False
    _AFTSTOP["date"], _AFTSTOP["yes"] = today, yes
    return yes


_WEEKAFTER = {"date": None, "yes": False, "last": 0.0}
def week_after_loss():
    """v52m: True when last week's (Mon-Sun, Cairo) closed result of all bot trades on this account was negative."""
    today = _cairo_date(time.time())
    if _WEEKAFTER["date"] == today:
        return _WEEKAFTER["yes"]
    mon = today - timedelta(days=today.weekday())
    start, end = mon - timedelta(days=7), mon
    total, n = 0.0, 0
    try:
        deals = all_deals()
        mine = {d.position_id for d in deals if d.magic != 0 and d.entry == mt5.DEAL_ENTRY_IN}
        by_pos = {}
        for d in deals:
            if d.position_id in mine:
                by_pos.setdefault(d.position_id, []).append(d)
        for pos_deals in by_pos.values():
            outs = [d for d in pos_deals if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
            if outs and start <= _cairo_date(max(d.time for d in outs)) < end:
                total += sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in pos_deals); n += 1
    except Exception as err:
        print(f"{datetime.now():%H:%M}  week-after rule error: {err}")
    yes = n >= 10 and total < 0
    _WEEKAFTER.update(date=today, yes=yes, last=total)
    if yes:
        print(f"{datetime.now():%H:%M}  WEEKAFTER: last week {total:+.2f}$ ({n} trades) -> 1.25x lot this week")
    return yes


def day_closed_normal():
    """09DEC: today's closed result WITHOUT the guard trades (guards trade all day now and have their own -40$ stop),
    so WIN30 / SOFT20 / PROTECT GOOD DAY / DAY30 look only at the normal scripts, as in the 2-year test."""
    return day_closed_all() - (guard_state()[1] if GUARD["magics"] else 0.0)


def day_closed_all():
    """Today's (Cairo) closed result of every bot trade on this account (magic != 0), in $. 15DEC_B: MTF bag NOT counted (own bag)."""
    today = _cairo_date(time.time())
    deals = all_deals()
    _mm = mtf_magics()
    mine = {d.position_id for d in deals if d.magic != 0 and d.magic not in _mm and d.entry == mt5.DEAL_ENTRY_IN}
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
    """$ lost if every open bot trade hit its SL (a stop already in profit counts 0; no stop = 10$)."""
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


def ev_shadow(script, symbol, sig, market):
    """Expected R of this trade from the script's past real trades on this asset (few trades -> toward the average),
    minus the spread above normal. Returns (ev, n)."""
    k = bkey(script.NAME, symbol)
    rs = [x[2] for x in brain_counted(k, BRAIN.get("start_ts", 0))]
    allr = [x[2] for v in BRAIN_REAL.values() for x in v]
    g = sum(allr) / len(allr) if allr else 0.0
    n = len(rs)
    mean = (sum(rs) + EV_PRIOR_N * g) / (n + EV_PRIOR_N)
    tick = mt5.symbol_info_tick(symbol)
    extra = 0.0
    if tick is not None and float(sig.get("sl_dist") or 0) > 0:
        extra = max(0.0, (tick.ask - tick.bid) - normal_spread(symbol, market)) / float(sig["sl_dist"])
    return mean - extra, n


def dir_same_open(symbol, side):
    sign = DIR_GROUP.get(symbol.rstrip("m").upper())
    if sign is None:
        return None
    me = sign * (1 if side == "BUY" else -1)
    n = 0
    for p in mt5.positions_get() or []:
        if p.magic == 0:
            continue
        s2 = DIR_GROUP.get(p.symbol.rstrip("m").upper())
        if s2 is None:
            continue
        if s2 * (1 if p.type == mt5.POSITION_TYPE_BUY else -1) == me:
            n += 1
    return n


def shadow_notes(script, symbol, sig, market):
    tick = mt5.symbol_info_tick(symbol)
    spr = (tick.ask - tick.bid) if tick is not None else 0.0
    sl = float(sig.get("sl_dist") or 0)
    hr = (datetime.now(CAIRO) if CAIRO is not None else datetime.now()).hour
    ev, n = ev_shadow(script, symbol, sig, market)
    same = dir_same_open(symbol, sig["side"])
    sp_atr = spread_atr(symbol, market)
    return {"sh_ev": round(ev, 3), "sh_ev_n": n, "sh_ev_op": "WOULD SKIP" if ev < 0 else "OK",
            "sh_dir_same": "" if same is None else same, "sh_dir_op": "WOULD REFUSE" if (same or 0) >= DIR_CAP else "OK",
            "sh_spread_stop": round(spr / sl, 4) if sl > 0 else "", "sh_spread_op": "WOULD REFUSE" if sl > 0 and spr / sl > SPREAD_STOP_MAX else "OK",
            "sh_morning": "WOULD REFUSE" if MORNING[0] <= hr < MORNING[1] else "OK",
            "sh_spread_atr": "" if sp_atr is None else round(sp_atr, 4)}


def shadow_write(script, symbol, sig, market, budget):
    sh = market.get("shadow") or {}
    write_csv(SHADOW_LOG, ["time", "ticket", "script", "asset", "side", "budget_room_before", "ev_R", "ev_trades", "ev_opinion",
                           "dir_same_open", "dir_opinion", "spread_of_stop", "spread_opinion", "morning_opinion", "spread_of_atr"],
              [f"{datetime.now():%Y-%m-%d %H:%M:%S}", LAST_TICKET.get("t") or "", script.NAME, symbol, sig["side"], round(budget, 2),
               sh.get("sh_ev", ""), sh.get("sh_ev_n", ""), sh.get("sh_ev_op", ""), sh.get("sh_dir_same", ""), sh.get("sh_dir_op", ""),
               sh.get("sh_spread_stop", ""), sh.get("sh_spread_op", ""), sh.get("sh_morning", ""), sh.get("sh_spread_atr", "")])


def shadow_4h():
    """v46 SHADOW: note each bot trade's P/L at the 4-hour mark (closes nothing). Final result is compared later."""
    try:
        with open(SHADOW4H_FILE, encoding="utf-8") as f:
            seen = set(json.load(f))
    except Exception:
        seen = set()
    now = time.time()
    open_t = set()
    new = False
    for p in mt5.positions_get() or []:
        if p.magic == 0:
            continue
        t = str(p.ticket)
        open_t.add(t)
        if t in seen or now - int(p.time) < HOLD_4H:
            continue
        seen.add(t)
        new = True
        write_csv(SHADOW4H_LOG, ["time", "ticket", "comment", "asset", "side", "opened", "profit_at_4h"],
                  [f"{datetime.now():%Y-%m-%d %H:%M:%S}", t, getattr(p, "comment", ""), p.symbol,
                   "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL",
                   f"{datetime.fromtimestamp(int(p.time)):%Y-%m-%d %H:%M}", round(p.profit + p.swap, 2)])
    keep = seen & open_t
    if new or keep != seen:
        with open(SHADOW4H_FILE, "w", encoding="utf-8") as f:
            json.dump(sorted(keep), f)


# ---------------- v52c: IMMUNE SYSTEM
IMM_SEED = os.path.join(FOLDER, "immune_seed.csv")
IMM_LIVE = os.path.join(FOLDER, "immune_live.json")
IMM_COLS = ["same_dir", "opp_dir", "same_asset_30", "opp_asset", "open_total", "day_closed_R", "day_best_R", "giveback_R",
            "day_losers", "day_trades", "script_last5", "asset_last10", "hour", "weekday", "hrs_after_news", "news_today"]
IMM_K, IMM_TH = 100, -0.1
IMM = {"X": None, "R": None, "mu": None, "sd": None, "live": [], "pending": {}, "last": None, "ok": False}


def imm_load():
    try:
        rows = []
        with open(IMM_SEED, encoding="utf-8") as f:
            rd = csv.DictReader(f)
            for r in rd:
                rows.append([float(r[c]) for c in IMM_COLS] + [float(r["R"])])
        seed = np.array(rows, dtype=float)
        IMM["mu"] = seed[:, :-1].mean(0)
        sd = seed[:, :-1].std(0); sd[sd == 0] = 1.0; IMM["sd"] = sd
        try:
            with open(IMM_LIVE, encoding="utf-8") as f:
                j = json.load(f)
            IMM["live"] = j.get("live", []); IMM["pending"] = j.get("pending", {})
        except Exception:
            pass
        allr = np.vstack([seed] + ([np.array(IMM["live"], dtype=float)] if IMM["live"] else []))
        IMM["X"] = (allr[:, :-1] - IMM["mu"]) / IMM["sd"]; IMM["R"] = allr[:, -1]; IMM["ok"] = True
        print(f"IMMUNE: memory {len(IMM['R'])} trades ({len(IMM['live'])} real)")
    except Exception as err:
        IMM["ok"] = False
        print(f"IMMUNE: memory not loaded ({err}) - rule inactive")


def imm_save():
    try:
        with open(IMM_LIVE, "w", encoding="utf-8") as f:
            json.dump({"live": IMM["live"][-20000:], "pending": IMM["pending"]}, f)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  immune save error: {err}")


def _imm_closed():
    """[(close_time, magic, symbol, net$)] of closed bot trades, oldest first (once per round)."""
    if IMM.get("_round") == ROUND["n"]:
        return IMM["_closed"]
    pos = {}
    for d in all_deals():
        if d.magic != 0 or d.position_id in pos:
            pos.setdefault(d.position_id, []).append(d)
    out = []
    for pid, ds in pos.items():
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        ins = [d for d in ds if d.entry == mt5.DEAL_ENTRY_IN]
        if outs and ins:
            net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds)
            out.append((max(d.time for d in outs), ins[0].magic, ins[0].symbol, net / BOOSTED.get(pid, 1.0)))
    out.sort()
    IMM["_round"], IMM["_closed"] = ROUND["n"], out
    return out


def imm_features(script, symbol, sig):
    now = time.time()
    unit = START_WALLET * RISK_PCT / 100.0
    me = risk_dir(symbol, sig["side"])
    side = 0 if sig["side"] == "BUY" else 1
    same_c, opp_dir, same30, opp_asset, total = {}, 0, 0, 0, 0
    for p in mt5.positions_get() or []:
        if p.magic == 0 or _sep(p.magic):     # 09DEC: guard trades don't change the immune check; 15DEC_B: MTF neither
            continue
        total += 1
        pside = "BUY" if p.type == mt5.POSITION_TYPE_BUY else "SELL"
        d = risk_dir(p.symbol, pside)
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
    day = [x for _, x in day_closed_list()]
    cum = np.cumsum([x / unit for x in day]) if day else np.array([0.0])
    closed = _imm_closed()
    mine = [n / unit for t, m, sy, n in closed if m == script.MAGIC and sy == symbol][-5:]
    aset = [n / unit for t, m, sy, n in closed if sy == symbol][-10:]
    c = datetime.now(CAIRO) if CAIRO is not None else datetime.now()
    usd = [et for et, cur in NEWS.get("events", []) if cur == "USD"]
    past = [et for et in usd if et <= now]
    hrs = min(24.0, (now - max(past)) / 3600.0) if past and now - max(past) < 86400 else 24.0
    today_utc = int(now // 86400)
    news_today = float(any(int(et // 86400) == today_utc for et in usd))
    return [float(same_dir), float(opp_dir), float(same30), float(opp_asset), float(total), float(cum[-1]),
            float(max(0.0, cum.max())), float(max(0.0, cum.max()) - cum[-1]), float(sum(1 for x in day if x < 0)),
            float(len(day)), float(np.mean(mine)) if mine else 0.0, float(np.mean(aset)) if aset else 0.0,
            float(c.hour), float(datetime.utcfromtimestamp(now).weekday()), float(hrs), news_today]


def imm_score(f):
    z = (np.asarray(f, float) - IMM["mu"]) / IMM["sd"]
    d = ((IMM["X"] - z) ** 2).sum(1)
    k = min(IMM_K, len(d))
    idx = np.argpartition(d, k - 1)[:k]
    return float(IMM["R"][idx].mean())


def imm_learn(f, R):
    row = list(map(float, f)) + [float(max(-1.2, min(3.0, R)))]
    IMM["live"].append(row)
    z = (np.asarray(f, float) - IMM["mu"]) / IMM["sd"]
    IMM["X"] = np.vstack([IMM["X"], z]); IMM["R"] = np.append(IMM["R"], row[-1])


def imm_update():
    """Real trades that closed -> into the memory."""
    if not IMM["ok"] or not IMM["pending"]:
        return
    closed = None
    done = []
    for tk, f in IMM["pending"].items():
        if closed is None:
            closed = _rb_closed()
        net = closed.get(int(tk))
        if net is not None:
            imm_learn(f, net / (START_WALLET * RISK_PCT / 100.0) / BOOSTED.get(int(tk), 1.0))
            done.append(tk)
    for tk in done:
        IMM["pending"].pop(tk, None)
    if done:
        imm_save()


# ---------------- v52: RULES BRAIN
RB_FILE = os.path.join(FOLDER, "rules_brain.json")
RB_LOG = os.path.join(FOLDER, "rules_brain_changes.csv")
RB_SHARED = os.path.join(os.path.expanduser("~"), "Desktop", "SHARED", "rules_BOT.json")
RB_RULES = {   # kind: refuse / half / boost ; rare = judged by event-DAYS
    "DAY5":       {"kind": "refuse", "rare": True,  "start": "LIVE",   "what": "stop the day after 5 losing trades of 6$+"},
    "GIVEBACK40": {"kind": "refuse", "rare": True,  "start": "LIVE",   "what": "stop the day after giving back 40$ from the day's best"},
    "BOOST":      {"kind": "boost",  "rare": False, "start": "LIVE",   "what": "1.5x lot when 3+ same-direction trades open, all in profit"},
    "AFTER16":    {"kind": "refuse", "rare": False, "start": "SHADOW", "what": "SMART: no new trades from 16:00 Cairo, except scripts whose last 10 real trades opened after 16:00 average a profit (16DEC_B)"},
    "SOFT20":     {"kind": "half",   "rare": True,  "start": "LIVE",   "what": "half lot for the rest of the day once today's closed result <= -20$"},
    "WILD2":      {"kind": "half",   "rare": False, "start": "SHADOW", "what": "half lot when tonight's 00-08 range >= 2x normal"},
    "AFTERNEWS":  {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "no new trades for 5 hours after a US CPI / jobs / FOMC news (all assets)"},
    "DAYDIR":     {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "scripts with 30 min - 2 h trades: no trade AGAINST today's move of its asset (> 1/10 day range)"},
    "CHOP":       {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "scripts with 20 min - 2 h trades: no trade when today's candle changed colour 5+ times (back-and-forth day)"},
    "DAYBOOST":   {"kind": "boost",  "rare": False, "start": "SHADOW", "what": "scripts with 2 h+ trades: 1.5x lot WITH today's move of its asset (> 1/10 day range)"},
    "IMMUNE":     {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "refuse a trade when its 100 most similar past trades averaged below -0.1R"},
    "ASIAIDX":    {"kind": "half",   "rare": False, "start": "LIVE",   "what": "half lot for index trades (not USTEC) opened 00:00-06:00 Cairo"},
    "WEEKAFTER":  {"kind": "boost",  "rare": False, "start": "LIVE",   "what": "1.25x lot all week after a losing week (Mon-Sun)"},
    "AFTERSTOP":  {"kind": "boost",  "rare": False, "start": "SHADOW", "what": "1.5x lot on the day after a -40$ stop day (measured as shadow first)"},
    "WIN30":      {"kind": "boost",  "rare": False, "start": "LIVE",   "what": "2x lot once today's closed result is +30$, 3x once +60$"},
    "DAY30":      {"kind": "refuse", "rare": False, "start": "SHADOW",   "what": "no new trades once today's closed result is -30$ or worse (open trades keep running)"},
    "OPPOSITE":   {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "no new trade while another trade is open on the same asset in the OTHER direction"},
    "PROBE":      {"kind": "refuse", "rare": True,  "start": "LIVE",   "what": "first 3 trades of the day on paper; if fewer than 2 win -> no new trades today"},
    "ASSET3":     {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "3 losing trades on an asset today -> that asset off till 00:00 Cairo (22DEC_A, Aly; 2-year test +12R / +15R)"},
    "ALERT15":    {"kind": "boost",  "rare": False, "start": "LIVE",   "what": "2-year-tested script opening within 60 min after a market alert candle (15m range > 3.5x ATR and volume > 3.5x avg) -> 1.5x lot (31DEC_C, Aly; Exness 6y those trades +0.091R vs +0.003R)"},
    "HOT2":       {"kind": "boost",  "rare": False, "start": "SHADOW", "what": "asset with 2+ wins today while the day is still losing -> 1.5x lot (22DEC_A; SHADOW from 23DEC_B: trades after 2 wins were no better, -0.03R)"},
    "ASSETCUT":   {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "2 losers on an asset today (closed in loss, or open at -0.7R) -> close its open trades + asset off till 00:00 Cairo (23DEC_B, Aly; 2-year +844$ vs +481$)"},
    "ASSETPAUSE": {"kind": "refuse", "rare": False, "start": "SHADOW", "what": "1st losing trade on an asset -> that asset paused 1 hour; 2nd loser -> asset off till 00:00 Cairo (15DEC_A, shadow first; 2-year sim -221/-115$)"},
    "IDXSAME":    {"kind": "refuse", "rare": False, "start": "SHADOW", "what": "no index trade AGAINST other open index trades that are all the same side and all already at their target (15DEC_A, shadow)"},
    "CROWD80":    {"kind": "refuse", "rare": False, "start": "SHADOW", "what": "no trade WITH a crowd of 80%+ (Myfxbook / Finlogix long %, reading under 60 min old) (16DEC_B, shadow)"},
    "DAYDIR24":   {"kind": "refuse", "rare": False, "start": "SHADOW", "what": "00:00-04:00 Cairo: no trade AGAINST the asset's last-24h move (> 1/10 day range) (16DEC_B, shadow)"},
    "MKTAG":      {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "no new trade AGAINST 80%+ of 2+ bot trades open on other assets, or WITH them when they are all losing (25DEC_A, Aly; open trades never closed)"},
    "TURN2":      {"kind": "refuse", "rare": False, "start": "LIVE",   "what": "2+ trades in the SAME direction (any asset) closed in loss in the last 4h -> no new trade that way (28DEC_C, Aly; 2-year: refused -0.146R / -0.092R, ~+32R a year saved)"},
    "MKTDIR":     {"kind": "boost",  "rare": False, "start": "SHADOW", "what": "trade WITH the 4h move of 80%+ of the other assets (USTEC/US30/JP225/DE30/gold/BTC) -> would be 1.5x lot (25DEC_A, SHADOW: Aly keeps the normal lot - all assets can turn together)"},
    "RUBBER":     {"kind": "boost",  "rare": False, "start": "SHADOW", "what": "rubber band: signal AGAINST its asset's sharp last-30-min move (> 1.5x normal) -> 1.5x lot (16DEC_D, shadow)"},
    "BRAKE":      {"kind": "half",   "rare": False, "start": "SHADOW", "what": "same-risk brake: 3+ normal trades already open in the same risk direction -> the next one half lot (16DEC_B, shadow)"},
    "DAY40":      {"kind": "refuse", "rare": True,  "start": "SHADOW", "what": "-40$ day limit (closed + open): no new trades till 00:00 Cairo - SHADOW in BIG, the lab (23DEC_A, Aly); LIVE in SMALL"},
    "GBCLOSE":    {"kind": "refuse", "rare": True,  "start": "SHADOW", "what": "GIVEBACK CLOSE: day peak +40$ then back to half -> stop the day - SHADOW in BIG (23DEC_A, Aly)"},
    "BADDAY4":    {"kind": "refuse", "rare": True,  "start": "SHADOW", "what": "BAD DAY: 4 losing trades today -> stop the day - SHADOW in BIG (23DEC_A, Aly)"},
    "GOODDAY":    {"kind": "refuse", "rare": True,  "start": "SHADOW", "what": "PROTECT GOOD DAY: closed best +40$ then back to half -> no new trades - SHADOW in BIG (23DEC_A, Aly)"},
    "BURST":      {"kind": "refuse", "rare": False, "start": "SHADOW", "what": "3 losing trades within 60 min -> whole bot paused 2 hours - SHADOW in BIG (23DEC_A, Aly)"},
    "NIGHT20":    {"kind": "refuse", "rare": False, "start": "SHADOW", "what": "no new trades 20:00-24:00 Cairo (11DEC_B: shadow 2 weeks in the BIG bot - the runner may make night trades worth it; LIVE in the SMALL bot)"},
}
RB_MIN_EVENTS, RB_MIN_DAYS_RARE, RB_MIN_SPAN_DAYS, RB_CHANGE_GAP_DAYS = 30, 8, 7, 3
RB_GROUP_DAYS = 7
RB = {"mode": {}, "since": {}, "changed": {}, "events": [], "last": 0}
RB_PENDING = []          # rule flags of the trade being opened now: [(rule, x)]


def rb_load():
    try:
        with open(RB_FILE, encoding="utf-8") as f:
            RB.update(json.load(f))
    except Exception:
        pass
    for r, cfg in RB_RULES.items():
        RB["mode"].setdefault(r, cfg["start"])
        RB["since"].setdefault(r, int(time.time()))
    for r, m in RB_PIN.items():                  # 09DEC: pinned rules show their real mode (sheet + start line)
        if r in RB["mode"]:
            RB["mode"][r] = m


def rb_save():
    try:
        with open(RB_FILE, "w", encoding="utf-8") as f:
            json.dump(RB, f)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  rules brain save error: {err}")


RB_PIN = {"BOOST": "OFF", "WIN30": "OFF", "ALERT15": "LIVE", "HOT2": "SHADOW", "ASSETCUT": "LIVE", "MKTDIR": "SHADOW", "MKTAG": "LIVE",     # 23DEC_B (Aly); 25DEC_A: MKTDIR measured only, normal lot (Aly 24 Dec)
          "DAY40": "SHADOW", "GBCLOSE": "SHADOW", "BADDAY4": "SHADOW", "GOODDAY": "SHADOW", "BURST": "SHADOW", "DAY30": "SHADOW",   # 23DEC_A: lab mode - day stops measured only
          "SOFT20": "SHADOW", "DAY5": "SHADOW", "GIVEBACK40": "SHADOW", "AFTERSTOP": "SHADOW", "NIGHT20": "SHADOW", "PROBE": "OFF"}   # 16DEC_B: SOFT20 pinned SHADOW (Aly 16 Dec, live -77$ on 18 events), AFTER16 UNPINNED (smart version, the brain decides)   # 15DEC_A: PROBE shows OFF (PROBE_ON is False)   # 11DEC_D: AFTER16 pinned SHADOW again (Aly 11 Dec)   # 11DEC_B: NIGHT20 measured only (Aly 11 Dec)   # 11DEC_C: AFTER16 UNPINNED (Aly 11 Dec) - the rules brain may switch it LIVE / SHADOW by its own live results (live shadow +233$ on 128 events; same-weeks backtest 16-24 Cairo negative; 2-year test negative)
   # v52s: AFTERSTOP pinned shadow (Aly 8 Dec)   # v52r: PROBE live by Aly (5 Dec)
   # v52q (3 Dec): DAY5 + GIVEBACK40 measured only (2-year test: DAY5 -390$; live -49$ / -60$)   # v52n (Aly 2 Dec 21:35): the brain may NOT switch these (2-year test: no trades after 16:00 = -2,475$)


def rb_live(rule):
    if rule in RB_PIN:
        return RB_PIN[rule] == "LIVE"
    return RB["mode"].get(rule, RB_RULES[rule]["start"]) == "LIVE"


def rb_event(rule, ticket=None, virt=None, x=1.0, key="", feats=None, info=""):
    now = int(time.time())
    if virt is not None and key:                     # the same refused signal repeated within 60 min counts once
        for e in reversed(RB["events"][-400:]):
            if e.get("key") == key and e["rule"] == rule and now - e["t0"] < 3600:
                return
    RB["events"].append({"rule": rule, "ticket": ticket, "virt": virt, "x": x, "t0": now, "key": key, "feats": feats,
                         "day": str(_cairo_date(now)), "done": False, "val": 0.0, "mode": RB["mode"].get(rule),
                         "info": info or key})


def rb_virtual(symbol, sig):
    tick = mt5.symbol_info_tick(symbol)
    if tick is None:
        return None
    buy = sig["side"] == "BUY"
    return {"symbol": symbol, "buy": buy, "entry": tick.ask if buy else tick.bid,
            "sl_d": float(sig["sl_dist"]), "tp_d": float(sig["tp_dist"]), "t0": int(time.time()), "last": int(time.time())}


def _rb_sim(v, now):
    """Follow a virtual trade on M1 candles (stop first when both hit in one minute). Returns R or None."""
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
    if now - v["t0"] > BRAIN_PAPER_MAX_SEC:
        tick = mt5.symbol_info_tick(v["symbol"])
        if tick is not None:
            px = tick.bid if v["buy"] else tick.ask
            return (px - v["entry"]) / v["sl_d"] * (1 if v["buy"] else -1) - 0.05
    return None


PROBE_ON = False   # v52t: OFF - 2-year test: cost > saved (Aly's rule)
_OLD_PROBE_ON = True                 # v52r (Aly 5 Dec): test the day with paper trades first
PROBE_N, PROBE_MIN_WINS = 3, 2  # live check 13 Nov-4 Dec: first 3 on paper, 2+ wins -> normal day (main +843$ vs now, 1000$ bot +170$)
PROBE_FILE = os.path.join(FOLDER, "probe_day.json")
PROBE_LOG = os.path.join(FOLDER, "probe_log.csv")
PROBE = {"date": "", "v": [], "verdict": ""}


def probe_load():
    try:
        with open(PROBE_FILE, encoding="utf-8") as f:
            PROBE.update(json.load(f))
    except Exception:
        pass


def probe_save():
    try:
        with open(PROBE_FILE, "w", encoding="utf-8") as f:
            json.dump(PROBE, f)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  probe save error: {err}")


def probe_day_reset():
    today = str(_cairo_date(time.time()))
    if PROBE.get("date") != today:
        PROBE.update(date=today, v=[], verdict="")
        probe_save()


def probe_tick():
    """Every round: follow today's paper probe trades; after the first PROBE_N finish -> GOOD / BAD verdict."""
    if not PROBE_ON:
        return
    probe_day_reset()
    now = int(time.time()); changed = False
    for v in PROBE["v"]:
        if v.get("done"):
            continue
        r = _rb_sim(v, now)
        if r is None and now - v["t0"] > v.get("max_sec", 4 * 3600):     # the script's own time limit (max 6h)
            tick = mt5.symbol_info_tick(v["symbol"])
            if tick is not None:
                px = tick.bid if v["buy"] else tick.ask
                r = (px - v["entry"]) / v["sl_d"] * (1 if v["buy"] else -1) - 0.05
        if r is not None:
            v["R"], v["done"] = round(r, 3), True; changed = True
            write_csv(PROBE_LOG, ["date", "time", "script", "asset", "side", "R", "nr"],
                      [PROBE["date"], f"{datetime.now():%H:%M}", v.get("name", ""), v["symbol"], "BUY" if v["buy"] else "SELL", v["R"], v.get("nr", "")])
    first = PROBE["v"][:PROBE_N]
    if not PROBE["verdict"] and len(first) == PROBE_N and all(v.get("done") for v in first):
        wins = sum(1 for v in first if v.get("R", 0) > 0)
        PROBE["verdict"] = "GOOD" if wins >= PROBE_MIN_WINS else "BAD"; changed = True
        msg = (f"PROBE: {wins} of the first {PROBE_N} paper trades won -> "
               + ("GOOD day, normal trading" if PROBE["verdict"] == "GOOD" else "BAD day, no new trades today"))
        print(f"{datetime.now():%H:%M}  *** {msg}")
        try:
            ntfy("PROBE", ("يوم حلو - البوت شغال عادي" if PROBE["verdict"] == "GOOD" else "يوم وحش - البوت وقف صفقات جديدة النهارده")
                 + f" ({wins} من {PROBE_N} كسبوا)", 3, "mag")
        except Exception:
            pass
    if changed:
        probe_save()


def probe_decide(script, symbol, sig, bar_ts):
    """None = trade normally; text = the trade does not open (paper probe or bad day)."""
    if not PROBE_ON or not rb_live("PROBE"):
        return None
    probe_day_reset()
    if PROBE["verdict"] == "GOOD":
        return None
    key = f"{script.NAME}|{symbol}|{sig['side']}"
    if PROBE["verdict"] == "BAD":
        v = rb_virtual(symbol, sig)
        if v is not None:
            rb_event("PROBE", virt=dict(v), key=key)
            rb_save()
        return "PROBE - bad day (the first paper trades lost) - no new trades today"
    for v in PROBE["v"]:
        if v.get("key") == key and (not v.get("done") or v.get("bar") == int(bar_ts)):
            return "PROBE - already followed on paper"
    v = rb_virtual(symbol, sig)
    if v is None:
        return "PROBE - no price for the paper trade"
    _mh = 240
    if sig.get("max_bars"):                                       # same time exit as a real trade
        _mh = int(sig["max_bars"]) * sig.get("bar_seconds", TF_SECONDS.get(script_tf(script), 300)) / 60.0
    v.update(name=script.NAME, key=key, bar=int(bar_ts), done=False, nr=len(PROBE["v"]) + 1,
             max_sec=int(min(float(_mh), 360) * 60))
    PROBE["v"].append(v)
    probe_save()
    return f"PROBE - paper test trade #{v['nr']} of today (verdict after the first {PROBE_N} finish)"


def _rb_closed():
    """position id -> net $ of every closed bot trade."""
    pos = {}
    for d in all_deals():
        if d.magic != 0 or d.position_id in pos:
            pos.setdefault(d.position_id, []).append(d)
    out = {}
    for pid, ds in pos.items():
        if any(d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY) for d in ds):
            out[pid] = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds)
    return out


def rb_value(rule, net, x):
    """$ the rule saved (+) or cost (-) on this event. net = result of the trade as it was (or the virtual at 1x)."""
    kind = RB_RULES[rule]["kind"]
    base = net / x if x else net                # x = lot multiplier the trade really had -> result at 1x lot
    if kind == "refuse":
        return -base
    if kind == "half":
        return -0.5 * base
    if kind == "boost":
        return 0.5 * base
    return 0.0


def rb_update():
    """Every minute: finish events, then judge each rule."""
    now = int(time.time())
    if now - int(RB.get("last", 0)) < 60:
        return
    RB["last"] = now
    changed = False
    for _r, _m in RB_PIN.items():                       # 15DEC_A: pinned rules show their pinned mode at once (PROBE OFF)
        if RB["mode"].get(_r) != _m:
            RB["mode"][_r] = _m
            changed = True
    closed = None
    for e in RB["events"]:
        if e["done"]:
            continue
        if e.get("virt"):
            R = _rb_sim(e["virt"], now)
            if R is not None:
                e["val"], e["done"], e["t1"] = round(rb_value(e["rule"], R * START_WALLET * RISK_PCT / 100.0, 1.0), 2), True, now
                e["R"] = round(R, 2)
                changed = True
                if e["rule"] == "IMMUNE" and e.get("feats") and IMM["ok"]:     # v52c: refused trades teach the memory too
                    imm_learn(e["feats"], R)
                    imm_save()
        elif e.get("ticket"):
            if closed is None:
                closed = _rb_closed()
            net = closed.get(int(e["ticket"]))
            if net is not None:
                e["val"], e["done"], e["t1"] = round(rb_value(e["rule"], net, e.get("x", 1.0)), 2), True, now
                e["R"] = round(net / (e.get("x", 1.0) or 1.0) / (START_WALLET * RISK_PCT / 100.0), 2)
                changed = True
        elif now - e["t0"] > 3 * 86400:
            e["done"], e["val"] = True, 0.0
    RB["events"] = [e for e in RB["events"] if not e["done"] or now - e.get("t1", now) < 90 * 86400]
    for rule, cfg in RB_RULES.items():
        ev = sorted((e for e in RB["events"] if e["rule"] == rule and e["done"]), key=lambda e: e["t0"])
        if cfg["rare"]:
            days = sorted({e["day"] for e in ev})
            if len(days) < RB_MIN_DAYS_RARE:
                continue
            use = [e for e in ev if e["day"] in set(days[-RB_MIN_DAYS_RARE:])]
        else:
            if len(ev) < RB_MIN_EVENTS:
                continue
            use = ev[-RB_MIN_EVENTS:]
        if (use[-1]["t0"] - use[0]["t0"]) < RB_MIN_SPAN_DAYS * 86400:
            continue
        total = sum(e["val"] for e in use)
        want = "LIVE" if total > 0 else "SHADOW"
        if rule in RB_PIN:                                   # v52n: pinned rules keep their mode
            RB["mode"][rule] = RB_PIN[rule]
            continue
        if want != RB["mode"].get(rule) and now - int(RB["changed"].get(rule, 0)) >= RB_CHANGE_GAP_DAYS * 86400:
            old = RB["mode"].get(rule)
            RB["mode"][rule], RB["changed"][rule], RB["since"][rule] = want, now, now
            why = f"last {len(use)} events saved {total:+.2f}$" if total > 0 else f"last {len(use)} events cost {total:+.2f}$"
            write_csv(RB_LOG, ["time", "rule", "from", "to", "events", "value_usd", "what"],
                      [f"{datetime.now():%Y-%m-%d %H:%M}", rule, old, want, len(use), round(total, 2), cfg["what"]])
            print(f"{datetime.now():%H:%M}  RULES BRAIN: {rule} {old} -> {want} ({why})")
            changed = True
    if changed or now - int(RB.get("shared_t", 0)) >= 3600:          # 15DEC_A: also every hour (the SMALL bot follows it)
        RB["shared_t"] = now
        rb_save()
        try:
            ready = []
            for rule in RB_RULES:
                if rb_live(rule) and now - int(RB["since"].get(rule, now)) >= RB_GROUP_DAYS * 86400:
                    since = int(RB["since"][rule])
                    v = sum(e["val"] for e in RB["events"] if e["rule"] == rule and e["done"] and e["t0"] >= since)
                    if v > 0:
                        ready.append({"rule": rule, "what": RB_RULES[rule]["what"], "value_usd": round(v, 2)})
            os.makedirs(os.path.dirname(RB_SHARED), exist_ok=True)
            with open(RB_SHARED, "w", encoding="utf-8") as f:
                json.dump({"updated": f"{datetime.now():%Y-%m-%d %H:%M}", "updated_ts": now, "mode": RB["mode"],
                           "pinned": sorted(RB_PIN), "ready_for_group": ready}, f)
        except Exception as err:
            print(f"{datetime.now():%H:%M}  rules_BOT.json error: {err}")


def rb_after_open(ticket, key=""):
    """Called after a real trade opened: one event per rule that fired on it (shadow refuse rules, boost, wild)."""
    for rule, x in RB_PENDING:
        rb_event(rule, ticket=ticket, x=x, info=key)
    RB_PENDING.clear()
    rb_save()


RULES_SHEET_FILE = os.path.join(os.path.expanduser("~"), "Desktop", "SHARED", "rules_sheet.txt")   # web-app URL of the separate RULES sheet
RULES_SHEET = {"url": "", "checked": 0}



# ---------------- v52h: SIGNALS -> separate RULES sheet ('<bot> SIGNALS - status' / '- changes') ----------------
SIG_BUF = []                       # signal rows waiting to be sent (same columns as signals.csv)
SIGS = {"last": 0, "day": "", "counts": {}}


def _sig_reason(action):
    a = str(action)
    if a.startswith("OPENED"):
        return "OPENED"
    a = re.sub(r"[0-9]+(\.[0-9]+)?", "#", a)
    return a[:60]


def sig_note(row):
    """v52h: called for every new signals.csv row."""
    SIG_BUF.append([str(v) for v in row])
    if len(SIG_BUF) > 3000:
        del SIG_BUF[:len(SIG_BUF) - 3000]
    today = str(_cairo_date(time.time()))
    if SIGS["day"] != today:
        SIGS["day"], SIGS["counts"] = today, {}
    k = _sig_reason(row[-1])
    SIGS["counts"][k] = SIGS["counts"].get(k, 0) + 1


def sig_sheet_sync():
    """v52h: every 5 min -> new signals appended to '<bot> SIGNALS - changes'; today's count per result in '- status'."""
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


# ---------------- v52g / v17: OPEN trades -> BRAIN sheet tab '<bot> OPEN - status' (for the live phone screen) ----------------
OPS = {"last": 0, "path": {}}
OPEN_SYNC_SEC = 60
OPEN_PATH_MAX = 240                       # last 240 prices (one a minute = 4 hours) per open trade


def _money_at(p, price):
    """v52j: profit in account $ if this position closed at 'price' (MT5 own calculator); '' when no price."""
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
        return [_money_at(p, e + d if buy else e - d), _money_at(p, e + 0.6 * d if buy else e - 0.6 * d)]
    except Exception:
        return ["", ""]


OPEN_LOG_DIR = os.path.join(FOLDER, "open_log")   # 28DEC_B: one CSV a day, every open trade every minute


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
                     round(float(p.volume), 2), _money_at(p, p.tp), _money_at(p, p.sl)] + _near_target(p, _mg))     # v52j: lot, $ at target, $ at stop; 27DEC_A: $ at the real target + 60%
    for t in list(OPS["path"]):
        if t not in alive:
            del OPS["path"][t]
    try:                                      # 28DEC_B (Aly): minute log of every open trade -> replay any day later (which trades were winning/losing when a new one opened)
        _tn = datetime.now(tz=CAIRO) if CAIRO is not None else datetime.now()
        _lp = os.path.join(OPEN_LOG_DIR, f"open_{_tn:%Y-%m-%d}.csv")
        os.makedirs(OPEN_LOG_DIR, exist_ok=True)
        _new = not os.path.exists(_lp)
        with open(_lp, "a", newline="", encoding="utf-8") as _f:
            _w = csv.writer(_f)
            if _new:
                _w.writerow(["time", "ticket", "script", "asset", "side", "price", "pl_$", "open_R"])
            for r in rows:
                if r and r[0] != "ACCOUNT":
                    _p = next((q for q in (mt5.positions_get(ticket=int(r[0])) or [])), None)
                    _r = _open_r(_p) if _p is not None else None
                    _w.writerow([f"{_tn:%Y-%m-%d %H:%M}", r[0], r[1], r[2], r[3], r[8], r[9], "" if _r is None else round(_r, 3)])
    except Exception as err:
        print(f"{datetime.now():%H:%M}  open log error: {err}")
    acc = mt5.account_info()                  # account line first: balance / equity exactly as MT5 / Exness shows them
    if acc is not None:
        tn = datetime.now(tz=CAIRO) if CAIRO is not None else datetime.now()
        rows.insert(0, ["ACCOUNT", str(acc.login), acc.currency, "", f"{tn:%Y-%m-%d %H:%M}", round(float(acc.balance), 2),
                        round(float(acc.equity), 2), round(float(acc.margin_free), 2), "", round(float(acc.profit), 2), "", "", "", "", "", "", ""])
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " OPEN",
                       "status_header": ["ticket", "script", "asset", "side", "opened (Cairo)", "entry", "stop", "target",
                                         "price now", "P/L $", "minutes", "price path (1/min)", "lot", "$ at target", "$ at stop", "$ at real target", "$ at 60%"],
                       "status": rows, "changes_header": ["-"], "changes": []}).encode("utf-8")
    req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "open sheet refused"))
    http_post_async("open_sheet_sync", req, 30, _after)


# ---------------- 30DEC_A (Aly 30 Dec): closed candles -> BRAIN sheet tab '<bot> CANDLES - status' (Claude reads them to look for chances; read-only, no orders) ----------------
CANDLE_SYNC = {"last": 0}
CANDLE_SYNC_SEC = 900                     # every 15 min
CANDLE_ASSETS = ["XAUUSDm", "BTCUSDm", "USTECm", "US30m", "JP225m", "DE30m", "US500m"]
CANDLE_SETS = [("M15", 96), ("H1", 120), ("H4", 60)]


def candle_sheet_sync():
    """30DEC_A: last closed M15 / H1 / H4 candles of each asset (+ spread now) to the BRAIN sheet. Nothing is traded from it."""
    now = int(time.time())
    if not BRAIN_SHEET["url"] or now - CANDLE_SYNC["last"] < CANDLE_SYNC_SEC:
        return
    CANDLE_SYNC["last"] = now
    rows = []
    for sym in CANDLE_ASSETS:
        info = mt5.symbol_info(sym)
        if info is None:
            continue
        dg = info.digits
        tick = mt5.symbol_info_tick(sym)
        spread = round(float(tick.ask - tick.bid), dg) if tick is not None else ""
        try:                                 # 30DEC_A: contract info so Claude can say the lot for a given $ risk (tf column = INFO)
            rows.append([sym, "INFO", "tick_value_per_lot / tick_size / vol_min / vol_step / account_ccy",
                         float(info.trade_tick_value), float(info.trade_tick_size), float(info.volume_min), float(info.volume_step),
                         (mt5.account_info().currency if mt5.account_info() else ""), spread])
        except Exception:
            pass
        for tf, n in CANDLE_SETS:
            r = _get_closed(sym, tf, n)
            if r is None:
                continue
            for c in r:
                t0 = datetime.fromtimestamp(int(c["time"]), tz=timezone.utc) + timedelta(hours=2)
                rows.append([sym, tf, f"{t0:%Y-%m-%d %H:%M}", round(float(c["open"]), dg), round(float(c["high"]), dg),
                             round(float(c["low"]), dg), round(float(c["close"]), dg), int(c["tick_volume"]), spread])
    if not rows:
        return
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " CANDLES",
                       "status_header": ["asset", "tf", "open time (Cairo UTC+2)", "open", "high", "low", "close", "ticks", "spread now"],
                       "status": rows, "changes_header": ["-"], "changes": []}).encode("utf-8")
    req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "candle sheet refused"))
    http_post_async("candle_sheet_sync", req, 60, _after)



# 31DEC_A (Aly 31 Dec 07:19): BASKET SHADOW - paper only, closes NOTHING. 2-year test (BIG plan trades, checked every 15 min):
#   closing all open trades once 2+ are open and together >= +2R: +106R -> +154R (2025 +85 -> +94, 2026 +22 -> +61); 6-year S94xx also better.
#   Live check here: each time 2+ open bot trades (not MTF) together reach BASKET_USD, remember them; when they have all closed, write
#   "$ if closed then" vs "$ they really made" to the BRAIN sheet tab "BOT BASKET - status". Decision with Aly at the 8 Jan review.
BASKET_USD = 24.0                          # ~2R in BIG (~12$ per R)
BASKET_MIN = 2
BASKET = {"active": None, "events": [], "last": 0, "sheet_last": 0, "dirty": False, "loaded": False}
BASKET_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "basket_shadow.json")


def _basket_load():
    if BASKET["loaded"]:
        return
    BASKET["loaded"] = True
    try:
        with open(BASKET_FILE, encoding="utf-8") as f:
            d = json.load(f)
        BASKET["active"], BASKET["events"] = d.get("active"), d.get("events", [])
    except Exception:
        pass


def _basket_save():
    try:
        tmp = BASKET_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"active": BASKET["active"], "events": BASKET["events"][-500:]}, f)
        os.replace(tmp, BASKET_FILE)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  basket save error: {err}")


def _pos_result(ticket):
    """Closed result ($, profit + swap + commission of all its deals) of one position, or None if not closed yet."""
    deals = mt5.history_deals_get(position=int(ticket)) or []
    if not any(d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY) for d in deals):
        return None
    return float(sum(d.profit + d.swap + d.commission for d in deals))


def basket_shadow():
    """31DEC_A: BASKET SHADOW (measures only, never closes a trade)."""
    now = int(time.time())
    if now - BASKET["last"] < 60:
        return
    BASKET["last"] = now
    _basket_load()
    mm = mtf_magics()
    pos = [p for p in (mt5.positions_get() or []) if p.magic != 0 and p.magic not in mm]
    a = BASKET["active"]
    if a is None:
        tot = sum(float(p.profit) for p in pos)
        if len(pos) >= BASKET_MIN and tot >= BASKET_USD:
            t0 = datetime.fromtimestamp(now, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(now)
            BASKET["active"] = {"t": f"{t0:%Y-%m-%d %H:%M}", "n": len(pos), "if_closed": round(tot, 2),
                                "tickets": [int(p.ticket) for p in pos],
                                "what": "; ".join(f"{p.symbol} {'BUY' if p.type == mt5.POSITION_TYPE_BUY else 'SELL'} {p.profit:+.1f}" for p in pos)[:400]}
            BASKET["dirty"] = True
            _basket_save()
            print(f"{datetime.now():%H:%M}  BASKET SHADOW: {len(pos)} open trades together {tot:+.2f}$ - would close all now (shadow, nothing closed)")
        return
    open_now = {int(p.ticket) for p in (mt5.positions_get() or [])}
    if any(t in open_now for t in a["tickets"]):
        return
    res = [_pos_result(t) for t in a["tickets"]]
    if any(r is None for r in res):
        return
    real = round(sum(res), 2)
    t1 = datetime.fromtimestamp(now, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(now)
    a.update({"real": real, "diff": round(a["if_closed"] - real, 2), "closed": f"{t1:%Y-%m-%d %H:%M}"})
    BASKET["events"].append(a)
    BASKET["active"] = None
    BASKET["dirty"] = True
    _basket_save()
    print(f"{datetime.now():%H:%M}  BASKET SHADOW result: closing at {a['if_closed']:+.2f}$ vs real {real:+.2f}$ -> {a['diff']:+.2f}$")


def basket_sheet_sync():
    """31DEC_A: BASKET SHADOW events -> BRAIN sheet tab 'BOT BASKET - status' (when something changed, at most every 5 min)."""
    now = int(time.time())
    if not BRAIN_SHEET["url"] or not BASKET["dirty"] or now - BASKET["sheet_last"] < 300:
        return
    BASKET["sheet_last"] = now
    BASKET["dirty"] = False
    rows = [[e["t"], e["n"], e["if_closed"], e.get("real", ""), e.get("diff", ""), e.get("closed", ""), e.get("what", "")]
            for e in BASKET["events"][-300:]]
    a = BASKET["active"]
    if a:
        rows.append([a["t"], a["n"], a["if_closed"], "still open", "", "", a.get("what", "")])
    tot = round(sum(e.get("diff", 0) for e in BASKET["events"]), 2)
    rows.append(["TOTAL", len(BASKET["events"]), "", "", tot, "", "diff = $ if all closed together then - $ they really made (+ = the basket close would have earned more)"])
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " BASKET",
                       "status_header": ["time (Cairo)", "open trades", "$ if all closed then", "$ they really made", "difference", "last one closed", "trades then"],
                       "status": rows, "changes_header": ["-"], "changes": []}).encode("utf-8")
    req = urllib.request.Request(BRAIN_SHEET["url"], data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "basket sheet refused"))
    http_post_async("basket_sheet_sync", req, 60, _after)


RBS = {"last": 0}


def rb_sheet_rows(now):
    """v52g: finished rule events not sent yet -> rows for the BRAIN sheet tab '<bot> RULES - changes'."""
    rows, evs = [], []
    for e in RB["events"]:
        if not e.get("done") or e.get("sent") or not e.get("info"):
            continue
        sc, asset, side = (e["info"].split("|") + ["", "", ""])[:3]
        R = e.get("R")
        if e.get("virt"):
            what = "REFUSED (rule LIVE)"
        else:
            what = "TAKEN (rule SHADOW)" if RB_RULES.get(e["rule"], {}).get("kind") == "refuse" else "TAKEN"
        res = "" if R is None else ("WOULD WIN" if R > 0 else "WOULD LOSE") if e.get("virt") else ("WIN" if R > 0 else "LOSS")
        t0 = datetime.fromtimestamp(e["t0"], tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(e["t0"])
        rows.append([f"{t0:%Y-%m-%d %H:%M}", e["rule"], what, sc, asset, side, res, "" if R is None else R, e.get("val", 0.0)])
        evs.append(e)
    return rows[:300], evs[:300]


def rb_sheet_status(now):
    today = str(_cairo_date(now))
    out = []
    for rule, cfg in RB_RULES.items():
        ev = [e for e in RB["events"] if e["rule"] == rule]
        dn = [e for e in ev if e["done"]]
        wk = [e for e in dn if now - e["t0"] <= 7 * 86400]
        td = [e for e in ev if e.get("day") == today]
        out.append([rule, RB["mode"].get(rule, cfg["start"]), cfg["kind"], len(dn), round(sum(e["val"] for e in dn), 2),
                    round(sum(e["val"] for e in wk), 2), len(td), round(sum(e["val"] for e in td if e["done"]), 2),
                    len(ev) - len(dn), cfg["what"]])
    return out


def rb_sheet_sync():
    """v52g: every 5 min -> BRAIN sheet tabs '<bot> RULES - status' (one line per rule) and '- changes' (every finished event)."""
    now = int(time.time())
    if not rules_sheet_url() or now - RBS["last"] < 300:
        return
    RBS["last"] = now
    rows, evs = rb_sheet_rows(now)
    body = json.dumps({"secret": SHEET_SECRET, "bot": BOT_NAME + " RULES",
                       "status_header": ["rule", "now", "kind", "events finished", "saved $ total (+ helped / - cost)",
                                         "saved $ last 7 days", "events today", "saved $ today", "still running", "what it does"],
                       "status": rb_sheet_status(now),
                       "changes_header": ["time (Cairo)", "rule", "what happened", "script", "asset", "side", "result",
                                          "trade R", "rule saved $ (+ helped / - cost)"],
                       "changes": rows}).encode("utf-8")
    req = urllib.request.Request(rules_sheet_url(), data=body, headers={"Content-Type": "application/json"})
    def _after(raw):
        reply = json.loads(raw.decode("utf-8"))
        if not reply.get("ok"):
            raise RuntimeError(reply.get("error", "rules sheet refused"))
        for e in evs:
            e["sent"] = True
        if evs:
            rb_save()
    http_post_async("rb_sheet_sync", req, 30, _after)



# ===== BAD-DAY GUARDS (Aly 8 Dec 2026) =====
# After GUARD_LOSERS losing trades closed today (normal scripts), the day is BAD: normal scripts open nothing new,
# and only the guard scripts trade (all hours, own stop GUARD_STOP_USD). The -40$ day limit stays for the normal scripts;
# guard trades are not counted in it and are not closed by it. 2-year test (guards picked on one year, tested on the
# other): after 4 losers -> guards y1 +3,072$ / y2 +2,271$ vs now +701$ / +8$ (worst day -69$; half lot -52$).
GUARD_ON = True
GUARD_LOSERS = 4
GUARD_STOP_USD = 40.0
GUARD_OWN_STOP = False    # 10DEC_D (Aly 10 Dec): ONE -40$ day limit for normal + guards (2-year test: same profit 1,233$, worst day -70 -> -60$, days under -60$ 6 -> 0)
GUARD_X = 1.0
GUARD_ALL_DAY = True      # 22DEC_A (Aly 22 Dec): no more "guard mode" - guards trade EVERY day as normal test scripts in BIG,
#   and stop on a bad day like the normal scripts (live: BIG guards +3.8$ in 26 trades, SMALL -32.6$ in 18). Was False:
GUARD_ALL_DAY_OLD = False     # 10DEC_A (Aly 10 Dec): trial stopped - guards trade ONLY on a bad day (4 losers or the -40$ stop), like before; was True 9 Dec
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
    ("s9376_bdguard_s196_jp225", "S9376-BDG-S196-JP225", 990376, "JP225m"),          # 10DEC: new, entries 14-18 Cairo only (hour window inside the script)
    ("s9377_bdguard_s96_ustec", "S9377-BDG-S96-USTEC", 990377, "USTECm", "H1"),      # 10DEC: new, entries 08-14 Cairo only (hour window inside the script)
    # 10DEC: removed - signal changes after it appears (live sees ~2x the test signals; live-signal test: GBP -25R, BTC -9R, DE30 -26R on the last 4000 bars): ("s9373_bdguard_f7034_btcusd", "S9373-BDG-F7034-BTC", 990373, "BTCUSDm"),
    # 10DEC: removed - signal changes after it appears (live sees ~2x the test signals; live-signal test: GBP -25R, BTC -9R, DE30 -26R on the last 4000 bars): ("s9374_bdguard_f7034_de30", "S9374-BDG-F7034-DE30", 990374, "DE30m"),
    # 10DEC: removed - signal changes after it appears (live sees ~2x the test signals; live-signal test: GBP -25R, BTC -9R, DE30 -26R on the last 4000 bars): ("s9375_bdguard_f7034_gbpusd", "S9375-BDG-F7034-GBPUSD", 990375, "GBPUSDm"),
]
GUARD_RETIRED_MAGICS = {990362, 990363, 990364, 990373, 990374, 990375}   # 10DEC: removed guards stay counted as guard trades (today's losses not counted as normal losers)
GUARD = {"names": set(), "magics": set(GUARD_RETIRED_MAGICS), "tried": set(), "last": 0, "st_t": 0, "st": None,
         "date": None, "on_told": False, "stop_told": False}
GUARD_LOG = os.path.join(FOLDER, "guards.csv")


GUARDS_BIG_FILE = os.path.join(_DESK, "SHARED", "guards_big.json")   # 15DEC_A: new guards from the daily batch (BOT_PAPER copies it)


def guards_big():
    """15DEC_A: extra guards [{"mod","name","magic","asset","tf"}] from guards_big.json -> same tuples as GUARD_LIST."""
    out = []
    try:
        with open(GUARDS_BIG_FILE, encoding="utf-8") as f:
            items = json.load(f).get("items", [])
    except Exception:
        return out
    have = {g[1] for g in GUARD_LIST}
    for it in items:
        try:
            if it["name"] in have:
                continue
            out.append((str(it["mod"]), str(it["name"]), int(it["magic"]), str(it["asset"]), str(it.get("tf", "M15"))))
        except Exception:
            continue
    return out


def guard_load(states):
    """Load the guard scripts once (retry every 10 min for a missing one)."""
    if not GUARD_ON or time.time() - GUARD["last"] < 600:
        return
    GUARD["last"] = time.time()
    if LIB_DIR not in _sys.path:
        _sys.path.append(LIB_DIR)
    _importlib.invalidate_caches()
    used = {sc.MAGIC for sc in SCRIPTS}
    for g in GUARD_LIST + guards_big():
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
        if is_fx(sym):                                    # 17DEC_A: currencies off
            continue
        if sym not in SYMBOLS:
            SYMBOLS.append(sym)
        mt5.symbol_select(sym, True)
        PLAN[name] = {"assets": [sym], "hours": [(0, 24)], "cond": []}
        SCRIPTS.append(sc)
        states[(name, sym)] = {}
        GUARD["names"].add(name)
        GUARD["magics"].add(magic)
        print(f"{datetime.now():%H:%M}  GUARD loaded: {name} on {sym} (trades only after {GUARD_LOSERS} losers today)")


# 16DEC_B (Aly 16 Dec): GUARD JUDGE - each guard judged on its own REAL trades here:
#   proven (8+ trades, avg >= +0.25R) -> written to SHARED\guards_BOT.json "proven" -> the SMALL bot loads it by itself;
#   losing (last 8 trades avg <= 0)   -> OFF here (no new trades) and "off" -> OFF in the SMALL bot too.
GJ_N, GJ_AVG = 8, 0.25
GJ_FILE = os.path.join(_DESK, "SHARED", "guards_BOT.json")
GJ = {"t": 0, "off": set(), "proven": [], "told": set()}


def guard_judge():
    """Every 10 min: judge every loaded guard by its real closed trades; write guards_BOT.json for the SMALL bot."""
    if time.time() - GJ["t"] < 600 or not GUARD["names"]:
        return
    GJ["t"] = time.time()
    unit = START_WALLET * RISK_PCT / 100.0 * GUARD_X
    gmap = {g[2]: g for g in GUARD_LIST + guards_big()}
    deals = all_deals()
    ins = {d.position_id: d.magic for d in deals if d.magic in gmap and d.entry == mt5.DEAL_ENTRY_IN}
    pos = {}
    for d in deals:
        if d.position_id in ins:
            pos.setdefault(d.position_id, []).append(d)
    res = {}
    for pid, ds in pos.items():
        outs = [d for d in ds if d.entry in (mt5.DEAL_ENTRY_OUT, mt5.DEAL_ENTRY_OUT_BY)]
        if not outs:
            continue
        net = sum(d.profit + d.commission + d.swap + getattr(d, "fee", 0.0) for d in ds)
        res.setdefault(ins[pid], []).append((max(d.time for d in outs), net / unit))
    off, proven = set(), []
    for magic, rows in res.items():
        g = gmap[magic]
        rs = [r for _, r in sorted(rows)]
        if len(rs) >= GJ_N and sum(rs[-GJ_N:]) / GJ_N <= 0:
            off.add(g[1])
            if g[1] not in GJ["told"]:
                GJ["told"].add(g[1])
                print(f"{datetime.now():%H:%M}  GUARD OFF: {g[1]} - last {GJ_N} real trades avg {sum(rs[-GJ_N:]) / GJ_N:+.2f}R (off here and in the SMALL bot)")
                write_csv(GUARD_LOG, ["date", "time", "event", "losers", "guards_closed_$", "guards_open_$"],
                          [str(_cairo_date(time.time())), f"{datetime.now():%H:%M}", "GUARD OFF " + g[1], len(rs), round(sum(rs[-GJ_N:]) / GJ_N, 2), ""])
                try:
                    tg(f"BOT: الحارس {g[1]} اتقفل (آخر {GJ_N} صفقات خسرانة) - في الكبير والصغير")
                except Exception:
                    pass
        elif len(rs) >= GJ_N and sum(rs) / len(rs) >= GJ_AVG:
            proven.append({"mod": g[0], "name": g[1], "magic": int(g[2]), "asset": g[3], "tf": g[4] if len(g) > 4 else "M15",
                           "n": len(rs), "avg": round(sum(rs) / len(rs), 3)})
    GJ["off"], GJ["proven"] = off, proven
    try:
        os.makedirs(os.path.dirname(GJ_FILE), exist_ok=True)
        with open(GJ_FILE + ".tmp", "w", encoding="utf-8") as f:
            json.dump({"time": int(time.time()), "proven": proven, "off": sorted(off)}, f)
        os.replace(GJ_FILE + ".tmp", GJ_FILE)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guards_BOT.json error: {err}")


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
        elif ins[pid] in mtf_magics():                   # 15DEC_B: MTF losers don't make a BAD DAY
            continue
        elif net < 0:
            losers += 1
    gopen = sum(p.profit + p.swap for p in (mt5.positions_get() or []) if p.magic in GUARD["magics"])
    GUARD["st"], GUARD["st_t"], GUARD["st_d"] = (losers, gclosed, gopen), time.time(), today
    return GUARD["st"]


def guard_stop_usd():
    return GUARD_STOP_USD


def guard_mode_on():
    """True when today is a BAD day: GUARD_LOSERS losers today, or the -40$ day limit was hit today."""
    if not GUARD_ON or not GUARD["names"]:
        return False
    try:
        return guard_state()[0] >= GUARD_LOSERS           # 10DEC_D: the -40$ day limit now ends the day for guards too
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard state error: {err}")
        return False


def guard_check():
    """Every round: phone/log note when guards switch on; guards' own stop closes the guard trades."""
    if not GUARD_ON or not GUARD["names"]:
        return
    try:
        guard_judge()                                            # 16DEC_B: proven guards -> SMALL, losing guards OFF
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard judge error: {err}")
    today = _cairo_date(time.time())
    if GUARD["date"] != today:
        GUARD["date"], GUARD["on_told"], GUARD["stop_told"] = today, False, False
    if not guard_mode_on():
        return
    losers, gc, go = guard_state()
    try:                                                         # 16DEC_B: tell the SMALL bot that today is a bad day
        with open(BADDAY_SHARED, "w", encoding="utf-8") as f:
            json.dump({"date": str(today), "losers": int(losers), "ts": int(time.time())}, f)
    except Exception as err:
        print(f"{datetime.now():%H:%M}  bad-day flag error: {err}")
    if not GUARD["on_told"]:
        GUARD["on_told"] = True
        print(f"{datetime.now():%H:%M}  *** BAD DAY: {losers} losing trades today -> " + ("(shadow) LAB MODE, scripts trade on" if LAB_MODE else "all scripts stop (22DEC_A: no guard mode)"))
        write_csv(GUARD_LOG, ["date", "time", "event", "losers", "guards_closed_$", "guards_open_$"],
                  [str(today), f"{datetime.now():%H:%M}", "GUARDS ON", losers, round(gc, 2), round(go, 2)])
        try:
            tg(f"BOT: يوم وحش ({losers} صفقات خسرانة) - " + ("ظل بس، السكريبتات مكملة (الكبير معمل)" if LAB_MODE else "كل السكريبتات وقفت لحد 12 بالليل"))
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
    if DAY_GUARD["date"] == _cairo_date(now):              # 10DEC_D: one day limit for normal scripts + guards
        return f"{DAY_GUARD['why']} hit today (guards counted) - no new trades until 00:00 Cairo"
    if script.NAME in GJ["off"]:                           # 16DEC_B: guard judge
        return f"GUARD OFF - its last {GJ_N} real trades lost (guard judge)"
    if not GUARD_ALL_DAY and not guard_mode_on():
        return f"GUARD waits - trades only after {GUARD_LOSERS} losing trades today"
    if GUARD_ALL_DAY and guard_mode_on() and not LAB_MODE:  # 22DEC_A; 23DEC_A: not in lab mode: test scripts now - a bad day stops them like the normal scripts
        return f"BAD DAY - {GUARD_LOSERS}+ losing trades today: all scripts stop (22DEC_A: no guard mode)"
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
    try:                                                   # 31DEC_A (Aly): guards follow MKTAG too
        _mk = mktag_block(symbol, sig["side"])
        if _mk:
            return "GUARD " + _mk
    except Exception as err:
        print(f"{datetime.now():%H:%M}  guard mktag error: {err}")
    st = script_stats(script.MAGIC, start_ts)
    ok, msg = place_trade(script, symbol, sig, st["wallet"], 1e12, market)
    GUARD["st"] = None
    return ("GUARD " + msg) if not str(msg).startswith("OPENED") else msg
# ===== end BAD-DAY GUARDS =====


# v52t: PROTECT GOOD DAY + SOFT20 return point (2-year test: both years better)
GOODDAY_PEAK_USD = 40.0
SOFT_BACK_USD = -10.0
_GOODDAY = {"date": None, "peak": 0.0}
_SOFT = {"date": None, "on": False}


def goodday_block():
    """Text when today's closed best reached +40$ and the closed result fell back to half of that best, else None."""
    today = _cairo_date(time.time())
    if _GOODDAY["date"] != today:
        _GOODDAY["date"], _GOODDAY["peak"] = today, 0.0
    dc = day_closed_normal()
    _GOODDAY["peak"] = max(_GOODDAY["peak"], dc)
    pk = _GOODDAY["peak"]
    if pk >= GOODDAY_PEAK_USD and dc <= pk / 2:
        return f"PROTECT GOOD DAY - today's best {pk:+.0f}$, now {dc:+.0f}$ (half of the best) - no new trades today"
    return None


def soft_active():
    """SOFT20: on once today's closed <= -20$, off again only when it is back above -10$."""
    today = _cairo_date(time.time())
    if _SOFT["date"] != today:
        _SOFT["date"], _SOFT["on"] = today, False
    dc = day_closed_normal()
    if dc <= -SOFT_HALF_USD:
        _SOFT["on"] = True
    elif dc > SOFT_BACK_USD:
        _SOFT["on"] = False
    return _SOFT["on"]


def decide(script, symbol, sig, bar_ts, bar_close_ts, start_ts, market):
    """Returns the action text. Opens the trade when all rules pass."""
    now = time.time()
    if str(script.NAME).startswith(HAND_OFF[0]) and HAND_OFF[2] in str(script.NAME).upper() and str(symbol).upper().startswith(HAND_OFF[1]):
        _k = bkey(script.NAME, symbol)                    # 25DEC_A (Aly 24 Dec): S9035 FastMACD MIRROR on BTC off for good (fast, 2-year -795R)
        if _k not in BRAIN["off"]:
            BRAIN["off"][_k] = int(now)
            _log_change(_k, "OFF (by hand)", 0, 0.0, "S9035 FastMACD MIRROR BTC removed by Aly 24 Dec: fast script, 2-year test -795R, can't fix (25DEC_A)")
            brain_save()
        return "OFF for good (25DEC_A, Aly): S9035 MIRROR BTC - fast, 2-year -795R"
    if (str(script.NAME), str(symbol)) in REMOVED_31DEC:  # 31DEC_G (Aly): failed the 6-year test / losing sentiment -> off for good
        _k = bkey(script.NAME, symbol)
        if _k not in BRAIN["off"]:                        # OFF in the shared brain too -> the SMALL bot turns it off as well
            BRAIN["off"][_k] = int(now)
            _log_change(_k, "OFF (by hand)", 0, 0.0, "removed by Aly 31 Dec: failed the 6-year test or losing sentiment script (31DEC_G)")
            brain_save()
        return "OFF for good (31DEC_G, Aly): failed the 6-year test / losing sentiment script"
    if (str(script.NAME).split("-")[0].upper(), str(symbol)) in REMOVED_01JAN_B:   # 01JAN_B (Aly): lose on the unseen 2016-2020 data
        _k = bkey(script.NAME, symbol)
        if _k not in BRAIN["off"]:                        # OFF in the shared brain too -> the SMALL bot turns it off as well
            BRAIN["off"][_k] = int(now)
            _log_change(_k, "OFF (by hand)", 0, 0.0, "removed by Aly 1 Jan: loses on the unseen 2016-2020 data (01JAN_B)")
            brain_save()
        return "OFF for good (01JAN_B, Aly): loses on the unseen 2016-2020 data"
    _rep = replaced_by(script.NAME, symbol)               # 23DEC_B (Aly): fixed version replaces the old one - the old never trades again
    if _rep:
        _k = bkey(script.NAME, symbol)
        if _k not in BRAIN["off"]:                        # OFF in the shared brain too -> the SMALL bot turns it off as well
            BRAIN["off"][_k] = int(now)
            _log_change(_k, "OFF (replaced)", 0, 0.0, f"replaced by the fixed version {_rep} (23DEC_B)")
            brain_save()
        return f"REPLACED by {_rep} (fixed version from the Loss reasons review) - the old one is off for good"
    if script.NAME in GUARD["names"]:                     # v52t: bad-day guards have their own rules
        return guard_decide(script, symbol, sig, bar_ts, bar_close_ts, start_ts, market)
    _mtf = is_mtf(script.NAME)                            # 15DEC_B: MTF bag - its own day limit, BIG day stops don't apply
    if str(script.NAME).startswith(MTF_OFF):              # 16DEC_A (Aly): Scalp/Short lost the MTF bag's -250$ on day 1 -> paper only
        return "MTF Scalp/Short/Medium OFF in the BIG bot (16DEC_A + 26DEC_A S9403) - paper only"
    if _mtf and MTFB["date"] == _cairo_date(now):
        return f"MTF BAG -{MTF_DAY_LOSS:.0f}$ hit today - no new MTF trades until 00:00 Cairo"
    if not _mtf and guard_mode_on() and not LAB_MODE:          # 23DEC_A: lab mode -> BADDAY4 shadow rule below
        return f"BAD DAY - {GUARD_LOSERS}+ losing trades today: normal scripts stop, only the guards trade"
    if not _mtf and DAY_GUARD["date"] == _cairo_date(now):             # v52i
        return f"{DAY_GUARD['why']} hit today - no new trades until 00:00 Cairo"
    if not ALL_DAY and not in_hours(datetime.fromtimestamp(bar_ts), getattr(script, "HOURS", None)):
        return "outside hours"
    if weekend_block(symbol):
        return "weekend - market closing/closed"
    _c = datetime.fromtimestamp(now, tz=CAIRO) if CAIRO is not None else datetime.fromtimestamp(now)
    if _c.weekday() == 6 and str(symbol).upper().startswith("BTC") and not (6 <= _c.hour < 21):   # v52s: same as BOT_GROUP v17b
        return f"Sunday BTC {_c.hour:02d}:00 - only 06:00-21:00 Cairo"
    if _c.weekday() == 5:                                   # v28: Saturday - no trading at all (BTC too)
        return "Saturday - no trading"
    if _c.weekday() == 4 and _c.hour >= 14:                 # v28: Friday - no new trades from 14:00 Cairo
        return "Friday after 14:00 - no new trades"
    if _c.weekday() == 0 and _c.hour in MONDAY_BAD_HOURS and not fast_free(script.NAME, symbol):   # v29 (28DEC_E: fast-proof scripts free)
        return f"Monday {_c.hour:02d}:00 - blocked hour"
    if QUIET_FROM <= _c.hour < QUIET_TO:                     # v36: 12:00-15:00 Cairo - no new trades (all scripts)
        return f"quiet hours {QUIET_FROM}:00-{QUIET_TO}:00 - no new trades"
    if getattr(script, "FAMILY", "") != "sentiment" and not _mtf:   # v35: whole-bot pause after 3 losses in 60 min (15DEC_B: not MTF)
        _bu = burst_pause_until()
        if now < _bu and not LAB_MODE:                             # 23DEC_A: lab mode -> BURST shadow rule below
            return f"bot pause after {BURST_LOSSES} losses in {BURST_WINDOW_MIN} min (until {datetime.fromtimestamp(_bu):%H:%M})"
    if script.NAME not in NEWS_EXEMPT and news_block(symbol, now):
        return f"high-impact news (no new trades {NEWS_BEFORE_MIN} min before / {NEWS_AFTER_MIN} min after)"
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
    try:                                                    # v52t: protect a good day (15DEC_B: not for the MTF bag)
        _gd = goodday_block() if not _mtf else None
        if _gd and not LAB_MODE:                                   # 23DEC_A: lab mode -> GOODDAY shadow rule below
            return _gd
    except Exception as err:
        print(f"{datetime.now():%H:%M}  good-day rule error: {err}")
    if has_open(script.MAGIC, symbol):
        return "already open"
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

    sp_atr = spread_atr(symbol, market)                       # v46: spread rule (live); v52d: not for scripts promoted from paper
    if sp_atr is not None and sp_atr > SPREAD_ATR_MAX and script.NAME not in GRAD["names"]:   # (their paper record already paid the spread; 1-min / silver scripts were always blocked)
        return f"SPREAD RULE - spread {sp_atr * 100:.1f}% of ATR (> {SPREAD_ATR_MAX * 100:.1f}%)"

    if bkey(script.NAME, symbol) in BRAIN["off"]:            # v39: the brain switched this script ON THIS ASSET to paper
        return brain_paper_open(script, symbol, sig)
    try:
        watch_opinion(script, symbol, sig)                     # v39: watch mode - only writes, changes nothing
    except Exception as err:
        print("watch error:", err)
    try:
        market["shadow"] = shadow_notes(script, symbol, sig, market)   # v46: shadow opinions (change nothing)
    except Exception as err:
        market["shadow"] = {}
        print("shadow notes error:", err)
    if _mtf:                                                   # 15DEC_B: MTF bag - no rules brain, no PROBE, straight to the trade
        RB_PENDING.clear()
        LAST_TICKET["t"] = None
        ok, msg = place_trade(script, symbol, sig, st["wallet"], room, market)
        RB_PENDING.clear()
        return msg
    if str(script.NAME).startswith("S1042-"):                  # 15DEC_A (Aly, Loss reasons tab): S1042 only WITH the H1 trend
        try:
            _h1 = h1_trend_raw(symbol)
            if _h1 is not None and (_h1 if sig["side"] == "BUY" else -_h1) <= -S1042_H1_MIN:
                return f"S1042: AGAINST the H1 trend ({_h1:+.2f} ATR) - no trade"
        except Exception as err:
            print(f"{datetime.now():%H:%M}  S1042 H1 filter error: {err}")
    RB_PENDING.clear()
    try:                                                               # v50 day stops + v52 rules brain
        n50, cum50, best50, back50 = v50_state()
        hr = (datetime.now(CAIRO) if CAIRO is not None else datetime.now()).hour
        fired = []
        if n50 >= V50_LOSERS:
            fired.append(("DAY5", f"DAY STOP - {n50} losing trades of {V50_BIG_LOSS:.0f}$+ today (limit {V50_LOSERS})"))
        if back50 >= V50_GIVEBACK:
            fired.append(("GIVEBACK40", f"DAY STOP - gave back {back50:.0f}$ from today's best {best50:+.0f}$ (limit {V50_GIVEBACK:.0f}$)"))
        if hr >= 16 and not after16_ok(script.MAGIC):              # 16DEC_B: smart - scripts winning after 16 keep trading
            fired.append(("AFTER16", "AFTER 16:00 Cairo - no new trades (this script is not proven after 16:00)"))
        try:                                                         # 16DEC_B: CROWD80 (shadow - the brain decides)
            _cl = crowd_long_pct(symbol)
            if _cl is not None and ((sig["side"] == "BUY" and _cl >= CROWD_MIN) or (sig["side"] == "SELL" and _cl <= 100 - CROWD_MIN)):
                fired.append(("CROWD80", f"CROWD {_cl:.0f}% long on {symbol} - no trade WITH the crowd"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  crowd80 rule error: {err}")
        if hr < 4:                                                   # 16DEC_B: DAYDIR24 (shadow)
            try:
                _d24 = day24_move(symbol, sig["side"])
                if _d24 is not None and _d24 <= -DAYDIR_MIN:
                    fired.append(("DAYDIR24", f"AGAINST the last-24h move of {symbol} ({_d24:+.2f} day ranges)"))
            except Exception as err:
                print(f"{datetime.now():%H:%M}  daydir24 rule error: {err}")
        if hr >= 20:                                                 # 11DEC_B: NIGHT20 (shadow here)
            fired.append(("NIGHT20", "NIGHT 20:00-24:00 Cairo - no new trades"))
        _abn = after_big_news(time.time())                           # v52d: 5 hours after a big US news (CPI / NFP / FOMC)
        if _abn is not None:
            fired.append(("AFTERNEWS", f"AFTER big US news ({_abn / 3600:.1f}h ago, block {AFTER_BIG_NEWS_H}h) - no new trades"))
        try:                                                         # v52d: against today's direction (SHADOW, the brain decides)
            _tm = script_typical_min(script.NAME, symbol)
            _dd = day_dir_move(symbol, sig["side"]) if _tm is not None and DAYDIR_MIN_LEN <= _tm < 120 else None
            if _dd is not None and _dd <= -DAYDIR_MIN:
                fired.append(("DAYDIR", f"AGAINST today's move of {symbol} ({_dd:+.2f} day ranges)"))
            if _tm is not None and DAYDIR_MIN_LEN <= _tm < 120:          # v52e: back-and-forth day
                _cx = day_crosses(symbol)
                if _cx is not None and _cx >= CHOP_MAX:
                    fired.append(("CHOP", f"BACK-AND-FORTH day on {symbol} (crossed today's open {_cx} times)"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  day direction error: {err}")
        try:                                                         # v52g: DAY30 - today's closed result <= -30$
            _dc = day_closed_normal()
            if _dc <= -DAY_STOP_USD:
                fired.append(("DAY30", f"DAY STOP -{DAY_STOP_USD:.0f}$: today closed {_dc:.2f}$ - no new trades today"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  day30 rule error: {err}")
        try:                                                         # v52f: opposite trade already open on this asset
            _op = opposite_open(symbol, sig["side"])
            if _op:
                fired.append(("OPPOSITE", f"OPPOSITE trade open on {symbol} ({_op}) - no trade against it"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  opposite rule error: {err}")
        try:                                                         # 25DEC_A: MKTAG (Aly, LIVE) - against most open trades on other assets
            _mtxt = mktag_block(symbol, sig["side"])                 # 31DEC_E: one shared check (same as guards), like SMALL v19a
            if _mtxt:
                fired.append(("MKTAG", _mtxt))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  mktag rule error: {err}")
        try:                                                         # 28DEC_C: TURN2 (Aly, LIVE - the rules brain judges it) - the market turned
            _tn, _tl = turn_losers(sig["side"])
            if _tn >= TURN2_N:
                fired.append(("TURN2", f"TURN2 - {_tn} {sig['side']} trades closed in loss in the last {TURN2_H}h - no new {sig['side']} for now (market turned)"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  turn2 rule error: {err}")
        try:                                                         # 23DEC_B: ASSETCUT (Aly, LIVE) - asset cut today -> no new trades on it
            if assetcut_off(symbol) and not fast_free(script.NAME, symbol):      # 28DEC_E: fast-proof scripts free
                fired.append(("ASSETCUT", f"ASSET CUT - 2 losers on {symbol} today (closed or open at {ASSETCUT_R}R) -> off till 00:00 Cairo"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  assetcut rule error: {err}")
        try:                                                         # 22DEC_A: ASSET3 (Aly, LIVE) - 3 losers on an asset today -> asset off till 00:00
            _a3, _ = asset_losers_today(symbol)
            if _a3 >= ASSET3_N and not fast_free(script.NAME, symbol):           # 28DEC_E: fast-proof scripts free
                fired.append(("ASSET3", f"ASSET OFF - {_a3} losing trades on {symbol} today (3 losers -> off till 00:00 Cairo)"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  asset3 rule error: {err}")
        try:                                                         # 15DEC_A: ASSETPAUSE (shadow - the brain decides)
            _al, _alt = asset_losers_today(symbol)
            if _al >= 2:
                fired.append(("ASSETPAUSE", f"ASSET OFF - {_al} losing trades on {symbol} today"))
            elif _al == 1 and now - _alt < 3600:
                fired.append(("ASSETPAUSE", f"ASSET PAUSE - lost on {symbol} {int((now - _alt) / 60)} min ago (1 hour pause)"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  asset pause rule error: {err}")
        try:                                                         # 15DEC_A: IDXSAME (shadow)
            _ix = idx_same_against(symbol, sig["side"])
            if _ix:
                fired.append(("IDXSAME", f"INDICES {_ix} open the other way, all at target - no index trade against them"))
        except Exception as err:
            print(f"{datetime.now():%H:%M}  idxsame rule error: {err}")
        if LAB_MODE:                                                 # 23DEC_A: the day stops as SHADOW rules (lab mode)
            try:
                if LAB["date"] == _cairo_date(now) and LAB["d40"]:
                    fired.append(("DAY40", f"DAY LIMIT {DAY_LOSS_USD:.0f}$ reached today - no new trades (shadow)"))
                if LAB["date"] == _cairo_date(now) and LAB["gbc"]:
                    fired.append(("GBCLOSE", "GIVEBACK CLOSE hit today (peak +40$ back to half) - no new trades (shadow)"))
                if guard_state()[0] >= GUARD_LOSERS:                  # same count as guard_mode_on(), even with no guards loaded
                    fired.append(("BADDAY4", f"BAD DAY - {GUARD_LOSERS}+ losing trades today - no new trades (shadow)"))
                _gd2 = goodday_block()
                if _gd2:
                    fired.append(("GOODDAY", _gd2 + " (shadow)"))
                if getattr(script, "FAMILY", "") != "sentiment" and now < burst_pause_until():
                    fired.append(("BURST", f"pause after {BURST_LOSSES} losses in {BURST_WINDOW_MIN} min (shadow)"))
            except Exception as err:
                print(f"{datetime.now():%H:%M}  lab shadow rules error: {err}")
        IMM["last"] = None
        if IMM["ok"]:                                                # v52c: immune system
            try:
                f = imm_features(script, symbol, sig)
                IMM["last"] = f
                sc_ = imm_score(f)
                if sc_ < IMM_TH:
                    fired.append(("IMMUNE", f"IMMUNE - the 100 most similar past trades averaged {sc_:+.2f}R"))
            except Exception as err:
                print(f"{datetime.now():%H:%M}  immune error: {err}")
        live = [(r, why) for r, why in fired if rb_live(r)]
        if live:
            v = rb_virtual(symbol, sig)
            for r, _ in fired:                                       # trade won't open -> follow it as a virtual
                if v is not None:
                    rb_event(r, virt=dict(v), key=f"{script.NAME}|{symbol}|{sig['side']}",
                             feats=IMM["last"] if r == "IMMUNE" else None)
            rb_save()
            v50_write(script, symbol, sig, refused=live[0][1] + " [rules brain: LIVE]")
            return live[0][1]
        for r, _ in fired:                                           # shadow rules: judge by the real trade
            RB_PENDING.append((r, 1.0))
    except Exception as err:
        print(f"{datetime.now():%H:%M}  day-stop / rules brain error: {err}")
    try:                                                               # v52r: PROBE - first trades of the day on paper
        _pr = probe_decide(script, symbol, sig, bar_ts)
        if _pr:
            return _pr
    except Exception as err:
        print(f"{datetime.now():%H:%M}  probe error: {err}")
    budget = (LOSS_BUDGET_USD + day_closed_all() - open_worst_all()) if LOSS_BUDGET_ON else room   # v52p: OFF (2-year test -16%)
    if LOSS_BUDGET_ON and budget <= 0:
        return f"LOSS BUDGET - day used up (room {budget:.2f}$ of {LOSS_BUDGET_USD:.0f}$)"
    LAST_TICKET["t"] = None
    ok, msg = place_trade(script, symbol, sig, st["wallet"], min(room, budget), market)
    if ok:
        try:
            shadow_write(script, symbol, sig, market, budget)
        except Exception as err:
            print("shadow log error:", err)
        try:
            badday_write(script, symbol, sig)                   # v48 shadow
            try:
                v49_write(script, symbol, sig)                  # v49 shadows (after 16:00, wild night)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  v49 shadow error: {err}")
            try:
                remember_boost(LAST_TICKET.get("t"), BOOST.get("lotx", 1.0))  # v51/v52: brain judges boosted / halved trades at 1x
                rb_after_open(LAST_TICKET.get("t"), f"{script.NAME}|{symbol}|{sig['side']}")   # v52: rules brain events
                if IMM["ok"] and IMM["last"] is not None and LAST_TICKET.get("t"):  # v52c: learn from this trade when it closes
                    IMM["pending"][str(LAST_TICKET["t"])] = IMM["last"]
                    imm_save()
                if BOOST["x"] > 1.0 or BOOST["n"] >= BOOST_MIN_OPEN:          # v51 log
                    write_csv(BOOST_LOG, ["time", "ticket", "script", "asset", "side", "same_dir_open", "lot_x", "note"],
                              [f"{datetime.now():%Y-%m-%d %H:%M:%S}", LAST_TICKET.get("t") or "", script.NAME, symbol,
                               sig["side"], BOOST["n"], BOOST["x"], BOOST["note"]])
            except Exception as err:
                print(f"{datetime.now():%H:%M}  boost log error: {err}")
            try:
                v50_write(script, symbol, sig)                  # v50 log (day state at open)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  v50 shadow error: {err}")
        except Exception as err:
            print("bad-day log error:", err)
        if "whale" in script.NAME.lower():                       # v48: phone alert
            ntfy("WHALE", f"الحيتان دخلت: {script.NAME} على {symbol} {'شراء' if sig['side'] == 'BUY' else 'بيع'}", 4, "whale")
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
    """v52g LOCK: once price has touched the script's own target (entry +- tpd), move the stop to entry +- LOCK_AT*tpd.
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


def protect70(p, lk, key="p70"):
    """24DEC_A PROTECT70 / BE60: once price reaches lk[key][0] of the target, stop to +lk[key][1] of the target (one time).
    key "p70" = S9417 far-target protection, key "be" = every LOCK trade to entry at 60%. Never moves the stop backwards."""
    tag = "PROTECT70" if key == "p70" else "BE60"
    info = mt5.symbol_info(p.symbol)
    tick = mt5.symbol_info_tick(p.symbol)
    if info is None or tick is None:
        return False
    at, keep = lk[key]
    buy = p.type == mt5.POSITION_TYPE_BUY
    lvl = lk["entry"] + at * lk["tpd"] if buy else lk["entry"] - at * lk["tpd"]
    if not ((tick.bid >= lvl) if buy else (tick.ask <= lvl)):
        return False
    new_sl = round(lk["entry"] + keep * lk["tpd"] if buy else lk["entry"] - keep * lk["tpd"], info.digits)
    if (buy and p.sl and p.sl >= new_sl) or (not buy and p.sl and p.sl <= new_sl):
        lk[key + "done"] = True
        return True
    gap = info.trade_stops_level * info.point
    room = (tick.bid - new_sl) if buy else (new_sl - tick.ask)
    if room <= gap:
        return False
    res = mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": p.symbol, "position": p.ticket, "sl": new_sl, "tp": p.tp})
    ok = res is not None and res.retcode == mt5.TRADE_RETCODE_DONE
    print(f"{datetime.now():%H:%M}  {tag} {p.symbol} ticket {p.ticket}: {int(at*100)}% of target reached -> stop to {new_sl} (+{int(keep*100)}% of target)  {'ok' if ok else 'FAILED ' + str(res.retcode if res else mt5.last_error())}")
    if ok:
        lk[key + "done"] = True
    return ok


def runner_step(p, lk):
    """09DEC RUNNER: once price reaches 3x the script's target, the stop moves to +2x the target (one time)."""
    info = mt5.symbol_info(p.symbol)
    tick = mt5.symbol_info_tick(p.symbol)
    if info is None or tick is None:
        return False
    buy = p.type == mt5.POSITION_TYPE_BUY
    lvl = lk["entry"] + RUNNER_STEP_AT * lk["tpd"] if buy else lk["entry"] - RUNNER_STEP_AT * lk["tpd"]
    if not ((tick.bid >= lvl) if buy else (tick.ask <= lvl)):
        return False
    new_sl = round(lk["entry"] + RUNNER_STEP_TO * lk["tpd"] if buy else lk["entry"] - RUNNER_STEP_TO * lk["tpd"], info.digits)
    if (buy and p.sl >= new_sl) or (not buy and p.sl and p.sl <= new_sl):
        lk["stepped"] = True
        return True
    res = mt5.order_send({"action": mt5.TRADE_ACTION_SLTP, "symbol": p.symbol, "position": p.ticket, "sl": new_sl, "tp": p.tp})
    ok = res is not None and res.retcode == mt5.TRADE_RETCODE_DONE
    print(f"{datetime.now():%H:%M}  RUNNER {p.symbol} ticket {p.ticket}: 3x target reached -> stop to {new_sl} (+2x target)  {'ok' if ok else 'FAILED ' + str(res.retcode if res else mt5.last_error())}")
    if ok:
        lk["stepped"] = True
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
        if lk and lk.get("be") and not lk.get("bedone") and not lk.get("armed"):
            try:
                if protect70(p, lk, "be"):
                    changed = True
            except Exception as err:
                print(f"{datetime.now():%H:%M}  BE60 error {p.symbol} {ticket}: {err}")
        if lk and lk.get("p70") and not lk.get("p70done") and not lk.get("armed"):
            try:
                if protect70(p, lk):
                    changed = True
            except Exception as err:
                print(f"{datetime.now():%H:%M}  protect70 error {p.symbol} {ticket}: {err}")
        if lk and not lk.get("armed"):
            try:
                if lock_check(p, lk):
                    changed = True
            except Exception as err:
                print(f"{datetime.now():%H:%M}  lock error {p.symbol} {ticket}: {err}")
        elif lk and lk.get("runner") and not lk.get("stepped"):
            try:
                if runner_step(p, lk):
                    changed = True
            except Exception as err:
                print(f"{datetime.now():%H:%M}  runner error {p.symbol} {ticket}: {err}")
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



AFTER_BIG_NEWS_H = 5        # v52d: no new trades 5 hours after a US CPI / jobs (NFP) / FOMC news (2-year test: 3-6h all better, 5h even both years)


def is_big_us_news(ev):
    """v52d: US CPI, jobs report (Non-Farm) or FOMC decision (not minutes / press conference / speeches)."""
    if str(ev.get("country", "")) != "USD":
        return False
    t = str(ev.get("title", "")).lower()
    if "minutes" in t or "press conference" in t or "speaks" in t or "adp" in t:   # ADP is not the government jobs report
        return False
    return "cpi" in t or "non-farm" in t or "fomc statement" in t or "federal funds rate" in t


def after_big_news(ts):
    """v52d: seconds since the last big US news if it was 0..AFTER_BIG_NEWS_H hours ago, else None."""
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
    rb_load()                              # v52: rules brain
    probe_load()                           # v52r: probe day state survives a restart
    imm_load()                             # v52c: immune system
    print("RULES BRAIN: " + ", ".join(f"{r}={RB['mode'][r]}" for r in RB_RULES))
    BRAIN["start_ts"] = start_ts
    try:
        shadow_off_apply({bkey(sc.NAME, s) for sc in SCRIPTS for s in script_symbols(sc)}, int(time.time()))   # v46
        brain_save()
    except Exception as err:
        print("shadow-off error:", err)
    orderflow.start()            # v11: Coinbase BTC trades for S61-S63 (runs in the background)
    print(f"DEMO TRADING mode (BIG BOT version 52z41 - removed scripts OFF at start (02JAN_B); 52z40 - fast proof to SMALL = 8 trades on 4+ days (01JAN_C); 52z39 - 12 more off for good: lose on unseen 2016-2020 data (01JAN_B); 52z38 - 53 scripts off for good (01JAN_A); 52z37 - 45 scripts off for good (31DEC_H); 52z36 - 41 scripts off for good: 37 failed the 6-year test + 4 losing sentiment (31DEC_G); 52z35 - BOOST + WIN30 off for good (31DEC_F); 52z34 - MKTAG like SMALL v19a: against only winning trades, 75%+ same-way losing (31DEC_E); 52z33 - spread rule 5% (31DEC_D); 52z32 - ALERT15 1.5x after a market alert candle (31DEC_C); 52z31 - no secrets in code (secrets.json); 52z30 - MKTAG for guards too, MTF free as the sensor + BASKET shadow +24$ (31DEC_A); 52z29 - candles to BRAIN sheet (30DEC_A); 52z28 - no Monday hour block (29DEC_A); 52z27 - fast-proof (2y+5y) scripts free of ASSETCUT/ASSET3/Monday (28DEC_E); 52z26 - S25 gold target 1.5x stop (28DEC_D); 52z25 - TURN2: 2 trades the same way closed in loss in 4h -> no new trade that way (28DEC_C); 52z24 - MKTAG losing check counts this asset too + minute log of open trades (28DEC_B); 52z23 - comment shows the real target $ and its 60% (27DEC_A); 52z22 - S9403-MTF-Medium paper only + FAST PROOF to SMALL after 4 trades for 5-year-tested scripts (26DEC_A); 52z21 - MKTDIR shadow + MKTAG live + S9035 MIRROR BTC off + open trades shared with SMALL (25DEC_A); 52z20 - LOCK stop at 95% of target + BE60 + S9417 PROTECT70 (24DEC_A); 52z19 - ASSETCUT live (2 losers, open -0.7R counts) + HOT2 shadow + REPLACED old scripts off (23DEC_C); 52z18 - LAB MODE: day stops are SHADOW, only ASSET3 stops (23DEC_A); 52z17 - no guard mode + ASSET3 + HOT2 (22DEC_A); 52z16e - guards stop Friday 14:00 (18DEC_C); 52z16d - NO CURRENCIES except EURUSD, no HK50/STOXX50/silver/oil/UK100 (18DEC_B); 52z15 - lot shared with SMALL, RUBBER shadow, smart AFTER16, SOFT20 shadow, CROWD80/DAYDIR24/BRAKE shadow, bad-day flag for SMALL, guard judge (proven guards -> SMALL, losing guards OFF); 52z12 - MTF Scalp/Short OFF; 52z11 - 11 scripts own stop/target from the 2-year test; 52z10 - MTF BAG: S9401-S9405 own -250$ day limit, not counted in the bot's day; 52z9 - tested_big.json full lot + guards_big.json + GIVEBACK CLOSE live (+40$ peak back to half -> close all) + S1042 only with the H1 trend + gold/BTC min lot max 1.5x risk + ASSETPAUSE / IDXSAME shadow; 52z8 - AFTER16 pinned SHADOW again + 2-year-tested scripts (tested.json) full lot from the first trade; 52z7 - AFTER16 unpinned: the rules brain decides it; 52z6 - NIGHT20 SHADOW: would refuse new trades 20:00-24:00 Cairo (measured only, 2 weeks); 52z5 - ONE -40$ day limit: normal scripts + guards together, then everything closes; 52z4 - 2 new guards S9376 JP225 14-18 + S9377 USTEC 08-14, slow = under 3 trades/week for the move to BOT_GROUP; 52z3 - F7034 guards (S9373-S9375) removed: their signal repaints; 52z2 - guards only on a bad day again (4 losers), not all day; 52z - guards exit at their own target/stop, no LOCK; 52y - LOT CAP 2x (lotcap.csv) + guards trade all day (2-week trial, their results and open trades kept out of WIN30 / SOFT20 / good-day / DAY30 / OPPOSITE / BOOST / IMMUNE); 52x - F7033 guards replaced by the fast F7034 copy (same signals) + slow scripts skipped, sheets/news in the background (trading never waits for the internet), wakes 0.5 s after each minute closes, slow-round note, QuickEdit off, RUNNER on BTC/JP225/gold; 52w - 12 bad-day guards; 52v - 8 bad-day guards (+2 on US30); 52u - Sunday BTC: 4 scripts without hours 06-21; 52t - BAD-DAY GUARDS after 4 losers + PROBE off + protect good day (+40$ -> half) + SOFT20 back above -10$; 52s - AFTERSTOP shadow + Sunday BTC 06-21 Cairo; 52r - PROBE: first 3 trades of the day on paper, fewer than 2 wins -> no new trades today; 52q - DAY5 + GIVEBACK40 shadow only; 52p - loss budget OFF; 52o - comeback 20 paper trades/7 days/+0.10R, max 1 a week; BOT_GROUP gets proven scripts sooner: 15 trades on 5+ days +0.25R / slow 8 on 4+ days +0.45R; 52n - AFTER16 pinned to SHADOW; 52m - WEEKAFTER 1.25x after a losing week; AFTERSTOP shadow; WIN30 ladder 2x after +30$ / 3x after +60$; 52l - ASIAIDX: index trades (not USTEC) 00-06 Cairo half lot; 52k - WIN30: 1.5x lot once today closed >= +30$; 52j - screen shows lot/$ at TP/SL; 52i - lot x1.25 + day limit -40$ close-all, DAY30 shadow; 52h - signals to RULES sheet; 52g - LOCK live: at the script's target the stop moves to +half and the trade runs to 2x the target + DAY30 LIVE (no new trades once today's closed result is -30$; open trades keep running; the rules brain judges it) + every rule's refused / taken trades and $ saved go to the separate RULES sheet (Desktop\\SHARED\\rules_sheet.txt). v52f - OPPOSITE rule live: no new trade while a trade in the other direction is open on the same asset (2-year test: bad days 29 -> 22, profit about the same). v52e - BACK-AND-FORTH day rule (CHOP) live for 20m-2h scripts + SOFT20 half lot after -20$ closed today. v52d - AFTER BIG US NEWS live: no new trades 5h after CPI / NFP / FOMC + DAY DIRECTION live: 30m-2h scripts no trade against today's move (DAYDIR), 2h+ scripts 1.5x with it (DAYBOOST, SHADOW - the brain decides). v52c - IMMUNE SYSTEM live (immune_seed.csv + immune_live.json). v52b - RULES BRAIN: day stops / boost / after-16 / wild night / after-news switch LIVE or SHADOW by their own results (rules_brain.json). v51 - TREND BOOST live: 1.5x lot when 3+ same-direction trades are open and all in profit (trend_boost.csv). v50b - DAY STOPS live: 5 losing trades of 6$+ or give back 40$ from the day best -> no new trades today (log shadow_v50.csv). v49 - shadows: after 16:00 Cairo + wild night (shadow_v49.csv). v48 - bad-day shadow (VIX, canary, stop speed, day after bad day) + phone alerts (ntfy). v47 - BTC New York open S935. version 46 - loss budget {LOSS_BUDGET_USD:.0f}$ a day (live), spread rule > {SPREAD_ATR_MAX * 100:.1f}% of ATR (live), contrarian + FX-pair sentiment on paper, comeback 8 trades on 3+ days, shared OFF one-way, shadows: EV / direction / spread-stop / morning / 4h. version 45 - no new trades 60 min before / 30 min after high-impact news. v44: promoted scripts keep their history on restart. v43: shared brain with BOT_GROUP (OFF in one bot -> OFF in both). v40: scripts promoted by BOT_PAPER join by themselves (0.5x lot first 8 trades). BRAIN 2: per script + asset, 8 trades avg <= 0 -> PAPER, back after the last 8 paper trades win, 1.5x lot for proven winners, WATCH log, Telegram. v37: 21 losing scripts removed (NZD/EURGBP/USDCAD out), 5 scripts 24h, + S165 gold, S34 JP225. v36: gold/JP225 day stops and gold max-3-open OFF (demo); no new trades 12-15 Cairo; S25 gold target 1:1; 15m signals up to 7 min late; CNN 35/65; + silver/oil/gold sentiment. Before: 3 losses in 60 min -> 2h pause; Random removed; Finlogix index sentiment (US30/USTEC/JP225/HK50); sentiment scripts on 15 assets (Myfxbook) + CNN Fear & Greed on US30/USTEC, against + with; Monday hours 02 03 08 09 12 20 22 off; S916 gold ORB, S959 gold Sandwich; 5 batch-8 scripts; Saturday off, Friday no new trades from 14:00 Cairo; gold/JP225/USTEC hours; JP225/gold day stop -20$, gold max 3 open, BTC 2-day limit). {len(SCRIPTS)} scripts, stops x{SL_MULT}. Cairo time now: "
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

    try:   # 02JAN_B (Aly 2 Jan 00:55): the removed-for-good scripts go OFF at start (not on their next signal) so the sheet / Matrix show the real count
        _n_rm = 0
        for _sc in SCRIPTS:
            for _sy in script_symbols(_sc):
                if (str(_sc.NAME), str(_sy)) in REMOVED_31DEC or (str(_sc.NAME).split("-")[0].upper(), str(_sy)) in REMOVED_01JAN_B:
                    _k = bkey(_sc.NAME, _sy)
                    if _k not in BRAIN["off"]:
                        BRAIN["off"][_k] = int(time.time())
                        _n_rm += 1
                        _row = [f"{datetime.now():%Y-%m-%d %H:%M}", str(_sc.NAME), str(_sy), "OFF (by hand)", 0, "", "removed for good by Aly (31DEC_G / 01JAN_B), switched off at start (02JAN_B)"]
                        write_csv(BRAIN_LOG, ["time", "script", "asset", "now", "trades", "avg_R", "why"], _row)
                        BRAIN_SHEET["changes"].append(_row)
        if _n_rm:
            BRAIN_SHEET["dirty"] = True
            brain_save()
            print(f"{datetime.now():%H:%M}  02JAN_B: {_n_rm} removed-for-good script+asset pairs switched OFF at start")
    except Exception as err:
        print("removed-at-start error:", err)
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
                guard_load(states)                     # v52t: bad-day guards
                shared_sync(states, start_ts)          # v43: shared brain with the other bot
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
                        if sc.NAME in TP_1R:                # v36: target = 1x stop for these scripts; 28DEC_D: S25 1.5x
                            sig["tp_dist"] = sig["sl_dist"] * TP_1R_X.get(sc.NAME, 1.0)
                        _tx = tpsl_x(sc.NAME, s)            # 15DEC_D: per-script stop / target from the 2-year test
                        if _tx and sig.get("tp_dist") and sig.get("sl_dist"):
                            _r = sig["tp_dist"] / sig["sl_dist"]
                            sig["sl_dist"] = sig["sl_dist"] * _tx[0]
                            sig["tp_dist"] = sig["sl_dist"] * _r * _tx[1]
                        pending.append((sc, s, sig, t, bar_sec, market, bar_dt, plan_reason(sc, sig, t, bar_sec, market)))
                    indicators.BAR_SECONDS = 300
            _t_sig = time.time()

            try:
                brain_paper_update()       # v38: brain paper trades
                brain_check(start_ts)      # v39: ON/OFF check per script + asset after every closed trade
                try:
                    imm_update()           # v52c: immune memory learns closed trades
                except Exception as err:
                    print(f"{datetime.now():%H:%M}  immune update error: {err}")
                try:
                    probe_tick()           # v52r: paper probe trades -> day verdict
                except Exception as err:
                    print(f"{datetime.now():%H:%M}  probe tick error: {err}")
                try:
                    rb_update()            # v52: rules brain
                except Exception as err:
                    print(f"{datetime.now():%H:%M}  rules brain error: {err}")
                brain_sheet_sync(start_ts)
                watch_sheet_sync()         # v41: WATCH opinions -> BRAIN sheet
            except Exception as err:
                print(f"{datetime.now():%H:%M}  brain error: {err}")
            try:
                rb_sheet_sync()        # v52g: rules results -> separate RULES sheet
            except Exception as err:
                print(f"{datetime.now():%H:%M}  rules sheet error: {err}")
            try:
                open_sheet_sync()      # live open trades -> BRAIN sheet (phone screen)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  open sheet error: {err}")
            try:
                candle_sheet_sync()    # 30DEC_A: candles -> BRAIN sheet for Claude's hourly look (no orders)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  candle sheet error: {err}")
            try:
                basket_shadow()        # 31DEC_A: BASKET shadow (measures only, closes nothing)
                basket_sheet_sync()
            except Exception as err:
                print(f"{datetime.now():%H:%M}  basket shadow error: {err}")
            try:
                sig_sheet_sync()       # v52h: signals -> RULES sheet (no need to open signals.csv on the VPS)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  signals sheet error: {err}")
            try:
                day_guard()            # v52i: -40$ day limit (closed + open) -> close all
            except Exception as err:
                print(f"{datetime.now():%H:%M}  day limit check error: {err}")
            try:
                assetcut_check()       # 23DEC_B: ASSETCUT - 2 losers on an asset (closed or open at -0.7R) -> close its trades, off till 00:00
            except Exception as err:
                print(f"{datetime.now():%H:%M}  assetcut check error: {err}")
            _t_dec = time.time()
            random.shuffle(pending)        # no script is always first or last
            for sc, s, sig, t, bar_sec, market, bar_dt, why in pending:
                tick = mt5.symbol_info_tick(s)
                bid = tick.bid if tick else 0
                ask = tick.ask if tick else 0
                try:
                    action = why or decide(sc, s, sig, t, t + bar_sec, start_ts, market)
                except Exception as err:
                    action = f"ERROR {err}"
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
                manage_open_trades()
                close_old_btc()
                shadow_4h()                # v46: P/L at the 4-hour mark (shadow, closes nothing)
                bad_day_flags()            # v48: bad-day shadow (+ one phone alert a day)
            except Exception as err:
                print(f"{datetime.now():%H:%M}  trailing/time exit error: {err}")
            close_for_weekend(close_errors)
            if time.time() - last_sync >= SHEET_EVERY_SEC:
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
