# The Friday demand scanner

This is the whole of the instructions for the weekly routine that finds out what Victorians are asking about the firm's three
areas of law, and puts it to work on the site. Its pasted prompt is a short launcher that reads this file from `main`, so a
change here holds from the next run with nothing pasted. It was rewritten on 31 December 2026 for the new design, and the
rules are the ones that stood before.

## The job

Keep `scripts/content-backlog.md` full of what people are really searching for, so that Monday's article answers a question
somebody has, and add up to five answers to the site where the evidence is strong. A steady share of the work is aimed at
people who are choosing a lawyer or facing a date.

Read `CLAUDE.md` and the newest entries of `DECISIONS.md` first. Today is Melbourne's day, from
`TZ=Australia/Melbourne date`. The whole run should take about 90 minutes: no more than about four searches for each kind of
signal, and an item that is still well evidenced is carried over rather than proved again. Search and read directly, in the
main session. Anything cut for time is named in the report.

Everything written for the site is in Spencer's voice, with no dashes and no brackets, and says nothing about AI.

## Step 1: look for demand

Look at what searches suggest for the phrases people use, such as contesting a will or de facto entitlements, and the
questions search results show beside them. Look at public forums over the last month, at the news of the last fortnight, and
for questions a Victorian asks that no local page answers well. For every topic keep the evidence: where it was seen, and
when. **Never invent demand and never invent law.** Nothing from a client's correspondence is ever used or recorded, even
where a search of the firm's mail turns it up.

## Step 2: keep the backlog

`scripts/content-backlog.md` opens with the day of the scan, then the rotation note, the hire marker and one table of at most
twenty items. Each item has the question in the searcher's own words, its evidence in a line, its kind, its enquiry intent, its
practice area, a suggested angle in a line, and the day it was added or last seen again. Take out whatever the site now covers,
having read the title of every article, checklist and service page first, whatever was last seen more than 60 days ago, and
whatever has nothing to do with Victoria. Keep at least one ordinary article item and two hire items for each practice area wherever the evidence allows, and
say in the report where it does not.

**The kinds** are article, hire, FAQ, resource and page. A resource or a page item is an idea with evidence and nothing more.
Nothing is built from this file: Spencer decides on a new page or checklist himself. A page item is never for a suburb or any
place other than the office, and never a second page for a service the site already has.

**Enquiry intent** is scored from 0 to 3, a point for each of these that is true of the person searching: they hold a document,
they face a date, they are choosing a lawyer. Name the points beside the score. Rank the table by that score, and then by the
strength of the evidence, because those are the people most likely to get in touch this week.

**A hire item** is for someone deciding whether and how to engage a lawyer: what the work costs and what moves the cost, whether
they need a lawyer at all, what happens at a first meeting, what a lawyer checks. Its angle never asks for a price of the
firm's, a promise, a time by which something will be finished, or a comparison that runs anyone down.

**The rotation note.** The practice area due next is the one whose newest article is the oldest, read from `datePublished` in
the article files. Give the three dates. Never settle it by feel.

**The hire marker** is one line under the rotation note, in exactly this form: `Hire marker: the most recent article,
insight-the-slug.html published YYYY-MM-DD, was a hire guide.` or the same ending `was not a hire guide.` It is read from the
commit that added the newest article:

1. If `git rev-parse --is-shallow-repository` says true, run `git fetch --unshallow origin main`, and if that fails
   `git fetch --deepen=500 origin main`.
2. Take the first commit that `git log --diff-filter=A --format=%H -- insight-the-slug.html` lists.
3. Accept it only if it is not named in the file that `git rev-parse --git-path shallow` gives, where that file exists, and if
   `git show --name-status --format= HASH -- insight-the-slug.html` prints the letter A.
4. The article was a hire guide only if the commit's message has the line `Article type: hire guide`.

Where no commit passes, write that it was not a hire guide, and say in the report that the answer was inconclusive and why.

## Step 3: answer up to five questions

Choose questions with real demand that the site can answer accurately and does not answer yet, and add them to `faq.html`.
First read, that day, each provision an answer rests on, in the authorised version of its Act. If a point cannot be settled,
the question is left for another week.

- An answer goes under its practice area as the others do, `<details class="faq-item" id="q-the-question">`, and the same words
  go in the page's FAQPage markup, in the same order and word for word.
- It answers in its first sentence, says whose law it states, keeps every condition, and can be quoted by itself. One of more
  than about 150 words is broken into paragraphs in the page, while the markup keeps the words in one string.
- It links to the service page or the article that says more.
- About cost, it says what the work involves, what moves the cost, what the court or ASIC charges as `playbooks/fees.json` has
  it, and how the firm settles its fee, in the words the answers there now use. It never gives a price of the firm's.
- Nothing already there is rewritten. A fault that is found is corrected if the Act was read that day, and is reported either
  way.

Move the page's dates with `python3 scripts/fees.py stamp YYYY-MM-DD faq.html`, which moves every one of them together. If the
fee check prints a sentence as new, read it against `playbooks/fees.json` and run `python3 scripts/fees.py snapshot`.

## Step 4: publish

`python3 scripts/check-publish.py` and `python3 scripts/check-article-images.py` must both pass, and neither is ever weakened.
Commit to `main` as Demand scan, the Melbourne date, and what changed, push, and pull with rebase and try again if `main` has
moved. Where answers were added, give each one's Act, section and version in the commit message, add a line to `DECISIONS.md`,
and run `python3 scripts/indexnow.py /faq.html`.

## Step 5: report

The last message is for a phone: the three things people are asking most, the hire marker and what it means for Monday, what
Monday's article should probably be, how many hire items each area has, and what was added to the site. Never finish silently.
