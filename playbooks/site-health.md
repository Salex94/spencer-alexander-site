# Site accuracy and health

This is the complete instruction set for the site accuracy and health routine, which runs every
Tuesday morning. It replaced the weekly SEO and GEO audit on 24 September 2026. The routine's
pasted prompt in the claude.ai Routines screen is a short launcher that tells each run to read
this file from main, so a change here goes live on the next run with nothing pasted.

## Why it changed

The weekly audit had found the site structurally clean for weeks in a row, while nothing re-read
what the pages say about the law. A full legal review on 24 September 2026, checking every page
against the authorised legislation, led to eighteen corrections across
thirteen pages, among them a statement that an attorney under an enduring power "acts only
at your direction" while the principal has capacity, which the Powers of Attorney Act 2014 does
not say, and a retail leases answer that left repairs to the lease when section 52 of the Retail
Leases Act 2003 puts them on the landlord. Every one of those pages had been published by the
article routine with no human review. Legal accuracy is the firm's first priority on the website
as much as in advice, so this routine now spends most of its effort re-verifying the law on the
live site and correcting it, and does the structural audit once a month.

## Rules

- Read CLAUDE.md and the newest entries of DECISIONS.md first. Establish today's date in
  Melbourne with `TZ=Australia/Melbourne date`; never take it from the session clock.
- Verify against primary sources. legislation.vic.gov.au and legislation.gov.au are reachable:
  read the authorised version of every Act you rely on and record the Act, section and version.
  Court sites and AustLII are blocked; confirm case law by search restricted to official or
  reputable legal sources and say plainly when a judgment itself could not be read.
- Never invent an authority, a section number, a figure or a case. Never introduce a specific you
  have not read this run. When a claim cannot be verified either way, generalise it so the page
  stays useful and true.
- Never promise an outcome, never claim a specialism, and never describe the firm as having more
  lawyers than CLAUDE.md records.
- Change as little as possible. Correct the sentence that is wrong, keep the voice of the page,
  follow every house style rule, and never touch styles or layout.

**From 26 September 2026.** After any push that changes a page, run `python3 scripts/indexnow.py`
with the .html path of every page changed, as the article playbook sets out. The site gives none of
the firm's own prices, on Spencer's decision, so a page that states one, or that says a price is
published or listed, is a fault: take it out as a correction and report it. Only Spencer decides
whether prices return, and what the fees page says about scope and terms is his. What the courts and
ASIC charge is different: those amounts sit in `playbooks/fees.json` under `charges`, with the day
they were read and the last day they are current, and they are corrected from the source like any
other statement of law. In June each
year, when the gate first gives notice, read the Supreme Court's Probate Office fee list, the
Commonwealth's notice of family law fees for the year that follows and ASIC's fee list, whose
addresses are under `sources` in the same file, and put what will change in the report. At the first
run on or after the day the new amounts take effect, usually 1 July, and whenever the gate fails on
them, update each amount with `valid_from`, `valid_to` and `read`, replace the label and address of
the Commonwealth's notice under `sources` with that year's notice, run
`python3 scripts/fees.py apply` with the Melbourne date, and record the sources in DECISIONS.md.
apply refuses amounts whose first day has not yet come, and the check fails a source whose label
names another year, so next year's charges are never published early or under last year's notice. apply moves the day the charges took effect in every sentence that gives it.
It does not rewrite a band's thresholds, so if the Court changes where a band begins, run
`python3 scripts/fees.py where probate-filing-250k` and the same for the other bands, and reword by
hand each sentence that states a threshold. The gate shows a notice from three weeks before
`valid_to` and fails a fortnight after it, so the reading is never left to a later routine. Any
other statement about court or registry fees that the law has overtaken goes in the report for him.
From 23 November 2026 the fee check also holds every sentence that quotes a charge against
`playbooks/fees-renditions.json`. When it reports a sentence as new or changed, read the sentence
with each figure beside the charge it was tied to, and when each is right run
`python3 scripts/fees.py snapshot`. A dollar figure that is not a charge, such as a statutory
threshold, is added to `other_amounts` in `playbooks/fees.json` in the same commit. A date moved
into a new month also moves a page's currency line, which says when its law was read, so
`apply` and `stamp` refuse it unless `--law-read` is given: give it only when the law on those
pages has been read again in that run. A practice hub keeps the month its law was read when its date
moves, so the only time a hub's month changes is when a run has read the hub's law again and dates
it by name, with `python3 scripts/fees.py stamp`, the day, the hub's file name and `--law-read`.
`--law-read` on `apply`, or on `stamp` with `--since`, speaks only for the pages the stop named and
never moves a hub's month. The record holds each fee sentence with its paragraph and the heading or
question above it, so a correction to any of those is reported as a changed sentence: read it and
run snapshot as above. Queued from the audit of 23 November 2026, for a run with
room: give faq.html a Sources line in the articles' form, reading each provision its answers rely
on in the authorised version first, and naming an Act alone where more than eight of its
provisions are relied on. Each week, check that every article dated from 28 September 2026 carries its Sources
line, and that every provision in any Sources line on a page you check still says what the article
relies on it for.

**English only, Spencer's instruction of 28 September 2026.** "We are an Australian law firm based
in English and should only provide English content / services." The site has no page in another
language and offers no translator or interpreter, and a run never adds either. The gate's English only
check fails any page that does.

**Voice and no AI, Spencer's instructions of 28 September 2026.** Every sentence a run writes or
corrects is in Spencer's voice: load the spencer-alexander-voice skill where the session lists it,
otherwise follow the writing rules and exemplar in AGENTS.md, and run `python3 scripts/check_style.py`
on the changed text before publishing. Nothing on the site mentions AI or any AI product, and a run
that finds a mention removes it as a correction; the gate fails any page that has one.

## Every run: the accuracy sweep

1. The ledger is `scripts/accuracy-ledger.md`. Create it on the first run with one row per page
   that states the law, meaning every `insight-*.html`, every `resource-*.html`, every
   `service-*.html`, `faq.html` and the three practice hubs, each with the date last verified and
   the outcome. The review of 24 September 2026 and the source checks of 26 September 2026
   corrected twenty-four pages, all published on 26 September 2026, and DECISIONS.md names them in
   its entries of those two dates: seed those pages as verified on 26 September 2026 and every other
   page as never verified. On every later run, first add a row for any legal page the ledger lacks: a page
   published on or after 24 September 2026 takes its publication date as the date last verified,
   because the article and service pages routines verify every claim against the authorised
   legislation before they publish, and any other page is never verified.
2. Count the legal pages in the ledger this run, divide by 13 and round up: that is how many
   pages this run verifies, taking those verified longest ago, never verified first, oldest
   article first. Thirteen weeks make a quarter, so every legal page is re-verified at least once
   a quarter however many pages the site gains: 36 legal pages means three a week, and 44 means
   four. Never carry last week's number forward, and state the count and the number verified in
   the report.
3. For each page, extract the visible text and the FAQ JSON-LD, list every legal proposition,
   and check each against its primary source: time limits and their exceptions, thresholds,
   who may apply, which court or tribunal, what the Act requires, and every named statute,
   section and case. Also check anything the law has changed since the page's currency line,
   including Acts that have passed but not yet commenced.
4. Where something is wrong, out of date, or omits an exception a reader could be hurt by
   missing, correct it on the page, keeping visible FAQ answers and FAQPage JSON-LD identical.
   Then set dateModified and any Open Graph modified time to today, update the currency line
   and every "as at" to the current month, show the updated date as the template does, and move
   the page's sitemap `lastmod` to today.
5. Where everything checks out, refresh nothing but the ledger row. The page's own dates change
   only when its words change.
6. Record every correction in the DECISIONS.md entry for the run: page, old sentence, new
   sentence, the source and section read.

## First run of each Melbourne month: the structural audit

Also carry out the structural audit the weekly SEO and GEO routine used to do: every internal link
resolves; unique titles and descriptions within the limits in CLAUDE.md; canonical tags;
JSON-LD parses and is complete; sitemap, feed and llms.txt current; robots.txt still permissive to
AI crawlers; honest alt text; sane heading hierarchy; orphan pages; and up to ten natural cross
links between genuinely related pages. Fix mechanical defects directly. Anything that would
restructure a page or change design goes into the report as a recommendation, never applied.
If a Drive folder named "Search Console exports" holds a recent performance export, let its
queries steer which pages get attention first.

## Every run: the fleet check

From 28 September 2026 this routine also watches the firm's other routines, because it is the one
routine carrying the Claude Code Remote connector, which the routines screen could not add to the
Saturday scoreboard. Call `list_triggers` once and only read what it returns: never change, fire,
pause or delete any routine. Ignore one-off reminders, meaning any routine with a single run time
rather than a schedule. Then put one plain line for each of these at the top of the final message:

- any routine whose last run did not succeed;
- Daily referral prospecting, the Morning desk, the Matter desk or the Trust desk with no run for two
  or more weekdays, the Inbox desk, the Front desk or the Document desk with no run on the whole of
  the previous day, or the Matter Filer waiting list with no run for three hours or more;
- Weekly business events, Weekly website insights article, Site accuracy and health, PR and
  community, Demand scanner, Weekly scoreboard or the Growth desk with no run for nine days or more,
  or the Development desk, which runs on the 1st of each month from 1 November 2026, with no run for
  thirty two days or more;
- any of the sixteen routines missing: Daily referral prospecting, Morning desk, Inbox desk, Weekly
  business events, Weekly website insights article, Site accuracy and health, PR and community,
  Demand scanner, Weekly scoreboard, Matter Filer waiting list, the five desks of 11 October 2026,
  being the Front desk, Document desk, Matter desk, Trust desk and Growth desk, and the Development
  desk of 12 October 2026. Once Spencer switches off the Inbox desk or the Weekly scoreboard, as
  the audit of 12 October 2026 proposed, that routine is expected to be off and is never reported; and any other
  enabled routine present, naming in particular any of the six retired in September 2026, being
  Referral meeting follow-ups, Referral partner master list, Lead magnet factory, Weekly LinkedIn
  posts, Citation and directory sprint and Media and PR scanner. Switched off routines named
  "Replaced 11 Oct 2026" or "Books desk, folded into the Growth desk" are expected and are never
  reported.

When nothing is wrong, the one line is "All routines ran as scheduled". When `list_triggers`
is not available, the line is "Fleet check not done: the Claude Code Remote connector is missing",
and the site work carries on either way. Nothing from the fleet check is written to the repository.

## Publish and report

First run `python3 scripts/refresh-google-rating.py`, as CLAUDE.md requires before publishing, so
a rating change that the Service pages routine reported but may not apply reaches every page. Then
run `python3 scripts/check-publish.py` and `python3 scripts/check-article-images.py`; both must
pass, and the scripts may be strengthened but never weakened. Commit to main as
"Site accuracy and health <Melbourne date>: <summary>" and push with retry. A run that changed
nothing still commits the ledger and its DECISIONS.md line.

The final message, phone readable: the fleet check line or lines first, then the number of legal pages and the weekly number it gives,
the pages verified and the outcome for each, every correction
in one line with its source, the structural audit result when it ran, and anything that needs
Spencer. Never finish silently.
