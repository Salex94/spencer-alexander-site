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

## Scan of 2026-12-25

Rotation note for the Monday article routine, derived mechanically: the area
whose most recent article is oldest is due. Newest article per area: Family
Law 2026-12-21, a first meeting with a family lawyer; Wills and Estates
2026-12-14, a power of attorney at an aged care move; Commercial Law
2026-12-07, do I need a lawyer for a shareholder dispute. Commercial Law is
therefore due Monday 28 December 2026.

Hire marker: the most recent article, insight-first-meeting-family-lawyer.html published 2026-12-21, was a hire guide.

The derivation was conclusive. The repository was shallow, so it was
unshallowed first with `git fetch --unshallow origin main`; `git log
--diff-filter=A` listed one adding commit, 642b000; no shallow boundary file
remained, and `git show --name-status` printed A against the file. That
commit's message carries the line `Article type: hire guide`. Monday
28 December is therefore due an ORDINARY article, in Commercial Law. Item 2,
what a company must do in the 21 days after a statutory demand is served, is
the recommendation, as the Commercial Law article item with the highest
enquiry intent score and fresh evidence; item 12, unfair contract terms, is
the fallback, and item 5, commercial and industrial property tax, only if
every figure can be verified that day.

| # | Topic, in the searcher's words | Demand evidence, source in one line | Intent | Enquiry intent | Practice area | Suggested angle | Added |
|---|---|---|---|---|---|---|---|
| 1 | is the wrong person named on my intervention order, and what changed on 10 November | Re-evidenced 11 Dec: Victoria Police's predominant aggressor page, on what police do when they learn a person was misidentified, and the Federation of Community Legal Centres' statement welcoming the reform still lead searches on a wrongly named respondent; re-evidenced 27 Nov from the Family Violence Reform Implementation Monitor, Mornington Peninsula News and Victoria Legal Aid; first evidenced 25 Sep from Victoria Legal Aid, the Women's Legal Service and the Federation of Community Legal Centres | article | 3: document, date, choosing a lawyer | Family Law | The respondent's side of an intervention order where the wrong person has been named: why it happens, what police and courts must now weigh, why the order must still be obeyed while it stands, and how an order is contested, varied or revoked, with the 21 day leave route for an order made in the respondent's absence. The strongest ordinary Family Law item for the next Family Law slot; read the Family Violence Protection Act 2008 in its current authorised version at writing time. PARTIAL OVERLAP: /insight-intervention-orders, two faq.html answers and service-intervention-orders.html, published 24 Nov 2026, which has sections on responding to an application and on interim orders made in your absence and one sentence on the wrong person being named, so the article must go well beyond them | 2026-12-11 |
| 2 | I have been served with a statutory demand, what do I do | Re-evidenced 25 Dec: Stonegate Legal's received a statutory demand, what directors must do in the next 21 days, LegalVision's received and how to respond pages and Sprintlaw's dealing with statutory demands, which notes service over the Christmas period, lead the results, again disagreeing on the minimum debt; Re-evidenced 18 Dec: LegalVision's received a statutory demand and how to respond pages, Lawpath's guide, Sprintlaw's dealing with statutory demands and the HIA's page still lead searches on the 21 days, with sources disagreeing on the minimum debt; re-evidenced 11 Dec: LegalVision's how to respond to a statutory demand and received a statutory demand pages, Lawpath's what to do guide and the HIA's statutory demands page lead searches on what to do in the 21 days; re-evidenced 4 Dec from the Federal Court's Corporations Information Sheet 1 and Colin Biggers and Paisley; first evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md, when two answer engines answered with the law of England and Wales | article | 3: document, date, choosing a lawyer | Commercial Law | What a company must do in the 21 days after a statutory demand under the Corporations Act 2001 (Cth) is served: pay, secure or compromise the debt, or apply to set the demand aside with the affidavit filed and served in time, what a genuine dispute and an offsetting claim are, and what follows if nothing is done. Open with a sentence that names Australia, the Act and the deadline. PARTIAL OVERLAP: /insight-debt-recovery-victoria treats the demand from the creditor's side, so this article stays on the recipient's side. Over the holidays a demand served in late December still runs its full 21 days, a strong seasonal angle; but no section 5C, the provision recalled as applying the Acts Interpretation Act 1901 as in force on 1 November 2005, was found in compilation 151 when searched on 25 Dec, so read how the Act now reckons time and a last day falling on a weekend or public holiday in the authorised versions before stating either, or leave both out | 2026-12-25 |
| 3 | do I need a lawyer to apply for probate, or can I do it myself | Re-evidenced 20 Nov: the Supreme Court's probate FAQs, which say an executor named in the will may apply, lead results alongside 2026 do it yourself guides from Willed, Safewill and Bare; first evidenced 16 Oct from the Probate Office's statement that applicants may apply without a lawyer | hire | 2: document, choosing a lawyer | Wills & Estates | When an executor can reasonably apply alone and when a lawyer earns the fee: the online application, the advertisement and the affidavits, the inventory, requisitions from the Probate Office, and the personal liability an executor carries for the administration that follows. Quote the probate application fee and the Court's filing fee exactly as playbooks/fees.json carries them, naming each in the sentence that quotes it. FAQ added 13 Nov on faq.html from the verified wording of service-probate.html. PARTIAL OVERLAP: service-probate.html already says an executor can apply without a lawyer and /insight-probate-victoria has a cost section, so the article must go well beyond both or wait | 2026-11-20 |
| 4 | how much does probate cost in Victoria with a lawyer | Re-evidenced 18 Dec: Bare's complete guide to the cost of probate in Victoria, Willed's fixed fee against a lawyer answer, Global Law Experts' probate fees piece and the Supreme Court's notice of fees from 1 July 2026 lead the results, with no Box Hill firm among them; first evidenced 23 Nov. evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: on Google, searched as if from Box Hill, seven of the ten first page results for how much does probate cost Victoria were pages about the cost alone and the firm was not among them; on the answer engines every fee question was answered from pages titled as the cost question, by cost guides and by firms such as Campus Lawyers and Holt and Macdonald | hire | 2: document, choosing a lawyer | Wills & Estates | A hire guide titled as the question. The fixed fee and what it covers and assumes, the Supreme Court's filing fee by the gross value of the assets in Victoria with one worked total, the notice fee, what makes an estate fall outside the fixed fee, and who pays, in the wording settled on 9 Nov 2026 for rule 9.01. Quote every figure exactly as playbooks/fees.json carries it, naming the fee or charge in the same sentence. PARTIAL OVERLAP: /insight-probate-victoria has a cost section and /service-probate a fee note, so the article must go well beyond both, and each then links to it | 2026-12-18 |
| 5 | commercial and industrial property tax, what will I pay if I buy commercial premises | Re-evidenced 11 Dec: the State Revenue Office's commercial and industrial property tax pages and the Department of Treasury and Finance's reform page lead the results, with the Office's note that from 1 January 2026 the Commissioner may provisionally decide whether land has a qualifying use; first evidenced 25 Sep, when LIV LawNews of 17 Sep led with property tax risks | article | 2: document, date | Commercial Law | What a buyer of commercial or industrial premises in Victoria needs to understand about the move from stamp duty to an annual property tax. HIGH ACCURACY RISK: tax, adjacent to the firm's work, and every rate, threshold and transition period changes. Verify each figure against the State Revenue Office at writing time or write without figures, and say plainly that tax advice comes from the client's accountant | 2026-12-11 |
| 6 | who gets the kids at Christmas when there are no orders, and can I take them overseas for the holidays | New on 18 Dec: Legalwise's who gets the kids at Christmas in separated families, Go To Court's Christmas after separation, Russell Kennedy's holiday arrangements tips and Mondaq's Christmas arrangements for separated families lead seasonal searches, with several noting that the Court's cut off for Christmas applications passed in November | article | 1: date | Family Law | Holiday arrangements where parents have no orders: agreement and a written parenting plan, family dispute resolution and when it is excused, what the Court can do once its Christmas cut off has passed, and overseas holidays under sections 65Y to 65ZAA of the Family Law Act 1975 (Cth). Seasonal, so best written for the November before the cut off rather than this December. FAQ added 18 Dec on faq.html on taking the children overseas without agreement. PARTIAL OVERLAP: /insight-child-not-returned and the holiday clauses in /insight-parenting-consent-orders, so stay on the no orders case | 2026-12-18 |
| 7 | how much does a lawyer charge to review a commercial lease | Re-evidenced 18 Dec: Sprintlaw's commercial lease review cost and lease lawyer cost guides and LegalVision's Melbourne leasing pages still lead, none from a Box Hill firm; re-evidenced 4 Dec: Sprintlaw's commercial lease review cost and commercial lease lawyer cost guides and LegalVision's do I need a commercial leasing lawyer page lead the results, none from a Box Hill firm; first evidenced 23 Nov by the audit of that day, when one engine said none of its results gave Melbourne pricing | hire | 1: choosing a lawyer | Commercial Law | A hire guide titled as the question: the fee for reviewing a lease for a tenant and what it covers, what a review looks for, and what costs more. PARTIAL OVERLAP: /service-commercial-leases and /insight-retail-leases-victoria | 2026-12-18 |
| 8 | can I still charge a card surcharge from 1 October | Re-evidenced 4 Dec: the ACCC's card surcharges page, stating that from 1 October 2026 a business can no longer surcharge payments by Visa, Mastercard, American Express or eftpos cards and that renaming a surcharge as another fee does not avoid the rules, leads the results; first evidenced 2 Oct from the Reserve Bank's conclusions on merchant card payment costs and surcharging | article | 1: date | Commercial Law | FAQ added 16 Oct on faq.html, read against the Reserve Bank's FAQs on its conclusions and the Ombudsman's page. Article angle: what the end of card surcharging means for a small business's pricing and its customer terms: that the change comes through the card networks' rules after the Reserve Bank's review, that it covers surcharges for paying by card and not weekend, public holiday, booking or service fees, and that the price shown must be the price paid under the Australian Consumer Law. ACCURACY CAUTION: this is payments regulation adjacent to the firm's work; read the Reserve Bank's own pages at writing time and avoid any penalty figure | 2026-12-04 |
| 9 | is a handwritten note or a note on Dad's phone a valid will | New on 4 Dec: Maddocks' note on Re the Estate of Gigliotti [2026] VSC 550, an informal handwritten will upheld after contested proceedings, with Hall and Wilcox, Hunt and Hunt and Hopgood Ganim pages on phone notes as wills, lead searches on informal wills in Victoria | article | 1: document | Wills & Estates | When the Supreme Court of Victoria will admit a document that was not signed and witnessed as a will under section 9 of the Wills Act 1997 (Vic): the intention test, the evidence the Court may consider, what the family should do with the note or the phone, the cost and delay of the application, and who can oppose it. Read sections 7 and 9 in the authorised version at writing time; name no case unless its judgment has been read. FAQ added 4 Dec on faq.html, read against version 036 of the Act. PARTIAL OVERLAP: /insight-making-a-valid-will mentions section 9 in one sentence | 2026-12-04 |
| 10 | can the executor sell mum's house before probate, and what if one of us wants to keep it | Re-evidenced 18 Dec: Armstrong Legal's Victorian executor won't sell property page and Willed's guide still lead, alongside interstate and English pages, so a Victorian answer is thin; re-evidenced 11 Dec: ProperEasy's executor sale and capital gains guide, Willed's guide to selling a loved one's house and Armstrong Legal's executor won't sell property and executor sold property at an undervalue pages lead searches on selling the family home in an estate; first evidenced 27 Nov from Collings | article | 1: document | Wills & Estates | When and how an executor in Victoria can sell estate real estate: the grant as the authority buyers and the land registry rely on, a contract signed before the grant, all executors joining in, a beneficiary who wants to keep or buy the house or is living in it, and capital gains and land tax questions for the accountant. Read the Administration and Probate Act 1958 in the authorised version at writing time. PARTIAL OVERLAP: /insight-executor-duties, /insight-probate-victoria and one faq.html answer on selling before the grant, so the article must stay on the house | 2026-12-18 |
| 11 | what will a family lawyer cost me, and do I need one at all | Re-evidenced 25 Dec: The Nightly's piece on family lawyers flooded with enquiries from as early as Christmas Day, KLM Solicitors' why January is branded divorce season and Lawyers Weekly's what couples should know before calling it quits in the new year lead seasonal searches; Re-evidenced 18 Dec: JB Solicitors' 2026 family lawyer cost guide, Unified Lawyers, Bark and What's The Damage's Melbourne cost guide lead the results with ranges that disagree with each other; re-evidenced 11 Dec: the January separation surge reported by Lawyers Weekly, with Melbourne cost guides from JB Solicitors, Jameson Law, Melbourne Family Lawyers and Unified Lawyers still leading cost searches; first evidenced 13 Nov | hire | 1: choosing a lawyer | Family Law | What drives the cost of a family law matter, which is mostly whether it settles by agreement or runs to court, what the written estimate and costs disclosure tell you before any substantive work, which steps the firm does on fixed fees, and what a client can do to keep the cost down. FAQ added 13 Nov on faq.html on whether a divorce needs a lawyer. State no hourly rate and none of the cost ranges other firms publish; quote only fees.html figures. PARTIAL OVERLAP: the cost sections of /insight-divorce-in-victoria and /insight-agreed-property-settlement, so stay on the whole matter rather than one step | 2026-12-25 |
| 12 | can they put that term in the contract, it seems unfair | Re-evidenced 11 Dec: the Treasury release of 29 June 2026 still leads results and still announces, without any bill found, infringement notices for unfair contract terms, while HWL Ebsworth and McCullough Robertson report the separate unfair trading practices Act passed on 1 July 2026 and commencing 1 July 2027; first evidenced 22 Aug | article | 1: document | Commercial Law | FAQ live since 11 Sep. Fuller article on the unfair terms regime for small business standard form contracts, penalty figures generalised. Treat the proposed penalty increase as a proposal unless the authorised legislation shows it enacted | 2026-12-11 |
| 13 | can I register a company myself with ASIC or should I use a lawyer | Re-evidenced 25 Dec: Sprintlaw's ASIC, online agent, accountant or lawyer company registration decision guide, Lawpath's company set up costs for 2026 to 2027 and its Lawpath against ASIC comparison, LegalVision's three ways to register a company and ASIC's own page saying some people pay a lawyer or accountant lead the results; New on 30 Oct: 2026 company registration guides from Sprintlaw, Sleek, Lawpath and Aspire all frame the do it yourself route against a lawyer or accountant, recommending professional help where ownership, trusts or investors are involved | hire | 1: choosing a lawyer | Commercial Law | When registering a company alone is reasonable and when it is not: the choice between a constitution and the replaceable rules, how the shares are issued and to whom, a company acting as trustee, director identification numbers, and why a shareholders agreement belongs at the start rather than after a dispute. Quote the company set up fee and ASIC's registration fee exactly as playbooks/fees.json carries them, naming each in the sentence that quotes it, and no other ASIC figure, since the guides disagree. PARTIAL OVERLAP: /insight-business-structures and /insight-shareholder-agreements, so stay on the engagement question | 2026-12-25 |
| 14 | how much does a will cost in Melbourne | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: the engines answered from pages titled as the cost question, among them Fogarty Oliver Rothschild's, and quoted the firm's own prices correctly whenever they found the fees page | hire | 1: choosing a lawyer | Wills & Estates | A hire guide titled as the question: a single will, wills for a couple, the two estate plans and the two testamentary trust fees, what each covers, and when a simple will is not enough. Quote every figure exactly as playbooks/fees.json carries it. PARTIAL OVERLAP: /service-wills-and-estate-planning and /insight-trustee-company-or-lawyer-will | 2026-11-23 |
| 15 | how much does a divorce cost in Victoria with a lawyer | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: one engine answered a Victorian divorce cost question with pages about Victoria in British Columbia, and the firm's fees were quoted correctly by another that found them | hire | 1: choosing a lawyer | Family Law | A hire guide titled as the question: the joint and sole application fees and what each covers, the Court's filing fee and its reduced fee, service, and what is not included, such as property and parenting. Name the Family Law Act 1975 (Cth) and the Federal Circuit and Family Court of Australia in the opening. PARTIAL OVERLAP: /service-divorce and item 12 | 2026-11-23 |
| 16 | how much do consent orders cost with a lawyer | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: two engines set the firm's consent orders fees in answers beside other firms' published prices, from pages titled for lawyers in Box Hill and not for the question | hire | 1: choosing a lawyer | Family Law | A hire guide titled as the question: the three consent orders fees, what each covers, the Court's filing fee, and what moves a matter outside an agreed application. PARTIAL OVERLAP: /insight-parenting-consent-orders and /insight-agreed-property-settlement | 2026-11-23 |
| 17 | how much does a shareholders agreement cost in Australia | Evidenced 23 Nov by the audit of that day, playbooks/audit-2026-11-23/article-proposals.md: the engines answered from Sprintlaw's and Blaze Business and Legal's pages titled as the question, and one cited the firm's shareholder agreements page for its fee and scope | hire | 1: choosing a lawyer | Commercial Law | A hire guide titled as the question: the fee and its scope of one company, up to three shareholders and agreed terms, what costs more, company set up and ASIC's registration fee. PARTIAL OVERLAP: /insight-shareholder-agreements, /insight-shareholder-dispute-lawyer and item 14 | 2026-11-23 |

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

- "what happens at a first meeting with a family lawyer, and what should I
  bring": covered by insight-first-meeting-family-lawyer.html, published
  21 December 2026.

Items 2, 11 and 13 in the new numbering were re-evidenced this scan and
their dates moved to 25 December; item 13, registering a company yourself,
is therefore no longer due to leave the 60 day window on 29 December. No
item is new. The oldest dates now in the table are 20 November, so nothing
leaves the window before 19 January 2027 unless re-evidenced.

### Hire items per practice area

Family Law 3, items 11, 15 and 16; Wills and Estates 3, items 3, 4 and 14;
Commercial Law 3, items 7, 13 and 17. Every area meets the quota with
evidence. Ordinary article items: Family Law items 1 and 6; Wills and
Estates items 9 and 10; Commercial Law items 2, 5, 8 and 12.

### Scan notes, 2026-12-25

Melbourne date established with `TZ=Australia/Melbourne date` before any other
step: Friday 25 December 2026, Christmas Day, while the session clock still
read 24 December UTC.

Research run directly with ordinary searches in the main session, no
subagents: four searches, one Gmail search, and reads of the authorised
versions of the Acts Interpretation Act 1901 (Cth), compilation 20, the
version in force on 1 November 2005, and the Corporations Act 2001 (Cth),
compilation 151, on legislation.gov.au. Nothing was cut for budget. News of
the fortnight was thin again: no Victorian wills and estates or family law
change surfaced. The strongest seasonal signals are the January rise in
separation enquiries, now reported as starting on Christmas Day, and
statutory demands served over the holiday period.

Fleet signal: no journalist callout or accepted pitch this week; Gmail sent
mail and drafts held no pitch from the PR and community routine. The
spencer-alexander-bd repository is not attached to this routine, so its
outreach tracker was not read. Client correspondence surfaced by the Gmail
search was not read or used as demand evidence. Reddit remains unsearchable
by the search tool.

No FAQ was added this scan. The candidate was whether the 21 days on a
statutory demand stop over Christmas. Section 459G of the Corporations Act
2001 (Cth) and the definition of statutory period as 21 days were read in
compilation 151, and section 36 of the Acts Interpretation Act 1901 (Cth) in
compilation 20, but no section 5C, the provision recalled as applying that 2005
version, was found in compilation 151 of the Corporations Act, so which reckoning rule
now governs the day of service and a last day falling on a public holiday
could not be settled, and the answer was not written.
