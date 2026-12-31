# The Tuesday accuracy and health run

This is the whole of the instructions for the weekly routine that keeps the law on the site right and the site sound. Its
pasted prompt is a short launcher that reads this file from `main`, so a change here holds from the next run with nothing
pasted. It was rewritten on 31 December 2026 for the new design, and the rules are the ones that stood before.

## Why it exists

Legal accuracy is the firm's first priority on the site, as much as in its advice. The full review of 24 September 2026 found
statements on thirteen pages that the Acts do not support, every one of them published with no person reading it first. Most
were not inventions. They were short sentences that had lost a condition. This run reads the pages against the Acts, a few
each week, so that every page is read at least once a quarter for as long as the site stands.

## Rules

- Read `CLAUDE.md` and the newest entries of `DECISIONS.md` first. Today is Melbourne's day, from
  `TZ=Australia/Melbourne date`.
- Read the authorised version of every Act relied on, on `legislation.vic.gov.au` or `legislation.gov.au`, and record the
  Act, the section and the version. What a court or an agency publishes is confirmed by search restricted to its own site
  where the site itself refuses reading. Say plainly what could not be read.
- Never bring in a statement, a section number or a figure that was not read in this run. What cannot be settled either way is
  made general, so that the page stays true and still useful.
- Change as little as possible: the sentence that is wrong, in the voice of the page. Never the design or the layout.
- Every sentence written is in Spencer's voice, through the spencer-alexander-voice skill where the session lists it and
  `AGENTS.md` where it does not, and passes `python3 scripts/check_style.py`.

## 1. Read the law again

1. The ledger is `scripts/accuracy-ledger.md`, one row for each page that states the law: the front page, every article,
   checklist and service page, the three practice pages, the questions page, the fees page and the privacy page. Add a row for
   any that is missing. An article
   takes the day it was published as its last reading, because the Monday routine reads every provision before it publishes.
2. Count the rows, divide by thirteen and round up. That is how many pages this run reads, taking those read longest ago, the
   oldest article first. Say both numbers in the report.
3. For each page list every statement of law in its words and its markup, and read each against its Act: every time limit and
   its exceptions, every limb of every test, who may apply, which court or tribunal, every figure, and every only, always,
   cannot, must and never. Look too for what has changed since the page was last read, including Acts that have passed and are
   not yet in force. A service page has its statements listed for this in its claims register, beside its content file.
4. Where something is wrong, out of date or missing an exception that could hurt a reader, correct it. A practice or service
   page is corrected in its content file in `playbooks/service-content/` and built again, never on the page. Anywhere else the
   visible words and the markup are changed together. The claims register is corrected the same day.
5. Then move the page's dates with `python3 scripts/fees.py stamp YYYY-MM-DD the-page.html --law-read`, which is right here
   because the page's law has just been read. For a practice or service page the same command moves the dates in its content
   file and builds it again.
6. Put the day and the outcome in the page's row of the ledger either way, because the gate holds a service page's month to that
   row. Where everything is right, change nothing else: a page's dates move only when its words do. Where an article's words
   changed, give its `wordCount` the figure the gate names.
7. Record each correction in `DECISIONS.md`: the page, the old sentence, the new one, and the source.

## 2. What the courts and ASIC charge

Those amounts stand in `playbooks/fees.json` under `charges`, with the day they were read and the last day they hold. The gate
warns three weeks before that day and fails a fortnight after it.

In June, when the warning first shows, read the Supreme Court's Probate Office fee list, the Commonwealth's notice of family
law fees for the coming year and ASIC's fee list, whose addresses are under `sources`, and put what will change in the report.
At the first run on or after the day the new amounts begin, usually 1 July, change each amount with `valid_from`, `valid_to`
and `read`, replace the label and the address of any source named for its year, and run `python3 scripts/fees.py apply` with
the Melbourne date. It moves the amounts and their day through every page. The first time, it stops and names the articles that
quote a charge, because each one's closing line says in which month its law was read. Read the law on each of those as section 1
sets out, put the day in its row of the ledger, and run the same command with `--law-read`. It does not move a threshold, so where the Court
changes where a band begins, find each sentence with `python3 scripts/fees.py where probate-filing-250k` and its sisters, and
reword it by hand. Read what the check then prints, and run `python3 scripts/fees.py snapshot`.

The firm's own prices are different. The site gives none, so one that appears on a page is a fault: take it out and report it.

## 3. The structure, on the first run of each month

Every link and picture resolves. Titles and descriptions are within their limits and no two are alike. Canonical addresses,
the markup, the sitemap, the feed and `llms.txt` agree with the pages. `robots.txt` still welcomes every crawler. No page has
been left without a link to it. Up to ten links are added between pages that truly bear on each other, on words they already
carry. Mechanical faults are mended. Anything that would change a page's shape goes in the report for Spencer.

Look at the front page, one practice page, one service page, one article and the contact page at 390 and at 1440 pixels wide,
because a gate cannot see a page that looks wrong.

If the Drive folder Search Console exports holds a recent export, let the searches in it say which pages come first.

## 4. The other routines

This routine carries the connector that can see the others. Call `list_triggers` once and only read it: never change, start,
stop or delete anything, and put nothing it says into this repository. Report any routine that is switched on whose last run
did not succeed, or that has not run for more than twice its usual interval. The three website routines and the Matter Filer
waiting list are the ones to expect. Most of the others were switched off or removed on Spencer's decision, so none is ever
reported as missing. Leave out one-off reminders altogether, and never repeat what one says. When all is well the line is All
routines ran as scheduled. When the connector is not there, say so in one line and carry on.

## 5. Publish and report

Run `python3 scripts/refresh-google-rating.py`, then `python3 scripts/check-publish.py` and
`python3 scripts/check-article-images.py`. Both checks must pass, and neither is ever weakened. Commit to `main` as Site
accuracy and health, the Melbourne date and a summary, push, and pull with rebase and try again if `main` has moved. Then run
`python3 scripts/indexnow.py` with the `.html` path of every page that changed. A run that changed nothing still commits the
ledger and its line in `DECISIONS.md`.

The last message is for a phone: the routines in one line, the number of pages in the ledger and the number read, each page
with its outcome, each correction in a line with its source, what the structure check found when it ran, and anything that
needs Spencer. Never finish silently.
