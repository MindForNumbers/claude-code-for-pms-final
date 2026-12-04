# 02 · Super Hearing: prompts

**Context:** You joined Rook two weeks ago as PM on Dispatch.
Release 4.2 shipped on 12 August, just before you arrived, and
landed badly. Last session you built a context file and met the
company.

You still do not know what actually went wrong.

At the end of this session, type `wrap up`. Claude Code saves the
prompts you wrote yourself and, below, your main findings from what you
read in the qualitative data: the interviews, the tickets and the
comparison of the two. It then saves your work to GitHub.

---

### 1.

read all four interviews only and

### 2.

Thank you for that. Please add an exec summary & TLDR. Also, it would be helpful for tables or any other visualizations to help extract high value signals etc.

### 3.

now read the support tickets in rook-database. Call describe_table on support_tickets, then run_query. Use the same framework as we did for the interviews.

### 4.

make the above output in a document i can reference use same frameworks as the others. It will be a reference doc

---

## What I found

**Lab A, the interviews:** Based on the interviews, the trouble with 4.2 is that pings vanish before responders can physically answer, and some responders have gone quiet while others are swamped, with handlers unable to see why.

**Lab B, the tickets:** Based on the tickets, here is what we found: complaints tripled from release day (about 8 to 28 a week); "gone before I could answer" came first (13 tickets from 12 Aug), then four responders went almost silent (30 tickets from 17 Aug), and none of the 45 has been answered.

**Lab C, both piles:** The trouble with 4.2 is that pings vanish before responders can answer and some responders then go almost silent; tickets show the scale and timing, interviews show the mechanics, and only together do they show it reaches responders with no tickets at all (Vesper, Meteor Mite) and that some got busier (The Gale).
