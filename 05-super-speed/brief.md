# Brief: What 4.3 should do instead of "changing a number"

**To:** Helen Achebe · **From:** Dispatch PM · **Decision needed:** approve the 4.3 plan below

## Takeaways

1. **Changing the one number won't fix it.** The scoring rule is one of five causes, and not the biggest.
2. **Recommendation:** lead 4.3 with a **two-week test of a 75–90 second ping wait**. It wins back the most coverage, it's easy to undo, and it also measures how many pings never arrive.
3. **Fix the scoring rule second,** and only after we check the four quiet responders' phones. Otherwise they'll sink again.

## The person it happens to

Dot handles Vesper from her kitchen counter. Before 4.2, Vesper got the first ping for **61 of 72** callouts in Old Town. Since 17 Aug, he's had **5 of 34**.

- **The race:** the phone buzzes, he runs downstairs, and the ping is gone. Dot says it "didn't used to feel like a fair race." (The window was cut from 90 to 60 seconds.)
- **The quiet weeks:** each miss counted as a "no" that never wears off, so his callouts now go to responders from other areas.
- **Her ask:** "something that tells me too." Today nobody tells her, or us.

## What success looks like

At the end of the two-week test, measured weekly by Ravi against last August:

| Measure | Before 4.2 | Today | Target by end of test |
|---|---|---|---|
| Unanswered callouts | 5.5% | 11.1% | **under 8%** (the revert model expects 7–10%) |
| Missed pings, everyone but the quiet four | about 2% | about 12% | **under 6%** |
| Riverside, Southport, Kingsbridge unfilled | about 5% | 21–26% | **under 12%** |

**Roll back to 60s if** unanswered callouts rise above 11.1% in either week. Targets are my proposal, to agree with Helen and Ravi.

## Insights

- **Unanswered callouts doubled** (5.5% → 11.1%), and all of the rise is missed pings. Turn-downs didn't change.
- **Most misses are slow yeses, not slow phones.** Turn-downs held steady while takes became misses.
- **Some pings never arrive.** In bursts, even people who'd say no stop answering. This could be up to half of misses.
- **The scoring rule explains the quiet four.** A ranking rebuilt from the code reproduces it, and freezing scores removes it.
- **The four miss 61% of their pings even when nobody else is missing.** Their phones need checking before any reset.
- **The headline hides it.** Acceptance is back to 73% because the four barely get asked.

## Top five hypotheses (likelihood × impact)

| # | Hypothesis | Score | Fix |
|---|---|---|---|
| 1 | **60-second window is too short for many yeses** ← recommended | 25 | 75–90s test |
| 2 | Some pings never arrive | 20 | Delivery logs, then repair |
| 3 | Thin cover: one miss often means nobody comes | 20 | Handler alert; backup cover in Q4 |
| 4 | A miss counts as "no," with no recovery | 20 | Gentler rule + reset |
| 5 | The headline number hides it | 20 | Honest weekly numbers |

## Actions for 4.3

| When | Action | Type | Owner |
|---|---|---|---|
| Week 1 | Ping wait back to 75–90s, as a two-week test. Keep 4.2's weights | Revert | Marcus |
| Week 1 | Alert the handler when a ping is missed | Build | Sofia, Marcus |
| Week 1 | Delivery logs for every ping (sent, arrived, shown), visible to engineering and Support | Build | Marcus, Wen |
| Week 1 | Weekly taken, missed and unanswered share, with last August's baseline | Build | Ravi |
| Week 1 | Answer all 45 open tickets | Do | Nadia |
| Week 1 | Name one owner to watch 4.3, with agreed rollback triggers | Do | PM |
| Week 2 | Check the four's phones: delivery logs plus a test ping with each handler | Do | Wen, handlers |
| Week 2 | Confirm score changes don't shift Supply's maintenance booking | Clear | PM, Supply |
| After test | Gentler rule (a miss costs less; scores recover), then reset the four | Build | Wen |
| After test | Start the ping wait when the phone shows the ping | Build | Marcus |

**Rule:** one change at a time, so we can tell what worked.

**Before Helen signs off:**
- **Owners:** each named owner confirms (Marcus, Sofia, Wen, Ravi, Nadia). These are my suggestions until they do.
- **Supply:** the test changes only the ping wait, which doesn't touch the availability record Supply reads, so it can start without them. The gentler score rule and reset don't start until Supply confirms their maintenance booking isn't affected.

## Ruled out, and what would change this

- **Ruled out:** a seasonal dip and responder fatigue, both tested in the stress test. The drop is a step change on release day.
- **Not enough on its own:** going back to 90s. The revert model shows it brings coverage back but doesn't restore the four.
- **What would change the recommendation:** if delivery logs show most misses are pings that never arrive, fixing delivery comes first and the window test second.

## Out of scope

- Backup and shared cover (Q4)
- Travel-estimate errors for flight-capable responders
- Bigger console text
- Ranking write-up (with Wen)

## Evidence

**Click through it:** `prototype.html` (choose-your-own-adventure: Vesper's phone, Dot's phone and console, with a 4.2 comparison; ETA sharing and "I'm here"/"Job done" are ideas beyond this 4.3 plan) · `pitch.html` (one-minute pitch)

[Stack rank](https://claude.ai/artifact/Qat7FyxXS7AFYrLLih5vGz) · [Revert model](https://claude.ai/artifact/1dRZPnkLybWvNQGFNsQCdo) · [Score rule model](https://claude.ai/artifact/C14LXuFK7NQn2eBUhu5Up1) · [Code tour](https://claude.ai/artifact/7PHtm1p5DoKcTivwXvfT5X) · Syntheses in `02-super-hearing/` and `03-rewind/`. The models are replays with stated assumptions; answer times and delivery logs would settle the open questions.
