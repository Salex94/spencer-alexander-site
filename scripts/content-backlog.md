# Content backlog: demand scanner

Maintained by the Friday demand scanner routine. Read by the Monday article
routine. Items are ranked by enquiry intent score first and by strength of
observed demand second, because a searcher who holds a document, faces a date
or is choosing a lawyer is the one most likely to call this week. Everything
here rests on evidence recorded in the row; nothing in this file is invented,
and nothing in this file is approval to build anything. Items covered by the
site, older than 60 days, or out of scope are removed on each scan.

Enquiry intent is scored 0 to 3, one point each for: the searcher holds a
document, the searcher faces a date, the searcher is choosing a lawyer.

## Scan of 2026-12-04

Rotation note for the Monday article routine, derived mechanically: the area
whose most recent article is oldest is due. Newest article per area: Family
Law 2026-11-30, a child not returned; Wills and Estates 2026-11-23, the cost
of contesting a will; Commercial Law 2026-11-16, make good at the end of a
commercial lease. Commercial Law is therefore due Monday 7 December 2026.

Hire marker: the most recent article, insight-child-not-returned.html published 2026-11-30, was not a hire guide.

The derivation was conclusive. The repository was shallow, so it was
unshallowed first with `git fetch --unshallow origin main`; `git log
--diff-filter=A` listed one adding commit, 850916e; no shallow boundary file
remained, and `git show --name-status` printed A against the file. That
commit's message carries the line `Article type: ordinary`. Monday
7 December is therefore due a HIRE GUIDE, in Commercial Law. Item 3, do I
need a lawyer for a shareholder dispute, is the recommendation; item 15,
registering a company yourself, is the fallback.

| # | Topic, in the searcher's words | Demand evidence, source in one line | Intent | Enquiry intent | Practice area | Suggested angle | Added |
|---|---|---|---|---|---|---|---|
| 1 | is the wrong person named on my intervention order, and what changed on 10 November | Re-evidenced 27 Nov: the Family Violence Reform Implementation Monitor's pages on accurate identification of the predominant aggressor, Mornington Peninsula News on the reforms and Victoria Legal Aid's page on the changes still lead searches on a wrongly named respondent; faq.html states the changes apply from 10 November 2026; first evidenced 25 Sep from Victoria Legal Aid, the Women's Legal Service and the Federation of Community Legal Centres | article | 3: document, date, choosing a lawyer | Family Law | The respondent's side of an intervention order where the wrong person has been named: why it happens, what police and courts must now weigh, why the order must still be obeyed while it stands, and how an order is contested, varied or revoked, with the 21 day leave route for an order made in the respondent's absence. The strongest ordinary Family Law item for the next Family Law slot; read the Family Violence Protection Act 2008 in its current authorised version at writing time. PARTIAL OVERLAP: /insight-intervention-orders, two faq.html answers and service-intervention-orders.html, published 24 Nov 2026, which has sections on responding to an application and on interim orders made in your absence and one sentence on the wrong person being named, so the article must go well beyond them | 2026-11-27 |
| 2 | I have been served with a statutory demand, what do I do | Re-evidenced 4 Dec: the Federal Court's Corporations Information Sheet 1, LegalVision's four grounds for setting aside a statutory demand and Colin Biggers and Paisley's note on section 459E still lead searches on what to do in the 21 days; first evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md, when two answer engines answered with the law of England and Wales | article | 3: document, date, choosing a lawyer | Commercial Law | What a company must do in the 21 days after a statutory demand under the Corporations Act 2001 (Cth) is served: pay, secure or compromise the debt, or apply to set the demand aside with the affidavit filed and served in time, what a genuine dispute and an offsetting claim are, and what follows if nothing is done. Open with a sentence that names Australia, the Act and the deadline. PARTIAL OVERLAP: /insight-debt-recovery-victoria treats the demand from the creditor's side, so this article stays on the recipient's side | 2026-12-04 |
| 3 | do I need a lawyer for a shareholder dispute, and what will it cost | Re-evidenced 4 Dec: shareholder dispute pages from LegalVision, Aherns, Boss Lawyers, Blackbay Lawyers and Chamberlains lead searches on whether a lawyer is needed and what it costs, each advising early advice; first evidenced 2 Oct from PCL, MST, Gibbs Wright, A and I Lawyers and Sajen Legal | hire | 2: document, choosing a lawyer | Commercial Law | The hire guide counterpart to /insight-business-partner-disputes-victoria, for a later Commercial Law hire slot: what a lawyer does first in a co-owner dispute, why the documents and the company records are read before anything else, what drives cost, which is mostly whether the matter settles or is litigated, and how early advice keeps a negotiated exit open. Keep to a written fee estimate before substantive work; state no rate and none of the litigation cost ranges other firms publish. RECOMMENDED for Monday 7 December, the Commercial Law hire guide slot; the business partner disputes article is now two months old, and this guide must stay on the engagement question and go well beyond it | 2026-12-04 |
| 4 | do I need a lawyer to apply for probate, or can I do it myself | Re-evidenced 20 Nov: the Supreme Court's probate FAQs, which say an executor named in the will may apply, lead results alongside 2026 do it yourself guides from Willed, Safewill and Bare; first evidenced 16 Oct from the Probate Office's statement that applicants may apply without a lawyer | hire | 2: document, choosing a lawyer | Wills & Estates | When an executor can reasonably apply alone and when a lawyer earns the fee: the online application, the advertisement and the affidavits, the inventory, requisitions from the Probate Office, and the personal liability an executor carries for the administration that follows. Quote the probate application fee and the Court's filing fee exactly as playbooks/fees.json carries them, naming each in the sentence that quotes it. FAQ added 13 Nov on faq.html from the verified wording of service-probate.html. PARTIAL OVERLAP: service-probate.html already says an executor can apply without a lawyer and /insight-probate-victoria has a cost section, so the article must go well beyond both or wait | 2026-11-20 |
| 5 | can I use mum's power of attorney to move her into aged care, and what if she never signed one | Re-evidenced 27 Nov: My Aged Care's appointed decision makers pages, Carer Gateway's power of attorney page and the Victorian Department of Health's substitute decision making page lead searches on attorneys at an aged care move; first evidenced 9 Oct, when the editor of Australian Ageing Agenda accepted on 5 Oct 2026 the PR routine's pitch on enduring powers of attorney at aged care admission | article | 2: document, date | Wills & Estates | What an attorney for personal and financial matters can and cannot do at an aged care move, and what the family faces where no power was signed, being an application to VCAT for a guardianship or administration order. FAQ added 9 Oct, read against the Powers of Attorney Act 2014 version 007, sections 3, 21, 22 and 23, and the Guardianship and Administration Act 2019 version 010, sections 30 and 31. PARTIAL OVERLAP: /insight-enduring-powers-of-attorney and /insight-guardianship-administration-orders, so the article must stay on the admission moment. State nothing about Commonwealth aged care agreements or fees unless read in the authorised version | 2026-11-27 |
| 6 | how much does probate cost in Victoria with a lawyer | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: on Google, searched as if from Box Hill, seven of the ten first page results for how much does probate cost Victoria were pages about the cost alone and the firm was not among them; on the answer engines every fee question was answered from pages titled as the cost question, by cost guides and by firms such as Campus Lawyers and Holt and Macdonald | hire | 2: document, choosing a lawyer | Wills & Estates | A hire guide titled as the question. The fixed fee and what it covers and assumes, the Supreme Court's filing fee by the gross value of the assets in Victoria with one worked total, the notice fee, what makes an estate fall outside the fixed fee, and who pays, in the wording settled on 9 Nov 2026 for rule 9.01. Quote every figure exactly as playbooks/fees.json carries it, naming the fee or charge in the same sentence. PARTIAL OVERLAP: /insight-probate-victoria has a cost section and /service-probate a fee note, so the article must go well beyond both, and each then links to it | 2026-11-23 |
| 7 | what happens at a first meeting with a family lawyer, and what should I bring | Re-evidenced 6 Nov: Unified Lawyers and Meillon and Bright first appointment guides, both on what to bring and that there is no obligation to engage; first evidenced 25 Sep from 2026 first consultation guides answering what to bring, how long it takes and whether there is any obligation | hire | 2: document, choosing a lawyer | Family Law | What actually happens in a first family law conversation, what is worth bringing, that a support person is welcome, that it is confidential whether or not you engage, and what you should expect to walk away knowing. PARTIAL OVERLAP: faq.html and family-law.html answer what to bring, and service-property-settlement.html has a what to bring section, so the article must go well beyond the document list | 2026-11-06 |
| 8 | commercial and industrial property tax, what will I pay if I buy commercial premises | Re-evidenced 13 Nov: the State Revenue Office's commercial and industrial property tax pages and videos lead the results, and Pitcher Partners' note on the Office's 2026 to 27 compliance focus names commercial and industrial land; first evidenced 25 Sep, when LIV LawNews of 17 Sep led with property tax risks | article | 2: document, date | Commercial Law | What a buyer of commercial or industrial premises in Victoria needs to understand about the move from stamp duty to an annual property tax. HIGH ACCURACY RISK: tax, adjacent to the firm's work, and every rate, threshold and transition period changes. Verify each figure against the State Revenue Office at writing time or write without figures, and say plainly that tax advice comes from the client's accountant | 2026-11-13 |
| 9 | how much does a lawyer charge to review a commercial lease | Re-evidenced 4 Dec: Sprintlaw's commercial lease review cost and commercial lease lawyer cost guides and LegalVision's do I need a commercial leasing lawyer page lead the results, none from a Box Hill firm; first evidenced 23 Nov by the audit of that day, when one engine said none of its results gave Melbourne pricing | hire | 1: choosing a lawyer | Commercial Law | A hire guide titled as the question: the fee for reviewing a lease for a tenant and what it covers, what a review looks for, and what costs more. PARTIAL OVERLAP: /service-commercial-leases and /insight-retail-leases-victoria | 2026-12-04 |
| 10 | can I still charge a card surcharge from 1 October | Re-evidenced 4 Dec: the ACCC's card surcharges page, stating that from 1 October 2026 a business can no longer surcharge payments by Visa, Mastercard, American Express or eftpos cards and that renaming a surcharge as another fee does not avoid the rules, leads the results; first evidenced 2 Oct from the Reserve Bank's conclusions on merchant card payment costs and surcharging | article | 1: date | Commercial Law | FAQ added 16 Oct on faq.html, read against the Reserve Bank's FAQs on its conclusions and the Ombudsman's page. Article angle: what the end of card surcharging means for a small business's pricing and its customer terms: that the change comes through the card networks' rules after the Reserve Bank's review, that it covers surcharges for paying by card and not weekend, public holiday, booking or service fees, and that the price shown must be the price paid under the Australian Consumer Law. ACCURACY CAUTION: this is payments regulation adjacent to the firm's work; read the Reserve Bank's own pages at writing time and avoid any penalty figure | 2026-12-04 |
| 11 | is a handwritten note or a note on Dad's phone a valid will | New on 4 Dec: Maddocks' note on Re the Estate of Gigliotti [2026] VSC 550, an informal handwritten will upheld after contested proceedings, with Hall and Wilcox, Hunt and Hunt and Hopgood Ganim pages on phone notes as wills, lead searches on informal wills in Victoria | article | 1: document | Wills & Estates | When the Supreme Court of Victoria will admit a document that was not signed and witnessed as a will under section 9 of the Wills Act 1997 (Vic): the intention test, the evidence the Court may consider, what the family should do with the note or the phone, the cost and delay of the application, and who can oppose it. Read sections 7 and 9 in the authorised version at writing time; name no case unless its judgment has been read. FAQ added 4 Dec on faq.html, read against version 036 of the Act. PARTIAL OVERLAP: /insight-making-a-valid-will mentions section 9 in one sentence | 2026-12-04 |
| 12 | can the executor sell mum's house before probate, and what if one of us wants to keep it | New on 27 Nov: 2026 guides from Collings on selling an inherited property in Victoria, ProperEasy's executor sale guide and Armstrong Legal's executor won't sell property page lead searches on selling the family home in an estate | article | 1: document | Wills & Estates | When and how an executor in Victoria can sell estate real estate: the grant as the authority buyers and the land registry rely on, a contract signed before the grant, all executors joining in, a beneficiary who wants to keep or buy the house or is living in it, and capital gains and land tax questions for the accountant. Read the Administration and Probate Act 1958 in the authorised version at writing time. PARTIAL OVERLAP: /insight-executor-duties, /insight-probate-victoria and one faq.html answer on selling before the grant, so the article must stay on the house | 2026-11-27 |
| 13 | what will a family lawyer cost me, and do I need one at all | New on 13 Nov: 2026 Melbourne cost guides from JB Solicitors, Jameson Law, Melbourne Family Lawyers and Unified Lawyers, and a cost comparison guide updated June 2026, all lead with what family law costs and when a lawyer is needed | hire | 1: choosing a lawyer | Family Law | What drives the cost of a family law matter, which is mostly whether it settles by agreement or runs to court, what the written estimate and costs disclosure tell you before any substantive work, which steps the firm does on fixed fees, and what a client can do to keep the cost down. FAQ added 13 Nov on faq.html on whether a divorce needs a lawyer. State no hourly rate and none of the cost ranges other firms publish; quote only fees.html figures. PARTIAL OVERLAP: the cost sections of /insight-divorce-in-victoria and /insight-agreed-property-settlement, so stay on the whole matter rather than one step | 2026-11-13 |
| 14 | can they put that term in the contract, it seems unfair | Re-evidenced 13 Nov: the Treasury release of 29 June 2026 still leads results, with SmartCompany and Astris Law explainers; on 16 Oct also proposing infringement notices and higher penalties for unfair terms, and recent ACCC undertakings from Mable and Aidacare; first evidenced 22 Aug | article | 1: document | Commercial Law | FAQ live since 11 Sep. Fuller article on the unfair terms regime for small business standard form contracts, penalty figures generalised. Treat the proposed penalty increase as a proposal unless the authorised legislation shows it enacted | 2026-11-13 |
| 15 | can I register a company myself with ASIC or should I use a lawyer | New on 30 Oct: 2026 company registration guides from Sprintlaw, Sleek, Lawpath and Aspire all frame the do it yourself route against a lawyer or accountant, recommending professional help where ownership, trusts or investors are involved | hire | 1: choosing a lawyer | Commercial Law | When registering a company alone is reasonable and when it is not: the choice between a constitution and the replaceable rules, how the shares are issued and to whom, a company acting as trustee, director identification numbers, and why a shareholders agreement belongs at the start rather than after a dispute. Quote the company set up fee and ASIC's registration fee exactly as playbooks/fees.json carries them, naming each in the sentence that quotes it, and no other ASIC figure, since the guides disagree. PARTIAL OVERLAP: /insight-business-structures and /insight-shareholder-agreements, so stay on the engagement question | 2026-10-30 |
| 16 | how much does a will cost in Melbourne | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: the engines answered from pages titled as the cost question, among them Fogarty Oliver Rothschild's, and quoted the firm's own prices correctly whenever they found the fees page | hire | 1: choosing a lawyer | Wills & Estates | A hire guide titled as the question: a single will, wills for a couple, the two estate plans and the two testamentary trust fees, what each covers, and when a simple will is not enough. Quote every figure exactly as playbooks/fees.json carries it. PARTIAL OVERLAP: /service-wills-and-estate-planning and /insight-trustee-company-or-lawyer-will | 2026-11-23 |
| 17 | how much does a divorce cost in Victoria with a lawyer | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: one engine answered a Victorian divorce cost question with pages about Victoria in British Columbia, and the firm's fees were quoted correctly by another that found them | hire | 1: choosing a lawyer | Family Law | A hire guide titled as the question: the joint and sole application fees and what each covers, the Court's filing fee and its reduced fee, service, and what is not included, such as property and parenting. Name the Family Law Act 1975 (Cth) and the Federal Circuit and Family Court of Australia in the opening. PARTIAL OVERLAP: /service-divorce and item 13 | 2026-11-23 |
| 18 | how much do consent orders cost with a lawyer | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: two engines set the firm's consent orders fees in answers beside other firms' published prices, from pages titled for lawyers in Box Hill and not for the question | hire | 1: choosing a lawyer | Family Law | A hire guide titled as the question: the three consent orders fees, what each covers, the Court's filing fee, and what moves a matter outside an agreed application. PARTIAL OVERLAP: /insight-parenting-consent-orders and /insight-agreed-property-settlement | 2026-11-23 |
| 19 | how much does a shareholders agreement cost in Australia | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: the engines answered from Sprintlaw's and Blaze Business and Legal's pages titled as the question, and one cited the firm's shareholder agreements page for its fee and scope | hire | 1: choosing a lawyer | Commercial Law | A hire guide titled as the question: the fee and its scope of one company, up to three shareholders and agreed terms, what costs more, company set up and ASIC's registration fee. PARTIAL OVERLAP: /insight-shareholder-agreements and item 15 | 2026-11-23 |

### Page candidates, ideas only and never approval

None. The site carries thirteen service pages, the cap Spencer set on
24 November 2026, so no page item may be proposed.

### Resource candidates, ideas only that nothing builds automatically

The lead magnet factory was retired on 24 September 2026 and the two published
resources stay. These remain evidenced ideas and nothing more.

1. Small business contract health check checklist, carried from 22 Aug.
2. Director insolvency early warning checklist, carried from 28 Aug.
3. New employer payroll compliance checklist, carried from 4 Sep. Verify every
   listed obligation at build time.
4. Family violence and property settlement records checklist, carried from
   18 Sep, to build only if it can be done responsibly.

### Removed this scan

- "my ex will not return the children, what can I do": covered by
  insight-child-not-returned.html, published 30 November 2026.
- "what happens with the kids at Christmas when we cannot agree": seasonal,
  and its value has passed for this year. The Court's cut off for Christmas
  holiday applications, reported for 13 November, has gone, and the next
  Family Law slot is 21 December. Worth re-evidencing in October 2027.

Items 2, 3, 9 and 10 were re-evidenced this scan and their dates moved to
4 December. Item 11, informal wills, is new. Item 15 leaves the 60 day window
on 29 December and item 7 on 5 January unless re-evidenced.

### Hire items per practice area

Family Law 4, items 7, 13, 17 and 18; Wills and Estates 3, items 4, 6 and 16;
Commercial Law 4, items 3, 9, 15 and 19. Every area meets the quota with
evidence. Ordinary article items: Family Law item 1; Wills and Estates items
5, 11 and 12; Commercial Law items 2, 8, 10 and 14.

### Scan notes, 2026-12-04

Melbourne date established with `TZ=Australia/Melbourne date` before any other
step: Friday 4 December 2026, while the session clock still read 3 December
UTC.

Research run directly with ordinary searches in the main session, no
subagents: eleven searches, one Gmail search, one fetch of an undated AAP
article and a read of the Wills Act 1997 (Vic), version 036, on
legislation.vic.gov.au. Nothing was cut for budget. News of the fortnight was
thin: the only near term change surfaced was the Privacy Act's automated
decision transparency rules from 10 December 2026, left out because most small
businesses sit outside the Act and the claim could not be read in the
authorised text within the budget. An AAP article on Victorian probate fee
rises carries no year and quotes lower bands than the Probate Office list
read on 23 November, so it is an older report and not a signal.

Fleet signal: no journalist callout or accepted pitch this week; Gmail sent
mail and drafts held no pitch from the PR and community routine. The
spencer-alexander-bd repository is not attached to this routine, so its
outreach tracker was not read. Client correspondence surfaced by the Gmail
search was not read or used as demand evidence. Reddit remains unsearchable
by the search tool.

FAQ added this scan on faq.html: "Is a handwritten note or a note on a phone
a valid will in Victoria?", placed after the question on will kits. Its
statements of law, the formal requirements in section 7 and the Supreme
Court's power to admit a document the person intended to be their will, with
the evidence it may consider, in section 9, were read in version 036 of the
Wills Act 1997 (Vic), the current authorised version, on 4 December 2026.
