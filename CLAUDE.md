@AGENTS.md

# The website of Spencer Alexander Lawyers

This repository is the live website, plain HTML, CSS and JavaScript with no build step, served by GitHub Pages from `main`. Whatever reaches `main` is published within a minute or two.

This file holds the rules in force since the site was made new on 31 December 2026, with the top of its front page made again that evening and given its film that night, and nothing else. The rules it replaced stand in this repository's history, in `CLAUDE.md` at commit e17d327, and word for word in the firm's private repository. They are history and never instructions. Read this file and the newest entries of `DECISIONS.md` at the start of every run, because each run starts with no memory of the last.

Five things carry the site, and each has one job. This file says what holds. `DECISIONS.md` says what was decided, when and why, newest first. `playbooks/` holds the jobs of the three routines and the words of the pages. `scripts/` holds the tools. `scripts/check-publish.py`, the gate, refuses anything a machine can see is wrong. When Spencer gives an instruction, write it here, record it in `DECISIONS.md` with the date and his words, and add it to the gate where a machine can check it, all in the same change.

## What never enters this repository

The repository is public. Nothing about an enquiry, a call, a client, a matter or the firm's income is written into it, in a page, a record, a commit message or a comment, and neither is any price the firm charges, a credential, or a plan of the firm's that is not public yet. Records of that kind belong in the private business development repository.

## What Spencer has decided

**The firm comes first, and not the man.** The site builds Spencer Alexander Lawyers as a Melbourne law firm in its own right. It speaks as the firm, of our lawyers in the plural, and never says or implies that he is the only one. `AGENTS.md` describes the firm to the tools that work for it and this rule governs the words of the site, so no run reports the plural as a fault or changes it. His portrait and his record stand on the About page and nowhere else. **The year or the date he was admitted appears nowhere**, in words, markup or a file a visitor can download. The one form for his experience is more than ten years of legal experience, never as a lawyer, with his two degrees and his membership of the Law Institute of Victoria. The firm publishes the articles, and he is the principal responsible for them. No page says that he wrote or read a particular article.

**What the principal does** is always said in the same words: he reads every piece of advice, every agreement and every court document before it leaves the firm. The engagement letter names him as the principal responsible. Both are true of the firm, and both must stay true to stay on the site.

**The order is always Commercial Law, Wills and Estates, Family Law**, in every menu, list and page, with equal room for each. Each has its advice and transactions on one side and its disputes and litigation on the other. Wills and Estates is written in full everywhere except the title of its practice page and the value the enquiry form holds for it.

**The firm gives none of its own prices.** Defined work has a fixed fee, a dispute has a written estimate, and both are given in writing before any substantive work begins. Each page says what the fee covers, what would add to it, and what is paid to a court or a registry, which it gives in dollars. A page may never say that the firm's prices are published, listed or shown. Only Spencer decides whether prices return and what they are.

**Nothing sounds like selling.** No page says that a first call is free or carries no obligation, that a visitor speaks with a lawyer straight away, or how soon a reply comes. Business days in a statement of law stay. After hours help is named only where a visitor may be in real urgency. No heading asks a question as an advertisement does. Every page that invites an enquiry ends with one calm sentence, the telephone number and the two buttons, except that the referrals page offers Email a referral in their place.

**What the site never claims.** Never a specialist or an expert, never a ranking or a superlative that cannot be proved, never an outcome promised, and never experience, staff, awards, clients or results that are not real. An example is always labelled as one made up to show the work.

**The words it never uses**: navigating complex legal landscapes, tailored solutions, trusted advisor, holistic approach, peace of mind, committed to excellence, client-centric, not a call centre, a minute with Spencer, or praise of the suburb's parking, station and shops. Nothing on the site mentions AI. The site is in English only and offers no translator or interpreter.

**Reviews** are real Google reviews, word for word, that praise the firm and do not name him. `playbooks/reviews.json` holds them. The rating is given and the number of reviews never is, and no review of the firm's own carries review markup. `python3 scripts/refresh-google-rating.py` reads the present rating.

**Where the firm is.** A Melbourne law firm in Box Hill, acting throughout Melbourne and its eastern suburbs, including Balwyn, Camberwell, Kew and Doncaster. The address is Suite 10, 1 Main Street, Box Hill VIC 3128. The office stands in one block on the contact page, in the footer, in the markup and in the contact card, and a change to it is made in all of them together. Every map link opens the firm's own Google listing by its place id and never a bare street address. No page is made for a suburb. The firm is Spencer Alexander Lawyers everywhere, never with Pty Ltd.

**No photo shoot and no drawing is proposed again.** The one film on the site is the short story at the top of the front page, which Spencer asked for on the night of 31 December 2026 and which The design sets out below. The introduction film made earlier in 2026 is kept in `assets/video`, off the site.

**The statement at the foot of every page** about professional standards is right and stays, and so does the note that the site is general information.

## The words

Every word is written as AGENTS.md and the spencer-alexander-voice skill set out, and `python3 scripts/check_style.py` checks it. These habits matter most here.

- **A statement of law keeps its condition.** Nearly every fault found in six reviews was a short sentence that had dropped the unless, the generally or the only if that the longer passage keeps. When a statement is shortened, its condition stays.
- **A passage that may be quoted stands on its own.** It names its Act, its court or its State inside the sentence: every article's opening, every answer, every In brief line. An answer about cost opens by saying whose cost it is and how the work is charged, never that it depends.
- **A person who has just been served reads standing up.** What they must do at once comes first, one thought to a paragraph. The leave of a court is called its permission, and a first mention is the first court date.
- **No solid blocks.** A passage of more than about 150 words is broken into paragraphs, and the gate fails one past 180. An answer that stands in two paragraphs on the page is one passage in its markup.
- **A section heading has no full stop.** Only a headline that is a whole sentence, as the front page's is, ends in one.
- Quotation marks are the curly pair, typed. The apostrophe is the keyboard's, and the site's own fonts draw it as a curly one.
- The fees and trust account statements are terms of the firm's own engagement letter and costs agreement: a client pays into the trust account before substantive work begins and the money stays theirs until the work is done and billed, a fixed fee does not change with the hours while the work stays within its scope, the total includes GST and what is paid to others, and extra work waits for the client's word unless something urgent cannot wait. A term changed there is changed here the same day.

## The law on the pages

Accuracy comes before everything else on the site, including search and persuasion. Every statement of law is read in the authorised version of the Act before it is written, with its conditions and exceptions, and a point that cannot be read is made general or left out. `legislation.vic.gov.au` and `legislation.gov.au` can both be read from here, as can the API at `api.prod.legislation.gov.au`. The pages cite Acts, Regulations and Rules and never a case, because a judgment cannot be read from here.

- Every article ends its body with a Sources line, linked to the authorised versions and repeated as `citation` in its markup, and then its currency line, This guide reflects the law applying in Victoria as at the month. Where a page relies on more than eight provisions of one Act, the line names the Act alone.
- Every service page has a claims register beside its content file, giving the Act, the section and the version for each statement. Every page's last reading is recorded in `scripts/accuracy-ledger.md`.
- What the courts and ASIC charge is in `playbooks/fees.json` under `charges`, with the day it was read and the last day it holds. The gate warns three weeks before that day and fails a fortnight after it. In late June and July the Tuesday routine reads the new amounts and publishes them.
- **What an estate pays for a grant.** Rule 9.01 of the Supreme Court's probate rules limits what may be paid from an estate for a lawyer's ordinary work in obtaining it, so no page says that the estate pays our fee for the grant.
- An example is headed as an example, names nobody and teaches how the firm thinks. It is never presented as a client's story.

## The design

**One city, one night.** The front page opens on Melbourne after dark, seen from above the Yarra in the firm's own wine and gold, and every photograph on the site has the colours of that same night. The page beneath it is divided in three, for the three practice areas side by side: columns with a hairline between them, everything on one middle line and everything equal that stands in pairs. The design is set out at the head of `styles/styles.css`.

- **The front page's headline has stature.** It is A life's work can turn on a word, with Choose your lawyers accordingly beneath it. It says what is at stake in all three areas, claims nothing the firm cannot prove, and its can keeps it true. Spencer rejected the line before it, about sending a letter, because it had no impact. A headline here is never modest, thrifty or clever for its own sake, and only he changes it.
- **Two grounds, the ivory and the night**, with linen for a shade beside the ivory and a deep wine for what clients say. Spencer likes this design and found it "just a little bit" dark, so on the night of 31 December 2026 the night went from #1B0A10 to #26101A and every photograph was lifted by one step. Nothing is taken darker again without his word. One metal, brass for lines and gold for words on the night. Two typefaces, Spectral for headings and reading and Libre Franklin for everything small. No cards, shadows, rounded corners, icons, arrows or ornament, and no line that divides nothing.
- **Sizes come from the tokens in `styles/styles.css`** and nowhere else. A new size needs a reason that none of them answers.
- **Every picture is a real photograph**, given the colours of the night by the one treatment in `scripts/make-webp.py`, with its source and licence recorded. The firm's own pages show real places in Melbourne and so does every new article, while the older articles keep the photographs they have. Nothing is drawn, and nothing is made by a computer. Anything changed in a photograph beyond its colours, such as another company's sign taken off a tower, is recorded in `playbooks/photographs.md` and said on the privacy page. `playbooks/photographs.md` has the rules, the list ready for new articles and every source. A picture that asks for a credit has one on the privacy page under Picture credits, which every footer links.
- **Words never stand on a photograph**, except at the top of the front page, where they stand in the dark clouds above the city, on the plain wine of the film or in the part of its footage that has been deepened for them, and every one of them reads at seven to one or better. Lower on that page the heading of a section that opens with a picture stands where the picture has already faded into the colour of the section, so no word ever crosses from one colour to another. An inner page opens with its title on the ivory and its picture straight beneath it across the whole page, with any time limit under that. On a phone or a tablet the time limit comes before the picture, and on a page whose notice names 000 it does so everywhere, because a person in danger comes before a view. The page on intervention orders has no picture at all.
- **The opening** of the front page plays once a visit, in about four seconds, and the film follows it. The city is dark, and its windows light one by one beneath the moving clouds while every word, number and button is on the screen from the first paint. `scripts/city.js` does it with the visitor's own graphics card, from the one photograph and a small map of it that says which part is sky, which is city and which is river. A visitor who asks for less motion or less data, whose machine has no graphics card or cannot keep up, or who comes back sees the finished photograph, and on a computer the view then leans a little towards the pointer. Never make it longer or put anything in front of the words. A new photograph there needs new maps, which are `assets/melbourne/city-map.webp` and `city-tall-map.webp`.
- **The film at the top of the front page** tells the client's story and never the firm's. The lights of the city go down and a match is struck. The sparks fill the screen and part into the page's own three columns, for the business you built, the home you made and the family you raised, one for each practice area in the order of the areas. Then one word, ours, takes a gold letter and becomes yours, and as the other letters go out like embers the view passes through its o to Melbourne, lighting up beneath the firm's name. It lasts 22 seconds, the headline then stands alone for nine, and it begins again. Its power is in its scale, its few words and the turn at the end, so nothing is added to it. Only Spencer changes its words, its story or its length, and it never has sound.
- **How the film is made.** `scripts/film.js` draws the words, the gold lines and the plain wine, and says when each thing happens. `scripts/make-film.py` cuts and colours the footage beneath them, which stands in `assets/film` in three forms for a wide screen and three for an upright one. All of it is real footage with its licence recorded in `playbooks/photographs.md`. Nobody in it can be known by their face, and nothing says that anyone in it is our client or our lawyer. No part of it flashes more than three times in any second, and a new shot, or a new movement of the words, is measured for that before it is used.
- **The film never stands in anyone's way.** The page is whole without it, and it is fetched only once the page has finished arriving. The number and both buttons never leave the screen while it plays. One press stops it, and it waits while the visitor is elsewhere on the page. It does not play by itself where a visitor asks for less motion or less data, on a slow line, in a high contrast theme, on a phone held sideways or on a machine with no graphics card. The city stands there instead. If the footage stops arriving, the city and the headline come back by themselves.
- **Movement** in the rest of the site is a block settling into place once as it arrives, a picture drawing back a little as it passes, and a slim bar in place of the tall header, and nothing more. Time limits, answers and anything a visitor came to read never move. If the script does not run, everything is there.
- **Spencer turned these down**, so none of them returns: a portrait in one ink, headings that cross blocks of different colours, a layout without symmetry, the hall of arches, drawn or computer made scenes, loose decorative lines, empty space that waits for nothing, a pale tower against an empty sky, and a headline that sounds small.
- **What must hold on every page**: it reads in windows from 320 pixels wide to 2560, on a phone held sideways, at 400 per cent and with text at twice its size. Nothing slides sideways. Everything can be reached and seen with a keyboard and heard by a screen reader. High contrast themes and paper keep every word. Widths are in em, being pixels divided by sixteen.
- **Rows line up.** In a row of columns the words begin at one height under their headings, whatever number of lines a heading takes, and the stylesheet sees to it. A title in two parts breaks between them, a sentence never opens on the last word of a line, a number stays with its unit and a paragraph never ends on a scrap of a line. The first lines of `scripts/site.js` see to those, so the pages keep plain spaces.
- **Buttons** are 54 pixels tall and there are at most two together. At the top of the front page they stand at the foot of the picture, where the film never covers them. The number stands in the header from 1100 pixels, and below that a bar at the foot of the screen carries Call and Send an enquiry. It steps aside only while a pair of the page's own buttons is in view, and on the contact page it keeps Call alone while the form is.

## How a page is made

**Each service has one name**, and it is the same in the menus, on the front page, on its practice page and in its own heading, breadcrumb and markup. The gold line beneath a service page's heading names the lawyers a person searches for, such as Probate lawyers in Box Hill, Melbourne, so the heading itself never has to.

**The front page** puts twelve situations under Start with what has happened, four for each area in the order of the areas, so that a person who does not know the legal word finds the page that answers them. They stand in three columns on a computer. A new one goes in only where another comes out. Every service page can also be reached from the menus, from its practice page and from the articles on its subject.

| To change | Edit | Then run |
|---|---|---|
| The header, menus, footer, call bar, or the shared lines of the head | `index.html` | `python3 scripts/propagate-chrome.py` |
| A practice or service page | its file in `playbooks/service-content/`, never the page | `python3 scripts/build-service-page.py` with that file |
| The picture on a page | `BANDS` in `scripts/parts.py` | `propagate-chrome.py`, and the builder for a service page |
| A court or ASIC charge, or a fee | `playbooks/fees.json` | `python3 scripts/fees.py apply` |
| The list pages and the front page's three newest, for a new article | nothing by hand | `python3 scripts/add-article.py`, as `playbooks/article.md` says |
| The words and the timing of the film | `scripts/film.js` | nothing, unless a time that `scripts/make-film.py` shares has moved |
| The footage of the film | `scripts/make-film.py` | `python3 scripts/make-film.py` with a folder outside this repository for the clips |
| Any other page | the page | nothing |

- `playbooks/service-pages.md` says what each part of a content file is for. There are eighteen service pages and three practice pages. A new one needs Spencer's word, its place in the menus on `index.html`, its row in `llms.txt` and the sitemap, and its reading in the ledger.
- **The security policy.** Every page carries a Content Security Policy that allows scripts, styles and footage only from this site, three short scripts named by their fingerprints, no request to any other address, and a form that can only open an email. An inline style, an `onclick` or a new inline script therefore does nothing at all. If one of the three scripts changes by a single character, its fingerprint in the policy must change with it, and the gate checks that they match. GitHub Pages cannot send security headers, caching rules or 301 redirects, so an address a visitor or a search engine can hold is never retired.
- **Version keys.** `styles.css`, `site.css`, `site.js`, `city.js`, `film.js`, `enquiry.js` and `insights.js` are linked with `?v=` and a number. Raise it on `index.html` when the file changes, and run `propagate-chrome.py`. The footage has a number of its own inside `film.js`, which is raised whenever the footage is made again.
- In `scripts/site.js` a name is given once in the function it belongs to, and a page works without it.
- `python3 scripts/make-webp.py --photo` makes the files of a new article's photograph.

## Fees and dates

- `python3 scripts/fees.py check`, which the gate runs, fails a price of the firm's own, a charge that differs from its record, and a sentence with a figure that is new or has changed. Read each one it prints against the source, then run `python3 scripts/fees.py snapshot` and commit the record.
- **Today is Melbourne's day**, from `TZ=Australia/Melbourne date`, and never the session's clock, which is a day behind each morning.
- A page's dates move together when what it says has changed, and never otherwise: `python3 scripts/fees.py stamp YYYY-MM-DD page.html` moves the visible date, the markup and the sitemap. It refuses a month in which the page's law was not read, and `--law-read` is given only when it has been. The three practice pages keep the month their law was read apart from the day they were updated.
- Reviewed dates are honest. A date is never moved to look fresh.

## Articles

A new article is published every Monday at 6:00am Melbourne time by the routine that follows `playbooks/article.md`. In choosing and writing one, the order is accuracy, ground no article has covered, the rotation of the three practice areas, what people really search for, a page an answer engine can quote, and a reason to think well of the firm.

- The article's date is the day of the run in Melbourne. If an article of that date is on `main` already, the run stops.
- The opening answers the title's question in at most 70 words and names the law. The headings are questions people ask, and every h2 has an id made from its words.
- Each article has its own photograph, taken from the ready list. No two share one, and two crops of one photograph are the same photograph.
- The byline is Published by Spencer Alexander Lawyers. The author in the markup is the firm, and the principal is the person accountable.
- Straight beneath its opening an article names the firm's own page on the subject, Our work: and the page's name. The same page is the first link at the article's foot and is offered beneath the search on the articles page.
- Older pages that already discuss the subject link to the new one, on words they already carry.

## Enquiries, safety and privacy

- **The enquiry form** writes the enquiry out as an email from the visitor to contact@spenceralexander.com.au, which opens in their own email for them to read over and send. No outside company ever holds an enquiry. Until 31 December 2026 a free service, FormSubmit, delivered the form. Its web address was suspended that morning, after outages in November and earlier in December, and while it was down an enquiry could be lost without a word to anyone. **So nothing a visitor types is ever sent to an outside form service again**, and the gate fails a page that does it. A form that sends in one press needs a receiver in the firm's own Google account, which is Spencer's to switch on. The business development repository holds one ready, with the steps, at `tools/enquiry-form`.
- The form asks for a name, a way to reply and what the matter is about. It holds an enquiry that could not be answered safely and says why in one sentence beside the field. Once it has opened the email it says beneath the button that the enquiry reaches us only when the visitor presses send there, and it offers the words to copy, the address and the number, because on some computers no email opens. A line before the button says that a copy stays in the visitor's sent mail and asks anyone whose email is read by somebody else to call. Where the script does not run, the email address on the button opens the email instead. It is never put on the form itself, because many versions of Chrome then tell the visitor that the form is not secure. Keep all of these, and the field names and the four answers about safety, which the firm's own tools know.
- `/contact#enquiry` and `/contact#appointment` both open the form, the second with the appointment asked for.
- **Every page about family law, the contact page, the questions page and both thank you pages carry the Quick exit**, straight after the skip link. It leaves for the weather site, and no page of ours shows itself when Back is pressed after it. The lines in every head that see to this are tried on a phone and a computer, with the browser's memory of pages switched on, whenever they change.
- 000 and 1800RESPECT, on 1800 737 732, can be tapped wherever a family law page names them. Every family law page says at its foot to call 000 in immediate danger, that an enquiry is answered only in the way the visitor tells us is safe, and that the Quick exit does not clear the browsing history. The gate checks all three.
- **The search on the articles page** answers a person in danger first. The words clients use stand on each article's card in `data-words`, and a new article brings its own.
- The two checklists can be printed, and a visitor can ask for a copy in an email of their own. The executor's keeps its ticks on the visitor's own device and says so. The separation checklist never does, because a device in that home may be shared.
- **There is no tracking, no cookie banner and no request to any other site** from a page. The privacy page describes the form, what is kept on the visitor's own device and the pictures, and it changes the day any of them does. It is linked from the footer and not from the menus.

## Search

- **Addresses never change.** A link a person can press has no `.html`: `/family-law`, `/insight-the-slug`, never with a slash at the end. The canonical address, the markup, the sitemap, the feed and `llms.txt` keep the full address with `.html`, because that is what search engines hold. Never move the canonicals without Spencer's word.
- Titles are at most about 70 characters with the firm's name. Descriptions are 120 to 160 characters and the same in all three places. What the feed and `llms.txt` say of an article or a checklist is its own page's description, word for word, and its card says the same or one plain sentence of its own. The gate checks the feed and `llms.txt` against the page and the length of every card, so a description is changed in all of them or in none.
- The firm is the node `https://www.spenceralexander.com.au/#firm`, a LegalService, and the principal is `about.html#spencer-alexander`. Everything else points at those two. The markup says only what the page shows, and each answer in it is the answer on the page, word for word.
- Each service page opens with an In brief passage that can be quoted alone, and each practice page has one straight after What we do. Its large type says something a client can use at once, four short points follow, and the small type at the end says who the firm is, where it acts, the day and the legislation. The sentence about the firm never takes the large type.
- `robots.txt` welcomes every crawler, search and answer engines alike. `llms.txt` keeps its name and says nothing about AI. The key file `25747fcf3f9fd2bc54bf5ee54d16b678.txt` proves the site to Bing and stays. After a push, `python3 scripts/indexnow.py` with the changed pages tells those engines.
- A shared link shows the page's own photograph with no words on it, served from this site.

## Publishing

1. Start from the newest `main`: `git fetch origin main`, then `git checkout -B main origin/main`.
2. Make the change, look at the page on a computer and a phone, and run `python3 scripts/check-publish.py` and `python3 scripts/check-article-images.py`. **Both must pass.** The gate may be made stricter and never weaker, and a check that cannot find what it reads fails. It cannot tell whether a statement of law is true, whether a topic is new or whether the writing is good.
3. Commit with a message that says what changed and why, push with `git push origin HEAD:main`, and where `main` has moved run `git pull --rebase --autostash origin main` and push again.
4. Look at the live page.

Spencer has set the article, the Tuesday accuracy and health routine and the Friday demand scanner up to publish on their own. Corrections of law and faults in the build are published at once by whoever finds them. A change to the design, to what the firm says of itself or to a decision above goes to him first.

A run never grants itself a permission or edits `.claude/settings.json`, and it never retries or works around a refusal. If publishing itself is blocked, stop and say exactly what was refused. Every run ends by telling Spencer what it did, whether it succeeded or not.

Reachable from here: legislation.vic.gov.au, legislation.gov.au, search, Coverr for the clips of the film, and Wikimedia Commons through the web fetch tool. The sites of many courts, tribunals and agencies refuse automated reading, and so do unsplash.com and the other picture libraries. A refusal is not retried by another route. A photograph of Spencer's own reaches the repository through Google Drive or GitHub and never through a chat.
