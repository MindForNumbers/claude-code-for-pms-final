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

- Student is the new Dispatch PM and prefers plain language, no jargon.
- Useful sources: Priya's handoff (00-rook/company/notes/handoff-from-priya.docx), the wiki's 4.2 release page and its comments, the Q3 roadmap, the pings and travel_times tables, and the code in 00-rook/code/dispatch-routing.
- 4.2 (12 Aug) raised the weight on how close a responder is (0.45 to 0.60), lowered the weight on recent acceptance (0.40 to 0.25), and cut the ping wait from 90 to 60 seconds. Availability Confidence was committed to 4.2 on the roadmap but didn't ship.
- Leading explanation (not yet confirmed): a missed ping counts the same as saying no, the score never recovers on its own, so responders who missed pings early in 4.2 sank down the list. Vesper, Farlight, The Undertow and Meteor Mite went from about 70–86 pings before 4.2 to 11–17 after. Taken share fell from about 77% a week to 54% in the release week.
- Travel-time estimates are badly off for Vesper (~38 min estimated vs ~6 actual), The Gale and Sgt. Falkirk.
- Open: Marcus's 14 Aug question (was the ranking change meant to apply to responders who'd been turning jobs down?) is unanswered. To do: confirm the loop with Wen Li, and get official weekly numbers and last August's numbers from Ravi to test Priya's seasonal explanation.
