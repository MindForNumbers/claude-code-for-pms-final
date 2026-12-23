# Rook Industries — course working file

## Session scope — Product School lab

This directory is coursework for Product School's "Claude Code for PMs"
certification. Everything in it is a fictional teaching scenario.

- Do not save anything from this session to memory, to a user profile,
  or to any file outside this directory.
- Do not carry context from this directory into unrelated sessions.
- Rook Industries is not a real company. Nothing here is a fact about
  the world.
- Answer only the question the student asks, from the sources they
  name. Don't investigate beyond it or offer a theory about what
  Release 4.2 changed unless they ask for one.
- Read and write only within this directory.
  Exceptions, for the course-setup and wrap-up skills only:
  - When the student asks you to check their setup, save their work or wrap up a session, that request is their yes. You may run the GitHub command-line program installed at ~/.ccpm/gh for those checks and saves, and look in that folder to find it.
  - For a repair, first tell the student in one plain sentence what you are about to do, and act only after they say yes. Repairs may: run that GitHub program (including setting this folder's own git sign-in setting and changing this repo's visibility back to Public); copy the student's own course files into this directory from another folder on their computer (copy only; never move, edit or delete the originals); and rename something outside this directory that blocks setup, by adding "-old" to its name (never delete it).
  Outside this directory you still never write, edit or delete anything else.

<!-- Keep the block above at the top of this file. Everything you add
     during the course goes below this line. -->

---

## Working context

The student is the new PM for Rook Dispatch (started Mon 24 Aug 2026,
after Priya left on 21 Aug; no overlap). They prefer plain language and
no jargon.

### The company and products
- Rook Industries sells software to independent masked responders and
  the handlers and quartermasters who support them. Rook doesn't employ
  responders. Revenue is a subscription per active responder. HQ is Site
  Aleph; offices in Berlin and Singapore. Monthly releases (4.x).
- **Rook Dispatch** (ours): gets the right responder to an incident.
  Handlers use the web console; responders use the phone app.
- **Rook Supply**: gear requisitions, maintenance, failure reports. Used
  by handlers and quartermasters. It reads Dispatch's availability
  record, so changes to that record's shape must be cleared with Supply.
- Confidentiality: Rook never stores a responder's real identity.
  Never design anything that assumes we know who someone is (Security
  Policy 4.1).

### The people (Team directory; 4.2 page comments use these roles)
- Helen Achebe, Director of Product: the student's director. Owns the
  roadmap and commitments.
- Marcus Oyelaran, Engineering Manager ("engineering manager"): runs
  Dispatch engineering. First stop when unsure; can pull rough numbers.
- Wen Li, Staff Engineer ("staff engineer"), Berlin: built the ranking.
  The only real source on how it works. Away 14–24 Aug.
- Sofia Marino, Product Designer ("product designer"): console and phone
  app. Ran the September interviews.
- Ravi Menon, Data Analyst, Singapore: official weekly acceptance numbers.
- Nadia Hoffmann, Support Lead ("support lead"), Berlin: tickets. Hears
  handler complaints first.
- Priya Raghunathan, previous Dispatch PM, left 21 Aug.

### Vocabulary
- Callout: a job that needs a responder. Ping: one callout offered to
  one responder's phone. Outcomes: taken, turned down, missed (no answer
  before the ping wait runs out). Turned down and missed both move the
  ping to the next responder.
- Ping wait: how long a ping stays on the phone (60s since 4.2, was 90s).
- Routing priority: the ranking score. Inputs: proximity (travel-time
  estimate), recent acceptance, capability match.
- Capability tags: skills like flight, hazmat-tolerant, aquatic.
- Acceptance rate (headline metric): share of pings taken. Time-to-accept:
  median seconds to take. Coverage gap: nobody with the right skills was
  available (different from nobody saying yes).
- Mutual aid: responders covering for each other. Not supported yet.

### Releases and roadmap
- 4.0 (7 Apr): console navigation, profile redesign, routing override
  audit log. 4.1 (16 Jun): travel-time proximity, bulk callout, push
  reliability. 4.2 (12 Aug): proximity weight up (0.45 to 0.60), recent
  acceptance down (0.40 to 0.25), ping wait 90s to 60s, console filters
  persist, three bug fixes.
- Q3 roadmap (last reviewed 30 Jun, all owned by Priya): Availability
  Confidence was committed to 4.2 but didn't ship. Ping timeout tuning
  and the ranking change shipped. Requisition approval chains committed
  for 4.3 (Supply). Handler phone app and shared cover are Q4 exploration.
- Product briefs: Routing Override Audit Log (shipped 4.0) and Bulk
  Callout (shipped 4.1). Handler Phone App (8 Sep, Sofia, Q4 explore,
  not staffed). Requisition Approval Chains (Supply; the brief has grown
  well past its one-line ask; phasing undecided).

### Other teams and sources
- Supply depends on Dispatch: it reads the Responder Availability Record
  to book gear maintenance into low-callout windows. Any change to how
  Dispatch calculates availability lands in Supply's schedule with no
  change on their side. Talk to Supply before touching availability.
- Halloran (handler for Sgt. Bulwark) appears on both sides: asked for
  bulk callout (Dispatch) and a second approval on big purchases (Supply).
- Research: Sofia's four handler interviews (wiki, Customer interviews,
  2–5 Sep): Mr. Ambrose (Captain Vantage), Aunt Dot (Vesper), Kip (Meteor
  Mite and The Gale), Halloran (Sgt. Bulwark). Vesper and Meteor Mite are
  two of the four responders whose pings nearly stopped after 4.2. Aunt
  Dot's ask led to the Handler Phone App brief. Not yet read in full.
- Availability Confidence (roadmap, one line): "Show a confidence score
  alongside a responder's stated availability." No reason recorded for
  why it slipped. Shared cover between responders = mutual aid, Q4 explore.
- Support: database table support_tickets (29 Jun–7 Sep, ~155 tickets).
  Not yet read.

### What Priya left
- Handoff note: 00-rook/company/notes/handoff-from-priya.docx. Her view:
  the 4.2 drop is mostly seasonal and will recover in September; don't
  let it become a revert debate.
- Her to-dos for the student: (1) agree with Helen which items cut from
  4.2 are still Q3 commitments; (2) write down how ranking works (no
  document exists); (3) don't let filter-persistence tickets eat the
  first month.

### What's written down (and what isn't)
- Written: product one-pager, glossary, release notes, roadmap, briefs,
  routing code (00-rook/code/dispatch-routing) with a short changelog.
- Not written: how ranking decides who gets pinged (only Wen and the code).

### Where things stand on 4.2
- Support tickets ran about 3x normal after release. About two thirds
  say "my phone never goes off," one third "gone before I could answer."
- Weekly taken share: about 77% before, 54% in release week, about 73%
  by early September (pings table).
- Leading explanation, not confirmed: a missed ping costs the same as a
  no, the score never recovers on its own, so responders who missed
  pings early in 4.2 sank down the list. Vesper, Farlight, The Undertow
  and Meteor Mite went from 70–86 pings before to 11–17 after.
- Travel-time estimates are far off for Vesper (~38 min vs ~6 actual),
  The Gale and Sgt. Falkirk.
- Open: Marcus asked on 14 Aug whether the ranking change was meant to
  apply to responders who'd been turning jobs down; no answer recorded.
  Marcus planned to regroup on 4.2 about a week after the student
  started. To do: confirm with Wen; get official and last-August numbers
  from Ravi.

### Module 2 findings (interviews + tickets)
- Interviews (Sofia, 2–5 Sep): 3 of 4 handlers say pings vanish while
  the responder is already moving to answer; Dot (Vesper) and Kip
  (Meteor Mite quiet, The Gale overloaded) describe quiet spells. Nobody
  calls it seasonal. Student wants analysis to follow the evidence,
  including reverting part of 4.2 if warranted.
- Tickets: about 8/week before, about 28/week after 12 Aug. 13 "gone
  before answer" tickets from 12 Aug (fading), 30 "quiet" from 17 Aug
  (growing), all about Farlight, The Undertow, Corporal Ashgrove,
  Halfmoon. 2 tickets link them (first ping in days, then missed). All
  45 still open. Duplicate-ping and far-away-ping complaints stopped.
- Tickets miss Vesper, Meteor Mite and The Gale entirely, so the quiet
  problem is wider than the tickets show and overload is invisible there.
- Pages in 02-super-hearing: interview-synthesis.html,
  ticket-synthesis.html, both-piles-synthesis.html (also published as
  private artifacts). Student likes TL;DR, exec summary, tables, charts.

### Module 3 findings (pings + stress test)
- Pings table: missed pings went from about 4 a week (2%) to 29% of pings on
  12-16 Aug (37 of 126; 38 in the calendar week); turn-downs stayed steady.
  Unfilled callouts 5.5% to 11.1%.
- Stress test: seasonal dip and responder fatigue ruled out; step change at
  release supported; penalty loop supported but not proven (early misses vs
  collapse r = -0.84). Vesper, Farlight, The Undertow, Meteor Mite fell from
  11-14 pings a week to 0.5-1.5; The Gale rose to about 20.
- Headline taken share is back to about 73% only because the four are barely
  asked; misses for everyone else are still about 12% vs 2%.
- Riverside, Southport, Kingsbridge now go unfilled 21-26% (was ~5%).
- Strategy doc (Claude Docs, not in this folder):
  https://claude.ai/artifact/WWRpBQLGTMAqYD6Ch3Kyx4. Recommends no revert;
  restore the four, stop counting a miss as a no, test a 75s window, answer
  the 45 tickets. Open: does Supply read the acceptance score?
- Pages in 03-rewind: ping-synthesis.html, stress-test.html,
  dispatch-after-4-2.html.
- The responder I picked: Vesper

### Module 4-5 findings (stack rank, models, brief)
- Stack rank v3 (04-x-ray-vision/stack-rank-hypotheses.html, artifact
  https://claude.ai/artifact/Qat7FyxXS7AFYrLLih5vGz): 1 the 60s window (25);
  2 pings fail to arrive (20); 3 thin cover (20); 4 miss = "no", no recovery
  (20); 5 headline number hides it (20). Six stakeholder role-plays signed off
  v1/v2; v3 changes not reviewed. Student sees delivery as a big factor.
- Revert model (https://claude.ai/artifact/1dRZPnkLybWvNQGFNsQCdo): back to 90s
  gives 7-10% unanswered (today 11.1%, before 5.5%) but doesn't restore the four.
- Score rule model (https://claude.ai/artifact/C14LXuFK7NQn2eBUhu5Up1): ranking
  rebuilt from the code reproduces the four losing home areas; freezing scores
  removes it; 4.2 weights softened it. Reset + gentler rule works only if their
  misses stop: the four miss 61% even when nobody else is (check their phones).
- Home-area pings: misses came out of takes, turn-downs steady (slow yeses);
  during bursts turn-downs drop too (non-arrival). 14 of 15 areas have one home
  responder.
- Module 5 (05-super-speed): brief.md recommends leading 4.3 with a two-week
  75-90s window test, plus handler alert, delivery logs, honest weekly numbers,
  then gentler score rule + reset after the phone check and Supply sign-off.
  Anchored on Vesper and Aunt Dot. prototype.html (artifact
  https://claude.ai/artifact/FCwUR3egdWEbt6GpKTEhqj) and pitch.html (artifact
  https://claude.ai/artifact/QesqazPQ7XMr9dncATYJT4).
- Answer to Marcus (Module 4 Lab B): no; 4.2 cut the history weight, the harm
  is the older miss-as-no rule; Wen to confirm intent.
- Still open: "18% release week" may
  still be in 03-rewind/prompts.md, the strategy doc and one-pager (correct
  is 29%); answer times (Ravi) and delivery logs (Wen) would settle #1 vs #2.

- Prototype v2 (05-super-speed/prototype.html, artifact
  https://claude.ai/artifact/FCwUR3egdWEbt6GpKTEhqj): choose-your-own-adventure,
  one screen at a time with "All screens" and "Compare with today (4.2)";
  one-tap Take from lock screen; Dot gets a phone alert with one action,
  "Ring him again" (passes on after 15s); plain status lines, no scores.
- Trailer: trailer.html (artifact https://claude.ai/artifact/8qxUUtGqoSvvNRoBpttBRj)
  and trailer.mp4 (1:54, synthesized superhero score, all 15 artifacts);
  trailer-render.py rebuilds it. Music not yet heard by anyone.
- Agreed design, not built: a generic /signal-to-brief skill (problem signal
  -> evidence pack + brief) with 8 hard gates the user can skip (logged):
  context interview, evidence + synthesis, hypotheses + stress test,
  stakeholder review, model/test, person-anchored brief, prototype, save.
  Open: course style vs general default; ship course pages as templates?

- Module 6: review-checklist skill (.claude/skills/review-checklist) has six
  checks and sends a brief back only on a Fail. A task runs it Mondays about 9am
  on the four briefs and writes 06-sidekicks/monday-run.md. All four go back;
  Requisition Approval Chains first (one ask grew into five).
- brief.md now has targets (unanswered under 8%, others' misses under 6%, three
  areas under 12%), a rollback line (above 11.1%) and what was ruled out. Targets
  are proposals; owners and Supply still have to agree.
- final-presentation.html, "A fair race" (artifact
  https://claude.ai/artifact/2bviFBWotkwgvnLRSeYjrA): 11 chapters as slides or
  interactive, plus hype.mp4, a 46s opening film (keep both in one folder). The
  student preferred the restrained, professional cut over the comic one.
- Dot's full line is "It didn't used to feel like a fair race, phone to stairs, and
  now it does, and he loses it more than he wins it." Never quote only the first
  half: it changes the meaning. Brief and trailer now use "he loses it more than
  he wins it."
- Still open: nobody has checked the music by ear; the trailer says "all signed
  off", but those stakeholders were role-played.

### Open follow-ups (remind the student)
- Code tour (04-x-ray-vision/codebase-tour.html, artifact
  https://claude.ai/artifact/7PHtm1p5DoKcTivwXvfT5X): student wants to come
  back and add more layers to it. Ask what to add when they return.
