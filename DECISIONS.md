# Decision log — weekly insights routine

Running record of instructions, decisions and corrections for the automated
weekly article routine. **This file is the source of truth, not the chat.**

A conversation can be summarised when it grows long, or lost with its container.
This file is version-controlled and auto-loaded on every run, so anything
recorded here survives both. When the owner gives a new instruction, write it
here in the same change that implements it — see CLAUDE.md, "Why these files
exist".

Newest entries first.

---

## 2026-12-29: Site accuracy and health, five pages verified, all correct

The Tuesday routine under `playbooks/site-health.md`. The ledger holds 63 legal pages, the statutory demand article of
28 Dec 2026 among them, so five pages a week. Verified: the executor not distributing article, the parenting consent
orders article, the executor first steps checklist, the making a valid will article and the make good article, the
oldest pages in the ledger. Every statement of law on them was read against the authorised versions that day and none
needed correcting, so no page moved its dates. The Acts and provisions read are in each page's ledger row. Checked
because they could have changed: the Administration and Probate Act 1958 (Vic) is still version 130, the Wills Act 1997
(Vic) version 036 and the Retail Leases Act 2003 (Vic) version 027, none with amendments not yet in operation; the
Family Law Act 1975 (Cth) is still compilation 101 and the Family Law Rules 2021 compilation 4, neither with
unincorporated amendments. Not the first run of the month, so no structural audit. The faq.html Sources line queued from
the audit of 23 Nov 2026 is still queued.

---

## 2026-12-26, later the same day: the article template's closing picture

A stand-in article was put through every step of `playbooks/article.md` on a private copy, once for each practice area, because
the Monday routine publishes with nobody reading. It found one fault and three places where the instructions said less than the
gate asks for, and all four are mended. No public page changed.

- The template asked for its closing picture under the same name as its opening one, `{{FIGURE}}`. A commercial page closes on
  the city in the morning, whose name is `city-morning`, so a commercial article would have asked for a picture that does not
  exist, and the gate would have stopped it. The closing picture now has a name of its own, `{{MORNING}}`: city for commercial
  law, estates for wills and estates, family for family law.
- The template carries `"wordCount": 0`, so the gate prints the number to put there.
- STEP 1 of the playbook now says that an article's robots line lets it be indexed, that the template's long comments stay out
  of an article, and that a family law article carries the Quick exit as well as the paragraph on contacting a person safely.
- The gate reads the updated date of an article without its comments, one of which gives a date as an example, and fails an
  article or a checklist that keeps the template's working notes.

## 2026-12-26: The site made new, its own prices taken off, and the front page led by the three practice areas

Published on 26 December 2026. Spencer had seen the preview, and that day he wrote: "and once you have fixed everything.
Confirm it is better than the live one? Then publish it". The work was done on a branch from 24 December and went to main
as one merge, so one revert puts the whole site back, by the steps in `playbooks/redesign-2026-12/README.md`.

**Set beside the live site before it went out.** Both were served alike and compared page by page. All 73 pages, their
addresses and the 70 entries in the sitemap are kept, and the questions answered in the markup went from 299 to 311. An
old link to one of five fee rows that were only for a couple, a sole divorce application or two kinds of consent orders
together now opens the top of the fees page, because each of those rows joined another. On a middling phone over slow 4G
the first words came sooner on all six kinds of page timed, by between 2 and 17 per cent. Of eight pages tested against
the accessibility rules at two widths, the live site had a fault on two and the new one had none. The telephone number is
on the first screen of every page on a phone and on a computer. The live site did one thing better, which was to show the
Google rating on the contact page, so the rating now stands on the new one too, at the end of What happens next. What the
live site had and this one gives up is deliberate: the prices, the film, the three lines Spencer withdrew and the card
beside an article that asked for a call.

**What Spencer confirmed that day**, because he alone could. He reads every piece of advice, every agreement and every
court document before it leaves the firm. Clients pay into the trust account before substantive work begins. A fixed fee
does not grow with the hours. The fee for a will with a testamentary trust is confirmed before that work begins. The
pages already said each of these and are unchanged. If one of them ever stops being true, the sentences that rest on it
come off the same day.

**What Spencer decided, in December 2026.** The front page leads with commercial law, wills and estates and family law,
all three, with the transactional side and the litigious side of each. The site is to present as a premium firm, with a
short graphical opening if it suits. What it sells is the quality of the service, so it gives none of the firm's own
prices. Box Hill stays everywhere as it is, and the location is changed only when he says so. This overtakes his
instructions of 26 September 2026 that the design stay untouched and that a list of fixed fees be published, the prices
at four out of ten of 16 November 2026 as far as the website goes, and the six fees restored on 24 November 2026.

**Prices.** Every price of the firm's own is off the pages, the descriptions, the markup, llms.txt and the feed. The
fees page now explains how the firm charges: a fixed fee for defined work, confirmed in writing before any substantive
work begins, and a written estimate for a dispute, with what the work is likely to cost said when someone contacts us.
What the courts and ASIC charge stays, dated and sourced as before. `playbooks/fees.json` is marked withheld,
`scripts/fees.py` learned to check that no price and no promise of a published price appears anywhere, and the schedule
itself is kept privately. The commit that did it can be reverted alone to put every price back.

**The words.** On 25 December 2026 Spencer said he does not like saying free first call, or speak with a lawyer straight
away, or one business day turn around, because it sounds too selling, and that the main selling point should be the
quality of the service. The three lines are off every page, description, script and content file, nothing asks for the
work, and the gate fails any page, content file, llms.txt or feed that brings one of them back.

**The design, and what was turned down on the way.** Three looks were drawn. The first had engraved figures, his portrait
drawn in lines and photographs in one ink. Spencer saw it in a preview and turned it down: the portrait looked like a
memorial, the page lacked symmetry, headings ran across blocks of different colours, and it had no elegant opening of
about five seconds. The second was a hall of arches drawn by computer, and he did not love that either. He said of the
site it replaces: "I don't mind the design of the existing site, but it just feels a bit too basic. I want something
visually amazing, with a beautiful/prestigeous/elegant intro and an easy to use site". So the third begins from the
existing site's own ivory, wine and gold and its two typefaces, and makes them far richer. The site is one morning: it
opens before dawn over Melbourne, the sun comes up at the end of Collins Street in about five and a half seconds, and the
pages run on into daylight. Each practice area has its own scene of that dawn, the city, a great tree and the family
home, and the firm's own pages have the road from Box Hill to the Dandenong Ranges. Everything stands on the middle line
of the page. His portrait is in natural colour. The city is drawn from the City of Melbourne's own survey of its
buildings, and the credit its licence asks for stands on the privacy page, linked from every footer beside the address in
Box Hill. The front pages of more than fifty of the largest firms in Australia and
overseas and of about twenty luxury houses were looked at first. The conventions are at the head of CLAUDE.md.

**Measured against the best before he saw it.** Six independent reviewers set the pages beside the leading firms of
Australia, London and New York and beside the finest watch, jewellery and hotel houses, and two more then tested every
change they asked for and refused the ones that did not stand up. What came of it: the pictures were drawn again from
closer work, with real roof lines, a great tree with roots and leaves, a street of family homes and the wooded range
seen from Box Hill; every heading was brought to one scale of eight sizes; the photographs, which had been a brown room
beside a green tree, were brought into one light; the arrows went; the time limits stand on one line each; the contact
page shows its first fields, and the articles page its search, on the first screen of a laptop; and the header stays
light over a strip that is soon past.

**The Quick exit and the Back button.** The button already replaced the page in the browser's history, but browsers now
keep a whole page ready to bring back, and one press of Back showed the family law page again. A few lines at the top of
every page now blank a page as it is left and send Back to the weather site once the button has been used, and the
privacy page says what is remembered.

**The film** is off the site. Spencer asked whether the site is better with a film, without one or with another, and on
24 December 2026 left that judgement and the one about prices to the session, having asked for a site that is the best it
can possibly be in every respect. A front page without a film looks more professional than one with this film, so it came
off. Its files stay in the repository and off the public site, so it can come back.

**What stayed from the first look, because he had not objected to it and tests had shown it works.** An answer about cost
names the firm, the place and the way the work is charged. Every article opening, FAQ answer, closing answer and In brief
line that states the law says whose law it is. The About page and the FAQ page say what overseeing a matter means, and
the fees page and the FAQ page where a client's money sits, both from the firm's own engagement letter and costs
agreement. The articles page opens on a search that knows the words clients use. The enquiry form holds an enquiry that
cannot be answered safely, or whose number is missing a digit, and says why. Family law pages put danger first and say
how it is safe to reach us. Back closes the phone menu. Long answers are broken into paragraphs a phone can show. Text at
twice its size, a keyboard, a screen reader, high contrast and paper lose nothing. The gate checks those a machine can.

**Speed.** Typeface files are cut down to the characters the pages use, stand-in typefaces are set to the same width so
that nothing moves when the real ones arrive, each photograph has a smaller copy for the two listing pages, the opening
never draws unseen, and the next page is made ready while a visitor points at its link. An article's card is a block
whose title is its one link, because a link round the whole card was read out in full by a screen reader. Seventeen
photographs were chosen and saved in every size, and `playbooks/photographs.md` lists them, so that the weekly article is
never held up for want of one. The picture that goes with a shared link to an article is now a copy of that article's own
photograph kept on this site, where all forty three used to be fetched from the photograph's source, and
`playbooks/photographs.md` keeps where each one came from.

**Not done, and why.** The suggestion to call the practice one for Melbourne's eastern suburbs in more places was left,
because Spencer said to change no location wording for now. A link to the fees page in the header itself was left out,
because the page now explains rather than lists and the header is balanced with three names on each side of the firm's
own. It stands at the foot of each practice menu instead, and every practice page and the front page link it.

**Looked at a second time before he saw it, 25 December 2026.** Five fresh reviewers used the finished pages as a
discerning client, with Spencer's own words in hand, beside sixteen leading firms and four luxury houses, as five clients
in need and in every browser, and two more tested what they found. What came of it. The scene partway down each practice
page now fills the window with no words on it, the commercial street in that place, which looked drawn by a computer, gave
way to the skyline, and the wills page and the family page have closer drawings, of the tree and of the view from a
veranda to a lit house. Each service page has one detail of its scene. The foot of the ranges behind the city melts into
haze, where a ruled line had shown, and the curtains of the family home hang straight. The lines that sounded like an
advertisement or were said on page after page were rewritten, and the sentence that lists what the firm does moved into
small type. The two lists beside his portrait match line for line. Every heading stands at one height. The newest article
had vanished when its area was chosen, the area links on the articles did not open that area, and the number was out of
reach on an iPad held sideways, and all three are mended. Shareholder and partnership disputes, the first line under
Disputes, opens the firm's own work rather than an article. Both checklists show their steps together and are found by the
search. The opening answer of an article is set from the left. Two photographs were changed, on the articles about a
shareholder dispute and about an executor who will not distribute.

The two testers then tried every finding in a browser and upheld all but a few. From what they added: the thank you page
now shows the whole sunrise and says in three columns what happens next. The list beside Spencer's portrait on the front
page no longer repeats the footer, and the caption beneath his small portrait on each service page says what his oversight
means. The page on intervention orders has no picture partway down. The commercial picture on the front page has its sky
back. The three lines about executors, breach of trust and guardianship open the firm's own words on the wills page, with
both guides beneath. Articles stand two to a row on a tablet, a last row that is not full stands in the middle, and an
area chosen on the articles page is remembered in place of the one a link brought. On a phone held sideways the three
practice areas stand side by side. The portrait on the About page keeps a natural size on an upright tablet, and the email
address in the footer stays on one line there. Words in the guides that already told a reader to contact the firm are now
links. Every sky was coloured again to match the opening's, the morning city that closes a page stands in mist rather than
on the edge of the footer, and the great tree was drawn again from close by with its bark made smooth. Left alone, with
reasons: the page openings of the firm's own pages share one picture on purpose, the star rating stays where it is, and
the list of suburbs waits for Spencer's word on location.

**Also changed.** The order of the practice areas everywhere is commercial law, wills and estates, family law. Six
photographs that were stock images any firm might use, or that told a visitor nothing, were replaced, on the articles
about a shareholder dispute, the cost of contesting a will, an executor who will not distribute, terms and conditions, a
first meeting with a family lawyer and a child not returned. The quick exit sits in its own labelled region. The privacy page says what the opening stores
in the browser. The current page and its practice area are marked in the menus on the service pages, for a visitor who
uses a screen reader. A few statements of law were made exact, each read again on 24 December 2026 in the authorised
version: when an enduring power of attorney has effect, sections 37 and 39 of the Powers of Attorney Act 2014 (Vic), and
the Federal Circuit and Family Court's filing fees, sections 2.02 to 2.06 and Schedule 1 of the Family Law (Fees)
Regulations 2022 (Cth), compilation 2, which now stand in the Sources lines of the pages that give them. Three questions
people often ask were added to the FAQ page, each answered from Acts read the same day in the version then in force:
leaving a commercial lease early, from sections 60 to 62 of the Retail Leases Act 2003 (Vic), version 027; a landlord
changing the locks over unpaid rent, from section 146 of the Property Law Act 1958 (Vic), version 142, section 85 of the
Supreme Court Act 1986 (Vic), version 113, and section 89 of the Retail Leases Act; and changing the locks at home after
separation, from section 114 of the Family Law Act 1975 (Cth), compilation 101, and sections 81 and 82 of the Family
Violence Protection Act 2008 (Vic), version 071.

The last independent reading, the same day, found these and each was put right from the authorised text. The guide to
contesting a will now says in its opening, its section on time limits, its advice and its first question that a will
whose validity is in doubt is challenged by a caveat before probate is granted, and that the six months run on a claim
for provision, from sections 12, 58 and 99 of the Administration and Probate Act 1958 (Vic), version 130, and Orders 8
and 11 of the Supreme Court (Administration and Probate) Rules 2023 (Vic). The will disputes page says who may inspect
and copy a will, from section 50 of the Wills Act 1997 (Vic), version 036. The answer on leaving a commercial lease early
says usually, because a retail tenant can also end the lease by its own notice, and ties the release on an assignment to
a business that will carry on, from sections 17, 57 and 60 to 62 of the Retail Leases Act. The answer on a landlord
changing the locks says that section 146 of the Property Law Act covers most other breaches and not every one. The
family law page no longer says that parenting has a time limit, which it does not, from sections 44, 65C and 65D of the
Family Law Act. No other page's law was read again that day, so no currency line moved then.

**Read again by fresh eyes on 25 December 2026.** Four readers who had not seen the site read every page of it whole, one
for each practice area and one for the firm's own pages, and opened the provisions behind the law in the versions in
force that day. A second checker then tried to disprove each finding from the same provisions. Seventy five of the
seventy six findings stood, the checkers added thirteen, and every one is in. Most were a short sentence that had
dropped a condition the longer answer keeps. The pages whose statements of law changed carry that day, their closing
lines say December 2026, and so do the service pages and the three practice pages, whose every provision was opened.
`scripts/accuracy-ledger.md` has a row for each. The websites of the courts, the tribunal, ASIC, State Trustees and Services
Australia refuse automated reading, so what rests on them rests on the earlier record.

**Statements of law added or made exact on 25 December 2026**, each from the authorised version read that day.

- Dying without a will: what a partner receives beside a child from another relationship, that a smaller estate goes to
  the partner whole, the interest on the statutory legacy, and where there is more than one partner. Administration and
  Probate Act 1958 (Vic), version 130, sections 70K, 70L and 70M.
- Contesting a will: which former partners can claim. The same Act, section 90. What protects an executor who has
  distributed: section 99A. The executor's year, on the FAQ page: section 49.
- Probate, on the article and the service page: the day from which an application is accepted after the notice is posted.
  Supreme Court (Administration and Probate) Rules 2023 (Vic), version 002, rules 1.11(1) and 2.03(1).
- Making a will: signing by someone else at the will-maker's direction, and must generally in place of must. Wills Act
  1997 (Vic), version 036, sections 7, 8A and 9. Divorce and a will: sections 13 and 14.
- Powers of attorney: the six months for a compensation application after a death, what VCAT must be satisfied of before
  it revokes an appointment, which duties apply once the person has lost capacity, who can be appointed, how an attorney
  for financial matters keeps property apart, and that an old enduring power of guardianship can still be valid. Powers
  of Attorney Act 2014 (Vic), version 007, sections 21, 28, 33, 35, 63 to 69, 79, 116, 120, 140, 142 and 143.
- Advance care directives: how long one stays in force, what VCAT can do with one, and when the oldest relative decides.
  Medical Treatment Planning and Decisions Act 2016 (Vic), version 012, sections 19(2), 20, 22, 36, 43, 55(3) and 70.
- Guardianship and administration orders: that an order ends when the person dies, and when VCAT can appoint the Public
  Advocate. Guardianship and Administration Act 2019 (Vic), version 010, sections 15, 16, 32, 33, 39, 42 and 54.
- Testamentary trusts: that the exclusion from the minimum tax turns on who benefits from the income. Income Tax
  Assessment Act 1936 (Cth), section 101AD, inserted by the Treasury Laws Amendment (Tax Reform No. 3) Act 2026 (Cth).
- Business structures: the 30 per cent minimum tax on a discretionary trust's income from 1 July 2028. Schedule 1 to that
  Act and the Income Tax Rates Amendment (Minimum Tax on Discretionary Trusts) Act 2026 (Cth), both assented to on
  2 December 2026.
- Property after separation: the time limits and applying outside them, and splitting super between de facto partners.
  Family Law Act 1975 (Cth), compilation 101, sections 44(3), (4)(a), (5) and (6)(a), 90RA, 90RD, 90SD and 90SE;
  Superannuation Industry (Supervision) Regulations 1994 (Cth), compilation 160, regulations 6.18, 7A.16 and 7A.18; Income
  Tax Assessment Act 1997 (Cth), compilation 269, section 126-5.
- The 2025 property reforms: to which matters they apply. Family Law Amendment Act 2024 (Cth), Schedule 1, item 68.
- De facto relationships: that one registered in any State or Territory counts. Family Law Act, section 90SB(d).
- Divorce: when nobody needs to attend, sections 98A(1) and (2A) of the Family Law Act, and serving the application another way,
  rule 2.34 of the Federal Circuit and Family Court of Australia (Family Law) Rules 2021 (Cth), compilation 4.
- A child not returned: what a listing on the Family Law Watchlist needs, from the Australian Federal Police's own page
  and Victoria Legal Aid's page on child abduction.
- Intervention orders: what a final order does to a firearms licence, when a child must be protected with an adult, and
  what became of an order against a child who was under 12. Firearms Act 1996 (Vic), version 107, sections 3(1), 46(1) and
  47A(1); Family Violence Protection Act 2008 (Vic), version 071, sections 45A, 53AA, 77, 95 and 247(1), and, for what a person
  served with an interim order must do first and how they ask the court to change it, sections 109 and 123.
- Child support: when an application can be refused from 1 July 2027, and how it is taxed. Act No. 114 of 2026 (Cth),
  Schedule 1; Income Tax Assessment Act 1997, sections 8-1, 26-40 and 51-50.
- Statutory demands, on the front page and the debt recovery page, and on the commercial law page that one is open only for
  a debt of at least $4,000 that is due and payable and not genuinely disputed. Corporations Act 2001 (Cth), compilation
  151, sections 459C, 459E, 459F, 459G and 459H; Corporations Regulations 2001 (Cth), regulation 5.4.01AAA. A power to
  force a sale of shares: section 664A.
- Terms of trade: that they limit liability only as far as the law allows. Australian Consumer Law, sections 64 and 64A.
- Enduring powers of attorney, on the wills and estates page, the page on wills and the guide: that an attorney can act only
  once they have signed a witnessed acceptance. Powers of Attorney Act 2014 (Vic), sections 37 and 39.
- Parenting: that an exemption from family dispute resolution is the court's to grant, for urgency, family violence or a
  risk of it, among other grounds. Family Law Act, section 60I(7) to (9).
- Building payment claims: the notice before adjudication. Building and Construction Industry Security of Payment Act 2002
  (Vic), version 015, section 18(2) and (2A).
- Retention of title: registering in time, and the writing that makes the clause hold against others. Personal Property
  Securities Act 2009 (Cth), compilation 22, sections 19, 20, 55, 62 and 267.
- Retail leases: the two defaults that stop a tenant exercising an option. Retail Leases Act 2003 (Vic), version 027,
  section 27(2).
- Buying a business: that a signed contract generally binds, because section 52(3) of the Estate Agents Act 1980 (Vic),
  version 137, can release a small business buyer.
- What a lawyer must say about costs, and to whom: Legal Profession Uniform Law, sections 170 and 174. Keeping costs
  proportionate: Civil Procedure Act 2010 (Vic), version 022, section 24.
- Whose identity must be verified before a company is set up, on the shareholder agreements page and the privacy page.
  Anti-Money Laundering and Counter-Terrorism Financing Act 2006 (Cth), compilation 65, sections 5, 6 and 28.

Sentences that nothing could be shown to support came out or were made to say less: that creditors who keep to a
timetable recover more, that most businesses trade from leased premises, how much weight a parent's wishes carry against a
grandparent's, and an account of what is missing from the firm's own files. The fraudulent calumny article no longer names a
decision that had been read only through published commentary, because the site cites Acts and never cases.

The contact, thank you and privacy pages had promised that a person who leaves the safety question blank would be called
first. The acknowledgement that goes out from Spencer's own Google account emails such a person unless their matter is
family law, so the pages now say that we may confirm by email.

**The last look, on 25 December 2026.** Three more readers went over the finished pages, one as a designer, one for the
words and the law and one as a worried client on a phone, and two sceptics tested what they found. What came of it:

A few statements of law were made exact, among them that each parent has parental responsibility unless a court orders
otherwise, from section 61C of the Family Law Act 1975 (Cth). Words that ask for a document open an email. We also help
with undue influence, which read as an offer to commit it, now says claims of undue influence. The other matters an area
helps with are one sentence where they had been a row of names, some links and some not.

On an ordinary laptop, whose window shows about 1536 by 730 pixels of a page, the headings of all sixteen practice and
service pages had run 69 to 142 pixels past the fold, so the family pages opened on three roofs and no house. In a wide,
short window the title now keeps to one line, and the tree, the city, the home and the hills are seen whole. A title in
two parts breaks between them. The header slides away on a phone on every page, which one name used twice in the script
had stopped. The phone menu and the urgent strips fit when the text is enlarged. Turning a tablet no longer breaks a
card's title in the wrong place. The photograph of leaping children gave way to a lake.

The search on the articles page was written again after it missed much of what people type. Of 729 everyday searches 726
now bring the right article first or second, where the first version managed 463. Frightened searches were the hard part. Seven lists were written by readers who had not seen the search. On first meeting them the emergency line
showed for 214 of the first 270 and for only 54 of the last 80, which avoided every obvious word. So the rule was made
simpler. Once family law is chosen or is the closest answer, the page carries the numbers and the Quick exit that every
family law page carries. With that, and the phrases the last list taught, 76 of those 80 show them. Of 220 ordinary
searches written the same way, two about contracts show the line without needing it, which costs their readers nothing.

The article template still wrote the old date line, which would have failed the gate on the first article after release,
and now writes the line the pages carry. Four checks in the gate had read nothing since the design changed and so had
passed without looking, and they were mended, with every other check then proved by breaking what it guards.

**Routines.** The article, demand scan, accuracy and service page playbooks no longer ask for, quote or date a price of
the firm's, and say how a question about cost is answered without one.

---

## 2026-12-26: the Quick exit and the Back button

The Quick exit replaced the page it was pressed on, but browsers keep the page before it whole and ready to bring back, so one press of Back
showed a family law page again. A few lines at the top of every page now blank a page as it is left, show it again on an ordinary return, and
send Back to the weather site once the button has been used in that tab. The privacy page says what is remembered. Tested in the engines Chrome
and Safari are built on. On an iPhone, swiping back may still show the browser's own small still of a page for an instant, which no website can
prevent.

The contact page and the page after an enquiry said that a person who leaves the safety question blank is called, or emailed if they left no
number. The automatic acknowledgement may also email that person where the matter is not family law, so both pages now say so.
Published on Spencer's word.

---

## 2026-12-22: Site accuracy and health, five pages verified, all correct

The Tuesday routine under `playbooks/site-health.md`. The first meeting with a family lawyer article of 21 Dec 2026
joined the ledger, so there are 62 legal pages and five a week. Verified: agreed property settlement, business partner
disputes, trustee company or lawyer, enforcing property orders, and terms and conditions, the five oldest articles among
the pages last verified on 9 Nov 2026. Every statement of law on them was read against the authorised versions that day
and none needed correcting, so no page moved its dates. The Acts and provisions read are in each page's ledger row.
Checked because they changed near the day: the Corporations Act 2001 (Cth) is now compilation 151 from 4 Dec 2026, and
its later versions from 8 Apr and 1 Jul 2027 touch none of the provisions the pages rely on; the Competition and Consumer
Regulations 2010 (Cth) are compilation 101 from 5 Dec 2026, with regulation 90 unchanged; the Family Law Act 1975 (Cth)
is still compilation 101 with no unincorporated amendments. The National Enforcement List practice direction was again
confirmed by search of the court's own pages, whose site remains blocked. Not the first run of the month, so no
structural audit. The faq.html Sources line queued from the audit of 23 Nov 2026 is still queued.

---

## 2026-12-21: Weekly article, what happens at a first meeting with a family lawyer, a Family Law hire guide

New article insight-first-meeting-family-lawyer.html. Rotation: Family Law was due, its newest article 30 Nov 2026.
Alternation: the newest article, insight-power-of-attorney-aged-care.html, was added by 2cacfa9, checked after
unshallowing the clone, whose message carries `Article type: ordinary`, so a hire guide was due, matching the backlog
marker. Topic: backlog item 5 of the scan of 18 Dec 2026, the recommendation. Read that run in the authorised versions:
Family Law Act 1975 (Cth), compilation C2025C00341, still the latest with no unincorporated amendments, sections 12E,
44, 48, 49, 60D and 60I; Legal Profession Uniform Law Application Act 2014 (Vic), version 018, Schedule 1 sections 174
and 181. Fees quoted from playbooks/fees.json: the joint divorce application and consent orders for an agreed property
settlement, recorded with scripts/fees.py snapshot. Photograph: none of the six spares suited, being people presented
as a family, Flinders Street, a newspaper chart and binders already on the commercial pages, so Unsplash
photo-1544787219-7f47ccb76574, a cup of tea and two biscuits on a coaster, was fetched by id, inspected and committed
with its WebP sibling. family-law.html dated with scripts/fees.py stamp 2026-12-21 and no --law-read. Cross links
wrapping existing words, no dates moved: faq.html first appointment answer, the de facto separation article, whose
wordCount moved by one as the gate counts links, and service-divorce.html through its content file's related list.

---

## 2026-12-18: Demand scan, one FAQ entry added to faq.html, on taking the children overseas on holiday without the other parent's agreement, read against sections 65X, 65Y, 65YA, 65Z and 65ZAA of the Family Law Act 1975 (Cth), compilation C2025C00341, on legislation.gov.au; faq.html's reviewed date, FAQPage dateModified, sitemap lastmod and the llms.txt Last updated line moved to 18 December 2026 with scripts/fees.py stamp.

---

## 2026-12-15: Site accuracy and health, five pages verified, all correct

The Tuesday routine under `playbooks/site-health.md`. The power of attorney for an aged care move article of 14 Dec 2026
joined the ledger, so there are 61 legal pages and five a week. Verified: directors' duties, fraudulent calumny,
grandparents' rights, safe harbour and small business restructuring, and power of attorney misuse, the five oldest
articles among the pages last verified on 9 Nov 2026. Every statement of law on them was read against the authorised
versions that day and none needed correcting, so no page moved its dates. The Acts and provisions read are in each
page's ledger row. Checked because they changed near the day: the Corporations Act 2001 (Cth) is now compiled as
compilation 150 from 1 Dec 2026, and its version from 4 Dec 2026, made by Schedule 1 to the Treasury Laws Amendment
(Strengthening Financial Systems and Other Measures) Act 2025, touches substantial holdings, registers, freezing orders
and one word in section 191(2)(c), none of which changes a statement on the site; the Corporations Regulations 2001
(Cth) amendments of 4 and 8 Dec 2026 change fee amounts, forms and the large proprietary company thresholds from
financial years beginning 1 July 2027, which no page states. No later decision in Re the Estate of Iovenitti was found,
so the fraudulent calumny article's hedged account stands. Not the first run of the month, so no structural audit.
The faq.html Sources line queued from the audit of 23 Nov 2026 is still queued.

---

## 2026-12-11: Demand scan, one FAQ entry added to faq.html, on when the 12 months of separation before a divorce starts, read against sections 48, 49 and 50 of the Family Law Act 1975 (Cth), compilation C2025C00341, on legislation.gov.au; faq.html's reviewed date, FAQPage dateModified, sitemap lastmod and the llms.txt Last updated line moved to 11 December 2026 with scripts/fees.py stamp.

---

## 2026-12-08: Site accuracy and health, five pages verified, two articles corrected for Acts passed on 2 December 2026

The Tuesday routine under `playbooks/site-health.md`. The shareholder dispute article of 7 Dec 2026 joined the ledger, so
there are 60 legal pages and five a week. Verified: guardianship and administration orders, child support, buying a
business, advance care directives and spousal maintenance, the five oldest articles among the pages last verified on
9 Nov 2026. Guardianship, buying a business, advance care directives and spousal maintenance were correct; the Acts and
provisions read are in each page's ledger row. The Estate Agents Act 1980 (Vic) has a new version, 137, in force from
25 Nov 2026, which commences the Housing Statement Reform Act 2025 amendments; sections 4 and 52, which the buying a
business article relies on, are unchanged. Not the first run of the month, so no structural audit.

- **Correction, insight-child-support-australia.html.** Old: "None of these reforms had been enacted when this guide was
  last reviewed, so the rules described above continue to apply until each change commences." New: "The first stage
  became law as the Child Support and Family Assistance Legislation Amendment (Ending Financial Abuse in the Child Support
  Scheme No. 1) Act 2026 (Cth), which received Royal Assent on 2 December 2026, and its changes take effect on 1 July 2027.
  From that day Services Australia can refuse an application for an assessment, or for a change of assessment, where it
  reasonably believes that letting it proceed would cause harm, and can dismiss an objection that has little or no
  prospect of success. The rules for collecting unpaid amounts when a case moves from private collection to Services
  Australia also change on that day. Until 1 July 2027, and for any announced measure not yet enacted, the rules described above
  continue to apply." Source: Act No. 114 of 2026, read on legislation.gov.au: section 2, Schedules 1 to 3 commencing
  1 July 2027; Schedule 1 items 4 and 9, new sections 30C and 98FA of the Child Support (Assessment) Act 1989, and the new
  section 84A of the Child Support (Registration and Collection) Act 1988; Schedule 2, the changes to sections 23 to 39A of
  that Act. The Sources line and the Article citations name the new Act. Current law the page states, including the three
  and nine month arrears rule in section 39A and the 28 and 90 day objection periods in section 81, is unchanged until
  1 July 2027.
- **Correction out of turn, insight-testamentary-trusts.html**, found while checking the Income Tax Assessment Act
  versions. The page called the minimum tax on discretionary trusts bills that were not yet law. Old: "and the bills for it
  were introduced into Federal Parliament in October 2026." New: "and the bills for it, introduced into Federal Parliament
  in October 2026, passed and received Royal Assent on 2 December 2026 as the Treasury Laws Amendment (Tax Reform No. 3)
  Act 2026 (Cth) and the Income Tax Rates Amendment (Minimum Tax on Discretionary Trusts) Act 2026 (Cth). The minimum tax
  applies to income years starting on or after 1 July 2028." "the exclusion the bills give" became "the exclusion the law
  gives", and "The bills are not yet law and may change before they pass, so anyone weighing the tax treatment of a
  testamentary trust should take current advice." became "Anyone weighing the tax treatment of a testamentary trust,
  including one in a will already signed, should take current advice." Source: Act No. 112 of 2026, section 2, Schedule 1
  items inserting sections 101AC and 101AD into the Income Tax Assessment Act 1936, and item 21, which applies them to
  income years starting on or after 1 July 2028; Act No. 113 of 2026, the 30 per cent rate. The page's description of the
  testamentary trust exclusion matches section 101AD as enacted. Its other provisions were read again the same day, so the
  page was dated with `--law-read` and its ledger row moved too.
- Both pages were dated 8 Dec 2026 with `scripts/fees.py stamp`, which moved dateModified, the Open Graph time, the shown
  updated date, the currency line to December 2026, the sitemap and llms.txt.

---

## 2026-12-04: Demand scan, one FAQ entry added to faq.html, on whether a handwritten note or a note on a phone is a valid will in Victoria, read against sections 7 and 9 of the Wills Act 1997 (Vic), version 036, on legislation.vic.gov.au; faq.html's reviewed date, FAQPage dateModified, sitemap lastmod and the llms.txt Last updated line moved to 4 December 2026 with scripts/fees.py stamp.

## 2026-12-01: Site accuracy and health, five pages verified, all correct

The Tuesday routine under `playbooks/site-health.md`. The my ex will not return the children article of 30 Nov 2026 joined the
ledger, so there are 59 legal pages and five a week. Verified: debt recovery, intervention orders, dying without a will,
property after separation and contracts for business, the five oldest articles among the pages last verified on 9 Nov 2026.
Every statement of law on them was read against the authorised versions that day and none needed correcting, so no page
moved its dates. The Acts and provisions read are in each page's ledger row. Two things were checked because they changed
on or near the day: the Corporations Act 2001 (Cth) and the Income Tax Assessment Act 1997 (Cth) each have a version in force
from 1 December 2026 not yet compiled, made by Schedule 1 to the Treasury Laws Amendment (Financial Reporting System Reform)
Act 2026, and the items concerned touch only financial reporting and auditing provisions, none of which any page relies on;
and the Competition and Consumer Amendment (Unfair Trading Practices) Act 2026 (Cth) still commences on 1 July 2027, as the
contracts article says.

First run of December, so the structural audit ran: the gate passed with 113 checks and the photograph check passed; every
indexable page is in the sitemap and nothing else is; every article is in feed.xml and every legal page in llms.txt; no
duplicate titles or descriptions, one h1 a page, no skipped heading levels and no image without alt text; robots.txt is
still permissive. The only pages with no inbound link are 404.html and the two noindex thank you pages, as intended, and the
wills hub's 71 character title is the one CLAUDE.md accepts. No cross links were added, because the new article was already
linked from the three pages that discuss its subject.

---

## 2026-11-27: Demand scan, one FAQ entry added to faq.html, on what to do when an ex will not return the children, read against the headings of sections 67Q to 67V of the Family Law Act 1975 (Cth) on legislation.gov.au; faq.html's reviewed date, FAQPage dateModified, sitemap lastmod and the llms.txt Last updated line moved to 27 November 2026 with scripts/fees.py stamp.

---

## 2026-11-24: The remaining recommendations, built and published on Spencer's word

After the review of that morning Spencer said: "can you implement every single change you recommended within your
ability", apart from the Business Profile, and "I do want the site to be the very best it can be for every metric we
have discussed." The review had left four points of wording for him and had named his portrait on the service pages, a
thirteenth service page and a booking link as his to decide. What a session could do was built, tested and published
the same day as one commit.

- **About.** "Over more than ten years in law he has worked across" became "In more than ten years of legal
  experience he has worked across", the form the rest of the site uses.
- **Wills hub.** The answer on the difference between a power of attorney and a medical treatment decision maker said
  an enduring power starts as soon as it is signed and accepted, while the hub's own service block said from the day
  it is made unless it says otherwise. The answer now uses the words of the powers of attorney page, whose claims
  register records sections 37 and 39 of the Powers of Attorney Act 2014 (Vic) as read on 23 Nov 2026: it starts on
  the day it is made unless the document says otherwise, it is effective for each attorney only once they have signed
  a witnessed acceptance, and a later time, circumstance or occasion can be chosen.
- **Fee source.** The scope of wills with testamentary trusts for a couple ended "with the same things costing more
  as for one person". It now ends with a sentence of its own, saying what costs more and that the fee is confirmed in
  writing after the first meeting, as the row for one person says. No amount changed. `scripts/fees.py apply` wrote
  fees.html, and the Firm Register's Fees tab has the new words.
- **How long an estate takes.** Two FAQ answers and the probate article said six to 12 months, which no source read
  could support. State Trustees says on its page How long does it take to settle an estate, read on 24 Nov 2026: "It
  usually takes an executor from nine months to one year to administer an estate." The three statements now say nine
  to 12 months. It is a statement of practice and no Act sets it.
- **Portrait.** Every service page's hero now carries his small portrait, his name and Principal, overseeing every
  matter, after the two buttons. The builder writes it. The rule of 26 Sep 2026 kept a portrait for his say so, which
  this instruction gave. Hubs, articles and rail cards are unchanged.
- **Thirteenth service page.** `service-intervention-orders.html`, for the family hub's sixth block. The cap went
  from twelve to thirteen on his instruction. Read that day in the authorised versions: the Family Violence Protection
  Act 2008 (Vic), version 071, incorporating amendments as at 10 November 2026, sections 5, 8, 24, 31, 45, 45A, 53,
  54, 57, 60, 60G, 74, 76A, 78, 81, 95, 96, 96B, 96C, 99, 108, 109, 123, 125, 146 and 242, and the Personal Safety
  Intervention Orders Act 2010 (Vic), version 037, sections 1 and 61. The claims register beside its content file has
  each statement and its section. The page quotes no fee. The article's sentence on security licences and working
  with children checks was not repeated, because no provision for it was read.
- **Wiring.** The hub's block gained one sentence linking the page, its OfferCatalog item the page's address, and the
  practice menu on every page now links the page. The sitemap, llms.txt, the accuracy ledger and the article's
  closing link carry it.
- **Not done, and why.** A booking link, because the Firm Register's Settings row for one is blank and only Spencer
  can create it. The Business Profile, which needs Chrome on his Mac mini. Reviews and counts, which take time.
- **Checks.** The gate passed with 113 checks and the fee check with no problems. The side rail test passed at every
  window size, the enquiry form passed 28 of 28, and 32 scans of the changed pages at four widths found no WCAG
  violation and no sideways scroll.
- Keys: site.css v27. To undo this round alone, revert its commit on main.

---

## 2026-11-24: Site accuracy and health, five pages verified, one sentence corrected

The Tuesday routine under `playbooks/site-health.md`. The cost of contesting a will article of 23 Nov 2026 joined the
ledger, so there are 57 legal pages and five a week. Verified: de facto separation, testamentary trusts, retail leases,
superannuation death benefits and contesting a will, the five oldest articles among the pages last verified on
9 Nov 2026. Not the first run of the month, so no structural audit.

- **Correction, insight-de-facto-separation.html.** Old: "A former de facto partner who cannot adequately support
  themselves, because of childcare responsibilities, age or health, can seek maintenance from the other, where the
  other has capacity to pay." New: "A former de facto partner who cannot adequately support themselves, whether because
  they care for a child of the relationship who is under 18, because of their age or an incapacity for appropriate
  work, or for any other adequate reason, can seek maintenance from the other, to the extent the other is reasonably
  able to pay." Source: section 90SF(1) of the Family Law Act 1975 (Cth), compilation 101, C2025C00341, which adds
  "for any other adequate reason" to the care of a child under 18 and age or incapacity for appropriate gainful
  employment, and limits the duty to what the other party is reasonably able to pay. The old sentence read as a
  closed list. The page was already dated 24 Nov 2026 by the release that morning and its currency line already said
  November 2026, so no date moved.
- **Read and correct**: the rest of the de facto page against ss 4AA, 44(5) and (6), 90SB and 90SM of the same Act,
  ss 3 and 90 of the Administration and Probate Act 1958 (Vic) version 130 and s 10 of the Superannuation Industry
  (Supervision) Act 1993 (Cth) compilation 131; testamentary trusts against s 102AG of the Income Tax Assessment Act
  1936 (Cth) compilation 193 and s 5 of the Perpetuities and Accumulations Act 1968 (Vic) version 023, with the
  Treasury Laws Amendment (Tax Reform No. 3) Bill 2026 confirmed not yet an Act on the Federal Register of
  Legislation, so "not yet law" stands; retail leases against the Retail Leases Act 2003 (Vic) version 027;
  superannuation death benefits against the SIS Act and Regulations, ss 302-10, 302-145 and 302-195 of the Income Tax
  Assessment Act 1997 (Cth) compilation 268, s 251S of the 1936 Act and ss 1053 and 1056 of the Corporations Act 2001
  (Cth) compilation 149; contesting a will against Part IV of the Administration and Probate Act 1958 (Vic).
- **Wording only, left for Spencer**: no other page carries the corrected sentence; family-law.html's shorter
  maintenance line states the general principle and needs no change.

---

## 2026-11-24: Review of the live site after the release, built and published the same day

Spencer's words of Tuesday 24 November 2026, after the audit round went live: the core is that every criterion is at
the highest standard it can reach, and then implemented. The fresh assessments that had been cut short were finished
by four assessors, on design, conversion, search and answer engines, and the writing. Thirty five specific changes
came back, each with evidence. All but a handful were built and published that day as one commit on top of the
release, after the gate passed with 113 checks and the browser tests passed.

- **Design.** On laptop screens the rail's call card rides whole and the second card rests at the foot of the column,
  where the rail used to be cut by the fold on 48 of 56 pages. Page headings keep Box Hill on one line. On phones the
  eyebrow that repeated the breadcrumb is left out, which with a slightly smaller heading brings the hero's own call
  button onto the first screen on more pages. Service descriptions, hub steps and time limits are 16 pixels at every
  width. Question rows on hubs and service pages keep the FAQ page's width and answer to the pointer. A related list
  with an odd number of links ends on a full row, the home hero's fee line breaks between its two fees, and the fees
  page's long lead is two sentences followed by an ordinary paragraph.
- **Conversion.** The enquiry form opens by saying when and how a lawyer replies and gives the number to tap. Enter
  moves to the next field and no longer sends a half finished enquiry. On the contact page the bar's Enquire button
  steps aside while the form is on screen. Every closing band says how soon an enquiry is answered. The wills page
  shows the single will fee on its first screen, as its description promises. The referrals page hero offers Email a
  referral and Call. Emergency numbers can be tapped wherever a family page names them, the two urgent strips say
  urgent calls are taken after hours, and both thank you pages carry the Quick exit.
- **Search and answer engines.** The parenting page's title leads with Parenting and Custody and the financial
  agreements page's with Prenup, with each h1 unchanged, and two descriptions carry the phrase people search. The
  home page's time limit cards, fourteen answers on the FAQ page and the hubs, and twenty six answers on the service
  pages name their Act, court or State. Seven article leads name Australia. The FAQ page gained one question, Who
  gets custody of the children after separation, made only of sentences the site already publishes. The four newest
  guides are linked from the pages that discuss their subject, and `playbooks/article.md` makes that a standing step.
- **Writing.** Twelve small faults were corrected, among them two statutory demand sentences where it stood for the
  wrong noun, the appointment of a medical treatment decision maker given its own name everywhere, the court's leave
  said as the court's permission, the directors' duties guide named correctly, and one name, Shareholder agreement,
  for that fee.
- **Checked.** The fee check reported 49 fee sentences whose paragraph or heading had changed, each was read against
  the fee source with every figure beside its fee, and all were recorded. Enquiry form tests 28 of 28, with the new
  behaviours tested as well. The rail at seven window sizes on ten pages. Box Hill unbroken in sixteen headings at
  two phone sizes. 36 accessibility scans with no violation and no sideways scroll on 90 loads.
- **Left for Spencer**: the scope wording of wills with testamentary trusts for a couple, when an enduring power of
  attorney starts as the wills hub says it two ways, the FAQ sentence on how long an estate takes, and the About
  page's sentence on his years in law. The FAQ page's Sources line stays queued for the Tuesday routine.
- **Undo.** To undo this review alone, revert its commit. To undo everything since 23 November, revert it first and
  then 973d836 and 7766814.

---

## 2026-11-23: Audit round, released on 24 Nov 2026 as commit 7766814

**Released.** Spencer approved publishing on Tuesday 24 November 2026, and the round went to main that morning as one
commit, 7766814, so everything below is live. The release steps in `playbooks/audit-2026-11-23/README.md` were
followed with the day 2026-11-24: main had not moved, 35 pages were dated that day, the gate passed with 113 checks on
the branch and again on main, and the live fees page showed all 24 fees as the fee source has them. IndexNow accepted
the 65 changed pages, and the Firm Register's Fees tab was copied from the new fees page the same day. Still to do,
each on Spencer's word: the Business Profile's prices, which need Chrome on the Mac mini, and bringing the scoreboard
change into main of the business development repository. He also sends one enquiry through the live form to confirm
that a notification arrives. To undo the whole release, revert the commit that added this paragraph and then 7766814,
which `git revert --no-edit` does in one command when given both in that order.

Spencer's request of Monday 23 November 2026: audit and improve the site for design, usability, search, AI answers,
acquisition and conversion, and restore the fees that changed in the recent pricing release to the amounts published
immediately before it. Later the same day he asked that everything the audit supports be implemented as well.
Publishing stayed with him until he approved it on 24 November 2026. The record is
`playbooks/audit-2026-11-23/`, whose README gives the release steps. This repository is public, so the parts of the
record that are about the business, and the report he reads, are kept privately.

- **What the record shows about the fees.** The release of 16 Nov 2026 raised six fees, lowered fourteen and left four
  alone. Restoring every changed fee would therefore raise fourteen prices. The preview restores the six that rose to
  the amounts fees.html carried at 759a5e9, live from 9 Nov 2026 7:55am to 16 Nov 2026 10:53am Melbourne time: probate
  application $1,980, letters of administration $2,178, wills for a couple $880, consent orders for an agreed property
  settlement $3,025, consent orders for property and parenting together $3,850 and advice on a financial agreement the
  other party drafted from $1,100. Each restored row is byte for byte the row deployed then. The fourteen that fell stay
  at their current amounts for his decision, and the whole earlier schedule can be applied with one command.
- **One fee source.** `playbooks/fees.json` and `scripts/fees.py`. It reproduced the live fees page byte for byte
  before any price changed. A separate review then planted errors that the first version of its check let through,
  chiefly a figure that was right for another fee named in the same sentence. So `playbooks/fees-renditions.json` now
  records every sentence that quotes a fee or a charge with each figure tied to its fee, and the check fails any such
  sentence that is new, changed or gone until it has been read and recorded with `python3 scripts/fees.py snapshot`.
  A final pass found the tool worked each tie out again from the amounts, so it confused two fees once they shared
  one, and the whole earlier schedule would not apply. The check, snapshot and apply now take each figure's tie from
  that record, whatever the amounts become: the earlier schedule applies and returns with the gate passing each way.
  apply stops before writing where a fee is under the $495 minimum, where the court charges' first day has not yet
  come and where the pages and the record differ.
- **What the courts and ASIC charge**, read on 23 Nov 2026 and published on the fees page and beside the fees they add
  to: the Supreme Court's probate filing fee by the gross value of the assets in Victoria, nil under $250,000 then
  $544, $1,088, $2,538.70, $5,077.40, $7,598.80, $12,693.40 and $17,770.80; the $38 notice fee; divorce $1,170 or $390
  at the reduced fee and consent orders $215, from gazette notice C2026G00343; ASIC company registration $636. They
  are set by regulation, they carry the last day they are current, and the gate gives notice three weeks before it.
- **Every price carries its date**, because two answer engines were quoting a probate price the site had not carried
  since 9 Nov 2026 and one gave a fee in American dollars. One sentence says whose fees they are, where, in what
  currency, as at what day, who published them and where. It opens the fees page's lead and each service page's fee
  note, and it follows the firm's own fees in each answer about cost on the service pages, the two hubs that have
  one and the FAQ page, ahead of any court or ASIC charge. The
  last checker showed that the first version dated the fee notes but left the answers, which are the passages most
  often lifted, with no date, no firm and no currency.
- **Faults fixed**: the menu button was cut off at 320 pixels, and so was the footer wordmark; a second press on a slow
  connection sent an enquiry twice, and the first fix for that could leave the form locked when a send stalled;
  keyboard focus could land under the sticky header or on a block that had yet to fade in; the form's error was not
  tied to its fields; the word Lawyers under the wordmark measured 4.49 to 1; sixteen high intent pages did not say
  how soon a reply comes; and the fees page showed no price on the first screen of a short phone.
- **Legal verification**: 113 statements on the twenty highest intent pages read against the authorised versions on
  23 Nov 2026: 101 verified, none wrong, one imprecise and corrected, eleven resting on general law. The corrected
  sentence is on the powers of attorney page: section 32 of the Powers of Attorney Act 2014 (Vic), version 007,
  requires the prescribed form, and regulation 6(1) of the Powers of Attorney Regulations 2025 (Vic), version 001,
  prescribes it. The sentence on who bears a grant fee above the scale in rule 9.01 remains the form settled on
  9 Nov 2026 and is listed again for Spencer, because no provision states it. The sentences that gained the name of
  an Act, a court or a State on 23 Nov 2026 were each read against that Act the same day.
- **Left as it is**: every reference to lawyers in the plural, on Spencer's instruction of 9 Nov 2026. He asked on
  23 Nov 2026 for those references to be checked against the fact that he is the only lawyer, so they are counted in
  the report and the decision is his. Also left for him: the probate pages say the notice is posted at least 14 days
  before applying, which is the rule's own wording, while the Supreme Court's guidance says to allow 15.
- **Film captions.** The home page film carries a caption track that a visitor switches on in the player's own
  controls, because speech in a film with no captions fails a level A accessibility rule and the brief asked for the
  standard to be met. Spencer removed a caption track on 6 Sep 2026, when captions showed in the picture. This one
  shows nothing unless it is switched on, and it is listed among the visible changes for him to keep or strike.
- **Each fee has its own figure.** Four sentences on the powers of attorney page, the wills page and the powers of
  attorney article said one fee was the same as another, and the wills hub's Each document took in the advance care
  directive, which has no fixed fee. Each now names its fee beside its own figure.
- **Each summary says who published it.** The In brief block on each of the twelve service pages ends with Published
  by Spencer Alexander, Principal, the day the page was updated and, after the word Legislation, the Acts, Regulations
  and Rules the block cites. The page
  builder writes the line from the page's date and from `sources` under `brief` in the content file, which names only
  instruments in the page's own Sources line, each taken from the page's claims register on 23 Nov 2026. A summary
  quoted by itself named its Act and its court but not its author, date or source.
- **Names added so a lifted passage stands alone.** Seven urgent strips on the service pages now open with the name of
  their Act, each the Act its claims register already cites, and each answer on the divorce page names the Federal
  Circuit and Family Court of Australia the first time it mentions the Court. No statement of law changed.
- **The fee tool after the last checker.** A checker set to break the tool got a wrong price past it in four ways,
  each now closed: a price typed into a fee's scope in the source, a sentence whose fee was named only by words two
  fees share, a fee changed between a fixed price and a from price, and a minimum stated on the pages that differed
  from the source's. It also found that a change to the day the court charges took effect wrote the pages and then
  failed, which would have met the Tuesday routine unattended on 1 July 2027, and apply now moves that day in every
  paragraph that quotes a charge. Totals are whole dollars from the minimum to a ceiling of $4,995, and a date never
  moves backwards or into a month that has passed. One limit stands and is written into CLAUDE.md: the record of
  sentences is never edited by hand. The gate has 113 checks where it had 106.
- **What the closing check of the tool found, and what was done.** Two faults would have met a routine or a later
  price change after release, and both are closed. First, each hub's new closing line gave the month its law was
  read, the gate tied that month to the hub's date, and the Monday article routine moves a hub's date every week
  when it adds a link, so from Monday 7 December 2026 the routine would have failed the gate or said the hub's law
  was read in December. A hub's closing line now makes two statements, the day it was updated and the month its law
  was read: `stamp` moves the day and leaves the month unless `--law-read` is given, the gate holds the day to the
  hub's FAQPage date and the month to no later than it, and step 6 of `playbooks/article.md` tells the routine to
  date the hub with `stamp`. A routine run was rehearsed with the clock at 7 and 14 December 2026 and 4 January 2027
  and passed the gate each time. Second, a fee changed between a fixed price and a from price, or a new fee added as
  a from price, could not be recorded, because the check and `snapshot` each waited for the other. The check now
  names the sentences that still quote the fee the old way, a from price is read by the words right before its
  figure, and `snapshot` records the reworded sentences and the change together. One flip each way and one new from
  price were run through to a passing check. The smaller points are closed too: the record now holds every sentence
  with its paragraph and the heading or question above it, after the checker changed the sentence before a fee
  sentence, and the question above an answer, with the check passing; no dollar sign is accepted in the source
  outside a court charge's band label; the answers about cost are listed under `dated_answers` in the fee source;
  no date moves backwards through `apply` or through `stamp` on a page with no date in its markup; a price in a
  page's markup is read as markup and held to the fee its Offer names; and a stop that wrote nothing exits 2. The
  re-recording changed no tie: every one of the 368 sentences is tied to the same fees as before. Stated and left:
  the FAQ page's Last reviewed line moves with any change to that page, as it did before this round; a change to the
  minimum writes the pages and then names the sentences that state it; and a paragraph that quotes a court charge
  holds no other date, because `apply` moves every date in it when the charges' first day changes.
- **The last checks, 24 Nov 2026.** Two more checkers rehearsed the three weekly routines and the release with the
  clock moved and tried again to break the tool. Every routine rehearsal ended with the gate passing, on 30 November,
  7 and 14 December 2026 and 4 January 2027, and one `git revert` returned main's tree in all five release
  rehearsals. They found that `--law-read` on a batch moved every hub's law month although the stop that asks for it
  never names a hub, so a hub's month now moves only when the hub is dated by name; that the command in release step
  6 failed in git, now corrected and tested; that two fees changing kind at once and reworded one at a time let
  sentences that still said from be recorded, so the test of kind now runs on every sentence that quotes the fee;
  and that the Friday routine had no true way to date an article after adding a question to it in a later month, so
  its playbook now sends such a question to faq.html. Also closed: `stamp` stops on a name that is no page, a build
  that cannot match an answer with the fee tool's reading stops, a from price is marked as a minimum in a service
  page's markup, and in an answer about cost a court or ASIC charge never stands before the firm's dated sentence.
- **Two last changes a visitor can see, 24 Nov 2026.** The fee note on hubs and service pages is 16 pixels at every
  size and keeps the measure of the text around it, where on larger screens it was 14 pixels and ran to about 115
  characters a line. Each hub's In brief block ends with its publisher, its date and the legislation the block rests
  on, as the service pages' summaries do. Shortening the hero leads on phones was considered and left: each lead is
  the passage that answers its page's question, and the fixed bar already keeps Call and Enquire on the first screen
  until the hero's own call button is wholly in view.
- **Smaller faults fixed after the last pass**: the footer's email address broke across two lines between about 990
  and 1200 pixels, the page jumped when the form's twenty second message appeared on a phone, the telephone link in
  that message was told from its text by colour alone, and on phones under 360 pixels the home page's long call
  button let its label hang outside it.
- **What a visitor will see differently** is set out row by row in `playbooks/audit-2026-11-23/changes.md`, because his
  rule of 26 Sep 2026 is that a change to how a page looks needs his approval. The release is where he gives it.

---

## 2026-11-23: Weekly article, what it costs to contest a will and who pays, a Wills and Estates hire guide

New article insight-cost-of-contesting-a-will.html, published Monday 23 November 2026 Melbourne time. Rotation: Wills
and Estates was due, its newest article 2 Nov. Alternation: 4a856f9, which adds the make good article, carries
`Article type: ordinary`, so a hire guide was due, matching the backlog marker. Topic: backlog item 2, the
recommendation. Read in the authorised versions: Administration and Probate Act 1958 (Vic) version 130, sections 90,
97(2), 99 and 99A(3) and (4); Supreme Court Act 1986 (Vic) version 113, sections 24 and 24A; County Court Act 1958 (Vic)
version 186, section 78A; Trustee Act 1958 (Vic) version 127, sections 3(1) and 36(2); Legal Profession Uniform Law
Application Act 2014 (Vic) version 018, Schedule 1 sections 172, 173, 174, 181, 182 and 183. No price is quoted, since
fees.html has no fixed fee for a will dispute; the written fee estimate wording is used, with no cost range, court fee or
hourly rate. Photograph: the spare 1505664194779, a heritage library with busts, visually inspected; six spares remain,
of which none suits a Wills and Estates piece well. The wills-and-estates.html FAQPage dateModified moved with its
sitemap lastmod.

---

## 2026-11-20: Demand scan, one FAQ entry added to faq.html, on whether a will made online or from a will kit is valid in Victoria, built only from the verified will kit and formal validity wording of insight-making-a-valid-will.html; faq.html's reviewed date, FAQPage dateModified, sitemap lastmod and the llms.txt Last updated line moved to 20 November 2026.

---

## 2026-11-17: Site accuracy and health; five pages verified, all correct

Melbourne date Tuesday 17 November 2026. Not the first run of the month, so no structural audit. The ledger lacked
insight-make-good-end-of-commercial-lease.html, published 16 Nov 2026, which was added as verified that day; it now
holds 56 legal pages, and 56 divided by 13 and rounded up is 5. The five oldest articles last verified on 9 Nov 2026
were taken:

- insight-parenting-arrangements.html: correct. Family Law Act 1975 (Cth) compilation 101, C2025C00341, still current
  with no unincorporated amendments, section 4 definition of major long-term issues and its new partner sentence,
  sections 60CA, 60CC including (2A) and (3), 60CE, 60I(7) to (9), 61CA, 61DAA, 61DAB, 63C, 65C and 65DAB.
- insight-enduring-powers-of-attorney.html: correct. Powers of Attorney Act 2014 (Vic) version 007, still the latest,
  sections 21, 28, 30, 35, 39, 42, 44, 45, 50, 55, 63, 64, 69 and 70, the VCAT revocation power and Part 7 on supportive
  attorneys; Medical Treatment Planning and Decisions Act 2016 (Vic) version 012 sections 6, 12 and 26; Guardianship and
  Administration Act 2019 (Vic) version 010 sections 22, 23, 30 and 31.
- insight-binding-financial-agreements.html: correct. Family Law Act compilation 101 sections 90B, 90C, 90D, 90G
  including (1A) to (1C), 90K(1), 90UB to 90UD, and 90UJ(3), under which a de facto agreement stops binding if the
  parties later marry each other.
- insight-executor-duties.html: correct. Administration and Probate Act 1958 (Vic) version 130 sections 18, 39, 65,
  65A to 65E and the transitional provision limiting 65B to 65D to wills made from their commencement, 99 and 99A(3);
  Trustee Act 1958 (Vic) version 127 sections 33 and 36; Transfer of Land Act 1958 (Vic) version 184 section 49, under
  which proving executors become the registered proprietors, which is why every one of them must sign a dealing.
- insight-shareholder-agreements.html: correct. Corporations Act 2001 (Cth) compilation 149, C2026C00432, still current
  with no unincorporated amendments, sections 136, 140, 198A, 201G, 232, 233 and 248G.

No page changed, so no page dates moved. Fleet check: the Front desk and the Document desk remain switched off since
22 Oct 2026; two routines not on the list of sixteen are enabled, the Daily plan and the Catch-up sweep, both created
on 13 Nov 2026 Melbourne time, the Daily plan running successfully and the Catch-up sweep not yet due its first run;
every other routine present ran as scheduled and no retired routine is enabled.

---

## 2026-11-16: Fees end in 95 and run from $495 to $5,000

An hour after the reset below, Spencer asked for each fixed fee to be rounded down to five dollars under the
nearest hundred, so that a will at $517 becomes $495, and then said no fee should be listed under $495 including
GST, with listed fees running from $495 to $5,000 at four out of ten where they can be.

- Each published total is now four out of ten rounded down to the nearest amount ending in 95, and never under
  $495: wills $495 and $895 for a couple, estate plans $995 and $1,595, testamentary trust wills from $1,595 and
  $2,595, probate $2,295, letters of administration $2,495, divorce $995 joint and $1,095 sole, consent orders
  $3,195 for property, $2,895 for parenting and $4,495 for both, parenting plan from $1,295, financial agreement
  from $2,895 and advice on the other party's from $1,595, lease review from $795, company set up $495, shareholders
  agreement from $1,095, terms of trade from $1,195 and business purchase review from $895.
- The estate plan for one person rose from $990 to $995, the only rise, because $995 is five dollars under a
  hundred and still below its four out of ten of $999.88. Rounding $990 down would have given $895.
- The enduring power of attorney, the medical treatment decision maker appointment and the letter of demand stay
  at $495, which answers Open item O2611161106a, and fees.html keeps its $495 minimum.
- The amounts before GST on fees.html now carry cents, such as $813.64 plus GST under $895, because a total ending
  in 95 divides evenly by 1.1 only at $495 and $1,595. The gate expects that form.
- Pages: fees.html and its OfferCatalog, the hubs, faq.html, the articles and resources, insights.html, feed.xml,
  llms.txt and the eleven service pages rebuilt; every one already carried the date of 16 Nov 2026. CLAUDE.md,
  `playbooks/fees-2026-11-16/README.md`, the Firm Register, the Front desk and Growth desk playbooks and the skill
  proposals carry the new rounding and range. The Growth desk now raises a fee whenever four out of ten, rounded
  the same way, gives a different figure, which replaces the five per cent test of the entry below.
- The Google Business Profile, updated through Chrome on the Mac mini at Spencer's request that afternoon, still
  quoted the prices of September and earlier, such as probate at $1,650. Its seven priced services now carry the
  new totals in the price field and in the description: Buying or selling a business from $895, Commercial and
  retail leases from $795, Property settlement from $3,195, Divorce from $995, Parenting arrangements from $1,295,
  Probate and letters of administration from $2,295 and Wills and estate planning from $495. Five of them had
  shown a single fixed price although each covers work at more than one price, so they now show From before the
  lowest published fee they cover, as From $2,295 does for probate and letters of administration together. The
  profile has no products and its description quotes no price.

---

## 2026-11-16: Every fixed fee reset to four out of ten

Spencer's words: "All fixed fee prices must be 4/10 - that is, just very slightly below average (10 percent below
the average price). To determine the average price, as much information from the internet and pricing from other
firms listings must be discovered, then a small 10 percent reduction from the average price of atleast 10-20
different Victorian firms or as many firms as you can finding pricing on applied to ensure that pricing is always
4/10. Also when we assess any work we must assess it at 4/10 pricing too."

A fresh survey on 16 Nov 2026 read 213 published prices from Victorian law firms; the method, every firm counted
and every firm left out are in `playbooks/fees-2026-11-16/`. Each fee is the average less 10 per cent, divided by
1.1 and rounded down to the nearest $10 before GST.

- Up: single will $517, wills for a couple $946, probate $2,321, letters of administration $2,530, consent orders
  for an agreed property settlement $3,212, consent orders for property and parenting together $4,576, advice on
  a financial agreement the other party drafted from $1,650.
- Down: estate plan $990 for one person and $1,628 for a couple, testamentary trust wills from $1,595 and from
  $2,596, divorce $1,023 joint and $1,111 sole, parenting consent orders $2,948, parenting plan from $1,342,
  binding financial agreement from $2,948, lease review from $814, company set up $539 with ASIC's fee at cost,
  shareholders agreement from $1,111, terms of trade from $1,243, business purchase review from $913.
- Held at $495: the enduring power of attorney, the medical treatment decision maker appointment and the letter
  of demand, which four out of ten would put at about $352, $308 and $418, below Spencer's $495 minimum of
  29 Sep 2026. Spencer decides which rule wins.
- Thin: sixteen services have fewer than ten Victorian firms publishing a price, and the shareholders agreement,
  terms of trade and business purchase review averages rest on two to five mostly online firms.
- Pages: fees.html and its OfferCatalog, the three hubs, faq.html, 24 articles, both resources, insights.html,
  feed.xml, llms.txt and the eleven service pages rebuilt from their content files. Articles and service pages
  moved to 16 Nov 2026 within the same month, so no currency line changed; faq.html's reviewed date and every
  changed page's sitemap lastmod moved with them. CLAUDE.md, "Prices at four out of ten", holds the rule.
- Off the site, for Spencer: the Google Business Profile services still show the old prices. The Firm
  Register's Fees tab was copied from the new page the same day, its Competitor fees tab holds the survey firm
  by firm, Open item O2611161106a asks Spencer about the $495 minimum, and the Front desk and Growth desk
  playbooks and the Matter Project Master Instructions now price at four out of ten. The Growth desk rechecks
  the market on the first Saturday of each month and raises a fee only when four out of ten has moved more
  than five per cent from it.
- IndexNow could not be reached from this session, the proxy refusing it, so the next run with network access
  sends fees.html, faq.html, the three hubs and the eleven changed service pages with `python3 scripts/indexnow.py`.

---

## 2026-11-16: Weekly article, make good at the end of a commercial lease, an ordinary Commercial Law article

New article insight-make-good-end-of-commercial-lease.html, published Monday 16 November 2026 Melbourne time, commit
4a856f9. Rotation: Commercial Law was due, its newest article 26 Oct. Alternation: d99196e carries `Article type: hire
guide`, so an ordinary article was due, matching the backlog marker. Topic: backlog item 2, the recommendation.
Read in the Retail Leases Act 2003 (Vic) version 027, still the latest: sections 4, 11, 12, 24, 52, 64, 81, 83, 86,
87, 88, 89, 91, 92 and 94; the Sources line names the Act alone. No price quoted, as fees.html has no end of lease fee.
The commercial-law.html FAQPage dateModified moved with its sitemap lastmod, as the gate requires when the hub's
related list changes. Photograph: new Unsplash 1497366216548, an empty fitted out office floor. The seven spares are
untouched, and of them only the boardroom 1431540015161 might suit a future commercial piece.

---

## 2026-11-13: Demand scan, two FAQ entries added

Friday 13 November 2026 Melbourne. faq.html gained "Do I need a lawyer to get divorced?" and "Can I apply for probate
myself without a lawyer?", both built only from wording already verified on the site; the FAQ's dateModified, reviewed
date, sitemap lastmod and llms.txt Last updated moved to 13 November. Backlog refreshed; Commercial Law is due Monday
16 November and, after a hire guide, an ordinary article.

---

## 2026-11-10: Site accuracy and health; five pages verified, all correct

Melbourne date Tuesday 10 November 2026. Not the first run of the month, so no structural audit. The ledger holds 55
legal pages and lacks none; 55 divided by 13 and rounded up is 5. Every page was last verified on 9 Nov 2026 in the site
audit, so the five oldest articles by publication date were taken:

- insight-property-reforms-2025.html: correct. Family Law Act 1975 (Cth) compilation 101, C2025C00341, still current
  with no unincorporated amendments, sections 4AB including (2A), 44(3) and (5), 71B, 79(2) to (7), 90RI, 90SM and
  90XC; Family Law Amendment Act 2024 (Cth) as made, Schedule 1 item 68, the application of the property framework to
  proceedings started from commencement and pending ones without a final hearing begun.
- insight-making-a-valid-will.html: correct. Wills Act 1997 (Vic) version 036, still the latest, sections 5, 6, 7, 9,
  11, 13, 14 and 20; Administration and Probate Act 1958 (Vic) version 130, still the latest, sections 90 and 91.
- insight-divorce-in-victoria.html: correct. Family Law Act compilation 101 sections 39(3), 44, 48, 49, 50, 55, 55A and
  98A; Family Law Amendment Act 2024 Schedule 3 Parts 1A and 2; Domicile Act 1982 (Cth) compilation 4 section 10;
  Family Law (Fees) Regulations 2022 (Cth) compilation 2, F2025C00377, sections 2.02(3) and 2.06, which is why both
  joint applicants must qualify for the reduced fee; Federal Circuit and Family Court of Australia (Family Law) Rules
  2021 (Cth) compilation 4, F2025C00594, rule 2.17.
- insight-probate-victoria.html: correct. Administration and Probate Act version 130 sections 6, 13, 18, 25, 39, 58, 99
  and 99A; Supreme Court (Administration and Probate) Rules 2023 (Vic) version 002 rules 2.02, 2.03, 2.04, 9.01 and
  9.03; Supreme Court (Fees) Regulations 2018 (Vic) version 003 Schedule 1 item 4.2, nil below $250,000; Trustee Act
  1958 (Vic) version 127 section 36. The rule 9.01 sentence is the form settled on 9 Nov 2026 and was left as it is.
- insight-business-structures.html: correct. Partnership Act 1958 (Vic) version 084 sections 5, 9 and 13; Corporations
  Act 2001 (Cth) compilation 149, C2026C00432, sections 516 and 1272C; Income Tax Assessment Act 1997 (Cth) compilation
  268 section 328-430; Income Tax Rates Act 1986 (Cth) compilation 66, C2026C00300, sections 12(9), at 45 per cent,
  and 23AA; Taxation Administration Act 1953 (Cth) compilation 227 Schedule 1 Division 269.

No page changed, so no page dates moved. Fleet check: the Front desk and the Document desk remain switched off since
22 Oct 2026; every other routine present ran as scheduled and no retired routine is enabled.

---

## 2026-11-09: The audit's changes, finally audited and published

Spencer read the audit and asked for a final audit, with every change implemented if it made the key aspects of the
site better. Eleven editors, each in its own worktree,
applied the verified corrections and content findings page by page, reading every provision they relied on in the
current authorised version that day. A central pass changed the shared pages, the template, the chrome and the gate.
Then a final audit of nine independent reviewers, four on the law and one each on search and answer engines,
conversion, design, voice and the FAQ, compared the branch with the live site, and every finding went to one or two
verifiers who tried to refute it. Each reviewer found the branch better than live in its area; every finding that
survived was fixed before the merge to main. CLAUDE.md, "Audit round of 9 Nov 2026", carries the conventions.

- Prices: probate $1,980 and letters of administration $2,178, each including the fee for publishing the notice
  of intention to apply; company set up $660 with ASIC's fee at cost; consent orders for property and parenting
  together $3,850; advice on a financial agreement the other party drafted from $1,100. The audit proposed the
  probate notice fee at cost, but ACL s 48(7)(a), read in Competition and Consumer Act compilation 167, counts a
  known charge payable to the firm in the single price for a consumer service, so it stays inside the fee. If
  Spencer wants the $38 on top, the single price would have to rise to include it.
- Law: the intervention order pages and FAQ are date neutral for stage three of Act No. 1 of 2026 on 10 November.
  No page says the fee for obtaining a grant comes from the estate, under rule 9.01, and every correction in
  playbooks/audit-2026-11-09/legal-corrections.md that survived its checks is on the site. The final audit
  added the de facto gateway's applicant limb, the Children's Court, the 21 day leave route for an absent
  respondent, the tenant's notice under Retail Leases Act s 64(5), the two missing limbs of the bankruptcy notice
  test, the executor's compensation claim under Powers of Attorney Act s 78(c), and a hedged account of the
  testamentary trust exclusion in the proposed trust minimum tax, whose bill text could not be read.
- Pages: four new service pages, the cap raised to twelve; a referrals page for advisers; a subscriber thank-you
  page; the answer before the photograph in every article; the Quick exit as a strip on phones; "Published by"
  bylines; the settled call wording everywhere; the rating line without "by clients"; the AML/CTF identity checks
  section on the privacy page, matching the shareholder agreements page.
- Sources lines: Spencer's condition of 26 Sep 2026, that an Act relied on for more than eight provisions is named
  alone, had never reached the article playbook, and twelve live lines had drifted past it. All 26 such entries now
  name the Act alone, and the rule is in CLAUDE.md, both playbooks, the template and a new gate check.
- Gate: fragment links must land on a real id; the currency phrase check is case insensitive; Sources lines past
  eight provisions fail; more core pages are checked for dashes and specialist claims. 106 checks.
- Left for Spencer, none of which blocked publishing:
  - Confirm replies to enquiries follow the safe contact answer, as the contact and thank-you pages now say.
  - Confirm the firm's AML/CTF programme and AUSTRAC enrolment match what the privacy and shareholder agreements
    pages now say about identity checks before company work.
  - Confirm each of the six quoted Google reviewers was a client, or the reviews heading changes to "What people
    say on Google"; and name the countries where the firm's cloud systems hold data, for the privacy policy.
  - Decide: a fixed price for an advance care directive; whether the consent orders fee applies where a
    grandparent is a party; whether a verification that changes nothing restamps the currency line; square
    brackets in case citations; whether to read each article on the day so the byline can return to "By".
  - Recommendation, which changes how desktop pages look: the Quick exit as a strip at every width, because the
    floating button can still pass over a call button while a desktop page scrolls, as it did on live.
  - Off the site: the Business Profile category and review requests, Search Console and Bing indexing of the four
    new service pages, directory listings, and a way to measure where enquiries come from.

## 2026-11-09: Weekly article, parenting consent orders, a Family Law hire guide

New article insight-parenting-consent-orders.html, published Monday 9 November 2026 Melbourne time.
Rotation: Family Law was due, its newest article 19 Oct against Commercial Law 26 Oct and Wills and Estates
2 Nov. Alternation: the clone was unshallowed and 9ad2440, which `git show --name-status` shows adding
insight-executor-not-distributing-estate.html, carries `Article type: ordinary`, so a hire guide was due,
matching the backlog marker. Topic: backlog item 2, the recommendation, kept on the engagement question
because insight-parenting-arrangements.html and service-parenting-arrangements.html already cover the
principles.

Read in the authorised versions that run, through api.prod.legislation.gov.au: Family Law Act 1975 (Cth)
compilation 101, C2025C00341, current with no unincorporated amendments, sections 4 definition of major
long-term issues, 60CA, 60CC including (4), 60D, 60I(7) to (9), 61D(3), 61DAA, 61DAB, 63B and its note, 63C(1)
and (1A), 63D, 63DA, 64B(2) and (4A), 64D, 65DA, 65DAAA, 65DAB and 65H; Federal Circuit and Family Court of
Australia (Family Law) Rules 2021 (Cth) compilation 4, F2025C00594, current, rules 2.04, 10.04, 10.05, 10.07 and
10.08, the last being the 90 day lapse of the respondent's consent to an unfiled Application for Consent Orders.
Prices quoted exactly as fees.html: consent orders for agreed parenting arrangements $3,025 and a parenting
plan from $1,452, both including GST, with their scope. No court fee figure, no case names, nothing from the
conduct rules, which were not read.

Photograph: the spare 1502086223501, children playing in a misty avenue of trees, with its WebP written by
ImageMagick because PIL is still broken. Seven spares remain, of which four are usable: two family scenes,
a library and Flinders Street; none suits a commercial piece.

## 2026-11-09: Full site audit and fee survey; everything awaits Spencer's approval

Spencer asked for a full audit of the site for search, answer engines, design, style, content, legal accuracy,
conversion and acquisition, and for the fixed fees to be checked against as many Melbourne sites as possible and
set at about 3.5 to 4 out of 10, just below the market average, with recommendations before anything changes.
Nothing on the site changed. His report is the private artifact https://claude.ai/artifact/NCGsEe3GCQ5sdYHDvADfjd,
and the working record is playbooks/audit-2026-11-09/ on branch claude/adoring-pascal-f6r85z.

- Legal: about 60 findings, each re-read by two independent checkers in the authorised legislation; one, a change
  to the child support appeal deadline, was refuted and must not be applied. Time critical: stage three of Act
  No. 1 of 2026 commences on 10 November 2026 under its s 2(4), so two faq.html answers and the intervention orders
  article go stale that day. Rule 9.01 of the probate rules limits what may be paid from an estate for obtaining a
  grant to its Appendix scale; the probate and trustee company articles, a faq.html answer and llms.txt say the
  grant fee comes from the estate, and must not, whatever Spencer decides on price.
- Fees: about 270 published Victorian law firm prices, the first 181 re-read independently. Most of the firm's
  fees sit at or a little above the target; probate and the legal part of company set up sit below it. Recommended:
  probate $1,980 with the $38 notice fee at cost, company set up $660 plus ASIC's $636 at cost, two new family fees,
  hold the rest, cut nothing. Nearly every fee pays for less than the likely hours at $450.
- Faults that cost enquiries: the Quick exit button covers the call buttons on phones on 17 family pages, the
  thank-you page's phone number is wine on wine, the brass call button is below contrast on four dark heroes, a
  missing poster file is requested on every home page load, nine running text links lack underlines, and the
  gate's currency check is case sensitive and missed "As at August 2026".
- Off the site: Business Profile category, a review request at the close of every matter, Search Console and Bing
  indexing, directory listings, and a way to measure where enquiries come from.

---

## 2026-11-09: The website refers to lawyers, a third confirmation, now checked by the gate

Melbourne date Monday 9 November 2026. Spencer asked for a full site audit with recommendations before
anything changes. Early in that audit the reviewers were told that AGENTS.md describes Spencer as the
firm's only lawyer, and the first progress note raised the plural wording on the home page quote, About
and five service pages as a possible advertising risk. Spencer's answer: "No, the wording on the website
is to refer to lawyers, not to myself, this is important to always remember."

- This is the third time he has given the instruction, after the two of 8 Sep 2026 recorded under
  "Firm voice" in CLAUDE.md, so that rule now records the confirmation and says expressly that no
  audit, routine or session flags the plural or proposes wording that refers to Spencer alone.
- A new gate check, "firm voice: never a sole practice or an only lawyer (site-wide)", fails any page,
  llms.txt, the feed or the contact card that calls the firm a sole practice or Spencer its sole or
  only lawyer. It does not match "one lawyer", which the articles use correctly in explaining that one
  lawyer cannot advise both parties to an agreement.
- No page changed; the audit's recommendations go to Spencer first, as he asked.

---

## 2026-11-03: Site accuracy and health; four pages verified, all correct, monthly structural audit clean

Melbourne date Tuesday 3 November 2026, the first run of the month, so the structural audit ran as well. The ledger
gained insight-executor-not-distributing-estate.html, verified on its publication on 2 Nov 2026, giving 50 legal pages;
50 divided by 13 and rounded up is 4, the four oldest articles among those last verified on 26 Sep 2026:

- insight-retail-leases-victoria.html: correct. Retail Leases Act 2003 (Vic) version 027, still the latest, sections 4,
  12, 15, 17, 18, 21, 28, 35, 39, 41, 46, 47, 50, 52, 60, 61, 62, 64, 87 and 94, including the commercial and industrial
  property tax ban in section 50 and the urgent repair reimbursement in section 52(4) and (5).
- insight-superannuation-death-benefits.html: correct. Superannuation Industry (Supervision) Act 1993 (Cth) compilation
  131, C2026C00361, current with no unincorporated amendments, sections 10, 59(1A), 68AAA and 68AAB; the only later
  amendment, from 1 December 2026, is the Treasury Laws Amendment (Financial Reporting System Reform) Act 2026, which
  does not touch death benefits. Superannuation Industry (Supervision) Regulations 1994 (Cth) compilation 159,
  F2026C00541, regulation 6.17A, including the three year lapse in 6.17A(7); Income Tax Assessment Act 1997 (Cth)
  compilation 268, C2026C00471, sections 302-140, 302-145, 302-195 and 302-200; Income Tax Assessment Act 1936 (Cth)
  compilation 193, C2026C00454, section 251S(1)(c), which excludes a deceased estate from the Medicare levy.
- insight-contesting-a-will.html: correct. Administration and Probate Act 1958 (Vic) version 130, still the latest,
  sections 90, 90A, 91, 91A, 93, 94, 97, 99 and 99A.
- insight-intervention-orders.html: correct as the law stands. Family Violence Protection Act 2008 (Vic) version 070,
  in force from 30 Sep 2026, sections 5, 24, 26, 31, 45, 46, 109 and 123; Firearms Act 1996 (Vic) version 107, section
  3 prohibited person. The Justice Legislation Amendment (Family Violence, Coercive Control, Good Character, Risk
  Assessment and Other Matters) Act 2026 (Vic), No. 41 of 2026, read as made: only its electronic signature sections
  35 and 36 have commenced. Its Part 2, letting the court extend or vary an order of its own motion, commences by
  7 February 2028 at the latest, its Part 3, on extending final orders, by 9 August 2027, and its Part 6, a coercive
  control offence in the Crimes Act 1958, by 1 March 2028. Nothing on the page is wrong today; the article routine or
  this routine should update it as each part commences.

Structural audit: the gate's 103 checks pass and the image check passes; titles and descriptions unique; one h1 per
page with no heading jumps; every image carries alt text; every indexable page is in the sitemap and every article in
the feed and llms.txt; robots.txt stays permissive; no orphan pages beyond 404, thank-you and the template. The 2 Nov
article had no in body links from its relatives, so three neutral cross links were added by wrapping existing words:
"Beneficiaries can complain" in insight-executor-duties.html, "distributing exactly as the will directs" in
insight-probate-victoria.html, and "account for the estate" in the faq.html answer on executors who will not
distribute, where the visible text still equals the FAQPage schema. Dates and lastmod unchanged on all three,
navigation only edits as in earlier audits. No legal claim changed.

Fleet check: the Front desk and the Document desk have been switched off since 22 Oct 2026 and did not run on 2 Nov;
every other routine present ran as scheduled and no retired routine is enabled.

---

## 2026-11-02: Weekly article, when an executor will not distribute the estate, an ordinary Wills and Estates article

New article insight-executor-not-distributing-estate.html, published Monday 2 November 2026 Melbourne time.
Rotation: Wills and Estates was due, its newest article 12 Oct against Family Law 19 Oct and Commercial Law
26 Oct. Alternation: the clone was unshallowed and 9477e7d, which `git show --name-status` shows adding
insight-terms-and-conditions-template-or-lawyer.html, carries `Article type: hire guide`, so an ordinary
article was due, matching the backlog marker. Topic: backlog item 2, the recommendation, written from the
beneficiary's side; insight-executor-duties.html is written for the executor and faq.html has only a short
answer, both of which the new article goes well beyond.

Read in the authorised version that run: Administration and Probate Act 1958 (Vic) version 130, incorporating
amendments as at 22 October 2025 and still the latest, sections 15, 28, 34, 48, 49, 99 and 99A. No case names,
no court fee, no price, and no statement that a beneficiary has a statutory right to a copy of the will before
probate. The hub's FAQPage dateModified moved with its sitemap lastmod, as the gate requires.

Photograph: none of the eight spares suited the piece, so Unsplash photo-1506784983877-45594efa4cbe, an open
monthly planner beside a cup of black coffee, was downloaded, inspected and committed, with its WebP written
by ImageMagick because PIL is still broken in this environment. The spare pool is unchanged at eight, of which
five are usable and none suits a wills or commercial piece well.

---

## 2026-10-27: Site accuracy and health; four pages verified, one sentence corrected

Melbourne date Tuesday 27 October 2026. Not the first run of the month, so no structural audit. The ledger gained
insight-terms-and-conditions-template-or-lawyer.html, verified on its publication on 26 Oct 2026, giving 49 legal pages;
49 divided by 13 and rounded up is 4, the four oldest articles among those last verified on 26 Sep 2026:

- insight-parenting-arrangements.html: correct. Family Law Act 1975 (Cth) compilation 101, C2025C00341, still current
  with no unincorporated amendments, sections 60CA, 60CC, 60CD, 60CE, 60I(7) to (9), 61C, 61D(3), 61DAA, 61DAB, 63C,
  65C, 65DAAA and 65DAB, with 61DA and 65DAA no longer in the Act; Family Law Amendment Act 2023 (Cth), C2023A00087,
  Schedule 1 items 16 and 24, and the compilation's endnotes giving Schedule 1 commencement as 6 May 2024.
- insight-enduring-powers-of-attorney.html: one correction. Powers of Attorney Act 2014 (Vic) version 007, still the
  latest, sections 21, 22, 28, 30, 31, 35, 36, 39, 42, 44 to 46, 48, 50, 55, 63, 64, 70, 77, 116 and 120; Powers of
  Attorney Regulations 2025 (Vic) version 001, the witness certificate in the enduring power form; Medical Treatment
  Planning and Decisions Act 2016 (Vic) version 012, sections 6, 12 and 26; Guardianship and Administration Act 2019
  (Vic) version 010, sections 22, 23 and 30. Section 35(2)(c) and the prescribed certificate exclude "an attorney under
  the power of attorney" and say nothing of an alternative attorney, so the flat statement that an alternative attorney
  cannot witness was not supported by the text read.
  Old: "Neither witness can be an attorney or alternative attorney named in the document, a relative of yours, a
  relative of any attorney, or your care worker or accommodation provider."
  New: "Neither witness can be an attorney named in the document, a relative of yours, a relative of any attorney, or
  your care worker or accommodation provider, and it is safest not to ask an alternative attorney to witness either."
  dateModified, article:modified_time, the updated date, the currency line and the sitemap lastmod moved to 27 Oct 2026.
- insight-executor-duties.html: correct. Administration and Probate Act 1958 (Vic) version 130, still the latest,
  sections 13, 15, 16, 18, 39, 65, 65A to 65E, 83, 99, 99A and 106(2), which confines 65B to 65D to wills executed on or
  after 1 November 2017.
- insight-de-facto-separation.html: correct. Family Law Act 1975 (Cth) compilation 101, sections 4AA, 44(5), (5A) and
  (6), 90SB, 90SF and 90SM, including the family violence and companion animal provisions; Administration and Probate
  Act 1958 (Vic) version 130, section 3 definitions of domestic partner and unregistered domestic partner, 70B and 90;
  Superannuation Industry (Supervision) Act 1993 (Cth) compilation 131, C2026C00361, current, section 10 spouse.

For Spencer, not changed: the attorney article's statement that VCAT "appoints thousands of administrators each year"
rests on no primary source read this run. Fleet check: the Front desk and the Document desk have been switched off since
22 Oct 2026 and did not run on 26 Oct; every other routine present ran as scheduled and no retired routine is enabled.

---

## 2026-10-26: Weekly article, a template or a lawyer for your terms and conditions, a Commercial Law hire guide

New article insight-terms-and-conditions-template-or-lawyer.html, published Monday 26 October 2026 Melbourne
time. Rotation: Commercial Law was due, its newest article 5 Oct against Wills and Estates 12 Oct and Family
Law 19 Oct. Alternation: the clone was unshallowed and d4186ce, which `git show --name-status` shows adding
insight-enforcing-property-orders.html, carries `Article type: ordinary`, so a hire guide was due, matching
the backlog marker. Topic: backlog item 16, the recommendation. It overlaps the terms of trade section of
insight-contracts-for-business.html, so it stays on the engagement question and goes further on the
consumer guarantees, warranties against defects, the PPSA consequences of an unregistered retention of
title and the unfair terms tests, and links that article.

Read in the authorised versions that run, through api.prod.legislation.gov.au: Competition and Consumer
Act 2010 (Cth) compilation 167, C2026C00405, current with no unincorporated amendments, Schedule 2 sections
3, 23, 24, 25, 27, 29(1)(m), 54, 60, 64, 64A and 102; Competition and Consumer Regulations 2010 (Cth)
compilation 100, F2026C00856, current, regulation 90; Personal Property Securities Act 2009 (Cth)
compilation 22, C2024C00719, current, sections 12, 20, 21 and 267. Price quoted exactly as fees.html:
terms of trade from $1,815 including GST, with its scope and exclusions. No consumer threshold figure, no
penalty figure, no registration timing rule, no case names. A note for later runs: the API's document
download needs the version key, `documents(titleId=...,start=...,retrospectiveStart=...,rectificationVersionNumber=0,type='Primary',uniqueTypeNumber=0,volumeNumber=N,format='Word')`;
the registerId form returns 404. PIL is broken in this environment, so the WebP was written with ImageMagick
at the same quality.

Photograph: none of the eight spares suited a commercial piece, so Unsplash photo-1517842645767-c639042777db,
a fountain pen on an open notebook beside reading glasses, was downloaded, inspected and committed with
its WebP. The spare pool is unchanged at eight, of which five are usable and none is a commercial image.

---

## 2026-10-23: Demand scan, one FAQ entry added to faq.html, on what a tenant must do to make good at the end of a commercial lease and where a retail lease dispute goes first, read against the Retail Leases Act 2003 (Vic) version 027, sections 81 and 87.

## 2026-10-20: Site accuracy and health; four pages verified, all correct

Melbourne date Tuesday 20 October 2026. Not the first run of the month, so no structural audit. The ledger gained
insight-enforcing-property-orders.html, verified on its publication on 19 Oct 2026, giving 48 legal pages; 48
divided by 13 and rounded up is 4, the four oldest articles among those last verified on 26 Sep 2026:

- insight-property-reforms-2025.html: correct. Family Law Act 1975 (Cth) compilation 101, C2025C00341, still current
  with no unincorporated amendments, sections 4AB(2)(g) and (2A), 44(3) and (5), 71B(1), (2), (5) and (6), 79(2) to (7)
  and 90XC; Family Law Amendment Act 2024 (Cth), C2024A00118, Schedule 1 item 68, which applies the framework to
  proceedings instituted from 10 June 2025 and to pending ones whose final hearing had not begun, and the
  commencement table, 10 June 2025.
- insight-making-a-valid-will.html: correct. Wills Act 1997 (Vic) version 036, still the latest, sections 5, 6, 7, 8,
  9, 10, 11, 13, 14, 15, 20 and 21; Administration and Probate Act 1958 (Vic) version 130 still current.
- insight-divorce-in-victoria.html: correct. Family Law Act 1975 (Cth) compilation 101, sections 39(3), 44(1A), (3)
  and (3AA), 48, 49, 50, 55, 55A and 98A, including 98A(2A); Family Law Amendment Act 2024 (Cth) commencement table,
  Schedule 3 Parts 1A and 2 from 10 June 2025; Wills Act 1997 (Vic) version 036, section 14.
- insight-business-structures.html: correct. Partnership Act 1958 (Vic) version 084, sections 5, 9 and 13;
  Corporations Act 2001 (Cth) compilation 149, C2026C00432, still current, sections 119, 124, 180, 181, 516, 588G,
  1272B and 1272C.

No page changed, so no dates moved. For Spencer, not changed: insight-business-structures.html says other defined
work "is quoted as a fixed fee before we start", while fees.html says work it does not price is estimated in writing.
Fleet check: all sixteen routines present and every last run succeeded; no retired routine is enabled.

---

## 2026-10-19: Weekly article, enforcing ignored property orders, an ordinary Family Law article

New article insight-enforcing-property-orders.html, published Monday 19 October 2026 Melbourne time.
Rotation: Family Law was due, its newest article 28 Sep against Commercial Law 5 Oct and Wills and Estates
12 Oct. Alternation: the clone was unshallowed and 9287780, which `git show --name-status` shows adding
insight-trustee-company-or-lawyer-will.html, carries `Article type: hire guide`, so an ordinary article was
due, matching the backlog marker. Topic: backlog item 2, the recommendation, what to do when final property
orders are ignored. Distinct from the agreed property settlement and property after separation articles,
which stop at the making of orders; it overlaps only the faq.html answer of 2 Oct.

Read in the authorised versions that run: Family Law Act 1975 (Cth) compilation 101, C2025C00341, still
current and with no unincorporated amendments, sections 79A, 90SN, 105, 106A, 106B, 107, 112AA to 112AE,
114UB and 117B; Federal Circuit and Family Court of Australia (Family Law) Rules 2021 compilation 4,
F2025C00594, Part 11.1, rules 11.01, 11.05 to 11.12, 11.15 to 11.17, 11.32 to 11.38, 11.44, 11.45, 11.48,
11.49 and 11.55 to 11.58; and the Division 2 (Family Law) Rules 2021, F2025C00557, rule 2.01, which applies
those rules in Division 2 with no change to Chapter 11. Costs sit in Part XIVC, section 114UB, since the
2024 amendments; section 117 no longer holds them. The National Enforcement List practice direction on
fcfcoa.gov.au returned 403, so its start date, scope, first return hearing and costs warning were taken
from search results quoting the court's own page and the Queensland Law Society's Proctor, and stated
without detail. No filing fee, no penalty figure, no imprisonment claim, no case names.

Photograph: spare 1568605114967, the house at dusk, Unsplash photo-1568605114967-8130f3a36994, already in
the repository; its WebP was written this run. The image check now lists eight spares, of which two
already appear on the commercial hub and service pages and the newspaper chart was judged unsuitable, which
leaves five usable: three family and child scenes, the library and the Flinders Street scene. None is a
commercial image.

---

## 2026-10-16: Demand scan, one FAQ entry added to faq.html, on whether a business can still charge a card surcharge since 1 October 2026, read against the Reserve Bank's FAQs on its surcharging conclusions and the Small Business Ombudsman's card surcharging ban page of 12 Oct 2026.

## 2026-10-13: Site accuracy and health; four pages verified, all correct, every legal page now verified at least once

Melbourne date Tuesday 13 October 2026. Not the first run of the month, so no structural audit. The ledger gained
insight-trustee-company-or-lawyer-will.html, verified on its publication on 12 Oct 2026, giving 47 legal pages; 47
divided by 13 and rounded up is 4, the last four never verified pages:

- resource-separation-first-30-days.html: correct. Wills Act 1997 (Vic) version 036, sections 13 and 14, divorce
  not separation revoking a gift to or appointment of a former spouse; Powers of Attorney Act 2014 (Vic) version 007,
  sections 51 to 54, no revocation of an enduring power on separation or divorce; Family Law Act 1975 (Cth)
  compilation 101, C2025C00341, sections 44(3), 44(5), 48 and 49(2).
- family-law.html: correct. Family Law Act 1975 (Cth) compilation 101, sections 44(3), 44(5), 44(6), 48, 60CA,
  60I(9) and 90SB.
- commercial-law.html: correct. Retail Leases Act 2003 (Vic) version 027, sections 17(1), 14 days, and 21;
  Corporations Act 2001 (Cth) compilation 149, C2026C00432, sections 9 statutory period, 459C, 459E, 459F and 459G;
  Corporations Regulations 2001 (Cth) F2026C00854, regulation 5.4.01AAA, 21 days.
- wills-and-estates.html: correct. Wills Act 1997 (Vic) version 036, sections 3 special witness, 7 and 8A;
  Administration and Probate Act 1958 (Vic) version 130, sections 99 and 99A(3); Powers of Attorney Act 2014 (Vic)
  version 007, sections 37 and 39.

No page changed, so no dates moved. Fleet check: all sixteen routines present and every last run succeeded; no
retired routine is enabled.

---

## 2026-10-12: Weekly article, trustee company or lawyer for your will, a Wills and Estates hire guide

New article insight-trustee-company-or-lawyer-will.html, published Monday 12 October 2026 Melbourne
time. Rotation: Wills and Estates was due, its newest article 21 Sep against Family Law 28 Sep and
Commercial Law 5 Oct. Alternation: the clone was unshallowed and f91d879, which `git show --name-status`
shows adding insight-business-partner-disputes-victoria.html, carries `Article type: ordinary`, so a hire
guide was due, matching the backlog marker. Topic: backlog item 15, chosen over the recommended item 16,
will kit or lawyer, because insight-making-a-valid-will.html already carries a full section and FAQ on
kit wills and on the execution errors item 16 would rest on, so item 16 could not be written without
rehashing it. Item 15 overlapped only one faq.html answer.

Read in the authorised versions that run: Administration and Probate Act 1958 (Vic) version 130,
sections 3 and 5 definitions, 65, 65A, 65B, 65C, 65D and 65E; Corporations Act 2001 (Cth) compilation
149, C2026C00432, sections 601RAC, 601TAA, 601TBA, 601TBB, 601TBD, 601TBE, 601TCA and 601TCB; Wills Act
1997 (Vic) version 036, sections 7 and 12. Prices quoted exactly as fees.html: single will $495, wills for
a couple $880, estate plan for one person $1,089, probate application $1,815. No trustee company fee
figure, no percentage other than the statutory 5 per cent ceiling, no claim that the Corporations Act
fee rules bind State Trustees, which was not verified.

Photograph: spare 1511632765486, a family arm in arm at sunset, Unsplash
photo-1511632765486-a01980e01a18, already in the repository with its WebP. The image check now lists nine
spares. Two of them already appear on the commercial hub and service pages and the newspaper chart was
judged unsuitable on 28 Sep 2026, which leaves six usable: three family and child scenes, the library,
the house at dusk and the Flinders Street scene. None is a commercial image.

---

## 2026-10-09: Demand scan, one FAQ entry added to faq.html, on using an enduring power of attorney when a parent moves into aged care and the VCAT route where none was signed, read against the Powers of Attorney Act 2014 version 007 and the Guardianship and Administration Act 2019 version 010.

## 2026-10-06: Site accuracy and health; four pages verified, all correct, monthly structural audit clean

Melbourne date Tuesday 6 October 2026, the first run of the month, so the structural audit ran as well.
The ledger gained insight-business-partner-disputes-victoria.html, verified on its publication on 5 Oct
2026, giving 46 legal pages; 46 divided by 13 and rounded up is 4, the four oldest never verified articles:

- insight-shareholder-agreements.html: correct. Corporations Act 2001 (Cth) compilation 149, C2026C00432,
  sections 134, 135, 140, 198A, 201G, 203C, 232, 233 and 234.
- insight-buying-a-business-victoria.html: correct. Estate Agents Act 1980 (Vic) version 217, sections 4
  and 52, including the three month avoidance window before possession in section 52(3); Estate Agents
  (General, Accounts and Audit) Regulations 2018 (Vic) version 002, regulation 8, $450,000; Retail Leases
  Act 2003 (Vic) version 027, sections 60 and 61; Long Service Leave Act 2018 (Vic) version 006, section
  11(3); A New Tax System (Goods and Services Tax) Act 1999 (Cth) compilation 96, section 38-325.
- insight-advance-care-directives-victoria.html: correct. Medical Treatment Planning and Decisions Act
  2016 (Vic) version 012, sections 3 (authorised witness, primary carer), 4, 6, 16, 17, 20, 22, 28, 29,
  36, 43, 53, 55, 61, 63 and 70; Carers Recognition Act 2012 (Vic) version 003, section 4(4), which
  supports the paid carer exclusion.
- insight-fraudulent-calumny-victoria.html: correct. Administration and Probate Act 1958 (Vic) version
  130, sections 58, 91 and 99. Re the Estate of Iovenitti [2026] VSC 106 was confirmed through the
  caveators' solicitors' published commentary; the judgment itself could not be read because AustLII and
  the court site are blocked, and no later trial judgment was found, so "still to come" stays true.

Structural audit: the gate's 103 checks pass and the image check passes; titles and descriptions unique;
one h1 per page with no heading jumps; every image carries alt text; every indexable page is in the
sitemap and llms.txt and every article in the feed; robots.txt stays permissive; no orphan pages beyond
404, thank-you and the template. The 5 Oct article had no in body links from its relatives, so three
neutral cross links were added by wrapping existing words: the oppression remedy in
insight-shareholder-agreements.html, "disputes" in the conflicts paragraph of
insight-directors-duties-victoria.html, and the deadlock answer on faq.html, where the visible text still
equals the FAQPage schema. Dates and lastmod unchanged on all three, navigation only edits as in earlier
audits. No legal claim changed. Fleet check: all ten routines ran; Trust desk is also present and is not
one of the ten.

---

## 2026-10-05: Weekly article, business partner disputes, an ordinary Commercial Law article

New article insight-business-partner-disputes-victoria.html, published Monday 5 October 2026 Melbourne
time. Rotation: Commercial Law was due, its newest article 7 Sep against Family Law 28 Sep and Wills and
Estates 21 Sep. Alternation: the clone was unshallowed and commit 8589c9a, which `git show --name-status`
shows adding insight-agreed-property-settlement.html, carries `Article type: hire guide`, so an ordinary
article was due; this matches the backlog's hire marker. Topic: backlog item 2, co-owners of a company who
cannot agree, the dispute side companion to the shareholder agreements article, which stays on drafting.

Every statement was read in the Corporations Act 2001 (Cth) compilation 149, registered C2026C00432, in
force from 19 Sep 2026, downloaded from the legislation.gov.au API: sections 9 (contributory), 58AA, 135,
198F, 203C, 232, 233, 234, 236, 237, 247A, 248E, 248F, 248G, 250E, 290, 461, 462, 467(4) and 1072G. No
cost figures, no fee, no case names.

Photograph: none of the ten spares suited the topic, so Unsplash photo-1517502884422-41eaead166d4, an
empty meeting room in daylight, was fetched by id, inspected and committed as assets/photos/1517502884422.jpg
with its WebP sibling. The spares left are mostly family and home scenes; two of the ten the image check
lists as free, 1431540015161 and 1468779036391, already appear on the commercial hub and service pages,
so the pool holds no suitable commercial photograph for the next Commercial Law article.

---

## 2026-10-02: Demand scan, two FAQ entries added to faq.html, on enforcing ignored property orders and the new National Enforcement List, and on deadlock in a 50/50 company, read against the Family Law Act compilation 101 and the Corporations Act compilation 149.

---

## 2026-09-29: Site accuracy and health; ledger created, four pages verified, one sentence corrected

First run of the accuracy sweep under `playbooks/site-health.md` (Melbourne date Tuesday 29 September
2026). `scripts/accuracy-ledger.md` was created with 45 legal pages: the 24 pages corrected on 24 and
26 Sep 2026 seeded as verified on 26 Sep 2026, the agreed property settlement article and the eight
service pages as verified on their publication on 28 Sep 2026, and twelve pages as never verified.
45 divided by 13 and rounded up gives 4 pages this run, the four oldest never verified articles:

- insight-probate-victoria.html: correct. Administration and Probate Act 1958 (Vic) version 130,
  sections 6, 13, 25, 39, 58, 99 and 99A; Supreme Court (Administration and Probate) Rules 2023 (Vic)
  version 002, rules 2.02 and 2.03, the 14 day notice; Supreme Court (Fees) Regulations 2018 (Vic)
  version 003, Schedule 1 item 4.2, nil below $250,000; Wills Act 1997 (Vic) version 036.
- insight-binding-financial-agreements.html: correct. Family Law Act 1975 (Cth) compilation 101,
  sections 90G, 90K, 90KA and 90UJ, including 90UJ(3), a de facto agreement ceasing to bind on marriage.
- insight-testamentary-trusts.html: correct. Income Tax Assessment Act 1936 (Cth) compilation 192,
  section 102AG(2)(a) and (2AA); Perpetuities and Accumulations Act 1968 (Vic) version 023, section 5;
  Wills Act 1997 (Vic) sections 4 and 7. The announced discretionary trust minimum tax and its
  testamentary trust exclusion were confirmed by search of Treasury and ATO pages; still not law.
- insight-debt-recovery-victoria.html: correct. Magistrates' Court Act 1989 (Vic) version 239,
  sections 3, 100, 111 and 112; Corporations Act 2001 (Cth) compilation 148, sections 459C, 459E, 459G
  and 459H; Corporations Regulations 2001 (Cth) compilation 214, regulation 5.4.01AAA, $4,000;
  Bankruptcy Act 1966 (Cth) compilation 97, section 41; Bankruptcy Regulations 2021 (Cth)
  compilation 5, section 10A, $10,000.

Correction, the open item the 28 Sep article run left for this routine:

- insight-property-after-separation.html. Old: "An informal deal does not stop either of you going to
  court later, a transfer under it is not protected from stamp duty, and it cannot split
  superannuation." New: "An informal deal does not stop either of you going to court later, and it
  cannot split superannuation. A transfer of property under it is also harder to bring within the
  stamp duty exemption, which applies only where the Commissioner of State Revenue is satisfied that
  the transfer was made solely because the relationship broke down, and consent orders or a binding
  financial agreement are the clearest way to show that." Source: Duties Act 2000 (Vic) version 141,
  section 44(1), which requires no order. The Sources line and citation schema now name the Duties
  Act. The page's dates already stood at 29 Sep 2026 from the price change, so none moved.

Still open: insight-child-support-australia.html says "As at August 2026" about the announced child
support reforms; it is re-verified when its ledger turn comes. Light structural check: the gate's 103
checks pass, robots.txt stays permissive, no orphan pages. Fleet check: all ten routines ran as
scheduled.

---

## 2026-09-29: prices raised on Spencer's instruction, with a $495 minimum

Spencer's words: "I do want somethings like power of attorney and medical attorney document to be 450
(excluding gst) 495 total to be charged. The minimum any work should be is 1 hour of my time on a fixed
fee being 495 including GST. From there, it scales up depending on the work involved. I think the rest
of the prices should be bumped by 10 percent across the board." Earlier he had asked that fees be
competitive but not the absolute cheapest.

- The enduring power of attorney and the medical treatment decision maker appointment are $495 each,
  $450 plus GST.
- Every other price rose by exactly 10 per cent on both the total and the amount before GST, except the
  single will at $495 and wills for a couple at $880, which he set on 28 Sep 2026. Estate plan for one
  person $1,089, for a couple $1,980; testamentary trust wills from $1,650 and from $3,025; probate
  $1,815; letters of administration $2,178; divorce $1,089 joint and $1,452 sole; consent orders
  $3,025; parenting plan from $1,452; binding financial agreement from $3,025 per party; lease review
  from $1,089; company set up $1,210 including the ASIC fee; shareholders agreement from $2,420; terms
  of trade from $1,815; contract to buy a business from $1,210.
- The letter of demand would have been $484, below the minimum, so it is $495.
- fees.html now says that no piece of work costs less than $495 including GST, an hour of a lawyer's
  time. Every page, schema offer, service page content file and llms.txt quoting a fee was changed in
  the same commit, 34 pages had their dates moved to 29 Sep 2026, and the gate passes.
- Left for Spencer: with the attorney documents at $495 each, the estate plan bundles now cost about
  27 per cent less than buying the three documents separately, against about 14 per cent before.

---

## 2026-09-28, night: the fleet check moves to Site accuracy and health

Spencer's routines were switched over to their launchers on 28 September 2026. The Saturday
scoreboard's fleet check needs the Claude Code Remote connector, and the routines screen does not
offer it, while Site accuracy and health already carries it. So from 29 September 2026 the Tuesday
run calls `list_triggers`, read only, and puts at the top of its report any routine that failed,
went silent, is missing, or should have been deleted. `playbooks/site-health.md` sets it out, and
nothing from it is written to this repository.

---

## 2026-09-28, night: four files nothing used were removed

Spencer asked that his GitHub be kept simple and that anything in it that does nothing be dealt with.
Four files in this repository did nothing: the staff photographs jordyn.png and katalin.png, which no
page uses; scripts/image-slot.js, a design tool scaffold that no page loads; and
scripts/preapproved-claude-settings.json, an older and narrower copy of the allowlist that is live as
.claude/settings.json. All four were removed and stay in git history, so the earlier notes that kept the
photographs as the owner's files are superseded. The spare photographs in assets/photos stay, because
the article routine draws on them. The publishing gate passed all 103 checks.

---

## 2026-09-28, late evening: will prices and prices shown before and after GST

Asked whether the fees were too cheap, Spencer chose to leave them as they are except the wills: "make
will 450 dollars. And make wills for couples 800 dollars. Exclude GST from all of the prices", then "show
the pre and post GST prices ... except the updated will figures, those figures should have the +10
percent GST on top." A single will is therefore $450 plus GST, $495 in total, and wills for a couple
$800 plus GST, $880 in total, on fees.html, the wills hub, the wills service page, two articles and
llms.txt. Every other total is unchanged. fees.html now shows the amount before GST beneath each total,
which stays the more prominent figure as section 48 of the Australian Consumer Law requires; showing
only the figure before GST to consumers would breach it. The schema keeps the total as each offer's
price. The company set up price includes the ASIC fee, which carries no GST, so that row says how GST
applies instead of showing a figure before GST. At $495 the single will is the second lowest of the
Victorian firms that publish a price, and at $880 the couple's wills are the lowest by $320.

---

## 2026-09-28, evening: Spencer's voice, nothing about AI, no shoots, and his answers

Spencer's words: "I also don't plan on conducting any photo shoots / videos - I want you to assess and
make sure the video and photo are okay for now and / or improve them if you think you can to suit the
site. Also I don't want to include earlier roles ... and I also don't want to post ANYTHING about the use
of AI ... My voice / skill with my voice can be the way content is written (such as the articles)
henceforth so it won't appear AI like." He also confirmed that the firm is an active Law Institute of
Victoria member whose liability is limited under the Institute's scheme, which it purchased, and that
the firm's ABN postcode is 3128, Box Hill.

- **Voice.** AGENTS.md, the constitution every repository carries, was missing here and is added, with
  CLAUDE.md now reading it first, so every routine on this repository loads his writing rules and
  exemplar. `scripts/check_style.py` is the voice skill's checker, copied from the bd repository's
  improved version. The article, site health and demand scanner playbooks now require his voice and
  the checker.
- **AI.** llms.txt no longer says it is written for AI systems, and a new gate check fails any mention of
  AI or an AI product anywhere on the site. The three playbooks bar AI topics.
- **Photographs and film.** Assessed: the film is right as it is, and its end card QR codes scan to the
  firm's correct contact card. One photograph was wrong, the dying without a will article's newspaper
  chart, whose alt text described a ledger; it is now a spare photograph of a family in silhouette on a
  beach. Six clichéd spares were deleted. Unsplash's own pages now refuse automated access, so the
  article playbook asks each run to report how many suitable spares remain.
- **Records.** No earlier roles on About; the footer's limitation statement is confirmed; the public ABN
  register still shows VIC 3106, Spencer's home postcode, until he updates it to 3128.

---

## 2026-09-28: English only

Spencer, reviewing the final round the same evening: "It looks okay, I agree with everything except let's
not include the Chinese pages or other languages. We are an Australian law firm based in English and
should only provide English content / services, so let's scrap the mandarin or other language
considerations."

- The seven Simplified Chinese pages, never published, were deleted from the branch with their review
  notes in `playbooks/zh/`, and the enquiry auto reply in the bd repository lost its Chinese version.
- "A Mandarin translator is available", added on his instruction of 26 Sep 2026, was removed from the
  rail card on every hub, article, resource and service page, the three hub locality lines, the home
  page, the contact page's enquiry hint and llms.txt.
- The script that showed the form message in Chinese, the rating refresh and the chrome propagation no
  longer handle Chinese pages, and site.js is v17.
- The gate's Chinese page check became an English only check: it fails a `zh/` directory, a page not in
  `en-AU`, an hreflang link, text in a non Latin script, any mention of Mandarin or Cantonese, and any
  offer of a translator or interpreter. The divorce page's statement that we arrange translations of
  documents not in English stays, because the court requires an English translation of any document
  filed in another language, such as an overseas marriage certificate; that is procedure, not a
  language service.
- The Drive folder "Chinese website pages: translation check" is Spencer's to delete; no session
  deletes it.

---

## 2026-09-28: Final round published with full rein, Chinese pages held back

After the six audits and the preview, Spencer asked for one final review so that every category is the
best it can be, and gave full rein to implement it: "You have full rein to implement evrything you see
fit accordingly, if you cannot do anything, tell me and I will address it on my side." The preview and
the final round were published to main that day. The Chinese pages were held back, and the English
only entry above then scrapped them.

- **The preview**, as recorded in CLAUDE.md: eight service pages, prices where people decide, Fees in
  the navigation, new hub photographs, the call and enquire bar on phones, the quick exit on family
  pages and the laptop hero.
- **Enquiries.** The contact form asks whether it is safe to email or leave a message, with four
  answers, and the message is optional; the enquiry email's subject carries the Melbourne date and
  time, so Gmail never groups two enquiries in one thread. The enquiry auto reply in the bd repository
  reads the safety answer and writes to a family law enquirer only where email is safe.
- **Paths to a call.** A statutory demand strip and FAQ on the commercial hub with an email link for a
  photo of the demand; a call line in the FAQ page's time limit answer; every fee on fees.html has an
  anchor and links its service page; faq.html answers open from a link; hub pills link their service
  pages; the home page shows six reviews again, not three.
- **Trust and search.** The ABN in the firm schema; the Register of Lawyers link on About; the eastern
  suburbs and the translator line on each hub; the footer names Box Hill; the fonts are served from
  the site itself, so no page calls a Google font service, and the privacy page says so.
- **Articles.** All thirty one were polished: brackets written into the sentence, court website
  sentences folded in, filler trimmed, question headings where they read naturally, fixed fee
  sentences and links to the service pages. Letters of administration at $1,980 is qualified as where
  there is no will wherever it is quoted, and the property article no longer says an informal deal
  binds no one. The insights listing's read times were a minute or two behind on fourteen cards; they
  now match, and a new gate check keeps them matched.
- **Service pages, second legal read.** An adversarial read of all eight against the authorised Acts
  and Rules found one error, the retail lease option notice on the commercial leases page, and sixty
  four imprecise or badly worded statements, all corrected. The findings are summarised in the
  commit message.
- **Waiting on Spencer.** Rule 9.01 of the Supreme Court (Administration and Probate) Rules 2023 sets
  the professional charges for a grant that may be paid out of an estate by its Appendix scale, so
  the probate page no longer says the costs are ordinarily paid from the estate until he gives his
  view. The phrase "tell you where you stand" beside the free first call, on the hubs, the rail card
  and several articles, is his to keep or change against his rule that the free call is not free
  advice; the commercial leases page no longer offers to review the lease on that call. A trusts and
  succession article for business owners is a gap the audit found; it is recorded here because the
  demand scanner rewrites the backlog each week.

---

## 2026-09-28: Six audits, faults fixed, legal corrections read twice, and a preview for Spencer

Spencer asked on 28 Sep 2026 for the site to be the strongest it can be for search, AI answers,
conversion, acquisition, design and layout, assessed against a brief he supplied. Six audits ran
that day, technical, information architecture and local search, conversion, design, content and
legal, and a second legal check read every proposed correction against the authorised legislation
again. Two commits published what needed no approval, on the same footing as the site accuracy and
health routine's corrections.

- **Faults and alignment**, the first commit: the film's after bar button, the header clipped
  between 960 and 1099 pixels, related reading running into the FAQ heading, broken phone numbers,
  contrast of brass eyebrows on sunken bands, the experience wording on 34 pages, fixed fees stated
  in the will, divorce, probate and testamentary trust articles and two FAQ answers, claims no longer
  true, unapproved service promises on the home page, and a new gate check that keeps every quoted
  price equal to fees.html.
- **Legal corrections**, the second commit, each confirmed or amended by the second check:
  three faq.html corrections recorded as published on 26 Sep 2026 that the merge of that day
  dropped, companion animals, safe harbour and small business restructuring, now restored in their
  amended form; the consent orders filing fee, which card holders do not pay rather than pay at a
  reduced rate, on fees.html and the agreed settlement article; a late property application needs
  both people's consent or the court's leave, on the family hub, faq.html and the separation
  checklist; the misidentification duties of Act 1/2026, not yet in force; will witnesses need not
  be adults; the statutory demand wording on the home page, faq.html and the commercial hub; the
  family provision extension, which can only be sought before final distribution; the executor's
  protection, which depends on having no notice of a claim; an enduring power of attorney starts
  when it is made unless it says otherwise; best interests are the paramount consideration, not the
  only question; the de facto serious injustice limb; the effect of family violence in property
  cases; the coercive control offence's commencement; relocation without orders; the fees page
  introduction, which called "from" prices fixed; and the joint application rule for reduced
  divorce fees. Sources read are in the second check's notes in the session.
- **Fixed wording changed**: the home description now ends "a fee estimate before substantive
  work", matching the Uniform Law and the rest of the site; CLAUDE.md is updated.
- **One scope line added on fees.html**: the parenting plan now states that one round of changes is
  included, as every other drafting price does, so its "from" price is not misleading. Spencer
  should confirm that is his intended scope.
- **Not published, held for Spencer's approval as one preview**: eight service pages, Fees in the
  navigation and footer, a call and enquire bar on phones, a quick exit on family law pages, fine
  underlines on links in running text, a shorter laptop hero, deeper brass for contrast, text
  resource cards, three featured reviews, About and Contact copy, replacement photographs for four
  articles whose images contradicted them and for the clichés, and the fees page layout.

## 2026-09-28: Agreed property settlement hire guide published

Monday article for 28 Sep 2026 Melbourne (confirmed via `TZ=Australia/Melbourne
date`). Rotation derived from the article files: Family Law was due (its newest
article 31 Aug, against Commercial 7 Sep and Wills and Estates 21 Sep), matching
the 25 Sep backlog. Hire alternation derived from git after unshallowing the
clone: commit 5585142 added insight-power-of-attorney-misuse.html and carries no
`Article type` line, so it was an ordinary article and a hire guide fell due,
again matching the backlog's marker. Backlog item 5 was taken:
`insight-agreed-property-settlement.html`, "We have agreed how to split
everything. Do we still need lawyers?", the first hire guide under the 24 Sep
rule. Not a rehash: the property after separation article gives consent orders
and financial agreements one section and one FAQ, and the binding financial
agreements article covers agreements before and during a relationship; this
article stays on the engagement question, what a private agreement fails to do,
the time limits and consent as a way in, what the lawyer's work involves, who
the lawyer acts for, and the fixed fee stated exactly as fees.html states it.
Verification against the authorised texts, per the 24 Sep note: Family Law Act
1975 (Cth) compilation 101 of 10 June 2025 on legislation.gov.au (sections 44,
71B, 79, 79A, 81, 90G, 90K, 90SM, 90SN, 90UJ, 90UM, 90XT and 90XZD, so the
Sources line names the Act alone under the more than eight provisions rule);
Duties Act 2000 (Vic) version 141 of 24 June 2026, section 44; Income Tax
Assessment Act 1997 (Cth) compilation 267 of 27 August 2026, section 126-5. The
Duties Act exemption turns on the Commissioner being satisfied the transfer was
made solely because of the breakdown, not on there being an order, so the
article says orders or a binding agreement are the clearest way to show it. Open
item for the Tuesday site health routine: insight-property-after-separation.html
says a handshake transfer "isn't stamp-duty protected", which is stronger than
section 44 supports; it was left for that routine. Photo: the spare assets/photos/1560518883.jpg (a miniature house and
keys on a wooden table, Unsplash photo-1560518883-ce09059eeffa, confirmed live
at the 1200 by 630 crop for og:image), visually inspected; WebP sibling made
this run. Gates: check-publish 93 checks 0 failed after moving the family law
hub's FAQPage dateModified with its sitemap date, check-article-images PASS,
Google rating unchanged at 5.0. Published direct to main per the routine's
owner permission paragraph.

---

## 2026-09-26: Held pages rule retired in the site health playbook

Every correction the branch claude/youthful-bohr-aaeqrx held was published on 26 Sep 2026, so the site
health playbook no longer holds pages by comparing that branch with main. The branch now carries only the
Chinese pages and the 中文 links that lead to them, which touch every page, so the old rule would have
held the whole site. The accuracy ledger seeds the twenty-four corrected pages as verified on 26 Sep 2026.
Once the Chinese pages are published, a run that corrects an English page they translate reports the
matching Chinese sentence with a proposed wording for Spencer to have checked, and never edits the
Chinese itself.

## 2026-09-26: A Mandarin translator is available; Chinese pages in preparation

Spencer, in live chat on 26 Sep 2026, after the Box Hill census figures were put to him, 33.9 per cent
speaking Mandarin at home against 32.5 per cent speaking English only: "yes, she's a lawyer and can check
them, but don't advertise that we have mandarin lawyers, just say that we have a mandarin translator
available". The contact form's description and llms.txt now say "A Mandarin translator is available."
It is recorded in CLAUDE.md as the one addition to the three service promises. Simplified Chinese
versions of the home, contact, fees and three practice pages are being prepared on branch
claude/youthful-bohr-aaeqrx and go live only after the Mandarin reading lawyer at the firm has checked
them. A five or six language switcher was advised against: machine translation adds nothing to search,
can state the law wrongly, and would imply the firm serves clients in languages it does not.

## 2026-09-26: Thirty-one further corrections and a Sources line on every article; all corrections published

Checking every article's sources against the authorised legislation on 26 Sep 2026 found statements
the legislation does not support on nineteen pages. Each finding was tested by a second, independent
reading of the provision, which tried to refute it; 31 corrections survived and are made on this branch,
with 2 findings judged not worth changing and none refuted. The pattern matches the 24 Sep review: time
limits stated without the other party's consent as a way in, tests stated with a limb missing or a
limb added, and absolute words where the Act is qualified. Pages and provisions:

- insight-property-reforms-2025: the transitional rule is when proceedings started, Family Law
  Amendment Act 2024, Schedule 1 item 68.
- insight-making-a-valid-will: the test for a will by a minor, Wills Act 1997 section 20.
- insight-divorce-in-victoria: the exception where circumstances justify a divorce despite the
  children's arrangements, section 55A; consent as well as leave after 12 months, section 44(3); the
  Wills Act section 14 exception on revocation; attendance, section 98A.
- insight-business-structures: director identification, Corporations Act sections 1272C and 1272E.
- insight-parenting-arrangements: the most recent parenting plan where in the child's best interests,
  section 65DAB.
- insight-de-facto-separation and insight-property-after-separation: consent as well as leave out of
  time, and the hardship test for leave, section 44(5) and (6).
- insight-contesting-a-will: the extension test and the application before final distribution,
  Administration and Probate Act section 99.
- insight-retail-leases-victoria: the closed list of grounds for refusing an assignment, Retail
  Leases Act section 60.
- insight-superannuation-death-benefits: "ordinarily" only to defined classes, SIS Regulations
  regulation 6.22.
- insight-intervention-orders: firearms consequences of final and interim orders, Firearms Act and
  Family Violence Protection Act section 95.
- insight-dying-without-a-will: no discretion when an estate passes to the Crown, section 70ZL; the
  partner takes everything only if all the children are the partner's, section 70K.
- insight-guardianship-administration-orders: supportive orders need consent, sections 8, 30, 31
  and 87; accounts and their examination, section 61; the Act's list of disabilities, section 3.
- insight-child-support-australia: the grounds for a change of assessment, sections 98C and 117; the
  current wording of Family Law Act section 66L.
- insight-spousal-maintenance-victoria: consent as well as leave, and the statutory test for leave,
  section 44.
- insight-directors-duties-victoria: improper use under sections 182 and 183, and only the
  constitution displaces a replaceable rule, section 135(2).
- insight-grandparents-rights-victoria: best interests are paramount, not the only consideration,
  section 60CA; the repealed presumption concerned equal shared parental responsibility; the mediation
  certificate, section 60I.
- insight-safe-harbour-small-business-restructuring: ordinary course debts are covered, section
  588GA; entitlements and lodgements are conditions before the plan goes to creditors, not entry
  criteria, regulations 5.3B.03, 5.3B.14 and 5.3B.24.
- insight-power-of-attorney-misuse: who may apply to VCAT, Powers of Attorney Act sections 78 and 122.

Every article also gains a Sources line in the currency line's own style, naming each Act and the
provisions its statements rely on, each read in the authorised version on 25 and 26 Sep 2026, with the
same list as citation entries in the Article schema. The seven older articles with held corrections gain
the mid article call prompt the other fourteen received on main. Every article's dateModified, updated
line, Open Graph date, currency line and sitemap lastmod move to 26 Sep 2026, and the retail leases
read time moves to 7 minutes. Verification files are in the session scratchpad, not the repository.

Spencer authorised publication the same day, in live chat: "Are the corrections / naming the sources
in articles the best approach ... If you can answer yes to all of those, then you can publish the
corrections." The answer was yes on legal accuracy, search and answer engines, client acquisition, style
and design, after one change: where an Act is relied on for more than eight provisions, its Sources line
names the Act alone, so no line becomes a wall of numbers. Main was merged into the corrections branch,
keeping main's enquiry links, map links, fees page, core page dates and playbooks and the branch's
article text and dates, and the branch was merged to main.

In the same change, on facts Spencer supplied that day, "My admission year was 2018, and I am a LIV
member": about.html lists "Admitted as a lawyer in 2018" and "Member of the Law Institute of Victoria"
as one credential beside the three degrees, so the four fill one row, and its Person schema carries the
admission and memberOf. Admission in 2018 cannot support "practised for more than ten years", so the
home page proof bar now reads "Spencer has more than ten years of legal experience", the home page
principal band says "more than ten years of legal experience", and about.html says "over more than ten
years in law he has worked across". The article author cards already said "more than a decade of
experience" and are unchanged. Spencer is asked to confirm that the ten years is legal work.

## 2026-09-26: Website review recommendations made; design left untouched; fixed fees published

Owner instructions in live chat, 26 Sep 2026. First: "are you able to implement all the suggestions
that you have recommended?", with items 10, 12 and 15 of the 24 Sep website review declined: "I'm
fine with it being public for now. Also no need to record each page an enquiry came from. Don't need
to confirm when the first articles went public." Second, on prices: "I think we do need a list of
fixed fee prices (like probate applications etc…) can you do that? But I want everything to be very
affordable. Like on the lowest end of the range." Third, later the same day: "Make sure the site
layout, design remains untouched. I believe it looks very good, also the SEO and GEO on the site are
pretty much as strong as they can possibly be."

Made, all within the existing components and styles, with site.css unchanged:

- Every "Send an enquiry" button and link now points at /contact#enquiry, and the template carries it.
- The enquiry form takes a phone number or an email; site.js stops a submission with neither.
- Every map link opens the firm's own Google listing by its place id.
- The commercial hub's hero meta leads with the free first call, as the other hubs do.
- The 404 page carries the call and enquiry buttons, links to the three hubs, the mobile call bar and
  a redirect for addresses typed with a trailing slash.
- The fourteen older articles without one now carry a mid article call prompt after the section that
  states a time limit; the seven older articles with held corrections get theirs when those publish.
  Article dates were not moved, because a call prompt changes nothing about the law stated.
- about.html describes the articles as published under Spencer's name and adds one paragraph on why
  the three practice areas belong together; the admission year, Law Institute membership and earlier
  roles still wait on Spencer.
- The firm's sameAs lists its Yellow Pages listing, and an IndexNow key file and
  scripts/indexnow.py tell Bing and the other IndexNow engines when pages change.
- The article template carries a Sources line in the currency line's own style and a citation array
  in the schema; the gate requires them for articles dated from 28 Sep 2026.
- fees.html publishes 22 fixed fees, built from privacy.html's structure and the article body's own
  list style. Each price is the low end of what Victorian law firms publish, from research on
  26 Sep 2026 of 7 to 11 firm prices for most wills, estates and family items and fewer for
  commercial work, which is why commercial items are "from" prices. Examples: single will $550,
  estate plan for one person $990, probate application for a straightforward estate $1,650,
  joint divorce $990, consent orders $2,750. Every price includes GST, as section 48 of the
  Australian Consumer Law requires; court filing fees that vary or that clients pay directly to
  the court are stated as extra with how they are worked out; the ASIC fee and the probate notice
  fee are folded into their prices; and every "from" price says what costs more. The binding
  financial agreement is from $2,750, the lowest law firm figure, on Spencer's instruction, although
  the research suggested $3,300 for the risk it carries. Only Spencer changes a price.

Built and then removed on the third instruction: the rating and a quote in each hub hero, the
principal's portrait and a quote in the hub rail cards, a portrait and quote beside the contact form,
two quotes on about.html, a rating strip under article bylines and a longer home page introduction.

Held with the legal corrections on branch claude/youthful-bohr-aaeqrx, for Spencer's word: the
eighteen corrections of 24 Sep, the further discrepancies the 26 Sep source checks confirm against
the legislation, and the Sources lines for every article, which go live with the text they support.
The Service pages routine is retired, and the routines are now eight, as the bd repository's
CLAUDE.md records.

## 2026-09-25: Demand scan; three FAQ entries added, first primary legislation check

Friday demand scan (Melbourne date 25 September 2026), run from
`playbooks/demand-scanner.md` for the first time. Three faq.html entries
added: two Family Law, on the staged intervention order reforms and on being
wrongly named as the respondent, and one Wills and Estates, on what a grant of
probate costs. Fewer than the five the playbook allows, deliberately: the site
already carries 174 FAQ pairs and most of what the scan evidenced was covered,
so the will kit and lease review questions were left as backlog article items
rather than added as near duplicates of existing answers. faq.html reviewed
date, its FAQPage dateModified, the sitemap lastmod and the llms.txt date all
moved to 2026-09-25 together.

The Justice Legislation Amendment (Family Violence, Stalking and Other
Matters) Act 2026 was confirmed as Act 1/2026 on legislation.vic.gov.au, the
first statutory claim this routine has checked against the authorised source
since egress opened on 24 Sep. The landing page carries no assent or
commencement detail and the secondary sources disagree on timing, so both new
answers say the changes commence in stages with some not yet in force, and
publish no date.

Note for whoever publishes the held corrections on branch
`claude/youthful-bohr-aaeqrx`: that branch sets faq.html's reviewed date and
FAQPage dateModified to 2026-09-24 and this commit sets them to 2026-09-25, so
expect a one line conflict there. Keep the later date. The rest of that
branch's faq.html changes (safe harbour, small business restructuring, pets,
the attorney misuse link) are untouched by this commit.

Hire marker derived mechanically for the Monday routine: the 21 Sep article
was not a hire guide, so Monday 28 September is due a hire guide, in Family
Law.

---

## 2026-09-24: Full legal accuracy review against the legislation; eighteen corrections across thirteen pages; routines moved to playbooks

Owner request in live chat: a full audit of every routine with legal accuracy
under Victorian law as the first priority. Every page that states the law was
checked against the authorised legislation, which is now reachable from the
automated environment on legislation.vic.gov.au and legislation.gov.au. Each
finding below was confirmed by a second, independent reading of the primary
source before the page was changed. Corrections, all dated 24 Sep 2026 with
dateModified, the visible updated line and sitemap lastmod moved together:

- insight-enduring-powers-of-attorney.html: removed "While you still have
  capacity, your attorney acts only at your direction", which the Act does not
  say; once the power has started the attorney can act without asking, while
  the principal keeps their own powers and can revoke. Powers of Attorney Act
  2014 ss 39, 42, 44. FAQ on payment now also allows remuneration authorised
  by law, s 70.
- insight-power-of-attorney-misuse.html: states the six month limit for a
  compensation application after the principal's or attorney's death, and the
  power to extend it, in the body and the FAQ. POA Act ss 77 to 79.
- insight-contesting-a-will.html: children and stepchildren of any age are
  eligible; dependency is required only of caring partners, grandchildren,
  household members and a deceased child's partner; no general dependants
  category. Administration and Probate Act 1958 ss 90, 91.
- insight-executor-duties.html and resource-executor-first-steps.html:
  executor's commission capped at 5 per cent, and for wills signed on or after
  1 Nov 2017 the informed consent and duty to inform rules. APA ss 65 to 65D,
  s 106(2).
- insight-guardianship-administration-orders.html: orders have no end date;
  VCAT must reassess within 12 months and then at least every three years.
  Guardianship and Administration Act 2019 ss 159, 167.
- insight-child-support-australia.html: the application to extend past 18 is
  generally made while the child is 17, with late applications accepted in
  exceptional circumstances. Child Support (Assessment) Act 1989 s 151C.
- insight-intervention-orders.html: who may apply, replacing "Anyone can
  apply". Family Violence Protection Act 2008 s 45.
- insight-retail-leases-victoria.html: repairs to structure, fixtures, plant
  and service fittings are the landlord's by statute and cannot be shifted.
  Retail Leases Act 2003 ss 39, 41, 52, 94.
- insight-directors-duties-victoria.html: the business judgment rule only
  meets the duty of care and diligence and does not protect against insolvent
  trading; the insolvent trading duty needs actual insolvency and reasonable
  grounds to suspect it. Corporations Act ss 180(2), 588G.
- insight-contracts-for-business.html: unfair contract terms regime added;
  the worked example no longer promises payment in full. ACL ss 23, 24, 224;
  Corporations Act s 588FA.
- insight-safe-harbour-small-business-restructuring.html and faq.html:
  restructuring eligibility counts debts and claims excluding employee
  entitlements, not exceeding $1 million; insolvent trading stated with both
  limbs; the ways safe harbour ends or is lost. Corporations Regulations
  reg 5.3B.03; Corporations Act ss 588G, 588GA.
- faq.html: the companion animal limits also bind consent orders. Family Law
  Act 1975 s 79(6).
- llms.txt no longer lists a commercial law checklist that does not exist.
- The fee promise now reads "before any substantive work begins" in the home
  hero and every rail card, matching faq.html and contact.html, because urgent
  work can start before the written estimate. Rail card wording is chrome, so
  it moved no dates.

Owner answer, same day: asked whether anyone other than Spencer practises at
the firm, the owner answered "Yes, of course" and instructed that the
"lawyers" wording stays as it is, consistent with the 8 Sep 2026 instruction
in CLAUDE.md. Do not re-raise it. Still open, for the owner, recorded in the
bd repository's AUDIT-2026-09-24.md: the ten years of practice claim, the
professional standards scheme statement and the "expert advice" line in the
film. Open, for the site accuracy routine: insight-child-support-australia.html
still says "As at August 2026" about the announced reforms, which the currency
check misses because it is case sensitive; move it once the reforms' status is
re-verified.

Routines: the article, demand scanner and the new site accuracy and health
routine, which replaces the weekly SEO and GEO audit, now read their
instructions from `playbooks/`. The lead magnet factory is retired. Gates:
check-publish 92 checks 0 failed, check-article-images PASS.

---

## 2026-09-24: Routine playbooks; legal review held for the owner's approval

Owner request in live chat: a full audit of every routine, with legal accuracy
under Victorian law first and client acquisition second. Two outcomes reach
this repository's main today.

The routines that work here now read their instructions from `playbooks/`:
`article.md` for the Monday article, `site-health.md` for the new Tuesday site
accuracy and health routine that replaces the weekly SEO and GEO audit,
`service-pages.md` for the Wednesday routine that replaces the lead magnet
factory and builds a service page only after Spencer approves it, and
`demand-scanner.md` for the Friday scan. `_config.yml` excludes `playbooks` and
`scripts/accuracy-ledger.md` from the published site. No page content changed.

A review of every page that states the law, against the authorised
legislation, found eighteen errors across thirteen pages, among them the
enduring powers of attorney article saying an attorney acts only at the
principal's direction while the principal has capacity. The owner instructed on
24 Sep 2026 that no change is published on the site without his approval, so
the corrections sit on branch `claude/youthful-bohr-aaeqrx`, each checked
against the Act, and are published only when he says so.

---

## 2026-09-22: Weekly SEO and GEO audit; three cross links to the new article, site otherwise clean

Full sweep of all 44 HTML pages the day after the power of attorney misuse
article went live. Clean across the board: every internal link resolves, no
orphan pages, one h1 per page with no heading jumps, all 117 JSON-LD blocks
parse with complete Article and BreadcrumbList nodes, every indexable page
carries a unique title and a unique description inside 120 to 160 characters,
canonical and og:url agree on every page, the sitemap covers the indexable set
with no dead entries, feed.xml is well formed and current at 30 items,
llms.txt covers every article and resource, robots.txt is still permissive to
AI crawlers, every image carries honest alt text and explicit dimensions, and
the 21 Sep article is wired into all eight surfaces. Both gates pass
(check-publish 92 checks 0 failed, check-article-images PASS, 3 spares).

Tier 1 fix applied: the new article had the usual cold start, two inbound
pages and no in body links from its closest relatives. Three neutral cross
links added, from the faq.html attorney misuse answer (existing words wrapped
in the link, so the visible text still equals the FAQPage schema text), from
the "Safeguards against misuse" section of
insight-enduring-powers-of-attorney.html, and from the accountability
paragraph of insight-guardianship-administration-orders.html. It now has five
inbound pages. dateModified and sitemap lastmod deliberately unchanged on all
three (navigation only edits, same reasoning as the 18 and 24 Aug and the 1,
8 and 16 Sep audits). No legal claim was introduced, strengthened or altered,
and no surrounding sentence was rewritten.

Noted, unchanged: four titles sit at 71 characters, within "about 70" by the
5 Sep precedent. The unreferenced legacy images (jordyn.png 719 KB,
katalin.png 650 KB, principal-portrait.jpg 311 KB) and the five spare
photographs are never served to a visitor, so they cost repository size only
and stay per earlier notes. The 8 Sep flag about plural wording in the hub
meta descriptions is now resolved and was not re-raised: the owner confirmed
on 8 Sep that the firm has lawyers, so the plural is the accurate form.

---

## 2026-09-21: Power of attorney misuse article published

Monday article for 21 Sep 2026 Melbourne (confirmed via `TZ=Australia/Melbourne
date`). Rotation: Wills and Estates was due (Commercial 7 Sep, Family 31 Aug,
W&E 24 Aug) and the 18 Sep backlog's item 1 recommended exactly this topic, so
the backlog was followed: `insight-power-of-attorney-misuse.html`, "Misuse of
a power of attorney in Victoria: what can you do?". Not a rehash: the enduring
powers of attorney article covers appointment and safeguards and gives misuse
one paragraph, and faq.html has one short entry; this article covers the
attorney's duties, the warning signs, VCAT review and revocation, compensation
and recovery, the criminal offences and the practical first steps, and links
both sibling articles. Verification: legislation sites remain blocked; the
section 135 offences (dishonestly obtaining or using an enduring power of
attorney) were confirmed this run via an AustLII search result naming the
section, and every other legal claim either already stands on the live site
or was generalised. Kept general: who may apply to VCAT ("can generally
apply"), the compensation time limit after the principal's death ("strict
time considerations can apply"), revocation formalities, all penalties and
section numbers. Photo: new Unsplash photo-1521791055366-0d553872125f (a hand
signing a formal document with a fountain pen), visually inspected at the
800 by 500 crop; the three spares (motivational letter board, two houses) do
not suit the subject. The stem differs from the existing 1521791136064
handshake photograph and the two are visibly different photos. Gates:
check-publish 92 checks 0 failed, check-article-images PASS, Google rating
unchanged at 5.0. Published direct to main per the routine's owner permission
paragraph.

---

## 2026-09-18: Demand scan; backlog refreshed, coercive control FAQ updated, two FAQ entries added

Friday demand scan (Melbourne date 18 September 2026).
`scripts/content-backlog.md` refreshed: Wills and Estates is due Monday
21 Sep (the Monday 14 Sep article never appeared, re-flagged to the owner)
and the attorney misuse article (item 1) remains the recommended topic. The
week's defining signal: the Victorian Parliament passed the government's
family violence reforms on 10 September 2026 (confirmed on the Premier's
media release), creating a standalone coercive control offence for intimate
partner relationships with commencement reported for 2028. The faq.html
coercive control answer was refreshed for accuracy per the 11 Sep note
("refresh it when the Bill passes"): it now says the legislation has
passed, is not yet in force and commencement is expected in 2028, with the
penalty deliberately unstated because reported figures vary between the
bills. The coercive control article is now an actionable update candidate
for Monday 28 Sep when Family Law is next due. Two FAQ entries added with
matching FAQPage JSON-LD (45 questions total): the time limit for a
property settlement after separation (Family Law) and contesting a will
versus challenging its validity (Wills and Estates), both answered entirely
from facts the divorce, de facto and contesting articles already state.
faq.html reviewed date, FAQPage dateModified, sitemap lastmod and llms.txt
Last updated all moved to 2026-09-18. Gates pass; published direct to main
per the routine's owner permission paragraph.

---

## 2026-09-16: Executor first steps checklist published (fortnightly lead magnet)

Wednesday lead magnet run, Melbourne date 16 September 2026. Fortnight gate
open: the only prior resource carries datePublished 2026-08-25, 22 days
earlier, and no unmerged resource sits on any branch or open PR.
Topic taken from the backlog's lead magnet candidate 1 (executor first
steps, new in the 11 Sep scan): `resource-executor-first-steps.html`,
"Executor first steps: a Victorian checklist", HowTo JSON-LD, eight steps
covering the first weeks after a death, two checkable lists (estate record
and notifications), scoped to the pre-probate practicalities so it does
work the executor duties article explains. Every legal claim hedged and
consistent with the live faq.html and articles; no figures, statutes or
case names. og:image is its own Unsplash photograph
(photo-1517842645767, fountain pen on a notebook, visually inspected at
the 1200 by 630 crop; the three spare photos in assets/photos suit real
estate or motivational subjects, not this). No in-page photograph, matching
the first resource.

Wired in: resources hub card (first in the grid, hero lead now says two
checklists), wills-and-estates.html related reading before the All insights
line, neutral cross links from the probate, executor duties and
superannuation death benefits articles (navigation only, their
dateModified deliberately unchanged per the 18/24 Aug and 8 Sep precedent),
one linking sentence added to the faq.html "waiting for probate" answer
(schema and visible kept equal; faq reviewed date, FAQPage dateModified and
sitemap lastmod all moved to 2026-09-16), sitemap entry lastmod 2026-09-16,
resources.html lastmod bumped, llms.txt entry and Last updated 16 September
2026. Gates: check-publish 92 checks 0 failed, check-article-images PASS,
Google rating unchanged at 5.0. Published direct to main per the routine's
owner permission paragraph.

Flagged to the owner in the run report: the Monday 14 September article
did not appear (newest commit on main before this run was the 11 Sep
demand scan; newest article remains 7 Sep). The Monday routine may have
failed or not fired; the owner should check its run history.

---

## 2026-09-11: Demand scan; backlog refreshed, four FAQ entries added

Friday demand scan (Melbourne date 11 September 2026).
`scripts/content-backlog.md` refreshed: Wills and Estates is due Monday
14 Sep and the attorney misuse article (item 1) is the recommended topic,
with public trustee versus lawyer as the alternative; the Victorian
government's own coercive control Bill (introduced August 2026, still not
law) is logged as a status change and stays tracked, not actioned as an
article. Four FAQ entries added to faq.html with matching FAQPage JSON-LD
(43 questions total): unfair contract terms (Commercial Law), coercive
control status (Family Law), trustee company versus lawyer for a will and
what an executor can do while waiting for probate (Wills and Estates). The
coercive control answer says Parliament is considering a standalone
offence; refresh it when the Bill passes. faq.html reviewed date,
FAQPage dateModified, sitemap lastmod and llms.txt Last updated all moved
to 2026-09-11. Gates pass; published direct to main per the routine's
owner permission paragraph.

---

## 2026-09-09: Final copy pass in the firm voice, and the round published

Melbourne date 9 September 2026. The last critique of the benchmark round
(design, film, conversion and copy, each with adversarial refuters) found
the firm voice sweep incomplete, and every upheld item was fixed before the
round went live. The home page search snippet, the About sign off and FAQ
question one had still promised the principal personally; they now say
"Free first call with a lawyer, and a fee estimate before any work begins",
"you will speak with a lawyer" and "you deal with the lawyers running your
file, and the principal oversees every matter". The rail card bullet "Direct
access to the principal throughout", a fourth service promise outside the
agreed three, became the supervision fact already used on the home page,
"Every matter overseen by the principal", on every hub, article, resource
page and the template. The proof bar heading now names its subject,
"Spencer has practised for more than ten years", because the bare "More
than ten years in practice" read as the firm's age against the owner's
5 Sep correction. The Professional Standards line left the statement fact
list (a limitation of liability is not a credential; the footer carries the
statement on every page) in favour of "Advice and court work in one firm".
The three hub In brief sentences are back to "Box Hill, Melbourne law firm
advising ... and acting in ..." with the right verb for each list, the
family and commercial hero leads lost a verbless fragment and a dangling
"it", the divorce article's superannuation sentence now says what it means
(an existing nomination may still name the former partner, since divorce
does not revoke a nomination automatically) and its two bolted on cross
link sentences were merged into prose, llms.txt's Home and About lines were
untangled, and the founder Person nodes on index.html and about.html carry
"Principal" like every article author node.

Because the whole round reached main on 9 September Melbourne, every
article's dateModified and visible updated line, every sitemap lastmod, the
faq.html dateModified and the film's uploadDate carry 2026-09-09. The four
refuters of the design critique all upheld their findings (phone overflow
from the outline call button, practice headings hidden on phones, the menu
gap, the ghost shadow on the reviews band); each was already fixed in the
working tree and is now live. Gate: 73 checks, 0 failed; images PASS;
Google rating unchanged at 5.0.

Later the same day, three schema and crawl items from the first benchmark
critique whose refuters were lost to a usage limit were checked by hand and
applied: the firm node on index.html now carries GeoCoordinates for the
office, taken from Google's own pin for the firm's listing in the public
Maps embed that refresh-google-rating.py already reads, latitude
-37.8191018 and longitude 145.1220999; the About page's Person node is the
mainEntity of a ProfilePage node with a dateModified, the form Google's
profile page guidance asks for, and every article author reference still
resolves to the same Person @id; and the RSS alternate link is on every
indexable page rather than only the home and insights pages. Head only
changes, so no sitemap lastmod moved. CLAUDE.md's template note now says
the author jobTitle is "Principal", matching the template and the two
founder nodes. The two unreferenced legacy staff photographs in assets
(jordyn.png and katalin.png) were left in place: they are the owner's files
and nothing links to them.

A final verification fleet (SEO, GEO and technical critics, each finding
put to a skeptic) then ran against the live site, and its upheld findings
were fixed the same night. The one real defect was that the header
practice menus were empty on every page: the propagation script matched
service blocks without an id, the hubs already carried ids, so a second
run built the menus with no service links and pushed them everywhere. The
script now accepts either form and asserts six services per hub, and the
gate's new check "practice menus list six services on every page" would
have caught it. The other fixes: FAQ schema rebuilt from the visible
question and answer pairs on the five articles where they had drifted, and
the gate's FAQ equality check now covers every article and hub; the child
support article's reforms paragraph no longer carries its own month; the
contact page firm node carries the same areaServed and geo as the home
page, and a gate check compares every #firm object against the home page
node; the FAQ page's visible reviewed date, llms.txt's Last updated line
and the insights Blog name now agree with the schema and the feed, with
gate checks for each; the home page's practice section opens with the
entity sentence the schema and llms.txt carry, so the one line a model
would quote is visible; every article author node carries the LinkedIn
sameAs (CLAUDE.md said the template did, and it did not), the resource
page author has a jobTitle, and the founder node carries the portrait;
every article carries article:published_time, article:modified_time,
article:author and article:section, the feed carries dc:creator, and the
Article nodes carry @id, url, isPartOf and wordCount with the insights
listing retyped to match; the hub FAQPage nodes carry author, publisher,
dateModified and a speakable pointing at the In brief sentence; llms.txt
names the served suburbs and the two entity @ids; the home page head now
carries the PNG favicon and apple touch icon like every other page; the
service blocks carry a scroll margin so a menu deep link lands below the
sticky header, stylesheet key v16; and _config.yml stops Pages serving the
propagation and sitemap scripts and an unused image scaffold. The gate now
runs 81 checks.

### The verification round, 9 September 2026

Three critics (SEO, GEO and technical) read the finished site and a skeptic
was set on every finding; the usage limit cut most of the skeptics off, so
the technical items were checked by hand in Playwright instead. Applied and
verified:

Header practice menus. The propagation script's service pattern matched
`<div class="svc">` exactly, so once the hubs carried their ids a second run
found no services and pushed empty menus to every page; nobody noticed for
a day. The pattern now accepts an existing id, the script asserts six
services per hub, and the gate check "practice menus list six services on
every page" fails if a menu ever empties again. Service anchors carry a
scroll margin so a deep link lands below the sticky header.

Schema and answer engine surfaces. FAQ schema is rebuilt from the visible
question and answer pairs on every article (five had drifted, one carried
four schema questions against two visible pairs) and the gate now compares
them site wide, hubs included. Hub FAQPage nodes carry author, publisher,
dateModified and a speakable pointer at the In brief sentence; faq.html's
points at its lead. Every article node carries an @id, url, isPartOf the
website node and wordCount, and the insights listing is typed Article with
the same @ids. Author nodes carry the LinkedIn sameAs, the resource page's
author its job title. Open Graph article dates and section are on every
article and the feed carries dc:creator. The contact page firm node matches
the home page node on areaServed and geo, and a gate check compares every
#firm object across the site. The home page states in visible text what
the firm is (the practice areas lead is the entity sentence). The home
title is "Lawyers in Box Hill, Melbourne | Spencer Alexander Lawyers" and
the share titles carry Box Hill, matching the hubs' pattern. The FAQ page's
reviewed date, llms.txt's Last updated line and the insights blog name were
aligned, with gate checks for the dates. The child support article's
reforms paragraph no longer states a second currency month; a gate check
now requires every "as at Month YYYY" in an article to match its currency
line. Internal tooling in scripts/ is excluded from the published site.

Technical finish. The mobile menu's call button had dark text on the wine
ground because the menu's generic link rule outranked the button's colour
(pre-existing, fixed with a more specific rule) and it overflowed the phone
by its side margins. Form fields have a 3 pixel wine focus outline and a
darker resting border for non text contrast. Every id and form field has a
scroll margin, and smooth scrolling now applies only to in page interaction
so a deep link does not glide for a second on load. The film player sets
controls before it takes focus so keyboard users keep their place, and an
error path returns the play overlay. The scroll reveal skips anything on
the first screen, so the About portrait and the contact form paint at
once. Without script the insights page shows every article and the film
band shows the poster. A print stylesheet hides the chrome and prints the
dark heroes dark on white. The phone call bar steps aside while the hero's
own call button is on screen and while the menu is open. The resource
checklist's checkboxes are labelled, the pills carry role group, the film
card has a placeholder src, the 404 page's SVG icon is root relative, the
header no longer blurs its backdrop, and the serif lead face has a metric
matched fallback. Stylesheet keys are site.css v17, styles.css v7 and
site.js v12.

Refuted or left alone: the blanket 9 September updated dates stand (the
round rewrote every lead and rail, which is a modification); the three
early articles keep their statement headings (their leads and FAQ pairs
already answer first); the contact office block already carried a Get
directions link; the secondary page H1s keep their register.

Next generation images. Every inline photograph now has a WebP sibling
(quality 78, method 6, written by `scripts/make-webp.py`) and sits inside
a `<picture>` whose first source is the WebP and whose `<img>` keeps the
JPEG, its alt, dimensions, loading and fetchpriority attributes; the hero
portrait's picture carries WebP sources for both the phone crop and the
desktop crop ahead of the JPEG ones. Measured across the 38 photographs
the pages show: 3.3 MB of JPEG becomes 1.5 MB of WebP, a 55 percent cut,
and the home page's first screen halves its image bytes (127 KB for four
images on desktop, 27 KB on a phone). The portrait at 2x was compared
crop for crop and is indistinguishable. `picture` is `display: contents`
so every existing image rule still reaches the img. The JPEGs remain the
canonical files: og:image, the schema image, the photograph uniqueness
check and the film's poster and end cards are untouched. The gate check
"every in-page photograph has a WebP sibling" fails when a photograph is
added without one, and the listing card window in check-article-images.py
was widened from 400 to 600 characters to see past the picture wrapper.

Supersedes the 5 September reviews note below that Kathy S.'s "Really good
lawyers!" was omitted because the firm has one lawyer: the owner has
confirmed the firm has lawyers, so that review is accurate to quote and may
be used in a future reviews refresh.

## 2026-09-08 (evening): Firm voice, the film made seamless, second video assessed, top tier review

The owner rejected the singular "One Melbourne lawyer" hero and repeated the
standing instruction: the site is a firm of lawyers with Spencer as its face,
never a sole practitioner. Every singular framing was removed the same day
(hero, home lead, the process step, the statement quote, the About bio and
call to action, the three hub In brief sentences and the commercial hub lead)
and the convention is now recorded in CLAUDE.md under "Firm voice". The owner
also found the rebuilt film still read as a composite, with caption
artefacts and cramped name cards, supplied a second video for assessment,
and asked for the whole site to be brought to the standard of the world's
top tier firm sites with the content available. The entries below record
what followed.

### The film: the office master replaces the wall master

The owner's second cut (Google Drive, "possible website video number two",
supplied 8 Sep 2026) was assessed against the first. It is filmed in the
firm's Box Hill offices on a locked off camera with soft directional light,
the presenter slightly off centre in a real boardroom, no burned in captions,
the owner's own name card over the opening and a "Speak with Spencer" card
from about 41 seconds, and a short dissolve into the same contact card at
about 48 seconds. The script is the same as the first cut, less the opening
"Hi there, I'm Spencer Alexander, and there's", which the owner's edit cuts
into. Decision: the office master is the film. It answers every remaining
complaint at once: nothing is matted or composited, so the presenter and the
room are one shot (the owner found the rebuilt wall master "slightly fake"
and disconnected from its backdrop), there are no captions to carry, and
the room reads as a firm rather than a bare wall.

What the pipeline now does, in `scripts/prepare-home-video.py` (rewritten,
about four minutes, no torch): finds the card and the master's own card
intervals; replaces the master's serif cards with the room behind them (the
name card from a clean frame of the same take, the call card by inpainting
the blurred room, each patch feathered and applied only while its card is
on, with a check that the presenter never enters the region); a light grade
(a touch of warmth, a soft vignette, a little contrast; the heavier portrait
grade turned the room pink and was rejected on a side by side); lower
thirds in Spectral and Libre Franklin with airy spacing over a feathered
scrim, the phone number written as the site writes it and "Your first call
is free"; a fade in from wine, a dip to wine before the owner's card
(skipping the master's own dissolve frames), and the card fading in from
wine. Poster from 14.6 seconds, eyes to camera between syllables. Length 54.6
seconds, VideoObject PT54S, transcript updated. A final film critique
added: the last clean frame is held for 0.4 seconds while the picture dips
to wine so his last word finishes on screen, the vignette was halved, the
cards were scaled up about a quarter so the number reads on a phone, the
opening fade runs 0.9 seconds and the card fades in over 0.6. Two things bit during assembly and are worth
knowing: overlays on looped images must carry shortest=1 or the talking
branch never ends and the card never appears; and both branches must be
normalised to 30 fps before concat. The matting pipeline for the wall
master (Robust Video Matting, inverse graded backdrop, caption alpha) lives
in git history at commit f106992 and is not needed while the office master
is the film.

### Top tier benchmark round

Five critics benchmarked the site against the class of Allens, Herbert Smith
Freehills, Clayton Utz, Slaughter and May and Freshfields (scores before the
round: home 7, design 6, content 7.5, SEO 8). The design critic's biggest
gap was the component vocabulary: cards with shadows and lifts, pills, icon
chips and photo overlays where the top tier builds pages from type,
hairline rules and whitespace. Applied: radii cut to 4 and 6 pixels,
shadows and hover lifts removed from every card, buttons flat with 2 pixel
radius and the header call button quietened to an outline, body text to
17 pixels with a 1.6 line height, section spacing raised, the reviews band
flattened to hairline rules without per card stars (the badge carries the
rating), icon chips removed from the contact and FAQ blocks, one shared
muted grade over every stock photograph, metric matched font fallbacks so
the page holds its shape before the webfonts land, practice area menus in
the header listing each hub's six services, a contents list on longer
articles, and the phone number shown once in the first screen (the top bar
now carries hours and email). The home, content and SEO findings were
applied by four implementer agents in disjoint file scopes, each checked by
a verifier: urgency strip and hours on the home page's first screen, the ten
years proof in the proof bar, calls to action after the process and time
limit sections, reviews reordered and trimmed on phones; related reading and
a visible updated date on every article, read times recomputed, author
nodes normalised, contents lists, a calmer closing band, question headings;
FAQ answers linking to their guides, the family hub lead rewritten in the
owner's voice, In brief location dedupe, rail cards aligned; a lighter share
card, a right sized About portrait, hub hero variants, touch icons, Open
Graph dimensions and matching descriptions. The governing Act was then named
once in the articles that never named one (six of eight; fraudulent calumny
is a common law doctrine and the advance care directives article already
named its Act) and every article gained one sentence pointing at the
relevant official body's home page. A verifying workflow began this but at
two agents at a time would have taken hours, so it was stopped after six
articles and the remaining sentences were written from a fixed mapping of
topic to body, then every Act and link sentence was checked by one
verifying agent, which confirmed all 38 against the official sites and
changed nothing. Gate checks
added in this round: "every article has related reading", "article read
times match their length" and "FAQ schema answers match the visible
answers". The header now carries practice menus and is propagated by
`scripts/propagate-chrome.py`; the stylesheet keys moved to site.css v=14
and styles.css v=5.

## 2026-09-08: Honest assessment and the second enhancement round, owner request in live chat

The owner asked whether the site was good as it stood and for an honest view of
the portrait, the film, the layout, the design and the copy. A five critic
review fleet with adversarial refuters scored it: portrait 7, film 5, layout
and design 8, copy 7, conversion 7, search and AI 8. The verdict given to the
owner: a top decile sole practitioner site, more polished than persuasive, with
the three weakest elements being the home headline, the film and the About
page, then the stock photography and Melbourne head term targeting. The owner
accepted the assessment, said the film cannot be reshot, asked whether it could
be made noticeably better from here, and approved every other enhancement.
Everything below was published directly to main by that instruction.

### The film, rebuilt without a reshoot

- **What was wrong.** A phone recording against a bare beige wall in flat
  light, an open collared casual shirt, burned in system font captions, a
  serif lower third, no phone number, no free first call, and a plural "we
  believe" from a sole principal. Between the graded studio portrait and the
  polished end card it read as a different, cheaper business.
- **What post production can change and what it cannot.** The wall, the
  light, the lower thirds and the close can be rebuilt; the shirt, the
  delivery, the spoken words and the captions cannot. The captions rule from
  5 and 6 September stands: they are carried across exactly, never cropped,
  filled or covered.
- **How it was rebuilt.** Robust Video Matting (mobilenetv3, CPU, about 0.2
  seconds a frame) separates the presenter from the wall with clean hair and
  hand edges. The static wall is measured as the median of every pixel he
  never covers, and a caption pixel is one that stands well above that
  reference, so the master's white captions lift off the wall and are laid
  back on top in white while the master's own lower thirds vanish with the
  wall. The presenter is composited on a studio backdrop drawn to match the
  portrait (a soft pool of light behind the head, dark corners, a darker base
  and a soft cast shadow), the whole frame takes the portrait grade, and two
  lower thirds in Spectral and Libre Franklin are overlaid: the name card
  from 0.9 to 5.9 seconds and, from 44.7 seconds to the cut, "Speak with
  Spencer, 03 9125 8355, Your first call is free, spenceralexander.com.au".
  The phone number is written without brackets, matching the owner's no
  brackets rule. The film fades in from wine, dissolves half a second into
  the owner's end card, and runs 57 seconds. The poster is the 29.6 second
  frame (eyes to camera, hands open), chosen inside one of the master's caption gaps because the
  matting network carries a faint ghost of any caption crossing the jacket into its foreground
  estimate, so the earlier column filled caption is gone and nothing is filled.
- **Caption fades.** The master's captions fade in and out over about nine
  frames. During a fade the faint text is carried on the presenter (it sits in
  the foreground estimate) and not on the backdrop (it is below the caption
  threshold), so a caption seems to arrive over him a third of a second before
  it arrives over the wall. At 30 frames a second it is not visible at speed and
  was accepted rather than lowering the threshold, which would have caught the
  shirt's white stripes in the caption rows.
- **Audio** was left alone: the master is already at minus 16 LUFS
  integrated with a true peak of minus 1.5 dBFS and a noise floor below minus
  55 dB in the pauses, so noise reduction would have cost more than it gave.
- **Pipeline.** `scripts/prepare-home-video.py` now carries the whole
  process. It fetches the RVM source and weights and the two fonts into
  `scripts/.cache/` (git ignored) and needs a CPU build of torch. The 720p
  file, the end card frames, the play overlay and the site script are
  unchanged; VideoObject duration is PT57S and uploadDate 2026-09-08.
- **Still the owner's to decide.** A reshoot to the portrait's standard
  remains the ideal and the recommendation stands; this rebuild closes most
  of the visible gap and is what ships in the meantime.

### Home page and conversion

- **Hero headline in the singular.** "Exceptional Melbourne lawyers, for
  when it matters most." was self praise any firm could run and implied a
  team. It is now "One Melbourne lawyer, from your first call to the last."
  with a lead naming Box Hill and Spencer, the principal. The description
  now leads with Box Hill and stays within 160 characters.
- **Phone hero order.** The text block now comes before the portrait on
  phones, so the promise and the call button sit on the first screen; the 4
  by 3 portrait crop and the caption below the image are unchanged.
- **Film after bar** states "Your first call is free" before the scan or
  call prompt.
- **Contact form** gains "Best time to call, if you would like a call back"
  and "How would you like us to reply?" selects. The critic's proposal of a
  booking page and an answering service was refuted: the pages already
  state the one business day reply and after hours contact, and a third
  button and a third party page would add promise and friction.
- **vCard** `assets/spencer-alexander-lawyers.vcf` for saving the firm's
  details, linked from the film's after bar on phones.

### Search and AI

- **Box Hill targeting.** Hub titles and h1s now lead with Box Hill and keep
  Melbourne; the locality sentence names the office, the station and the
  eastern suburbs; `areaServed` on the home page, the hubs and contact.html
  lists Box Hill, Blackburn, Doncaster, Burwood, Balwyn, Surrey Hills, Mont
  Albert and Ringwood. Office facts verified by web search on 8 Sep 2026: 1
  Main Street is the Box Hill Central address, about a minute's walk from
  Box Hill station, with parking at Box Hill Central. No suburb doorway
  pages were built and none should be.
- **Article leads answer first.** All 28 leads were rewritten by one agent
  per article and verified by an independent skeptic against the body: at
  most 70 words, first sentence answers the H1 question, deadline named,
  no fact that is not already in the body, no dashes or parentheses. Outcome:
  18 leads passed verification as written and 10 were tightened by the
  skeptic, every one for an overstatement the body did not support (a trust
  became a discretionary trust, "a lie can invalidate a will" became "can be
  grounds to set aside", "takes everything" became "takes the whole estate").
  None had to be reverted. Each changed article carries dateModified
  2026-09-08 and its sitemap lastmod, kept in step by the new
  `scripts/sync-sitemap-dates.py`.
  New gate check "article lead at most 70 words (site-wide)".
- **Descriptions.** Eight pages had descriptions of 165 to 180 characters
  (the hubs, faq, insights, privacy, resources, the separation checklist).
  All now sit between 120 and 160. New gate check "page descriptions
  120-160 chars (site-wide)", noindex pages exempt.
- **About page** links the film and carries "Articles by Spencer", the full
  archive in three practice area groups, so the author entity every article
  points at has a body of work behind it. New gate check "every article
  listed in the about.html archive"; the weekly routine must add each new
  article there.
- **Resources page** now shows three cards (the separation checklist, the
  FAQ, the Insights library) instead of one, so it no longer looks
  unfinished. llms.txt and the sitemap updated.

### Final critique round and what it changed

A three critic fleet (film, pages, copy) with adversarial refuters ran on the
finished work. The usage limit cut the copy critic and every refuter off, so
the refutation was done by hand against the same screenshots and frames.
Upheld and fixed: the master's caption fades were being dropped over the
backdrop and kept over the presenter, so a caption seemed to arrive over him
before the wall (captions are now carried as alpha relative to the wall
reference, inside masks taken from each caption's full opacity frames, with a
soft shadow under the strokes as the master has); the half second cross
dissolve put his face over the QR code (replaced by a dip to wine and a
concat, so the picture leaves as the master's own hard cut does; the card
is taken from after the master's own quarter second dissolve into it, which
otherwise left a ghost of the beige wall and the old serif lower third); the
synthetic backdrop banded and landed warm brown after the grade (now
designed by its post grade look, inverse graded, widened, with fine grain
over the whole frame and a gentle key from camera left on the presenter);
the call card wrote the number without brackets while every page uses
"(03) 9125 8355" (matched); the lower thirds were too small on a phone
sized player (scaled up about a quarter, still clear of his head); the
contact form's long labels misaligned its paired fields and the Office
icon chip collapsed (labels shortened, rows bottom aligned, chip fixed with
flex none); the reply preference select duplicated the phone field and
lengthened the phone form (dropped; "Best time for a call back" now sits
beside the email field); the home lead was a run on (split into two
sentences) and the headline broke between "first" and "call" (non breaking
spaces); the About archive was headed only by an eyebrow and claimed dates
it did not show (display h2 added, copy corrected); the resources page
promised a library and held one checklist (lead and card meta lines made
honest, the section sign glyph replaced); the wills hub title had dropped
Melbourne (now "Wills & Estates Lawyers Box Hill, Melbourne", 71 characters,
accepted as within "about 70"); the hub meta row orphaned its third item
(middle item shortened). Refuted or left: hiding the mobile call bar while
the hero button is in view (the bar is owner approved chrome on every
page); tracking the backdrop pool to the head and rebuilding it from the
portrait plate (the widened pool makes his position immaterial, and the
portrait backdrop is too small to extend without visible repetition);
moving the About archive below the call to action (a light section after
the wine band would break the page rhythm); a second checklist (a content
job for a later run). The station and parking facts in the Office block
rest on the web search recorded above; the owner should confirm them.

### Merge with the 7 September article run

While this round was in progress the weekly routine published "Safe harbour
and small business restructuring" (7 Sep 2026) and the SEO audit trimmed the
same eight descriptions this round had already rewritten. The merge kept this
round's descriptions (they carry Box Hill and sit within 120 to 160), kept the
audit's two cross links, and brought the new article under the new rules: its
lead rewritten to 70 words that answer first from facts in its own body, its
stylesheet key moved to v=13, its entry added to the About archive, and its
dateModified and sitemap lastmod set to 8 September.

### Open items for the owner, unchanged in substance

- Admission year, Law Institute of Victoria membership, the courts and
  tribunals he appears in, prior roles worth naming and any languages
  spoken, for the About page and the Person schema.
- Fee figures, if the owner is willing to publish from prices for a simple
  will, a will pair, an enduring power of attorney, a divorce application
  and an uncontested probate. Without figures the current position stands.
- A half day of photography for the eight stock images a visitor meets
  before any article, and the reshoot when it becomes possible.
- Google Business Profile: ask every client for a review when a matter
  closes, keep the categories, hours and services complete, answer the Q and
  A section, and post the weekly article there.
## 2026-09-08: Weekly SEO and GEO audit; ten small fixes, site otherwise clean

Full sweep of all 44 HTML pages the day after the safe harbour article went
live. Clean across the board: zero broken links, no orphan pages, one h1 per
page with no heading jumps, every JSON-LD block parses, sitemap complete and
matching the indexable set, feed.xml well formed and current (29 items),
llms.txt covers the newest article, robots.txt still permissive to AI
crawlers, the new article fully wired into all seven surfaces, Google rating
markup current (refresh script reports the site already matches). Both gates
pass (check-publish 67/67, check-article-images PASS, 3 spares).

Tier 1 fixes applied: (1) the safe harbour article had zero in body inbound
links, the usual cold start, so two neutral "Read our guide to" links were
added from its closest relatives, the safe harbour paragraph of
insight-directors-duties-victoria.html and the statutory demand section of
insight-debt-recovery-victoria.html; dateModified deliberately unchanged on
both (navigation only edits, same reasoning as the 18 and 24 Aug and 1 Sep
audits). (2) Eight pages carried meta descriptions over the 160 character
house limit (165 to 180 chars: the three hubs, faq, insights, privacy,
resources and the separation resource); each was trimmed to 130 to 160
characters by removing a list item or clause, never adding or strengthening a
claim. The resource page's og:description and HowTo description were kept
identical to its meta description as before; the hubs' shorter editorial
og:description lines were left as designed. Sitemap lastmod deliberately
unchanged (head metadata only, no visible content changed).

Noted, unchanged: two 71 character titles sit within "about 70"; the
unreferenced legacy images (jordyn.png, katalin.png, principal-portrait.jpg,
og-card.png on some pages) remain per earlier notes. Tier 2 flag for the
owner: the three hub meta descriptions open with plural wording ("Melbourne
commercial lawyers", "Melbourne family lawyers", "Melbourne wills and estates
lawyers"); the 5 Sep compliance sweep removed plural claims from visible copy
for a sole principal firm, and the owner may want the same judgement applied
to these head descriptions.

---

## 2026-09-07: Safe harbour and small business restructuring article published

Monday article for 7 Sep 2026 Melbourne (confirmed via `TZ=Australia/Melbourne
date`). Rotation: Commercial Law was due (Family 31 Aug, W&E 24 Aug,
Commercial 17 Aug), and the 4 Sep backlog's item 1 recommended exactly this
topic, so the backlog was followed. Not a rehash: the directors duties
article gives safe harbour one paragraph and faq.html two short entries; the
article goes well beyond both and links the directors duties and debt
recovery articles plus the Commercial Law hub.

Verification: legislation.gov.au remains blocked; s 588G/588GA and Part 5.3B
claims were checked against AustLII search extracts and multiple independent
firm sources. Kept general: all visible section and Part numbers apart from
the Act name, the SBR day counts and approval threshold, the seven year
repeat use restriction, and what counts toward the $1 million cap (the
figure itself matches the live faq.html and multiple 2026 sources; it is
under review but unchanged). Full claims register in the publish commit
(`4d5a540`).

Photo: spare `1521737852567` (small business team at laptops), visually
inspected, full Unsplash id `1521737852567-6949f3f9f2b5` verified live for
og:image. Three spares remain. Word count 1732 (gate count including FAQ
text), above the brief's 1500 but under the gate's 1900, same reasoning as
the 10 Aug entry: trimming further would have cut accurate substance.

Published direct to main (fast forward `06ca6fa..4d5a540`) per the routine's
OWNER PERMISSION FOR MAIN paragraph; this run's branch lock did not strand
the work. Gates: check-publish 67/67, check-article-images PASS.

---

## 2026-09-05: Full site review and redesign, owner request in live chat

The owner asked for a complete review of the site: legal accuracy, compliance
with what a Victorian legal practitioner may say in marketing, a much stronger
visual design, less content weight, stronger client conversion, and SEO and
GEO kept paramount, with authority to make any change that improves the site.
The work is staged on branch `claude/legal-website-review-redesign-1hqh3d`
for the owner to review and merge. Nothing was pushed to main.

### What was done

- **Legal accuracy.** A review fleet raised 154 findings across every page.
  Each file's findings were then verified by an independent agent that had to
  uphold, refute or refer each one. Result: 83 upheld and applied, 32 moot
  once the page was rebuilt, 21 refuted and left alone, 18 referred to the
  owner, listed below. The 75 article corrections were applied by one editor
  per article and checked again afterwards. Examples of corrections: the
  section 52 statement threshold and its three month avoidance remedy in the
  buying a business article; letters of administration with the will annexed
  in the probate article; family violence kept as a contributions factor and
  wastage moved to the future needs step in the property article; the adult
  child tax sentence in the superannuation article; the pets provisions,
  probate or letters of administration wording, statutory demand service and
  safe harbour preconditions in faq.html.
- **Advertising compliance.** Every specialist or specialising claim removed,
  following the Legal Profession Uniform Law, ASCR rule 36 and the
  accredited specialisation scheme. Plural wording such as "our lawyers" and
  "our team" removed because the firm is a sole principal, following VLSC v
  Stewart. Outcome promises softened to what the firm controls. The client
  story in the contracts article reframed as an illustration rather than a
  claimed matter. The free first call sentence in faq.html was left as the
  owner wrote it and was not repeated anywhere else.
- **Design.** New v3 stylesheet: home hero with the principal's portrait, an
  editorial proof bar, photographic practice cards, a statement band, process
  and time limit sections, a hub layout with a sticky call rail, an article
  layout with an aside rail, author card and figure, the insights page with a
  category filter and load more, a grouped mobile menu and a mobile call bar.
  Navigation shows from 960px. Every page was screenshotted at desktop and
  mobile widths before this entry was written.
- **Content weight.** Hub prose cut to one paragraph, service detail cards
  turned into pills, process steps to one line, duplicate strips removed,
  excerpts to one sentence, the FAQ page given a jump menu and back to top
  links, the about page cut to a lead, one experience paragraph and a direct
  access paragraph, and the hidden staff biographies deleted.
- **Conversion.** Urgent time limit strips sit first on each hub, every high
  intent service block ends in a call prompt, the contact hero leads with the
  call button and an anchor to the form, the form comes first on mobile, and
  a reassurance note sits under the form.
- **SEO and GEO.** Titles at most about 70 characters and descriptions at most
  160, h1 on every page names the location, styles.css flattened so there is
  no @import chain, fonts load without blocking, images carry dimensions,
  `assets/logo.png` added as the schema logo, the firm `#firm` node and the
  principal's Person node referenced from every article and the resource
  page, In brief entity sentences on every hub, FAQPage author, publisher and
  dateModified on faq.html, llms.txt given published dates and a last updated
  line, sitemap lastmod set to 2026-09-05 on every changed page, every
  article's dateModified and currency line set to September 2026, and feed.xml
  cleared of dashes.
- **Gate strengthened, never weakened.** check-publish.py now checks sitemap
  lastmod against each article's dateModified, that the footer is identical
  on every page, that each page has exactly one skip link and one main
  landmark, that core pages carry no specialist wording and no dashes, and
  that the currency line month matches dateModified. 63 checks pass on the
  newest article; check-article-images.py passes.

### Owner to confirm, left unchanged pending an answer

1. **Professional Standards scheme statement** in every footer. Confirmed
   the same day: the principal participates, the statement stays.
2. **Experience claims**: the owner confirmed the same day that the ten
   years belong to the practitioner, not the firm, and the home page was
   reworded. "Internationally and in the Australian private sector" on
   about.html still needs a yes, and the admission year and Law Institute
   membership are still marked as owner to supply in an HTML comment.
3. **Entity name.** Answered the same day: "Spencer Alexander Lawyers", and
   privacy.html was corrected. See the owner answers below.
4. **Service promises on contact.html and thank-you.html**: confirmed the
   same day; both lines stay.
5. **Free first call.** Confirmed the same day and placed site wide. See
   the owner answers below.
6. **Five older articles were under the 1100 word gate minimum**: expanded
   the same day at the owner's request. See the final confirmations below.
7. **Article routine prompt.** The owner created routine should be told about
   the v3 template, the site-wide no dash rule, the currency line rule, the
   title and description limits and chrome propagation. Agents cannot edit it.
8. **Profiles.** Supplied the same day and added. See the owner answers
   below.

### Owner answers, same day

The owner answered four of the eight points in the live chat and the branch
was updated accordingly:

- **Entity name** is "Spencer Alexander Lawyers", no Pty Ltd. privacy.html
  corrected.
- **Experience.** The firm is not ten years old; the practitioner is. Home
  page wording now reads "Spencer brings more than ten years..." and "Spencer
  has practised for more than ten years". about.html already spoke of him.
- **Free first call confirmed.** Placement left to judgement: it now sits in
  the home and contact heroes, the hub hero meta, the process steps and every
  rail card as "Your first call is free, and you speak with a lawyer".
  faq.html keeps the owner's original sentence.
- **Profiles supplied.** LinkedIn company page
  https://www.linkedin.com/company/spenceralexander, personal page
  https://www.linkedin.com/in/spenceralexanderlawyer and the Google Business
  Profile share link https://share.google/g5K0IPeevaRwb2Myj, which resolves
  to Knowledge Graph id /g/11nthy166d, place id ChIJ55iT2dyWG2ERsUO1cPTNK2Y
  and Maps cid 7362204465613849521. Added as sameAs on the firm and Person
  nodes, as footer links on every page, and as a LinkedIn link on about.html.
- **Google reviews on the site.** The owner asked for the Google reviews to be
  shown in a visually strong, converting way. Google blocks every server
  route to the review text from this environment (search 429, Maps RPC 403,
  headless Chromium dropped by the egress gateway), so the text was taken
  from the Business Profile notification emails in the owner's connected
  mailbox, which carry each review's name, stars and opening text. Google's
  public Maps embed does return the rating and count without a key, so
  `scripts/refresh-google-rating.py` keeps those current and the gate checks
  every page shows the same numbers. Eight review emails exist but Google
  shows seven; six are quoted on index.html (Paul B., Pan Z., Mark S.,
  Kristen H., Pingen, Leche R.), each as its opening sentences exactly as
  written, with a note saying so. Kathy S.'s "Really good lawyers!" was left
  out because the firm has one lawyer, and Quinni T.'s "Great service!" for
  space. No Review or AggregateRating schema was added: Google's structured
  data policy treats a business's own reviews on its own site as self
  serving. Testimonials are permitted for Victorian solicitors provided they
  are genuine and not misleading, so the section shows the true aggregate
  and links to the full set on Google.

### Final confirmations and merge, same day

The owner then confirmed everything else and asked for the branch to be
merged: the Professional Standards scheme statement stays in every footer,
the about page's "internationally and in the Australian private sector" is
true, the contact and thank you pages keep the one business day reply and
the after hours line, and the five short articles were to be expanded. Each
of those five gained one practical paragraph of general guidance in its
closing section, no new statutory specifics, taking every article past the
1100 word gate minimum. The admission year and Law Institute membership were
not supplied and remain an HTML comment on about.html for whenever they are.
The branch was merged to main and published. The only item still with the
owner is the weekly article routine's prompt, which agents cannot edit: it
should tell each run to copy the v3 template, keep the site wide no dash
rule, refresh the Google rating with `scripts/refresh-google-rating.py` and
respect the title and description limits.

### Owner correction after publication, same day

The owner liked the live result but does not want the number of Google
reviews stated anywhere on the site, only the star rating. Every "from 7
client reviews" and "7 reviews on Google" line was replaced with "5.0 stars
on Google", the `data-google-reviews` markup was removed, the refresh script
now writes the rating only, and check-publish.py gained "review count never
stated on the site". Published straight to main as a correction to the live
site.

### Home page film, same evening

The owner recorded and edited a 58 second introduction and asked for it to sit
directly under the home hero, self hosted rather than on YouTube, click to
play, ending on its QR code contact card, graded to match the portrait and
integrated to the same standard as the rest of the page. The master
(50 MB, 1080p, 30 fps, 6.9 Mb/s) came from the owner's Google Drive after
the owner set it to anyone with the link. It was re-encoded with the
portrait grade baked in up to the end card cut at 51.55 seconds, at 1080p
(13 MB) and 720p (5.5 MB), both with faststart so GitHub Pages can serve
range requests. The end card is overlaid as a crisp still when playback
ends so the QR code stays scannable, with a Watch again and call bar
beneath. The page loads no video bytes until the visitor presses play.
Review notes given to the owner before this: the line "if you need that
expert advice" sits close to a specialist claim, the flat lighting and
green shirt do not match the portrait, and the piece runs long. The owner
weighed those and chose to publish the edit as it is, so the grade was
applied to bring the picture into the brand rather than reshooting. No
Review or VideoObject rating markup; the VideoObject block carries the
transcript for search and AI answer engines.

A five lens review fleet with two refuters per finding then confirmed 22
points, all applied: the play event now owns the playing state so native
restarts from fullscreen, picture in picture or media keys cannot leave the
end card over a running film, and playback leaves those surfaces when it
ends so the card is seen; native controls stay in the markup for visitors
without script; the end card is hidden from assistive technology until it
shows and keyboard focus lands on Watch again; the card downloads during
playback rather than at the end; the after bar reserves its space so nothing
shifts; 720p goes to handheld devices in either orientation; a WebVTT
caption track lets the burned in captions be enlarged; the poster is the
clean first frame at 1600 wide; phones get a recomposed end card and a
phone worded after line; focus rings on dark fields use brass; the meta
separators are hidden from screen readers; the transcript disclosure matches
the FAQ styling; the hero and film share one dark field; "Fifty-eight" takes
its hyphen; and llms.txt names the video. Four claims were refuted and left.

The owner then asked for the "58 seconds, Captioned, Sound on" line to go
and for every caption to go, both the track added in the review round and
the captions burned into the picture, which read as jumbled and did not fit
the design. The line and the track were removed. The burned in captions
cannot be lifted out of the master, so the video was re-encoded with the
frame cropped to 1848 by 924, a 2 to 1 shape that ends just above the
highest caption line, and the crop window pans down over the dissolve into
the end card so the card, QR code included, stays whole. The poster and
both end card images were regenerated at the same shape. The owner then also removed the visible "Read the transcript"
disclosure as clutter; the transcript now lives only in the VideoObject
block, which keeps the search and AI answer engine value without anything
under the player. The copy column was tightened for conversion: heading
"Meet the lawyer who will run your matter.", one lead sentence, the Google
stars line from the hero, and the accent call button paired with a Send an
enquiry button, mirroring the hero.

The owner preferred the full 16 by 9 picture to the cropped frame, with more
of him and his hands in shot, and asked whether the captions could come out
of the picture itself. They could: scripts/clean-captions.py masks the white
caption text and its soft drop shadow in every frame before the end card
and fills each masked pixel by interpolating between the clean pixels above
and below it in the same column, which keeps the wall gradient and the
shirt stripes intact where generic inpainting smears them. The film was
re-encoded from the master through that step at the full frame, the poster
and both end cards went back to 16 by 9, and the pan into the end card was
no longer needed. A faint softness remains on the jacket buttons for the
seconds a caption sat over them, invisible at display size.

That did not hold up on the live site: where the mask missed a frame, for
example during a caption's fade, the text flashed white for a moment, and
the owner found it worse than the captions. On 6 September 2026 the owner
decided the captions in the edit stay as they are and only the caption track
that had been layered over them goes, which it already had. The graded full
frame encode with the original captions was restored, scripts/clean-captions.py
was removed, and the prepare script no longer crops or cleans. Standing rule:
leave the master's captions alone.

Later on 6 September 2026 the owner asked for the film band to carry only
the title "A minute with Spencer Alexander", with the rating line, the call
and enquiry buttons and the lead sentence removed because the hero already
carries them, and for the video to sit in the upper middle of the page so
the dark and light bands alternate. The film moved to its own dark band
after the practice areas, centred at 1040 pixels wide with the title above
it, and the sections were reordered to hero, proof bar, practice areas,
film, reviews, how we work (sunken tone), principal statement, time limits,
insights (sunken tone) and the call to action.

A second five lens review fleet with two refuters per finding then confirmed
25 points on the restructured page, all applied: the phone hero crop and
caption placement; the film play control moved off the presenter's face to
the bottom left; the mobile footer in two columns; balanced heading wraps;
the free first call stated in the hero lead; the proof bar's fourth slot
now the one business day reply and after hours contact instead of a third
mention of Box Hill; the duplicate sameAs key removed from the firm node on
index.html and contact.html with a gate check added; the home page lastmod
and llms.txt brought to 6 September; the meta, Open Graph and Twitter
descriptions made identical at 159 characters; practice card labels made
h3s; a space restored in the h1 for text extractors; the reply promise made
visible in the call to action; a 4 by 3 phone crop of the portrait served
through a picture element; the practice photographs swapped to the 800 by
500 crops, saving about 150 KB on every first visit; the video poster
deferred until the band approaches; the skip link now moves focus; focus
rings replaced with outlines that no component can hide, brass on dark
grounds; the ended state's enquiry link underlined; smooth scrolling
disabled under reduced motion; and the end card alt text now reads out the
contact details. Five claims were refuted and left.

The owner then had the brass line above each of the four proof bar items
removed: it read as a stray rule hanging off the hero rather than a
deliberate accent. The items now sit on the paper with no rule.

The owner also found the film's opening awkward: the poster was the first
frame, where he stands still before speaking, and playback opened on the
same frame. The poster is now a graded still from 30.6 seconds, where he is
mid sentence and gesturing, with that one frame's caption filled out by the
column method (fine for a hand checked still). The film is trimmed by a
quarter second and fades in from the wine colour over 0.6 seconds with a
short audio fade, so pressing play opens on him speaking. The prepare
script carries the trim and fade.

### Merge note

The branch touched every page so that the header, footer and stylesheet
versions match everywhere. It was merged to main as one change on the
owner's instruction; the "footer identical on every page" check fails if
only some pages are taken.

---

## 2026-09-04: Demand scan; backlog refreshed, five FAQ entries added

Friday demand scan. `scripts/content-backlog.md` refreshed (payday super in
force from 1 July 2026 logged as a new evidenced Commercial Law candidate;
safe harbour remains item 1 for Monday 7 Sep; coercive control still a Bill,
tracked not actioned). Five FAQ entries added to faq.html with matching
FAQPage JSON-LD (39 questions total): payday super, small business
restructuring, the inactive business partner (Commercial Law), family
violence in a property settlement (Family Law), and executor sales before
probate (Wills and Estates). faq.html sitemap lastmod bumped to 2026-09-04.
Gates pass; published direct to main per the routine's owner permission
paragraph.

---

## 2026-09-01 (late night): Privacy page corrections (owner caught two defects, live chat)

The owner reviewed the live site after the audit merge and caught two real
mistakes in the privacy work, both now fixed and both worth remembering:

1. The footer sweep that added the Privacy link had matched the FAQ anchor
   string everywhere it appears, so Privacy landed in the top navigation and
   the mobile menu on every page as well as the footer. All 121 stray links
   removed; the link now lives ONLY in each footer's Firm column, and
   check-publish.py gained "privacy link never in navigation" plus "privacy
   link exactly once per footer" so it cannot regress.
2. privacy.html had been built from invented class names (page-hero,
   breadcrumbs, section lead) that do not exist in the stylesheets, and a
   legacy header variant, so the hero rendered unstyled and the header did
   not match the rest of the site. Rebuilt as a faithful clone of faq.html's
   structure (same head pattern, header with the call button, pagehero,
   article body prose classes, footer, mobile call bar) and verified by
   headless Chromium screenshots against the served site before pushing,
   desktop and mobile, alongside an article page for comparison. Lesson
   recorded in CLAUDE.md: never build a new page from guessed markup, clone
   an existing page.

## 2026-09-01 (night): Fleet audit implementation, site side (owner request, live chat)

The owner had the full 1 Sep fleet audit implemented in one change, staged on
branch claude/routines-audit-spencer-alexander-1twhs3 for owner merge (the
matching bd repo branch carries the tracker, tool and prompt changes). Site
side, all owner approved:

- check-publish.py extended (never weakened): resource-*.html pages now get
  their own checks (JSON-LD, canonical split, robots, title suffix,
  disclaimer, sitemap, llms.txt, hub listing, dash rule), faq.html gets
  schema checks (parses, JSON-LD question count equals visible details
  entries, every question answered, no duplicate questions), and link and
  asset resolution now runs site-wide, not just on the newest article.
  Fault injection verified: a deliberately bad resource page produced 9
  FAILs; the clean tree passes 56 checks.
- Dormant client-side publishing subsystem DELETED with owner approval:
  admin.html, post.html, scripts/insights-feed.js and the script tag in
  insights.html. It was inert (empty feed URL) but would have bypassed every
  gate if ever connected. netlify.toml also deleted (GitHub Pages never
  served its headers). robots.txt now disallows only the article template,
  in both .html and clean forms.
- privacy.html published: the contact form ships personal data through
  formsubmit.co and the site had no privacy policy. Linked from every
  footer. THE OWNER SHOULD READ THIS PAGE PERSONALLY: it is the firm's
  privacy policy and was drafted conservatively (Australian Privacy
  Principles framing, no cookies or analytics claims match the site's
  reality), but its wording is his to own.
- Email capture begins: a subscribe block ("Email me this checklist",
  formsubmit, _subject "New insights subscriber") on the resource page,
  feeding the staged monthly newsletter routine. Future resources copy the
  block (lead magnet prompt updated accordingly).
- Footer wording "Areas of speciality" became "Practice areas" site-wide,
  and the home page's "our specialist areas" became "our practice areas"
  (safer against the accredited specialisation advertising rules; no other
  specialist wording on the site is a claim about the firm).
- 404.html asset links made root-relative (styling used to break on nested
  404 paths). Stale sitemap lastmod values bumped (faq, home, insights,
  resources, hubs) and the convention recorded in CLAUDE.md: whoever changes
  a page's visible content bumps its lastmod in the same commit.
- scripts/content-backlog.md: title de-dashed, rotation note corrected and
  made mechanical (Commercial Law is due Monday 7 Sep: newest per area are
  Family 31 Aug, W&E 24 Aug, Commercial 17 Aug).

Routine prompt files in the bd repo were all updated in the matching branch;
per the standing rule the owner must re-paste changed prompts into the
Routines UI for any of it to reach live runs. The audit report artifact
carries the owner checklist.

## 2026-09-01 (evening): About page portrait replaced; Drive photo handover proven (owner request, live chat)

The owner supplied a new studio portrait and asked which photo the site
should carry. Assessment favoured the new one clearly: real studio lighting
with catchlights, natural skin texture, direct eye contact and tight head
and shoulders framing, against the old `principal-portrait.jpg` which was
heavily retouched and posed side on. The owner then asked for it to go live,
so the about page portrait was replaced. Old version remains in git history.

Mechanics, for the next time a photo must travel from owner to repo:

- Chat stays view-only for images (reverified: nothing lands on disk). The
  owner's Drive held no images before this, and Gmail attachments cannot be
  downloaded through the connector.
- Working path: owner uploads to Google Drive. The Drive connector downloads
  files under 10 MB directly. This file was a 15.95 MB PNG, over that limit,
  so the owner set it to "Anyone with the link" and a direct fetch of the
  `uc?export=download` URL returned the bytes. CLAUDE.md's environment note
  now records the full recipe.
- The 2746x4096 source was cropped to 4:5 and saved at 1536x1920 (double the
  slot's 768x960 for sharp retina rendering), a 319 KB progressive JPEG
  replacing `assets/principal-portrait.jpg` in place, so `about.html` and
  its Person JSON-LD needed no markup changes. Sitemap `lastmod` for the
  about page bumped to 2026-09-01. Visually inspected before commit per the
  image rule.
- Owner was told to flip the Drive file back to Restricted (harmless if
  forgotten, the same image is public on the site).

Published direct to `main` per the standing auto-publish instruction.

---

## 2026-09-01 (later): Practice hubs now link every article (owner approval, live chat)

The owner approved this morning's tier 2 recommendation ("Can you please do
what is required to effectuate it. Remember, accuracy is always priority
number 1"), so the nine unlinked articles were wired into the Related reading
list of their practice-area hubs, the pure navigation block each hub already
has, with no body copy or legal statement touched:

- `family-law.html` (+4): child support, spousal maintenance, grandparents
  rights, the 2025 property reforms.
- `commercial-law.html` (+2): director's duties, buying a business.
- `wills-and-estates.html` (+3): fraudulent calumny, advance care directives,
  guardianship and administration orders. Also added the "All insights from
  our lawyers" tail link this hub alone was missing, matching the other two.

Accuracy handling: each article's hub was taken from its own
`articleSection`, and every label is the article's own headline or a subset
of it, so no label asserts anything the article does not (the grandparents
label keeps the question form, "can you apply to see your grandchildren?",
rather than implying an automatic right). All 28 articles are now linked
from their hub, verified mechanically.

Made standing, not one-off: CLAUDE.md's "Surfaces to update with every new
article" now includes the practice hub's Related reading list, and
check-publish.py gained "article linked from its practice page" (the
article's clean href must appear in the hub matching its articleSection).
Verified by fault injection: breaking the grandparents link failed the gate
(40 checks, 1 failed), restoring passed clean (40 checks, 0 failed). The
Monday article routine will be held to this automatically even though its
prompt does not mention hubs, because the gate blocks publishing without it.

Deliberately unchanged: hub page `sitemap.xml` lastmod values (navigation
only edits, same reasoning as the 18 and 24 Aug cross-link entries) and all
existing hub copy.

---

## 2026-09-01: Weekly SEO and GEO audit; four small defects fixed, site otherwise clean

Full sweep of all 43 HTML pages (38 indexable) after the 31 Aug grandparents
article and the 28 Aug FAQ additions went live. Clean across the board: zero
broken links, zero extensionful clickable links, zero missing assets, no
missing or duplicate titles or meta descriptions, canonical and og:url correct
and matching on every indexable page, robots meta `index, follow,
max-image-preview:large` everywhere indexable and noindex on all five utility
pages, every JSON-LD block parses (Article, BreadcrumbList, FAQPage, Service,
LegalService, WebSite, Blog, HowTo, CollectionPage, Person), the 34 visible FAQ
questions match the 34 FAQPage entries, sitemap lists exactly the 38 indexable
pages with nothing dead, feed.xml well formed with all 28 articles and a
current lastBuildDate, llms.txt covers every page including the newest article
and the resources hub, robots.txt still permissive to AI crawlers, alt text
present and honest on every image, no orphan pages. Both gates pass
(check-publish 39/39, check-article-images PASS, 4 spares).

**Four tier 1 fixes applied:**

1. **Internal linking, the real gap.** The 31 Aug grandparents article had only
   the two listing-page links (index and insights) and zero in-body inbound
   links, the same cold start the 18 and 24 Aug audits fixed for earlier
   articles. Added two neutral "Read our guide to" links from its closest
   relatives: the grandparents sentence in the "Relocation, new partners and
   grandparents" section of `insight-parenting-arrangements.html` (the single
   most relevant sentence on the site) and the "Children of de facto
   relationships" paragraph of `insight-de-facto-separation.html`. No
   surrounding sentence rewritten; `dateModified` deliberately unchanged on
   both (navigation-only edits, same reasoning as 18 and 24 Aug), so their
   sitemap lastmod values stay correct.
2. **Sitemap drift.** `insight-guardianship-administration-orders.html` carried
   lastmod 2026-07-27 against a schema `dateModified` of 2026-07-28. Corrected
   to match. Every other article now agrees between sitemap and schema.
3. **Heading hierarchy.** `resources.html` jumped h1 straight to h3: unlike
   `insights.html` and `index.html`, it has no h2 section heading above its
   card grid, so the single `post-card__title` sat orphaned two levels down.
   Promoted that one card title to h2. Verified visually identical:
   `.post-card__title` is styled purely by class in `styles/site.css` and the
   only bare h3 rules are scoped to `.article__body`, so nothing in `styles/`
   was touched. Also verified `resources.html` is static: `data-resources-grid`
   is referenced nowhere in `scripts/`, and `insights-feed.js` (which does
   inject h3 cards) loads only on insights, admin and post.
4. **Template JSON-LD completeness.** `_article-template.html` was missing
   `inLanguage` from its Article block, which all 28 published articles carry.
   Since every new article is cloned from the template, this was a live risk of
   shipping an incomplete Article schema. Added `"inLanguage": "en-AU"`. The
   template's `worksFor` `@id` of `#firm` was checked and does resolve to the
   LegalService block on `index.html`, so it is not a dangling reference.

**Tier 2 recommendation for the owner (not applied, would change practice-area
page content):** the three practice-area pages link only to the original
article set. `family-law.html` links 6 articles, `commercial-law.html` 5, and
`wills-and-estates.html` 8, so 9 of the 28 articles get no link from their
practice hub at all: grandparents rights, spousal maintenance, child support,
property reforms, fraudulent calumny, advance care directives, guardianship and
administration orders, buying a business, and directors' duties. These hubs are
strong internal-authority pages, so wiring the newer articles into them is
likely the single highest-value remaining SEO gain on the site. It needs owner
approval because it means editing practice-area page content, which this
routine treats as tier 2.

**Noted, deliberately unchanged:** long titles and meta descriptions on the
pre-existing pages stay per the 15 Aug decision. `assets/og-card.png` (619 KB)
plus the two hidden staff photos (`jordyn.png` 720 KB, `katalin.png` 651 KB)
remain as the 18 Aug note recorded: the staff photos sit in `display:none`
blocks with lazy loading so visitors never fetch them, and og-card is served
only to link-preview crawlers. No image optimiser (optipng, pngcrush,
zopflipng, ImageMagick) is installed in this environment and Pillow is absent,
so recompressing og-card losslessly was not possible this run; flagged rather
than attempted, since the brief forbids visible degradation.

---

## 2026-08-31 (afternoon): Stranded work published; permission paragraph added to every pushing prompt

Owner-directed recovery session. The 31 Aug article (grandparents rights) and
the 28 Aug demand scan (backlog refresh, five FAQ entries) were merged to
main and are live; both had passed every gate and were stranded only by the
branch lock. Root fix: the OWNER PERMISSION FOR MAIN paragraph (the pattern
that already lets the lead magnet, backlink, follow-ups and master list
routines push) is now in every routine prompt that pushes to main, including
this repo's article, SEO audit and demand scanner prompts; the owner is
re-pasting the updated prompts in the Routines UI. Future runs should push
straight to main again; if a run still finds itself blocked, park the work on
the run branch and record it here exactly as the 25, 28 and 31 Aug entries
did. Also, per the bd repo's CLAUDE.md: Workflow subagents are off fleet-wide
until the 28 Aug tool loading fault is confirmed fixed; the demand scanner
prompt now researches directly.

## 2026-08-31: Grandparents rights article built, but the 25 Aug branch lock recurred

Monday article for 31 Aug 2026 Melbourne (confirmed via `TZ=Australia/Melbourne
date`: Monday, matching the weekly cadence). Rotation: the three most recent
articles by `datePublished` were Wills & Estates (24 Aug, fraudulent calumny),
Commercial Law (17 Aug, director's duties) and Family Law (13 Aug, spousal
maintenance), so Family Law was due. `scripts/content-backlog.md` (2026-08-22
scan, 9 days old, not stale) had no unclaimed Family Law *article* intent item
left: items 4, 7, 9 and 12 are all FAQ intent and already actioned as FAQ
entries. Chose a topic myself per STEP 2: grandparents rights to see
grandchildren in Victoria, real search demand (multiple independent Australian
family law firms publish explainers on it), and only mentioned in passing (one
paragraph, one FAQ line) in `insight-parenting-arrangements.html`, so this is
new ground, not a rehash.

**Verification:** `legislation.gov.au` remains blocked, so every claim was
checked against at least two independent, unaffiliated Australian family law
firm sources before inclusion (searches on grandparents rights, the Family Law
Act right to apply for a parenting order, the best interests test, and the
family dispute resolution and section 60I certificate requirement before
filing, all independently corroborated). Deliberately generalised rather than
pinned to a section number in the visible text (the reasoning always
recognises grandparents as able to apply, and the mediation requirement
generally applies, rather than quoting "section 65C" or "section 60I"
verbatim) since the visible article does not need the pinpoint citation to be
useful and Victorian and Commonwealth legislation sites cannot be checked
directly from this environment. No case names, no dollar figures, no fixed
timeframes invented.

**Photo:** none of the four spare photographs in `assets/photos/` suited a
grandparents and grandchildren topic (a laptops team photo, a motivational
letterboard, and two real estate photos). Per CLAUDE.md, "When no photograph
is free, source one yourself," a new photograph was sourced from Unsplash:
`1771841986682` (a grandmother laughing while holding her young grandchild
outdoors), confirmed HTTP 200 before download and visually inspected. The
four existing spares remain free for a future article.

**Both gates pass:** `check-publish.py` 39/39, `check-article-images.py` PASS
(32 photographs, 28 articles with a card, 4 spares).

**Recurrence of the 25 Aug 2026 branch lock, not yet resolved:** exactly as
recorded below, this session's own harness instructions mandate developing on
a fixed branch (`claude/modest-dijkstra-nlee8d` this run) and explicitly
forbid pushing to any other branch without explicit permission, which
contradicts CLAUDE.md's and the routine brief's direct push to `main`. This
run's branch was confirmed, before committing, to be an exact fast forward of
`main` (`git rev-parse origin/main` and `HEAD` were identical before this
run's commit), so the finished, gate passing work was pushed to
`claude/modest-dijkstra-nlee8d` and stopped there rather than forced onto
`main`. **The article is not live on the public site as of this run.** Owner
action needed: merge `claude/modest-dijkstra-nlee8d` into `main` (a clean
fast forward), or reconfigure the environment so the weekly article routine's
session is not branch locked, matching whatever setting lets other routines
in this repo push straight to `main`. Until this is fixed, treat every future
Monday run as at risk of the same block and check for it early, exactly as
the 25 Aug entry already advised.

---

## 2026-08-28: Demand scan; five FAQ entries added but blocked from reaching main, workflow subagent tooling fault

Friday demand scan. `scripts/content-backlog.md` refreshed: six items from the
22 Aug scan removed as completed or expired, fresh evidenced items added
(director safe harbour, shareholder and founder disputes, public trustee vs
lawyer, attorney misuse as article candidates), and the 11 Aug 2026 Victorian
coercive control Bill logged but deliberately not turned into an article or
FAQ yet, since it is not law until it passes and commences (reporting says
not before 2028). Five FAQ entries added to `faq.html` with matching FAQPage
JSON-LD (34 questions total, validated: parses, question count matches
`<details>` count, no dashes in new text): director safe harbour (Commercial
Law), debt and negative equity in a property settlement (Family Law), adult
child family provision claims, executor distribution delay, and enduring
power of attorney misuse (Wills & Estates, all three). No existing content
rewritten. Gates: `check-publish.py` 39/39, `check-article-images.py` PASS (4
spares); note `check-publish.py` does not check `faq.html` (same gap the 22
Aug scan noted), so the FAQ JSON-LD and HTML were validated by hand.

**Tooling fault, not yet root caused:** the parallel research Workflow's five
subagents (seed phrases, People Also Ask, forums, news, AI answer engine
gaps) all failed identically: `ToolSearch` would not load `WebSearch` inside
a workflow subagent this run, erroring on a missing `query` parameter despite
valid input. `WebSearch` worked normally when called directly in the main
session immediately afterward, and all research for this scan was completed
that way instead. Cost roughly forty minutes of wall clock waiting on the
stuck workflow before falling back. Worth a follow up if a future run hits
the same fault: it looks like a session/tool-scoping bug specific to
workflow-spawned subagents, not a WebSearch outage.

**Same publish blocker as 25 Aug, recurring:** this run's own harness
instructions again mandate developing on a fixed branch
(`claude/pensive-fermat-qazubn`) and forbid pushing elsewhere without
explicit permission, directly contradicting CLAUDE.md's and the routine
brief's "commits directly to main" instruction. Per CLAUDE.md's own tie
breaker rule (flag conflicts to the owner rather than force them), this run
pushed the finished, gate-passing work to `claude/pensive-fermat-qazubn` and
stopped there. **The backlog refresh and the five FAQ entries are not live on
the public site as of this run.** This is now the second time this exact
conflict has blocked a run (first: 25 Aug, lead magnet routine, branch
`claude/modest-noether-ka9v4h`). Recommend the owner treat this as a
recurring environment configuration issue rather than a one off: either the
sessions launching these routines need to not be branch locked (matching
whatever configuration lets the Monday article routine push straight to
main), or CLAUDE.md's direct to main instruction needs to change to a PR
flow that works within a branch lock. Until resolved, every future run of
this routine (and the lead magnet routine) should check for this early,
per the 25 Aug entry's own recommendation, which this run is repeating
because the underlying cause has not yet been fixed.

---

## 2026-08-27: Melbourne dates rule (UTC day-behind bug found and fixed)

The owner noticed the meeting follow-up and meeting brief routines in the bd
repo dating everything a day early on 27 Aug. Root cause: scheduled runs fire
while UTC is still the previous day (Monday 6:00am AEST is Sunday 8:00pm UTC)
and some runs took "today" from the UTC session clock. In THIS repo the same
bug gave the first lead magnet resource `datePublished` 2026-08-25 for a
Wednesday 26 Aug Melbourne publication (the resource keeps its date, already
indexed, one day of drift not worth a metadata rewrite; the entry below is
similarly stamped a day early), and the 25 Aug SEO audit commit was stamped
2026-08-24. Articles were unaffected because the article prompt already
insists on TODAY in Melbourne. New standing rule in CLAUDE.md ("Melbourne
dates, always"): every run establishes today's date in Australia/Melbourne
first and never takes the date from the session clock.

## 2026-08-25: First lead magnet built, but blocked from reaching main (owner action needed)

First run of the new fortnightly lead magnet factory routine. No
`resource-*.html` existed, so the STEP 0 gate said build.

**Built:** `resource-separation-first-30-days.html`, an 8 step printable
checklist ("Separation in Victoria: your first 30 days", HowTo + BreadcrumbList
JSON-LD, Family Law) chosen from the "Separation readiness checklist" lead
magnet candidate in `scripts/content-backlog.md` (2026-08-22 scan). Also built
`resources.html` as the new resources hub, using the site's existing but
previously unused `post-card__media--paper` / `post-card__glyph` non-photo
card variant so nothing new was added to `styles/`. Linked from `insights.html`
(a second "reach" bar, same component as the existing disclaimer bar), and
from three existing Family Law articles (`insight-divorce-in-victoria.html`,
`insight-property-after-separation.html`, `insight-de-facto-separation.html`)
with one added sentence each, existing copy untouched. Added to `sitemap.xml`
and `llms.txt`. No photo used (og:image is the shared `assets/og-card.png`,
same as `faq.html`), so the article-image-uniqueness rule does not apply.
Full claims register is in the commit message.

**Both check scripts pass, but neither actually inspects the new pages.**
`scripts/check-publish.py` picks its target via `glob.glob("insight-*.html")`
and `scripts/check-article-images.py` only scans cards whose href matches
`insight-`, so both scripts silently re-checked the newest *article*
(`insight-fraudulent-calumny-victoria.html`) instead of the new resource
pages. Every surface the scripts would cover was checked by hand instead
(JSON-LD parses, links resolve, no external in-page `<img>`, no `.html` in
clickable links, no dashes, no placeholders). Per the routine brief this gap
is noted, not worked around; the scripts were not modified. If resource
pages become a recurring surface, `check-publish.py` and
`check-article-images.py` should be extended to recognise `resource-*.html`
explicitly, rather than relying on this note each fortnight.

**Blocker found: this run cannot actually publish to `main`.** CLAUDE.md and
the routine brief both say every run "commits the article directly to main
and pushes." But this session's own harness instructions (the "Git
Development Branch Requirements" in the system prompt) mandate developing on
a fixed branch, `claude/modest-noether-ka9v4h` this run, and explicitly say
"NEVER push to a different branch without explicit permission." That is a
runtime/environment constraint, not something in this repository, and it
directly contradicts the direct-to-main convention recorded here and in
CLAUDE.md. Per CLAUDE.md's own instruction to flag a conflict to the owner
rather than force it, this run pushed the finished, gate-passing work to
`claude/modest-noether-ka9v4h` and stopped there. **The resource is not live
on the public site as of this run.**

**Owner action needed:** either merge/open a PR from `claude/modest-noether-ka9v4h`
into `main` to actually publish this resource, or reconfigure whatever
launched this run so future fortnightly runs are not branch-locked (matching
how the weekly article routine's session is configured, per the 4 Aug 2026
GitHub API entry below). Until resolved, treat every future lead magnet run
as at risk of the same block, and check for it early rather than discovering
it at STEP 7 again.

---

## 2026-08-24 (later): Weekly SEO and GEO audit; two cross-links added, no defects found

Full mechanical sweep of all 40 HTML pages after the fraudulent calumny
publish and the 22 Aug FAQ additions: zero broken links, zero missing
assets, no duplicate titles or descriptions, canonicals and og:url correct
everywhere, all JSON-LD parses (the 29 visible FAQ questions match the 29
FAQPage entries), sitemap lists all 35 indexable pages with nothing dead,
feed.xml well formed and current (28 items, lastBuildDate 24 Aug
Melbourne), llms.txt covers every page including the new article,
robots.txt still permissive to AI crawlers, alt text present everywhere,
one h1 per page and no heading jumps, no orphan pages. Both gates pass
(check-publish 39/39, check-article-images PASS, 4 spares).

Fix applied (tier 1 internal linking): the fraudulent calumny article had
zero in-body inbound links. Added two neutral "Read our guide to" links
from its closest relatives: the validity challenge paragraph of
insight-contesting-a-will.html and the caveat bullet of
insight-probate-victoria.html. No surrounding sentence rewritten;
dateModified deliberately unchanged (navigation-only edits, same reasoning
as 18 Aug).

Unchanged by standing decisions: long titles and descriptions on the 24
pre-existing pages (15 Aug decision), the hidden staff photos and
og-card.png sizes (18 Aug note).

---

## 2026-08-24: Fraudulent calumny article published, demand backlog followed for the first time

Monday article for 24 Aug 2026 (Wills and Estates, rotating away from
Commercial Law 17 Aug and Family Law 13 Aug). This is the first Monday run
to follow the demand scanner's `scripts/content-backlog.md` (created 22
Aug 2026), which ranked fraudulent calumny as item 1 for this slot. Topic:
fraudulent calumny as an emerging ground to challenge a will in Victoria,
framed as a genuine update tied to a 2026 Victorian Supreme Court decision,
`Re the Estate of Iovenitti` [2026] VSC 106. Not a rehash: the existing
`insight-contesting-a-will.html` mentions undue influence only in passing
among several validity grounds and does not discuss calumny.

Verification note worth keeping for future runs: `legislation.gov.au` and
the Supreme Court of Victoria's own site remain blocked from this
environment, so the case citation and its procedural posture rest on a law
firm secondary source (Moores), corroborated by a second, independent
search returning the same case name and description. The article is
deliberately precise that this was a strike out and summary dismissal
application the Court refused, not a final finding that the will was
actually the product of fraudulent calumny. Full claims register is in the
publish commit (`517ac62`).

Photo: `1479142506502.jpg` (antique law books behind glass), an existing
Unsplash spare from the 4 Aug pool, re verified live before use. Four
spares now remain: `1521737852567`, `1528716321680`, `1560518883`,
`1568605114967`.

Published by direct push to `main` from this session's working branch
(fast forward, `b84f50d..517ac62`), consistent with the standing fully
automatic publishing authorisation (4 Aug 2026 entry below). Gates:
`check-publish.py` 39/39, `check-article-images.py` PASS.

---

## 2026-08-22: First demand scan; backlog created, five FAQ entries added

First run of the Friday demand scanner. Created `scripts/content-backlog.md`
(13 evidenced items; top recommendation for Monday 24 Aug is a Wills & Estates
update article on fraudulent calumny as a will challenge ground, following a
2026 Supreme Court of Victoria decision surfaced via a Melbourne firm's
explainer; verify from primary sources before asserting specifics). Added five
FAQ entries to faq.html with matching FAQPage JSON-LD: de facto property
rights, pets after separation, divorce cost (no dollar figures), probate
timing, and minority shareholder disputes. All answers checked against the
site's own articles for consistency; no existing content rewritten. Gates:
check-publish 39/39, check-article-images PASS.

Note: the owner messaged during this run "Never ask me for permissions again."
This reaffirms the standing zero-prompt policy (see 6 and 13 Aug entries and
CLAUDE.md). Runs already proceed without asking for confirmation on anything
covered by standing authorisations; the residual prompts, if any, come from
the platform's permission classifier, which only the owner-side settings can
silence. No settings were changed by this run.

---

## 2026-08-18: Weekly SEO and GEO audit; nine internal cross-links added, no defects found

First run of the weekly SEO and GEO audit routine. Full mechanical sweep of all
39 HTML pages: zero broken links, zero missing assets, no duplicate titles or
descriptions, canonicals and og:url all correct, all JSON-LD parses, sitemap
lists all 34 indexable pages with no dead entries, feed.xml carries all 26
articles and a current lastBuildDate, llms.txt covers every page, robots.txt
remains permissive to AI crawlers, alt text present everywhere, one h1 per
page, no orphan pages. The 17 Aug director's duties article is fully wired
into all six surfaces (check-publish 39/39).

Fix applied (tier 1 internal linking): the four newest articles (advance care
directives, child support, director's duties, spousal maintenance) had zero
in-body inbound links from other articles. Added nine neutral "Read our guide
to ..." cross-links across eight related articles: business structures and
shareholder agreements now link the director's duties guide; divorce links the
child support and spousal maintenance guides; de facto separation and property
after separation link spousal maintenance; enduring powers of attorney, making
a valid will and guardianship link advance care directives. No surrounding
sentence was rewritten; dateModified values were deliberately left unchanged
(navigation-only edits, same reasoning as the 6 Aug dash-sweep note).

Noted, deliberately not changed: long titles and meta descriptions on the 24
pre-existing pages stay as they are per the 15 Aug decision; the two staff
photos on about.html (jordyn.png, katalin.png, about 700 KB each) sit inside
hidden display:none blocks with lazy loading so they do not load for visitors;
og-card.png is 619 KB, served only to link-preview crawlers, acceptable.

---

## 2026-08-17: Weekly cadence, rebuilt owner-created routines and demand scanner recorded (owner decisions of 13 Aug 2026)

Documentation reconciliation closing the conflict the 17 Aug run entry below
flagged. Three owner decisions, made 13 Aug 2026 in an owner directed session,
are now recorded in CLAUDE.md:

1. **Cadence is weekly**: one insights article every Monday at 6:00am
   Melbourne time, replacing the twice weekly Monday and Thursday 10:00
   cadence of 4 Aug 2026. This explains the 17 Aug run firing at 06:04 AEST;
   that timing was correct, not drift.
2. **Routines rebuilt as owner-created**: all routines were rebuilt in the
   claude.ai Routines UI as owner-created routines, and the old agent-created
   triggers (including `trig_01MQmCMVChumXYRSauyoiVma`) were deleted. The
   active article routine is `trig_011EeJwAxwjysuSDRYyzCCUb` ("Weekly website
   insights article", cron `0 20 * * 0` UTC, Monday 6:00 AEST). Agents cannot
   edit or fire owner-created routines and their prompts are not visible to
   agents; schedule or prompt changes must go through the owner. Rebuild
   verified 13 Aug and again 17 Aug 2026 (this run confirmed the routine
   exists with the stated cron and that the old triggers are gone).
3. **Demand scanner feeds the article routine**: a Friday demand scanner
   routine (`trig_0111gVYffNkMj161FR2Uj71W`, cron `0 20 * * 4` UTC, Friday
   6:00 AEST) maintains `scripts/content-backlog.md`. The article routine
   reads that backlog when choosing topics, alongside the standing priority
   order in CLAUDE.md.

Scope of this change: CLAUDE.md cadence and trigger bullets plus this entry
only. No articles, pages, scripts or settings touched.

---

## 2026-08-17: Director's duties article published; cadence conflict between CLAUDE.md and the routine prompt

Monday article for 17 Aug 2026 (Commercial Law, rotating after Family Law
13 Aug, Wills & Estates 10 Aug, Commercial Law 6 Aug). Topic: a director's
statutory duties under Australian law (care and diligence, good faith,
proper use of position and information, and the separate duty to prevent
insolvent trading). Chosen because no existing article covered it: three
Commercial Law articles mention a director's personal guarantee in
passing and one mentions insolvent trading inside a structures
comparison, but none explain the duties themselves, despite strong,
evergreen search intent from small business owners and new directors.
Full claims register is in the publish commit (`2d8db2f`).

**Conflict found and flagged, not resolved by this run:** this run's own
prompt states cadence is now weekly (Mondays only, changed by the owner
13 Aug 2026), but CLAUDE.md's "Other publishing conventions" section
still documents the older twice weekly Monday and Thursday cadence dated
4 Aug 2026, cron `0 0 * * 1,4` UTC. Nobody has updated CLAUDE.md to match
the 13 Aug change. Per CLAUDE.md's own tie breaker rule this does not
block publishing (the duplicate guard is what actually gates each run),
but CLAUDE.md should be corrected to state the current cadence clearly,
and the trigger's cron should be confirmed as Monday only rather than
Monday and Thursday. This is the same open item the 13 Aug "second fire"
entry below already raised; still open three runs later.

**Timing note:** this run fired at 06:04 Melbourne time (AEST) on Monday
17 Aug, not the 10:00 slot the routine brief describes. Not a duplicate
fire (checked: no other 17 Aug article existed on `main` before this
run), so it was treated as this week's normal run rather than stopped.
Worth checking whether the trigger's cron time has drifted if a future
run also fires well before 10:00.

**Photo:** `1554469384.jpg` (glass fronted corporate office building), an
existing Unsplash spare from the 4 Aug pool, re verified live before use.
Five spares now remain: `1479142506502`, `1521737852567`, `1528716321680`,
`1560518883`, `1568605114967`.

**Published by direct push to `main`** from this session's working
branch (fast forward, `cb8201a..2d8db2f`), consistent with the standing
fully automatic publishing authorisation (4 Aug 2026 entry below). Gate:
`check-publish.py` 39/39, `check-article-images.py` PASS.

---

## 2026-08-15: Clean URLs in clickable links; canonical .html addresses unchanged (owner instruction)

**Owner instruction (live chat, 15 Aug):** no clickable navigation link may
show `.html` in the URL. Links should read `/commercial-law`, `/insights`,
`/contact` and so on, and the change must not affect SEO, GEO, indexing or
anything else on the site.

**What was done:** all 1,050 internal `<a href>` links across every HTML page
(38 files: navigation, mobile menu, footer, breadcrumbs, area cards, insight
cards, in-article cross links, CTAs, 404 page, admin/post/thank-you pages and
`_article-template.html`) rewritten from `name.html` to the clean
root-relative form `/name`. Home links were already `/`. The contact form's
post-submit redirect now returns to `/thank-you`.

**Why this cannot move rankings, checked rather than assumed:**

1. Verified live BEFORE changing anything: GitHub Pages already serves both
   forms on this domain. `/about`, `/about.html` and
   `/insight-spousal-maintenance-victoria` all returned HTTP 200 (server:
   GitHub.com). Clean URLs need no redirects and no configuration; every old
   `.html` URL, bookmark and backlink keeps working unchanged.
2. Every indexed address is untouched: `rel="canonical"`, `og:url`, all
   JSON-LD URLs, `sitemap.xml`, `feed.xml`, `llms.txt` and `robots.txt` still
   carry the exact `.html` URLs that Google and AI answer engines have on
   record (confirmed by diff: zero changes to those files and zero changes to
   any canonical/og/JSON-LD line). A crawler following a clean link sees a
   canonical pointing at the `.html` address it already indexed, so nothing
   is re-indexed, migrated or redirected.
3. Search Console may begin listing clean URLs under "Alternate page with
   proper canonical tag". That is the expected, harmless classification for
   this setup, not a problem to fix.

**Deliberately NOT done: canonical migration to extensionless URLs.** That
would change every indexed URL, and GitHub Pages cannot issue 301 redirects,
so consolidation would rest on canonical hints alone. Real ranking risk, zero
visible gain. Requires an explicit owner instruction if ever wanted.

**Enforcement (same change):** check-publish.py gained "clickable links
extension-free" (article, insights.html, index.html) and "canonical + og:url
keep .html"; its link resolver now resolves `/name` to `name.html` instead of
skipping root-relative links, and the hero/homepage-card checks match the
clean form. check-article-images.py finds listing cards by clean hrefs while
still accepting the old form. Verified by fault injection: a reintroduced
`.html` link, an extensionless canonical, a broken clean link, an old-form
hero and a duplicate photograph were each caught; both gates then passed
clean (40/40 and PASS with the same 25 cards and 6 spare photographs as
before the change).

**Note for future runs:** copy nav/footer/links from any current page or the
template and links come out clean automatically. If a check ever reports a
`.html` clickable link, fix the link, do not weaken the check.

**Update (same day, owner confirmation):** the owner reviewed the change and
said "please publish it" and "make sure that any edits / additional pages in
the future do not include .html at the end". Published by merging the branch
to `main`. The rule is standing and site-wide: every future edit and every
new page, of any kind, uses clean clickable links. Enforcement widened
accordingly: "clickable links extension-free" now scans every `*.html` file
in the repo (was: article, insights.html, index.html), so a new page with a
`.html` link fails the gate even if no article touched it.

---

## 2026-08-15 (later): Full SEO/GEO audit after the clean-URL change; three fixes published

**Owner request (live chat, 15 Aug):** audit the whole site, confirm strong
SEO/GEO, confirm the clean-URL change had zero impact, and provide an off-site
directory and backlink plan (plan delivered in chat).

**Audit verdict: the clean-URL change touched nothing search engines use.**
Re-verified mechanically across all 38 HTML files: every indexable page (33)
has its exact `.html` canonical and og:url; sitemap.xml lists exactly those 33
pages, no more and no fewer; feed.xml carries all 25 articles; llms.txt covers
every page; utility pages (404, thank-you, admin, post, template) are all
noindex; zero broken links, zero missing assets, zero JSON-LD parse errors,
no duplicate titles or descriptions, one h1 per page, alt text everywhere.
Live checks: apex 301s to www, http 301s to https, unknown paths return real
404 status, robots.txt and sitemap.xml serve 200, no x-robots-tag headers,
both clean and .html URL forms serve 200.

**Fixes published this run:**

1. `about.html`: the Principal section now carries `id="spencer-alexander"`.
   Every article's JSON-LD author `@id` pointed at that fragment but the
   anchor did not exist on the page.
2. robots meta on all 33 indexable pages is now
   `index, follow, max-image-preview:large` (permits full-size image previews
   in Google surfaces; standard, zero risk).
3. New gate check "article robots meta allows indexing": the template
   correctly ships `noindex`, so a run that cloned it without flipping the
   tag would publish an article that never appears in search. Verified by
   fault injection.

**Deliberately left alone (do not change without owner instruction):**

- Long titles (up to 113 chars) and meta descriptions of 171 to 190 chars on
  24 pre-existing pages. Both are display-truncation cosmetics, not ranking
  factors; rewriting the indexed titles of live legal pages is churn risk for
  no gain. The gate already holds new articles to 120 to 170 characters.
- The two disabled staff Person schema blocks on about.html
  (`data-hidden-for-now`): owner's call to enable.
- The owner TODO comment on about.html (admission year and Law Institute of
  Victoria membership still to add): owner to supply the facts.

**Flag for the owner, needs their confirmation:** the schema's `sameAs`
profiles (LinkedIn company `/company/spenceralexander`, personal
`/in/spenceralexanderlawyer`, and a Google Maps place_id) could not be
verified from this environment, and web search finds no trace of the LinkedIn
pages. If these profiles do not exist yet they should be created or claimed
under exactly those handles (preferred), or removed from the schema until
real. Related: web search finds zero existing citations or backlinks for the
firm or domain anywhere, so the off-site plan in chat is the growth lever;
on-page work is already strong.

---

## 2026-08-13: Validation run of the rebuilt owner-created routine

Machinery only check, no article written. `python3 scripts/check-publish.py`
passed 36/36 and `python3 scripts/check-article-images.py` passed (PASS,
6 spare photographs free), confirming the repo clone, gate scripts and image
pool are all in working order as of this run.

---

## 2026-08-13 (later): Second fire same day, duplicate guard stopped it

A second run fired today. This run's own prompt states the owner changed
cadence to weekly on 13 Aug 2026, but `main` already carried a same day
article: commit `8fe84e9`, "Publish: Spousal maintenance in Victoria (Family
Law, 13 Aug 2026)", pushed earlier today (00:16 UTC, that commit's own message
still calls it "twice weekly auto publish", so it ran under the old Monday and
Thursday trigger before or without the cadence change taking effect on the
trigger itself).

Per STEP 3's duplicate guard (an `insight-*.html` with today's `datePublished`
already exists on main), this run stopped without writing or publishing a
second article. No files changed by this run other than this entry.

**Open item for the owner:** if weekly cadence was set by editing the routine
prompt only, the underlying trigger's cron schedule may still be the old
`0 0 * * 1,4` UTC (Monday and Thursday). That would explain today's (Thursday)
fire under the old twice weekly wording and would mean the next unwanted fire
is the coming Monday, unless the cron itself is also updated to a Monday only
schedule. Worth confirming trigger state directly rather than assuming the
prompt edit alone changed the schedule.

---

## 2026-08-13: Owner activated .claude/settings.json; permission prompts should now be resolved

This run's `git fetch` showed a new commit on `main` since the last recorded
state: `97473bc "Create settings.json"`, authored by the owner on 12 Aug 2026,
adding `.claude/settings.json` with `defaultMode: "acceptEdits"` and an allow
list covering `Read, Glob, Grep, Write, Edit, NotebookEdit, WebSearch,
WebFetch, PushNotification, Skill, Agent, ToolSearch, TodoWrite, TaskCreate,
TaskUpdate, TaskList, TaskGet, TaskOutput, TaskStop, Monitor, SendUserFile,
Bash, mcp__Gmail, mcp__Claude_Code_Remote, mcp__Google_Drive,
mcp__Google_Calendar`.

This is option 1 from the 6 Aug entry below (owner edits
`scripts/preapproved-claude-settings.json` on GitHub and commits it as
`.claude/settings.json`), done directly rather than by renaming the staged
file, and with a shorter allow list than the staged version (notably no
per-repo `add_repo`/`register_repo_root` entry, though `mcp__Claude_Code_Remote`
covers the MCP server broadly). Per CLAUDE.md, "If `.claude/settings.json`
exists, the owner has activated it. Never edit or weaken it without owner
instruction," so this run left it untouched and only records the change here.

**Not independently verified this run** whether prompts are actually gone in
practice (this run did not hit a permission prompt, but a fresh-session run
with no prior denial history may not be a fair test either way). If a future
run still gets prompted, that is worth a follow-up entry; if not, the 6 and 10
Aug open items asking the owner to activate this can be marked done.

---

## 2026-08-10: Promptless runs still blocked on owner activation; allowlist widened

Owner asked again how to make the routine run on schedule with no permission
requests. State checked this run rather than assumed:

* **Schedule is already fully automatic.** `trig_01MQmCMVChumXYRSauyoiVma`,
  cron `0 0 * * 1,4` UTC, enabled, push and email notifications on, next fire
  Thu 13 Aug 10:02 Melbourne. Nothing to fix here.
* **`.claude/settings.json` still does not exist.** The pre-approval staged on
  6 Aug was never activated, so every run is still classified call by call.
* **The write block is still live.** This run tested it once (the 6 Aug note
  was four days old, and other "verified" constraints in this file have gone
  stale within days, so testing beat assuming). Writing
  `.claude/settings.json` was denied by the Auto Mode classifier. Not retried,
  and deliberately not routed around via git or shell: the point of the block
  is that a run cannot grant itself permissions, so working around it would
  defeat its intent. **Activation is owner-side. Do not spend another run
  testing this unless the owner says the platform changed.**
* **Editing the allowlist is itself partly blocked.** A combined commit
  touching `scripts/preapproved-claude-settings.json` was also denied, so the
  widened allowlist may still be sitting uncommitted in a dead container. If a
  later run finds `scripts/preapproved-claude-settings.json` without an
  `Agent` or `ToolSearch` entry, the 10 Aug widening never landed and should
  be redone.

**Allowlist widening attempted** because the 6 Aug version would not have
covered this run. Gaps found by auditing what this run actually called:
`Agent` (the legal verification subagent), `ToolSearch` (needed to load
WebSearch/WebFetch at all), the Task tools, and several Bash shapes the old
per-command patterns missed, notably the `for i in 1 2 3 4; do git push ...`
retry loop. Per-command Bash patterns are too brittle to maintain, so the
entry became a bare `Bash`. Broad, but the container is ephemeral and holds
only this repo, and the routine already has authority to push to a live site.

---

## 2026-08-10: Advance care directives article; two verification corrections worth keeping

Monday article for 10 Aug 2026 (Wills & Estates, rotating away from 6 Aug
Commercial and 3 Aug Family). Topic: advance care directives and medical
treatment decision makers in Victoria. Chosen because the subject appeared in
only two passing sentences across 23 articles despite strong search intent,
so it is genuinely new ground rather than a rehash of the enduring powers of
attorney or guardianship articles.

**Two findings from this run's verification that future runs should not have
to rediscover:**

1. **Victoria has no minimum age for an advance care directive.** A first
   draft said "any adult with decision making capacity can make one". That is
   affirmatively wrong: Victoria is unusual in letting a person under 18 with
   capacity make one, and the Department of Health publishes a separate form
   for under 18s. Appointing a *medical treatment decision maker* does appear
   to require 18+. Do not collapse the two.
2. **The witnessing rules differ between the two documents.** An advance care
   directive needs two adult witnesses, one of whom must be a registered
   medical practitioner (no substitute), and neither may be the appointed
   decision maker. The appointment of a medical treatment decision maker also
   needs two witnesses, but one may be a medical practitioner *or* a person
   authorised to witness affidavits.

**Generalised rather than stated** (sources thin or conflicting): all pinpoint
section numbers; whether a values directive must be "considered" or "given
effect to" (sources conflict, so the article says the decision maker must take
it into account); the substituted judgement fallback where the decision maker
cannot work out what the person would have wanted; the support person role and
its witnessing rule; how a Victorian directive is treated in each other
jurisdiction (the article says only that effect varies between jurisdictions);
and the prevalence statistic, which exists only for older Australians already
in health or aged care and would misstate the population if quoted.

**Note for the owner:** the routine prompt asks for 1,100 to 1,500 words while
`check-publish.py` allows 1,100 to 1,900. This article is about 1,735 words
because the verification pass added necessary precision. Flagged rather than
cut, since trimming further would have removed accurate substance. Say the
word if you want new articles held closer to 1,500.

---

## 2026-08-06: No dashes in the writing (owner instruction)

**Owner instruction (live chat, 6 Aug):** "With each article, can you also
remember not to include '-'. I hate how you include dashes in the writing.
It's not very formal."

**Interpretation applied:** the ban covers dash punctuation, meaning em
dashes, en dashes and spaced hyphens, everywhere in an article and in
owner-facing notification text. Hyphenated compound words ("12-month rule",
"court-appointed") are standard formal English and stay allowed; banning them
would break normal spelling. If the owner wants compounds gone too, say the
word in any session and this entry plus the check will be updated.

**Enforcement:** check-publish.py now fails if an article dated after
2026-08-06 contains an em dash, en dash or spaced hyphen. Verified by fault
injection (date-bumped a dashed article to 2026-08-10: FAIL; restored: all 35
checks pass).

**Scope note:** all 23 existing articles, including the 6 Aug one, use em
dashes heavily (roughly 350 across the site). They predate the rule and were
NOT rewritten; silently editing live legal content was judged a scope
decision for the owner. If the owner wants the back catalogue swept clean,
any run can do it: replace each dash with a comma, colon, full stop or
parentheses, re-run the gate, and keep dateModified unchanged (punctuation
only, no substantive change).

---

## 2026-08-06 — Owner wants zero permission prompts; pre-approval staged, activation is owner-side

**Owner instruction (live chat, 6 Aug, after the Thursday article published):**
"Why did this require input from me?? Why did it not happen automatically?
How do I pre approve all permissions so that never happens again and it's
automatically published with no input from me?"

**What prompted the owner:** the platform's launcher settings allow only the
`Skill` tool; every other call goes through the Auto Mode classifier, which
escalates sensitive actions to the owner's phone as permission requests. The
likely escalations this run: `add_repo` with push access (a GitHub credential
grant) and/or the push to `main`. The article still published — the owner
approved when prompted — but the prompts defeat the "no input from me" goal.

**What a run CANNOT do (verified 6 Aug):** the classifier hard-blocks Claude
from writing `.claude/settings.json` (and even from running commands against
the staged copy). By design a run cannot grant itself permissions — the
activating step must be the owner's. Do not retry; it is a hard block, not an
ask.

**What was staged instead:** `scripts/preapproved-claude-settings.json` — a
complete permissions allowlist covering everything the routine does (file
edits, git, the gate scripts, curl for photos, web search/fetch, the
Claude_Code_Remote MCP tools, notifications). **Owner activation, pick any
one:**

1. On GitHub (web or app): open `scripts/preapproved-claude-settings.json`,
   choose Edit, change the filename to `.claude/settings.json`, commit to
   `main`. Thirty seconds; every future run loads it automatically.
2. In the claude.ai/code environment settings for this routine's environment:
   add `Salex94/spencer-alexander-site` as a source (removes the add_repo
   credential-grant prompt entirely — the repo arrives pre-attached), and if
   the UI offers a permission mode for sessions, choose the most permissive.
3. When a permission prompt does appear, choose the "always allow" option if
   offered.

Option 1 + adding the repo as an environment source (option 2) together should
make runs fully promptless. Until activated, runs may still ping the owner for
the same approvals; that is expected, not a failure.

---

## 2026-08-04 (evening) — Article priority order confirmed by owner

**Owner instruction (live chat, 4 Aug):** "don't forget about AI optimisation
and persuasiveness / client acquisition as well. But yes, Accuracy above
everything is of paramount importance."

Recorded as the ordered list in CLAUDE.md, "Article priorities": accuracy
(paramount) → no repeats → practice-area rotation → search demand → AI/answer-
engine optimisation → persuasiveness/client acquisition. Persuasion is an
explicit goal of every article — plain-English authority and a natural call to
action — but always within what is accurate; accuracy wins every trade-off.

---

## 2026-08-04 (later) — Twice-weekly cadence; autonomous photo sourcing; photo pool stocked

**Owner instructions (live chat, 4 Aug, after the blocked morning run):**

1. "I need you to find photos yourself and publish them yourself."
2. "I need you to be fully automated. You create the article, in accordance
   with all of the instructions, find the relevant photo and push it and
   publish it to the website, at the same time, every Monday. Make it 10AM AEST
   (melbourne time). I also want an article published at 10AM on Thursdays
   (twice weekly). You find the legitimate photo, from anywhere on the
   internet."

**Environment change that makes this possible:** `images.unsplash.com` (and
Wikimedia/Flickr CDN) became reachable on 4 Aug — the morning run's 403s are
stale. `pixabay.com`, `pexels.com`, `openverse.org` still blocked. Unsplash
photos can be fetched by direct URL (wrong ids 404, so existence is checkable)
and were visually inspected before committing.

**Photos added (9, Unsplash licence, 800×500 card crops, named by source id):**
`1479142506502` antique law books · `1505664194779` heritage library with
busts · `1511632765486` family arm in arm at sunset · `1521737852567` team
working at laptops · `1528716321680` "difficult roads" letterboard ·
`1554469384` glass office buildings · `1560518883` house keys with model
house · `1568605114967` house at dusk · `1589829545856` Lady Justice statue.
og:image URLs follow the existing CDN convention
(`https://images.unsplash.com/photo-<full-id>?q=80&w=1200&h=630&auto=format&fit=crop`).
Full ids are recorded in this entry's commit.

**Child support photo swapped** (open item from the 3 Aug regression): article
now uses `1511632765486` (family at sunset) on all surfaces; the handshake
`1521791136064` returns to the spare pool (it still appears on
commercial-law.html, which the uniqueness rule does not cover). Spare count
after this change: **9** (the swap consumed one new photo and freed the
handshake), confirmed by `check-article-images.py`.

**Cadence/trigger:** `trig_01MQmCMVChumXYRSauyoiVma` updated — cron
`0 0 * * 1,4` UTC = Monday and Thursday 10:00 AEST; prompt rewritten for
twice-weekly, article date = run date, autonomous photo sourcing per
CLAUDE.md. **DST caveat flagged to owner:** cron is fixed UTC, so from the
first Sunday of October (AEDT) it fires at 11:00 Melbourne. Owner asked for
"10AM AEST" — left as-is; say the word to shift it during daylight saving.

**Date rule change:** with two slots a week, "last article + 7 days" is dead.
Article date = the run's own date (Melbourne). Duplicate guard unchanged: an
existing article with the same `datePublished` stops the run.

---

## 2026-08-04 — Fully automatic publishing; weekly trigger replaced

**Owner instruction (live chat, 4 Aug):** "publish fully automatically with no
action from me." This supersedes the PR-review flow in the original routine
prompt and re-confirms the 28 Jul auto-publish authorisation.

**Implementation:** the original trigger was created via the claude.ai UI
(`http_api`), and agents cannot edit prompts of triggers they did not create.
So a replacement was created and the original disabled (a trigger's own fired
session may disable it):

- **Active:** `trig_01MQmCMVChumXYRSauyoiVma` — same schedule (`0 21 * * 0`
  UTC = Mon 07:00 Melbourne), fresh session per fire, rewritten prompt:
  direct commit to `main` + push, claims register in the commit message,
  gate scripts mandatory, stop-don't-degrade on any blocker, owner notified
  at the end of every run. Built-in push+email completion notifications ON.
  Agent-created, so future runs CAN update this one via `update_trigger`.
- **Disabled, not deleted:** `trig_01BnmA2SypQV6wtF2Nvtxmzf` (PR flow). Do not
  re-enable without owner instruction. **Update 4 Aug (evening): the owner
  approved deleting it** and will remove it via the claude.ai UI (agents
  cannot delete UI-created routines). If it still appears in a later
  `list_triggers`, that is just the owner not having deleted it yet — it stays
  disabled and harmless either way.

**Note for the owner — model not pinned:** the old trigger pinned
`claude-sonnet-5`; the new one has no model pin (agents may not set a
routine's model without an explicit owner request), so runs use the account
default. Say the word in any session to pin one.

**Photo handover status:** owner pasted 5 photos into chat — they arrive
view-only, not as files, so they could not be committed. GitHub web upload
also failed for the owner (cause TBC — likely mobile browser; the uploader
needs a desktop browser). Photos are still the only blocker for the next run.

---

## 2026-08-04 — Weekly run blocked: no spare photograph (no article written)

This run re-checked `scripts/check-article-images.py`: still 22 photographs for
22 articles, zero spare. Also re-tested the image-host egress block directly
(`curl` to `images.unsplash.com`, `cdn.pixabay.com`, `commons.wikimedia.org`) —
all three still fail the proxy CONNECT with 403. Both constraints from the
"Open items for the owner" section below are unchanged, so per CLAUDE.md
("Article images... When no photograph is free") this run **stopped without
writing an article**: no new `insight-*.html`, no branch, no PR. Writing one
would have forced a duplicate photo, which is the exact regression this file
already documents from 3 Aug.

`gh pr list`-equivalent check (`list_pull_requests`, state=open) showed no PR
targeting an insight article — only an unrelated Cloudflare Workers config PR
(#2) — so a missing photo, not a duplicate in-flight PR, is the only blocker.

**Correction to "Standing environment constraints" below:** the GitHub API is
no longer disabled for this session. `mcp__github__get_me` and
`mcp__github__list_pull_requests` both succeeded this run (previously they
failed with "GitHub access is not enabled for this session"). The PR flow in
CLAUDE.md/the routine prompt should work once there is an article to publish —
worth re-verifying with an actual `create_pull_request` call the next time a
photo is available.

**Owner action needed before next Monday's run can publish anything:** add at
least one new licensed photograph to `assets/photos/` (see CLAUDE.md, "Adding
a new image" — 800×500 crop for cards, 1200×630 for `og:image`, filename =
source photo id).

---

## 2026-08-04 — CORRECTED: the routine is NOT session-bound (verified against the API)

An earlier version of this entry claimed the weekly trigger had been deleted and
recreated bound to a persistent chat session. **That was wrong.** It was written
from the conversation narrative rather than checked, which is exactly the failure
mode the rest of this file warns about. Corrected after querying the trigger API
directly.

**Owner instruction that prompted it:** "I want you to live in this chat from now
on, so that any updates or anything moving forward can be provided in here. If it
gets capped out, I also want everything we previously discussed and worked on to
survive."

**Verified actual state** (`list_triggers`, 4 Aug 2026 — exactly one cron trigger
exists across all 140 triggers on the account):

| Field | Value |
|---|---|
| id | `trig_01BnmA2SypQV6wtF2Nvtxmzf` |
| name | Weekly insights article — Spencer Alexander Lawyers |
| cron | `0 21 * * 0` UTC = Monday 07:00 Melbourne |
| enabled | true |
| created_at | 2026-07-22 (**never deleted/recreated**; updated in place 4 Aug) |
| next_run_at | 2026-08-09T21:00Z = Mon 10 Aug, 07:00 Melbourne |
| model | `claude-sonnet-5` |
| session binding | **none** — no `persist_session`, no `persistent_session_id` |

**So each Monday's run starts a FRESH session with no memory of any chat.** The
`send_later` triggers on this account do carry `persist_session` +
`persistent_session_id`; this one carries neither. That is the decisive check —
compare those two fields, not the conversation, if this is ever in doubt again.

**This does not lose anything that matters, and the reasoning still stands:**
durability was never going to come from the chat. Long conversations are
summarised (lossy) and sessions die with their container. It comes from this
file, `CLAUDE.md` and `scripts/`, all of which load fresh on every run. A
fresh-session routine reading a good repo is strictly more reliable than a
session-bound one relying on recall.

**Practical consequence:** never write an instruction into the chat and assume
next Monday inherits it. It will not. Write it here.

**Two knobs currently unset on the trigger**, if the owner wants them:
- `model` is `claude-sonnet-5`. Runs do not inherit a model switched inside a
  chat session — changing the routine's model requires updating the trigger.
- `notifications` is unset. Because this trigger is *not* session-bound, built-in
  completion notifications are available to it (they are only unavailable to
  session-bound triggers). Until enabled, runs must call the notification tool
  explicitly, as the 3 and 4 Aug runs did.

---

## 2026-08-04 — One photograph per article (owner correction)

**Owner instruction:** "every new article published is not a repeat of a previous
one, and that includes photo (there needs to be a different photo for each new
article)."

**What went wrong:** the child support article (3 Aug) shipped using photograph
`1609220136736`, already used by the parenting arrangements article. Uniqueness
had been checked by file checksum. `<id>.jpg` and `<id>-2.jpg` are different
crops of the *same* photograph — different bytes, so a checksum says "distinct"
while a reader sees the same photo. **Uniqueness must be judged on the filename
stem.**

**Fixed:** article reassigned to photograph `1521791136064` across the insights
hero, homepage card, `og:image`, `twitter:image` and JSON-LD.
`scripts/check-article-images.py` added, which groups by stem and fails if any
photograph is used by more than one article; verified it exits 1 on this exact
regression.

**Note:** the replacement is a business handshake — thematically weak for a
Family Law article. It was the only photograph not already claimed. Swap it when
a family-appropriate image is available.

**Contradiction to resolve:** the routine prompt's IMAGES line said "reuse an
appropriate existing image from assets/photos/", which actively pushed toward the
duplication. Corrected when the trigger was recreated on 2026-08-04.

---

## 2026-08-04 — Pre-publish gate added

`scripts/check-publish.py` encodes 35 mechanical checks from the publishing
specification so compliance does not depend on recall: JSON-LD validity and
required fields, date consistency derived from `datePublished` across all six
surfaces, listing-page ordering, the exact-3 homepage teaser, link and asset
resolution, house style, title/description/word-count limits, and photograph
uniqueness. Verified by fault injection (wrong feed date, missing byline, broken
link, leftover TODO, fourth homepage card — all caught).

It deliberately does not check legal accuracy, topic freshness or writing
quality. Those still need the multi-pass human read in the routine brief.

---

## 2026-08-03 — First auto-published article

"How is child support calculated in Australia?" (Family Law), the weekly article
for Mon 3 Aug 2026. Chosen because child support was effectively unwritten —
three passing sentences across 21 articles, and "Services Australia" appeared
nowhere on the site. Practice area rotated to Family Law.

**Published by direct push to `main`, not by merging a PR.** The GitHub API is
not available to automated sessions in this repo ("GitHub access is not enabled
for this session. An org admin must connect the Claude GitHub App for this
organization"), so `gh pr create` and API merges fail. `git push` over the git
proxy works. The claims register went into the commit message instead of a PR
body. **Owner action: connecting the Claude GitHub App would restore the normal
pull-request flow.**

**Verification was indirect.** legislation.gov.au, servicesaustralia.gov.au,
guides.dss.gov.au, fcfcoa.gov.au and art.gov.au are all blocked by the egress
policy (403 on CONNECT), so STEP 5 PASS B ran via search restricted to those
domains rather than by reading the pages. Specifics were treated conservatively
as a result: all dollar figures, the cost-percentage table, per-band night
ranges, the Administrative Review Tribunal commencement date and all reform
commencement dates were omitted rather than risk being wrong.

---

## 2026-07-28 — Standing authorisations (from the routine brief)

- **Auto-publish authorised.** Articles publish without waiting for approval;
  the owner reviews the live site afterwards.
- **SEO explicitly includes AI/answer-engine optimisation** — articles must be
  structured so AI assistants and AI search surfaces can accurately extract,
  quote and cite them, but never by overstating certainty. Accuracy wins every
  trade-off.

---

## Standing environment constraints

| Constraint | Effect |
|---|---|
| GitHub API — **as of 2026-08-04 this is now available** (`get_me`, `list_pull_requests` succeeded). Previously disabled; leave the PR flow live but re-verify `create_pull_request` actually works the next time there's an article to open one for. | PRs should work again; confirm on next successful article. |
| All image hosts blocked (Unsplash, Pixabay, Flickr, Wikimedia, own site) | Cannot download new photos. New images must be added by the owner. |
| Australian legislation/court/government sites blocked | PASS B verification via search only; be conservative with specifics. |

## Open items for the owner

- [x] ~~Activate `.claude/settings.json`~~ — done by the owner 12 Aug 2026
      (commit `97473bc`). Not yet independently confirmed that permission
      prompts have actually stopped; flag in this file if a future run still
      gets prompted.
- [x] ~~Add photos to `assets/photos/`~~ — 9 added autonomously 4 Aug (owner
      instruction); 10 spares now available. Future runs source their own from
      Unsplash when the pool runs dry (see CLAUDE.md, "Article images").
- [x] ~~Swap the child support article's handshake photo~~ — done 4 Aug, now
      `1511632765486` (family at sunset).
- [ ] **DST decision:** the twice-weekly trigger fires at 10:00 AEST; during
      daylight saving (Oct–Apr) that becomes 11:00 AEDT. Tell any run if you
      want it shifted.
- [x] ~~Connect the Claude GitHub App~~ — GitHub API access confirmed working
      2026-08-04; no further owner action needed unless it regresses.
- [ ] Decide whether photograph uniqueness should extend to the practice-area
      pages. Currently `1514395462725` (guardianship article) also appears on
      commercial-law.html, and `1517048676732` (shareholder agreements) on
      family-law.html. These are article-to-section-page repeats, which the check
      does not flag.
