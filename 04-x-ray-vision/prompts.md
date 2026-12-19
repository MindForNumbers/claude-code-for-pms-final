# 04 · X-Ray Vision: prompts

**Context:** You joined Rook two weeks ago as PM on Dispatch.
Release 4.2 shipped on 12 August, just before you arrived, and
landed badly.

Last session you checked what people said against the pings.

At the end of this session, type `wrap up`. Claude Code saves the
prompts you wrote yourself and, below, your main findings from the
code: your group's theory for what is happening to responders, your
answer to Marcus, and your verdict on what the code does to responders.
It then saves your work to GitHub.

---

### 1.

start to piece together a stack rank hypothesis based on data, code, and all the info we've gathered. we need to account for all vantage points. ask me questions until your 99% confident on the work. (we can use any other questions from the various techniques i mentioned besides interviewing feel free to use those too)

### 2.

after the sharable artifact is created, i want you to play the role of each stakeholder using different models (sonnet and opus). i want the stakeholders to debate until they are aligned on my proposed stack ranking and understanding of each hypothesis statement. come back to me once they're done and let me know what/if any changes we should consider.

### 3.

question. how fast we're calls being answered before?

### 4.

* People who say no tap within 40 seconds every time, even back when they had 90. so what does this tell us? is it possible late delievery or even no delievery now

### 5.

My personal opinion is this is a big factor. along with the shorter time window. what are the current hypothesis rankings?

### 6.

explain each hypothesis

### 7.

People who say no tap within 40 seconds every time, even back when they had 90. what hypothesis would this data help?

### 8.

But #8 that data point was before 4.2 so that would actually support it the update enhanced the misses

### 9.

if we proceed with the first hypothesis and revert the 60s time, can we run some kind of modeling around the data that we have to see how it'd change the shape of things?

### 10.

so what are the other close hypothesis based on these findings?

### 11.

Ok, should we model the next hypothesis?

### 12.

Ok, so do we go with that hypothesis. or should we test another?

### 13.

can we test the late arrival hypothesis

### 14.

ok explain top 5 hypothesis ranked

### 15.

I feel like the ping is higher no? we tried the 90 seconds model and we found that it was a actually a factor. because even if 90 seconds if the ping is later or never arrives then it wouldn't matter as much.

---

## What I found

**Lab A, the code:** Our theory for what is happening to responders is the shorter 60-second window plus pings arriving late or never (delivery is a big factor), because people who say no tap within 40 seconds every time, misses only bunch together after 4.2, and even at 90 seconds a ping that never arrives can't be answered.

**Lab B, Marcus's question:** Our answer to Marcus is no, and it isn't what hurt them: 4.2 actually cut how much a responder's history counts (0.40 to 0.25), and only Wen can confirm the intent, because replaying the callouts through the code shows the old weights would have made the four responders worse off. The harm comes from an older rule that counts a miss as a "no" and never recovers.

**Lab C, how the code scores responders:** Our verdict on what the code does to responders is that it treats a missed ping exactly like a "no" and never lets the score recover, so a few early misses after the 60-second cut sank four reliable responders out of their own areas, because the ranking rebuilt from the code reproduces the four losing their home areas, and freezing the scores makes that disappear.
