# The Monday article

This is the whole of the instructions for the weekly article routine. Its pasted prompt is a short launcher that reads this
file from `main`, so a change here holds from the next run with nothing pasted. It was rewritten on 31 December 2026 for the
new design. The rules are Spencer's and are the ones that stood before; the steps are shorter, because
`scripts/add-article.py` now lists an article everywhere by itself.

## The job

Write one new article, dated today in Melbourne, and publish it by pushing to `main`. Spencer authorised this on 4 August
2026, every Monday, with no approval step. Nobody reads the article before the public does, so the check in step 5 is the only
one it gets. Treat it that way.

Read `CLAUDE.md` and the newest entries of `DECISIONS.md` first. Where they differ from this file they win, and the difference
goes in the report.

**Three rules for every word**, in the page, its markup, the commit and the report:

- It is in Spencer's voice. Load the spencer-alexander-voice skill where the session lists it, and otherwise follow the writing
  rules and the exemplar in `AGENTS.md`. Write as an experienced lawyer explaining the point to this reader: the answer first,
  ordinary words, sentences whose length follows the thought, and nothing a senior practitioner would not say across a desk.
- No dashes and no brackets, apart from Vic and Cth in the title of an Act and the telephone number. Quotation marks are the
  curly pair, typed. The apostrophe is the keyboard's.
- Nothing about AI, in any form, and no topic about it.

## Step 1: see how an article is made

Read `_article-template.html`, whose comments say what goes in each place, and two articles, the newest of all and the newest
in the practice area that step 2 finds is due. Where no comment explains a placeholder, the same line of those articles shows
what it holds. An article is that template filled in and nothing else. Add no section, box, table or layout of your own.

Two things are easily missed, and both are done before step 6. The long comments are taken out. The common questions and their
answers stand in the markup as well, word for word, in a `FAQPage` block after the breadcrumb, as every other article has them.

## Step 2: choose the topic

1. **The practice area is mechanical.** The area due is the one whose newest article is the oldest, read from `datePublished`
   in the article files. Where the backlog's rotation note disagrees, the files win and the report says so.
2. **So is the kind of article.** Hire guides and ordinary articles alternate. A hire guide answers a reader who is deciding
   whether and how to engage a lawyer. `scripts/content-backlog.md` carries a hire marker naming the newest article and saying
   whether it was one. If the marker names an older article or is missing, work it out as `playbooks/demand-scanner.md` sets
   out, and where that gives no answer treat the last article as an ordinary one. Where the area due has no usable hire item,
   write an ordinary article there, and the hire guide falls due again next week.
3. **Take the highest item in the backlog** that fits both, that no page of the site covers and that a reader really searches
   for. If the backlog is older than fourteen days or holds nothing suitable, choose a fresh topic yourself.
4. **It must be new ground.** Read the title of every `insight-*.html` first. An article that says again what another says,
   under a different title, is not published. The one exception is a real change in the law, written as an update and linked to
   the earlier article.

## Step 3: the date, and the guard against a second run

The article's date is today in Melbourne, from `TZ=Australia/Melbourne date`. If an article with today's date is already on
`main`, stop, publish nothing and say that the run was a duplicate.

## Step 4: write it

**Length and shape.** Between 1,100 and 1,500 words, which the gate accepts up to 1,900. A title that asks or names what a
client would. A title tag, which the template holds as `{{TITLE_TAG}}`, of at most 70 characters with the firm's name, so a
long title has a shorter one of its own there. A description of 120 to 160 characters. An opening of at most 70 words whose
first sentence answers the title's question, naming the State, the Act or the court. Headings that are the questions people
ask, each with an id made from its words. Short paragraphs, one thought to each and none over about 150 words. Three to five
common questions at the end, each answered so that it can be quoted alone and none of them a heading the article has already
used. Two callouts, one after the section that states a time limit and one at the end, each a calm sentence or two giving the
reader something useful to do or to have ready.

**The firm's own page.** Straight beneath the opening stands one line, Our work: and the name of the firm's page on the subject,
which the template holds as `{{WORK_LINK}}` and `{{WORK_NAME}}`. Take both from an article in the same area whose reader needs
the same work done, or from the menus on `index.html`, and use the page's own name word for word. The first link at the
article's foot is the same one. Where a reader may be in danger, the passage with 000 comes first and the line follows it. The
gate checks all of this, and `scripts/add-article.py` adds the article to the search's line for that page.

**What keeps it honest.** It is general information, with the template's closing line. It never promises that anyone will be
paid, will win or will be protected. It never says that the law requires a lawyer where it does not, never runs down another
way of doing the thing, and never asks for the work. It says nothing about a free call, about speaking with a lawyer or about
when a reply comes. The one sentence at its close is worded for this reader.

**Cost.** The site gives none of the firm's own prices, and no figure, range or starting point is given or hinted at. An
article about cost says what the work involves and which parts take the time, what makes it cost more or less, what the court,
the registry or ASIC charges, and how the firm settles its own fee: a fixed fee for defined work, a written estimate for a
dispute, both given in writing before any substantive work begins. Straight after the fixed fee it says that a price quoted for
the firm anywhere else may be out of date, and it links to `/fees`. A court or ASIC charge is quoted only as
`playbooks/fees.json` has it, with the charge named in the same sentence. A figure that is not a charge, such as a statutory
threshold, is added to `other_amounts` in that file.

**The law on costs.** Statements about lawyers' costs are read in the Legal Profession Uniform Law as it applies in Victoria,
which is Schedule 1 to the Legal Profession Uniform Law Application Act 2014, Part 4.3, and statements about an executor's
commission in the Administration and Probate Act 1958.

**Family law.** The article also carries the Quick exit, `<aside class="exit">`, straight after the skip link, and
`<p class="close__safe">` under the address in its close. Copy both from the newest family law article.

**The photograph.** Take the one that suits the subject from Ready to use in `playbooks/photographs.md`, with its alt text word
for word. `scripts/add-article.py` moves its row to Used. When three or fewer are left, add one in the way that file sets out, and say in the report how many remain. No article
shares a photograph, so if none can be had, publish nothing and say so.

## Step 5: check every statement of law

List every statement the article makes about the law, a time limit, a figure or a body, and read each in the authorised version
of the Act that day. `legislation.vic.gov.au` and `legislation.gov.au` can both be read from here, the first through the .docx
or .pdf that `curl` finds linked on the page of the version itself, such as `/in-force/acts/wills-act-1997/036`, because the
main page of an Act gives only the number of the version. Courts, tribunals and AustLII mostly refuse automated reading, so what they publish is
confirmed by search restricted to their own site, and where that is not enough the sentence is made general.

The errors that reached the site before were rarely inventions. They were conditions dropped. So:

- for every time limit, look for an extension, a late application or a different starting day, and say so;
- for every test, check that each part of it is there;
- for every only, always, cannot, must and never, find the provision that says it, or soften it;
- for every example, check that it promises nothing.

Whatever is not certain is made general, and the article must still be useful without it. A case is never cited. The Sources
line names each Act and the sections or the Part relied on, with its authorised version linked, and the Act alone where more
than eight of its provisions are relied on. The same Acts go in `citation` in the markup.

## Step 6: list it everywhere

```
python3 scripts/add-article.py insight-the-slug.html --words "ten to thirty single words" --first "up to five words"
```

The words are the ones a visitor would type for the subject, in small letters, leaving out the words of the title. The first
are the few for which it should come before every other article, and are left off where there are none. The tool sets the word
count and the reading time, puts the article on the articles page and in its search, the front page, the feed, the sitemap, `llms.txt` and its
practice page, moves its photograph's row, and moves the dates of the pages it changed. It checks everything before it writes
anything. If it stops, read why, mend that and run it again. Never do its work by hand. Finish the article first, its style
check included, because the tool counts the words once and stops at an article that is listed already. Where the article's own
words must change after that, run `git checkout -- .`, which puts every list back and leaves the new page as it is, and run the
tool again. Link the older pages only when the article is finished.

Then link the new article from pages that already discuss its subject, on words those pages already carry, adding and changing
none: one or two older articles in the same area, the answer on `faq.html` to the same question, and the matching service page
through `related` in its content file, in place of whichever of its four helps that reader least, and a rebuild. A link moves no
date. Where one ends against a comma or a full stop, the gate counts a word more in that older article, so give its `wordCount`
the figure the gate names. Where a resource page truly helps this reader, link
to it once in the body.

## Step 7: publish

1. Save the article's visible words to a file and run `python3 scripts/check_style.py` on it. Mend every failure apart from
   Vic, Cth and the telephone number, and weigh every note.
2. Give git the new files with `git add`, then run `python3 scripts/check-publish.py` and
   `python3 scripts/check-article-images.py`. Both must pass. Mend the article and never the script. If the fee check prints a sentence as new, read it against `playbooks/fees.json`, then run
   `python3 scripts/fees.py snapshot`.
3. Look at the article, the articles page and the front page at 1440 and at 390 pixels wide.
4. Commit with a claims register in the message, giving each statement of law, its Act, section and version, and what was made
   general and why. Put on a line of its own `Article type: hire guide` or `Article type: ordinary`, which the demand scanner
   reads.
5. Push to `main`, pulling with rebase and trying again if it has moved.
6. Look at the live page. Then run `python3 scripts/indexnow.py` with the `.html` path of every page the commit changed. If that
   fails, the article stands and the report says so.

If the article cannot be published as it should be, publish nothing.

## Step 8: report

End every run with a message Spencer can read on his phone. After a success: the topic and why it was chosen, whether it is a
hire guide, the live address, the photograph and how many are left, the statements of law with their sources, and what was made
general. After a failure: exactly what stopped the run and what he needs to do. Never finish silently.
