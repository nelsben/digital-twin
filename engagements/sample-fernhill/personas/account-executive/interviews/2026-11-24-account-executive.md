# Interview notes

> **Fictional.** Fernhill, the interviewee, every buyer company and every figure here are invented. See the [sample README](../../../README.md).

| Item | Value |
|---|---|
| Customer id | fernhill |
| Persona id | account-executive |
| Date | 2026-11-24 |
| Interviewee's role | Account executive (Sam Okafor) |
| Interviewer | Corin Ashby (consultant) |

Write what they said in their words. Questions are in [interview-guide.md](../../../../../partner-kit/plugins/twin-consultant/templates/interview-guide.md).

## Persona answers

### P1. Your role

"I'm an account executive on the sales team. All day I've got HubSpot open, plus my own Google Sheet for the deals I haven't put in HubSpot yet, Gmail, my calendar and Slack. I use Claude in the desktop app. Fernhill bought the laptop, but nobody manages it; it's mine to look after."

### P2. Who you serve

"My buyers, in the end. Day to day it's Rhea, our sales director: she's waiting on my forecast every Thursday."

### P3. A good week

"Every deal in HubSpot and in my sheet says what's really happening, I've moved two or three deals forward, and Rhea doesn't have to ask me anything on Thursday. The jobs: tell me which deals need me each morning, keep the records true after a buyer writes or we meet, get my forecast ready, and follow up after calls. House rules: a next step is a thing with a date, not 'follow up'. And if the buyer didn't say it, it doesn't go in the record."

### P4. How it should sound

"Short. Tell me what changed and what to do about it. No cheerleading."

### P5. Never, and ask first

"Never email a buyer as me. Never change the amount on a deal. Ask me before it changes anything in HubSpot or in my sheet."

### P6. Who you turn to

"Rhea. Anything about price or contract terms goes to her, and she takes the big ones to Maren, our COO."

## Task block

Task id: S1    Task name: Morning deal review: which deals need me today

#### F1. Your tasks

"Every morning, five days a week, about half an hour before my first call. All five of us account executives do it, in our own way. This is the first thing I'd pilot. I want it to tell me each morning which deals need me today and why, with the email or the meeting it comes from, so I spend that first half hour selling instead of reading."

#### F2. What goes in, what comes out

"HubSpot for my deals, the contacts and the last activity. My sheet for the deals that aren't in HubSpot. My mail with the buyers and my calendar. I only look at those. What comes out is a short list for me: the deal, what changed, what to do. It's all confidential: deal values and what buyers write to us."

#### F3. What good looks like

"I keep a doc of pipeline notes for myself. I can show you two good mornings and one bad one. A good one starts with the deal that changed overnight, says what the buyer actually wrote and when, and gives me one thing to do. The bad one is from a deal I lost in the autumn, Gorsehaven Partners: my list had it as 'waiting on legal' for two weeks after their buyer had written that they'd picked someone else. It was right there in my mail. And if there's nothing on a deal, no mail, no meeting, it should say so, not make something up. Rhea is who I'd ask whether a morning list is right."

#### F4. If it goes wrong

"Medium. I chase the wrong deal, and the one that's slipping goes quiet for another week. Ostrander Labs has gone quiet on me since the proposal, and I only half noticed."

#### F5. What starts it

"Me, every morning, my own. Nobody else runs it. Ideally it would be waiting for me when I open the laptop, without me starting it."

#### F6. Who else sees it

"Just me. It stays inside the company."

#### F7. Undo and money

"It's a list; I can ignore it. No money moves."

#### F8. Things written by outsiders

"Yes. The buyers' emails are the main thing it reads."

#### F9. Remembering

"Yes. Remember how I like the list laid out, and the deals I've told it to leave alone."

## Task block

Task id: S2    Task name: Update the deal record after a buyer writes or we meet

#### F1. Your tasks

"About fifteen times a week, five or six minutes each, say six. All five of us. Pilot it with the morning list. I want it to suggest the next step and the close date from what the buyer last said, and make the change in HubSpot or my sheet when I say yes, so Rhea's forecast is right without me spending Friday afternoon cleaning up."

#### F2. What goes in, what comes out

"My mail with the buyer and the meeting on my calendar, which I only read. Then I change the deal in HubSpot, or the row in my sheet: the next step, the close date, sometimes the stage. Confidential, same as the rest."

#### F3. What good looks like

"Rhea's Thursday review notes have three good ones and one bad one she called out. A good update says what the buyer said and the date they said it. The bad one was a close date I pushed a month with nothing from the buyer behind it. Rhea's who I'd ask whether an update is right."

#### F4. If it goes wrong

"Medium. A wrong close date puts a deal in the wrong month of Rhea's forecast. Never move a close date without telling me why."

#### F5. What starts it

"Me, when I've read the mail or come off a call."

#### F6. Who else sees it

"Rhea and the team see HubSpot. My sheet is just mine, but Rhea asks about it."

#### F7. Undo and money

"Yes, it can be undone: HubSpot keeps the old value and I can put it back, and the sheet has its version history. I want to see each change and say yes before it goes in. No money moves; nothing gets billed from it."

#### F8. Things written by outsiders

"Yes. It works from what the buyers wrote."

#### F9. Remembering

"Same as the morning list."

## Task block

Task id: S4    Task name: Follow-up email to the buyer after a call

#### F1. Your tasks

"About six calls a week, twenty minutes on each follow-up. All five of us. Not in the pilot; I write my own mail for now."

#### F2. What goes in, what comes out

"The meeting on my calendar, the thread with the buyer in Gmail and the deal in HubSpot, which I only read. Out comes a draft email to the buyer, in my Gmail drafts, that I check and send myself. Confidential."

#### F3. What good looks like

"I've got two good follow-ups and one I wish I hadn't sent, in my sent mail. Rhea would judge them."

#### F4. If it goes wrong

"High. A wrong price or a promise we can't keep, in front of a buyer. I check every number before I send."

#### F5. What starts it

"Me, after the call."

#### F6. Who else sees it

"The buyer, once I send it."

#### F7. Undo and money

"The draft I can delete; the twin only drafts and I send it myself, always. And yes, it touches money: a follow-up often carries a price or a discount."

#### F8. Things written by outsiders

"Yes, it reads the buyer's side of the thread."

#### F9. Remembering

"Remember how I sign off."

## Features (closing step)

| Feature name (their words) | Why it matters | Task ids |
|---|---|---|
| Keeping the pipeline true | It's where my mornings go, and Rhea's forecast sits on it | S1, S2 |
| Follow-up | Buyers judge us on the follow-up | S4 |

## Open questions

| Question | Owner | Due date |
|---|---|---|
| Sam wants the morning list waiting when he opens the laptop, without starting it. What would run it first thing: a scheduled run on his own machine, or a routine in the cloud? | Idris Kaye | 2026-12-04 |
