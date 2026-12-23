# Monday brief review

Run date: Monday 21 December 2026 (automated run of the review checklist)

## TL;DR

All four briefs come back as **Send back**: each has at least one check that fails, and none of them says how sure it is or what it ruled out. Send **Requisition Approval Chains** back first: a one-step ask has grown into five pieces of work with no plan for what ships first, so nobody can size it or build it as written. The Handler Phone App is closest to ready (one fail).

## Summary

| Brief | Pass | Partial | Fail | Verdict |
|---|---|---|---|---|
| Bulk Callout | 2 | 2 | 2 | Send back |
| Handler Phone App | 3 | 2 | 1 | Send back |
| Requisition Approval Chains | 0 | 4 | 2 | Send back |
| Routing Override Audit Log | 3 | 1 | 2 | Send back |

---

## Bulk Callout — Send back

| Check | Result | What the brief says | What to add |
|---|---|---|---|
| 1. A real person it happens to | Partial | "a handler right now sends callouts the same way they'd send one"; Halloran is named, but only "on the Supply side, when a shift needs several people kitted out" | Name one handler and a real multi-responder incident, with how long it took to get everyone moving. |
| 2. Success measure with a baseline | Partial | "Fewer support tickets…"; "we don't have a clean baseline for it yet" | Give today's time-to-full-coverage (or ticket count), a target and a date to check it. |
| 3. An owner | Fail | "Flagging this for whoever picks it up next quarter… nobody's picked it up yet." | Name the person or team who will own it and get their agreement. |
| 4. Tight scope | Pass | "Only the existing callout flow, sent to more than one responder. No group chat… no bulk requisitions, no change to how… callout is scored or ranked." | — |
| 5. How sure we are and what was ruled out | Fail | Not stated | Say how confident we are that sending one at a time is the real slowdown, what else was considered, and what would change the plan. |
| 6. Other teams it affects | Pass | "no change to how any individual responder's callout is scored or ranked"; bulk requisitions ruled out | — (optional: one line confirming nothing Supply reads changes) |

**Most important fix:** Name an owner who has agreed to take it; right now it is parked for "whoever picks it up."

---

## Handler Phone App — Send back

| Check | Result | What the brief says | What to add |
|---|---|---|---|
| 1. A real person it happens to | Pass | Aunt Dot: "maybe something that tells me too, not just him, when something's come in, so I'm not relying on hearing a buzz through a ceiling." | — |
| 2. Success measure with a baseline | Partial | "Fewer handlers reporting they missed a status change… No baseline number yet" | Count how many handlers report a missed status change today, and set a target and a check date. |
| 3. An owner | Partial | "The product designer, exploring for Q4… Not yet staffed for a build." | Say who owns the build decision and whether engineering has agreed to staff it. |
| 4. Tight scope | Pass | "Just the three things above: notifications, status view, one-tap contact… a phone app that mirrors the console's other features is a second project" | — |
| 5. How sure we are and what was ruled out | Fail | Not stated | Say how sure we are a full app is needed (versus a simpler alert to the handler's phone), what was ruled out, and what would change the plan. |
| 6. Other teams it affects | Pass | "Nothing from Supply, nothing from the console's activity log" | — |

**Most important fix:** Say what simpler options were considered and ruled out, since Dot's ask is for an alert, not necessarily a whole app.

---

## Requisition Approval Chains — Send back

| Check | Result | What the brief says | What to add |
|---|---|---|---|
| 1. A real person it happens to | Partial | "Halloran's asked more than once for a second set of eyes on the big-ticket items" | Add Halloran's own words, or a real purchase over $2,000 that went wrong with only one sign-off. |
| 2. Success measure with a baseline | Partial | "Fewer requisitions over $2,000 that ship without a second sign-off… when that number is zero." | Give how many such requisitions ship today and a check date; better, measure the problem itself (bad big purchases), since the new step makes this number zero by design. |
| 3. An owner | Partial | "The Rook Supply team." | Name the accountable person on Supply and confirm they have agreed. |
| 4. Tight scope | Fail | "That's the whole ask. And while we're building the approval step, we should also…" (route around slow approvers, a three-site dashboard, handler status view, replacing the gear-cage spreadsheet); "How much… ships together versus in phases — TBD." | Cut back to the second sign-off over $2,000, and list the other four ideas as separate, later items. |
| 5. How sure we are and what was ruled out | Fail | Not stated | Say how sure we are that one approver is the real risk, what else was considered, and what would change the plan. |
| 6. Other teams it affects | Partial | Pulls in managers as approvers, handlers checking their own requisitions, and Halloran's spreadsheet — none said to be asked or agreed | Name everyone the change lands on (managers, handlers, Halloran) and say whether each has agreed. |

**Most important fix:** Shrink it back to the one ask (a second sign-off over $2,000) and move the four add-ons out.

---

## Routing Override Audit Log — Send back

| Check | Result | What the brief says | What to add |
|---|---|---|---|
| 1. A real person it happens to | Partial | "The support lead's team has hit this more than once: a complaint comes in about a responder who was passed over" | Name one real complaint: the responder passed over, and what support couldn't answer. |
| 2. Success measure with a baseline | Fail | Not stated | Pick a measure (for example, share of passed-over complaints support can answer), today's number, a target and a check date. |
| 3. An owner | Pass | "The engineering manager's team builds it… can pick this up once profile redesign wraps." | — |
| 4. Tight scope | Pass | "Overrides only. Not a general audit log for every action in the console" | — |
| 5. How sure we are and what was ruled out | Fail | Not stated ("Small, contained, ready to build" is about size, not about the problem) | Say how often this happens, what else was considered, and what would change the plan. |
| 6. Other teams it affects | Pass | Adds a record and a line in the console's activity view; nothing others rely on changes | — |

**Most important fix:** Add a success measure with today's number, so we'll know whether the log actually helps support answer complaints.

---

Send back first: **Requisition Approval Chains**, because its scope has grown from one approval step to five pieces of work with phasing left "TBD," so it can't be sized, owned or built until it is cut back to the original ask.
