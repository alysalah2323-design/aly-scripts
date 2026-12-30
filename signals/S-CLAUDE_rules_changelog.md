# S-CLAUDE rules changelog (paper trades only)

- 2026-12-30: US-open block - no new trades 16:00-16:45 Cairo (winter). Why: JP225m 16:12 BUY stopped out by the 16:30 US-open spike (265 pts in one M15, stop was 216).
- 2026-12-30: Medium trades need M15 confirmation (last closed M15 beyond the last small swing in trade direction). Why: JP225m was bought while M15 was still making lower highs.
- 2026-12-30: Minimum stop = 1.5x H1 ATR14 (lot shrinks, risk stays 12$/6$). Why: stop was smaller than one normal spike candle.
- 2026-12-30: Aly allowed S-CLAUDE to apply clearly useful rule changes without asking; each change is logged here and told to him in the run's reply.
