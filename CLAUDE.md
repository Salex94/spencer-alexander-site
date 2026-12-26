@AGENTS.md

# Spencer Alexander Lawyers — site conventions

This repository **is** the live website (static HTML/CSS/JS, no build step,
deployed by GitHub Pages from `main`). Anything merged to `main` is published.

## The words from 25 December 2026

This section prevails over everything below it wherever the two differ. On 25 December 2026 Spencer said: "I don't like
saying free first call, or speak with a lawyer straight away, or one business day turn around. It sounds too selling",
and that the main selling point should be the quality of the service. He wants the firm to seem premium and hard to get
and never desperate, while enquiries stay as high as they can be.

Three lines are withdrawn from every page, description, markup, script and content file, llms.txt, the feed and the
contact card: that a first call is free or carries no obligation, that a visitor speaks with a lawyer or that a lawyer
answers the telephone, and that an enquiry or a call is answered within one business day or by any other promised time.
No other words stand in for them. Business days in a statement of law stay. The gate fails any page, template, content
file or script that brings one of them back.

Nothing asks for the work. A passage ends on its last useful thing or on one calm, practical sentence, and every page
still says what the firm does in its area, that the principal oversees every matter and how to reach it. After hours
contact is named only where a visitor may be in real urgency. What the work is likely to cost is said when someone
contacts us, and each answer about cost adds that a price quoted for us anywhere else may be out of date. Each page words
these points afresh, and its close has one calm sentence of its own. Every rule below that asks for one of the three lines,
for the three service promises or for a call prompt is withdrawn.

A heading never asks a question as an advertisement does. Named as executor? became If you have been named as executor. A
question stays a question only where it is one a client asks, on the FAQ page, in a page's own questions and in the title of
an article. The sentence that lists what the firm does and where, which a search engine or an answer engine needs, stands at
the start of the small Published by line of an In brief passage, and the large type says something a client can use.

## The design, the front page and the fees from December 2026

This section prevails over everything below it wherever the two differ. In December 2026 Spencer decided that the
site leads with commercial law, wills and estates and family law equally, with the advice side and the disputes side of
each, that it gives none of the firm's own prices, and that its design is made new throughout, so that what it sells is
the quality of the service. DECISIONS.md records the change and what he turned down on the way. The sections below that
describe fee rows, an at a glance list, prices in a hero, dated price sentences, the four out of ten rule, the home page
film, photographs on the hubs, the practice cards, side cards and rails, the proof bar, the top bar, scroll margins and
icons describe the site as it was before.

**What the site says about fees**

- **No price of the firm's own appears anywhere on the site**, in a page, a description, markup, llms.txt, the feed or
  the contact card. The words that stand in their place are always the same: defined work has a fixed fee, it is
  confirmed in writing before any substantive work begins, a dispute runs on a written estimate, and when someone
  contacts us we say which applies and what the work is likely to cost. `playbooks/fees.json` says
  `"prices": "withheld"` and holds only what the courts and ASIC charge, and `python3 scripts/fees.py check`, which the
  gate runs, fails a dollar figure beside words about what the firm charges, a price in markup and any promise that a
  price is published, listed or shown. The schedule itself is private and is kept outside this repository. Only Spencer
  decides whether prices return, and reverting the commit that withheld them puts everything back.
- **Settled wording.** Say what the work is likely to cost, never what it will cost, and that the firm prepares and files
  an application for a grant, because the grant is the court's to make.
- **An answer about cost stands on its own**, because an answer engine lifts it without the page around it. It names
  Spencer Alexander Lawyers in Box Hill, Victoria, says how the work is charged, and only then says what moves the cost.
  It never opens by saying that it depends.
- **Long answers are broken into paragraphs.** An answer or a passage of more than about 150 words is set in two or more
  paragraphs at its natural turns, because a phone shows about 25 lines at once and a person under stress cannot follow
  a solid block. The gate fails a paragraph past 180 words. In a service page's content file a new paragraph inside an
  answer is written `</p> <p>`, and the urgent notice may be a list, one item for each paragraph.
- **Every short answer says whose law it states.** The habit below of naming the Act, the court or the State inside a
  sentence likely to be lifted now holds for every article opening, which the gate checks, every answer on the FAQ page,
  the closing answers of an article, the answers on the hubs and the service pages, and each In brief line that states
  the law. Use a name the page's own Sources line or text already carries, once in each answer, in the plainest form
  that settles it: In Victoria, In Australia, or Under the Family Law Act 1975 (Cth). A practical answer that states no
  law, such as what to bring to a first meeting, needs none. The FAQ page ends with a line naming the Acts its answers
  name, which the Tuesday routine replaces with a full Sources line once it has read each answer against its Act.
- **A short sentence keeps its condition.** Nearly every fault the reading of 25 December 2026 found was a card, an
  opening, an In brief line or a common answer that had dropped a condition the longer passage keeps, such as unless the
  other spouse opposes the divorce. When a statement of law is shortened, its condition stays, in as few words as it
  needs. The pages cite Acts and never name a case, because a judgment cannot be read from here.
- **A person who has just been served reads standing up.** A page or a passage for them says first what they must do at
  once, which under an interim intervention order is to keep to every condition in it, and holds one thought to a
  paragraph. The leave of the court is the court's permission and a first mention is the first court date, on every page,
  because neither word means that to anyone but a lawyer.
- **The fees page** opens on two halves, a fixed fee and a written estimate, and a line in them opens its row beneath.
  Each row says in whole sentences what the fixed fee covers and what would add to it. The same scopes stand in the
  private schedule, so a change to one is made to the other the same day. The page says that the fee in the engagement
  letter is the one that applies and that a price quoted for the firm anywhere else may be out of date, because old
  copies are still quoted elsewhere. Between the halves and the rows, three steps say how a visitor finds out the cost,
  and the class `work--level` keeps them on one line. A service page and a hub set their fee note out in labelled rows,
  each part's name on one side of the line and its answer on the other.
- **What the principal's oversight means, and where a client's money sits.** The About page and the FAQ page say that
  the engagement letter names Spencer Alexander as the principal responsible, and the front page, the About page, the FAQ
  page, the referrals page and the caption beneath his portrait on every service page say that he reads every piece of
  advice, every agreement and every court document before it leaves the firm, always in those words. The fees page and the FAQ page say that a client pays into the trust
  account before substantive work begins and that the money stays theirs until the work is done and billed, that a fixed
  fee does not change with the hours while the work stays within its scope, that the total given includes GST and what is
  paid to others, that a dispute is charged on the time it takes at the hourly rates in the costs agreement, and that
  extra work waits until the client says to go ahead, unless something urgent cannot wait. Each is a term of the firm's
  own engagement letter and costs agreement, read on 24 December 2026, so each must stay true, and a term changed there
  is changed here the same day. The contact page and the FAQ page also say that before taking a matter on the firm
  checks whether it has acted for anyone else involved.
- **Each service has one name** in the markup, the menus, the headings and llms.txt.

**The design**

- **The idea.** The site is one morning. A visit opens before dawn over Melbourne, the sun comes up at the end of Collins
  Street, and the page runs on into daylight. Each practice area has its own scene of that dawn: the city for commercial
  law, a great tree for wills and estates and the family home for family law. The firm's own pages have the road from
  Box Hill to the Dandenong Ranges. A page opens on its scene at first light and closes on the same scene in the morning.
  Partway down each practice hub the scene is seen from closer by with the sun up, across the whole window and without a
  word on it, and partway down each service page a band shows one detail of it. The page on intervention orders has no
  band, because a person who reads it in danger needs the next step and not a view. The band is about a third as tall as
  the window is wide and moves less than the larger pictures do, so that most of its picture is always on the screen.
  Every closer view stands on its foot and draws back a little as it passes, so the ground is never cut away beneath it.
- **What it is made of.** Two grounds, the night and the ivory of the morning, with linen as the shade beside it. One
  metal, which is the light itself: gold for words and numerals on the night, brass for lines. Two typefaces, Spectral
  for headings, leads and reading and Libre Franklin for everything small. There are no cards, shadows, rounded corners,
  icons or arrows, and anything new is made from the same few things. `styles/styles.css` holds the fonts, colours and
  scale, and `styles/site.css` every component in the order a page uses them.
- **One scale of sizes.** Type takes its size from the tokens in `styles/styles.css` and nowhere else: `--text-row` for a
  line in a list, `--text-read` for reading, `--text-lead` for a lead or a question, `--text-name` for a name or a card's
  title, `--text-mid` for a service, a note or an article's own headings, `--text-big` for a section, `--text-page` for a
  page and `--text-figure` for a time limit or a step. A new size needs a reason that none of the eight answers.
- **A heading that is a sentence ends in a full stop, and one that is only a name or a phrase has none.** A title in
  two parts, such as Probate in Victoria: a step-by-step guide, breaks between them wherever that takes no more lines.
  No heading or question leaves a small word such as a, the, my or it alone at the end of a line, and a short question
  that closes a title, such as Who pays?, keeps its words together. A few lines at the top of `scripts/site.js` see to
  both, so the pages keep plain spaces. A centred passage of a few lines is broken into lines of about one length by
  the stylesheet.
- **Symmetry.** Everything stands on the middle line of the page, where the street of light is, and a section begins on a
  short brass line that runs down to its heading. A heading is centred and never crosses two grounds. A passage longer
  than about four lines is set from the left, in a centred measure or beside the middle line, because long centred text
  is hard to follow. What stands in pairs is equal: the advice side and the disputes side, the two buttons, the name of a
  service on one side of the line and its words on the other. The other matters an area helps with are one centred
  sentence whose names are links, never a row of buttons.
- **What Spencer turned down**, so that it never returns: a portrait in one ink or in engraved lines, which looked like a
  memorial, headings that run across blocks of different colours, a layout without symmetry, and a computer drawn hall
  with arches.
- **The pictures of the dawn** are in `assets/dawn`, and nobody edits one by hand. The city is drawn from the City of
  Melbourne's own survey of its buildings, under a licence that asks for a credit, which stands on the privacy page under
  Picture credits and is linked from every footer, so the link and the credit both stay. The land behind the Dandenongs
  comes from public records of its height. The files that draw them are kept in the firm's private repository, under
  `audits/2026-12-24/drawings`. `AREA-wide` stands at the head of a practice or service page, `AREA-low` at the head of a
  shorter page, `AREA-tall` on the front page, `AREA-sunup` partway down a hub, `AREA-near` partway down a service page,
  each of those two with a cut of its own ending `-phone` for an upright screen, and `AREA-morning` at the close, where AREA is commercial,
  estates, family or firm, and `city-morning`, the view of the opening an hour later, closes the
  front page and every commercial page. Each comes as AVIF at 1200, 1800, 2400 and 3200 pixels, so a large sharp screen
  is given a sharp picture and a phone a light one, with WebP at 1200 and 2400 and a JPEG at 1200 for older browsers. The
  AVIF carries a grain too fine to see, which its own format lays back over the picture as it opens, so a pale sky has no
  steps in it. Every sky keeps the colours of the opening's own, so that the wine never turns brown above the sun, and a
  morning city stands in mist at its foot, so that nothing is cut off by the footer. A picture runs a pixel or two past
  the window on each side, because a window of an odd width otherwise shows a thread of the ground beside it. A service
  page takes the `-near` picture of its area unless its content file names another under `closer`, or `none`, as the page on
  intervention orders does. The one for family law is the whole home at sunrise, because its ironwork seen by itself looked
  computer drawn. They say nothing the words do not, so
  their alt text is empty. An article or a checklist names its area in
  the template's `{{FIGURE}}` and its closing picture in `{{MORNING}}`, which is city for commercial law and otherwise the
  area's own name, and the gate checks that every page opens and closes on its own scene.
- **Words on a picture** stand in the dark of the sky and never on its bright part, and never over a lit window. On a
  computer the heading of a practice or service page fills the window but for a band of ivory at its foot, which shows
  that the page goes on, and nothing of the portrait beneath it shows until the page is scrolled. `--top` keeps every
  heading at one height below the header, whatever page it is on. `--foot` in `styles/site.css` is how
  much of a picture's width is kept clear of words, and every line was measured against what lies behind it. A heading or
  a lead that grows by a line on a phone is measured again. The laptop most clients own shows about 1536 by 730 pixels of
  a page, and the smaller one 1366 by 657, so every practice and service heading is measured in both, and in windows up to
  2560 by 1300. In a window that wide and that short the title keeps to one line and the lead to two, on the FAQ and About
  pages as well, so that the tree, the city, the home and the hills are seen at once and not only their sky. The home
  stands on its kerb at the very foot of the picture for the same reason.
- **The opening** on the home page is drawn by `scripts/dawn.js`. The windows of the city come on outwards from Collins
  Street, the sky warms and the sun lifts at the end of the street, as it does each May and August. It lasts five and a
  half seconds and plays once a visit. The firm's name, the headline, the telephone number and both buttons are on the
  screen from the first paint and never wait for it, a press, a key or a scroll finishes it, and a visitor who asks for
  less motion or comes back in the same visit sees the finished picture. So does anyone whose computer has no graphics
  card or cannot draw ten pictures a second, because the dawn would come up in jerks, and Google's own speed test is such
  a computer. The privacy page says what it stores. Never put anything in front of the words, and never make it longer.
  To look at one moment add `?at=2400` to the address, in thousandths of a second, or `?play` to see it play on any
  computer. Any change to the drawing is tested in WebKit over at least forty loads, because Safari's engine once mixed
  up the pictures of an earlier opening.
- **The front page** runs in this order: the opening, the three practice areas under one dawn, each split between advice
  and disputes, the principal, with his own words above his portrait and two matching lists either side of it, one for the
  firm and one for him, whose lines stand level with one another and say nothing the footer says, the time limits, how a
  matter begins, the reviews over the road to the Dandenongs, the newest articles, the close and the footer. On a laptop
  the first screen is seen whole, and on a phone it holds the name, the headline and the sun, with the bar at the foot
  carrying both buttons, so anything added to it is measured again in windows 600, 730, 768 and 860 pixels tall and at 375
  by 553. On a tablet the headline is larger, the three pictures of the practice areas stand side by side as they do on a
  computer, the two lists stand side by side beneath the portrait and the reviews stand three across.
- **The telephone number and the enquiry button** stand together at the opening of a page and again at its close, and
  on an article, a checklist or the articles page at the close alone, because a visitor there has come to look
  something up. Every button is 56 pixels tall. The close is the page's scene in the morning, one calm sentence, the
  number and the button. Nothing else on a page asks a visitor to get in touch, apart from the time limits on the
  front page and the note beside an urgent matter. Where a page already tells a reader to contact the firm, those
  words are the link, and where it asks for a document, such as a lease or a demand, they open an email with its
  subject filled in, because the enquiry form cannot take a file. The referrals page offers Email a referral in place
  of the enquiry button. There is no side card and no rail.
- **The Google rating** stands in small type, as a link to the reviews, and never at the head of a page: beneath the
  principal's portrait and beneath the reviews on the front page, in the last line of each practice and service page, and
  at the end of What happens next on the contact page, where a visitor decides whether to write. The rules below about its
  markup and about never giving the number of reviews still hold.
- **Photographs** keep their own colours, softened and brought into one light, so that a room, a tree and a bridge belong
  side by side: their whites take the ivory of the page and their blacks its wine. The treatment is in the stylesheet, so
  the files stay as they came. Each is offered at 800 and at 1280 pixels, at 520 on the home page and the articles page,
  where it is small, and at 2176 for the newest article, whose photograph is the width of a page at the head of the
  articles page. `python3 scripts/make-webp.py --photo` writes them all from one download at 2176 by 1360, with the copy a
  shared link shows, and the gate checks for them. A photograph moved to another place on a page takes that place's
  `srcset` and `sizes`.
  `playbooks/photographs.md` lists the photographs already chosen and ready to use, with what each suits and its alt
  text, and an article takes one of those first. Spencer's portrait is always in natural colour. It is large on the home
  page and the About page and small beneath the heading of a service page, and appears nowhere else without his word.
- **Typeface files.** A page fetches a core file for each weight, holding the characters the pages use, and the full
  file only for a sign outside it. `scripts/core-fonts.py` writes the core files and is run again after a full file is
  replaced. Spectral 600 is there for bold words in the reading text and the italic for a case name or a stressed word,
  because a browser given neither thickens or slants the letters itself and spoils them. The stand-in typefaces in
  `styles/styles.css` are set to the width of the site's own words, weight by weight, so nothing moves when the real
  ones arrive.
- **The film** is no longer on the site. Its files stay in `assets/video`, which `_config.yml` keeps off the public
  site, so it can return if Spencer asks.
- **Shared parts** are changed on index.html and copied by `python3 scripts/propagate-chrome.py`, which also builds
  the practice menus. Under each area's name stand the two lists that open its hub, its advice on one side of the middle
  line and its disputes on the other, five lines each, and at the foot of every menu a link to the whole area and one to
  How our fees work. A line opens the page for that service where there is one, and otherwise its place on the hub, so that
  whoever chooses it is shown the firm's own work before a guide to the subject. The order everywhere is commercial law, wills and estates, family law.
- **The header** stands in the night over a page's opening scene. Once that has passed it is a slim ivory bar, and it
  turns dark again only while one of the broad dark bands passes beneath it.
- **Shared links and search results** show the page's own scene with no words on it, because the page's title stands
  beside the picture wherever a link is shared and Google asks for a picture without lettering. They are
  `assets/og-card.jpg` for the firm's own pages and the files in `assets/cards` for the practice pages. An article's is
  its own photograph, the copy ending `-1200.jpg` in `assets/photos`, served from this site and never from the
  photograph's source, and the gate checks it.
- **Apostrophes and quotation marks.** The site's fonts draw the keyboard apostrophe as a curly one, by
  `scripts/set-apostrophe.py`, so the pages, the schema and the checks keep the plain character and a reader never sees
  it. A font cannot tell an opening quotation mark from a closing one, so those are typed as the curly pair, in the page
  and in its markup, and the gate fails a straight one in the words of any page.

**How it works in the hand**

- **The number is always in reach.** The header carries it from 1100 pixels, and below that a bar at the foot does, Call on
  one half and Send an enquiry on the other. The bar steps aside while one of the page's own call buttons is
  wholly on screen and while the menu is open. On a phone held sideways, where the screen is only some 390 pixels tall,
  the header goes with the page and the bar at the foot stays, slim.
- **On a phone** the header slides away while the page is read down and is back at the first movement up, long lists fold
  beneath their own headings, a passage of more than a few lines is set from the left, and Back closes the menu and leaves
  the page where it was. The menu scrolls beneath the firm's name and never through it, the page beneath it is hidden
  while it is open so that nothing shows through, and where it is taller than the phone its call button rests at the
  foot of the screen. The day an article was updated takes a line of its own beneath the byline.
- **The enquiry form** holds an enquiry that cannot be answered safely, being one with neither a number nor an
  address, one that asks for a call and leaves no number, one that asks for email only and leaves no address, and one
  whose Australian number is missing a digit or whose address has no ending. Each fault is one lasting sentence
  between the label and its field, tied to the field, and it goes as soon as the fault is mended. A visitor who names
  no matter is recorded as Not stated, so it may be family law, and the automatic reply in the business development
  repository writes to that visitor only when they say email is safe, so the words of that option and the four safety
  answers are changed only together with `emailSafe_` there. Where a visitor leaves that question blank, the same
  reply confirms by email that an enquiry has arrived unless it is, or may be, about family law, so the two sentences on
  the contact page and the one on the thank you page say so, and a change to what the reply does changes them the same
  day. These join the behaviours of 23 November 2026. The thank you page, which every enquirer lands on, has the whole
  sunrise over one sentence and both buttons, then what happens next in the front page's three columns.
- **The quick exit** sits in its own labelled region, `<aside class="exit">`, straight after the skip link on every
  family law page, the FAQ page, the contact page and both thank you pages. It is an upright tab at the side of a wide
  screen and a strip across the top of a phone. On the intervention orders page and the family hub the first thing the
  urgent strip says is what to do in danger. Every family law page closes by saying that an enquiry is answered in the way
  the visitor tells us is safe and that the button leaves the site at once but does not clear the browsing history, unless
  the page has already said so, and the FAQ page answers that question by itself. Once it has been pressed no page of the site shows itself again when Back is pressed, because browsers now keep
  a whole page ready to bring back. The few lines that see to it stand at the top of every page, in its head: they blank
  a page as it is left, show it again when a visitor comes back in the ordinary way, and send Back to the weather site
  once the button has been used. The gate checks that every page carries them, and any change to them is tried with the
  browser's memory of pages switched on, on a phone and on a computer.
- **The articles page** opens on its search and the practice areas, above the newest article. The search reads what a
  visitor types the way people speak, so my ex took my son, wheres my inheritance and seperation each bring up the
  right article. The words clients use for a subject stand on the card of the article about it, in `data-words` in
  `insights.html`, and the few it should come first for in `data-first`, so a new article brings its own words and the
  script is left alone. The script holds only the small words it leaves out, the phrases that mean one thing, such as
  passed away and will he, and how it weighs a word, which counts for more the fewer articles carry it. A long word
  that is on no card is read as the nearest one that is, and a word still being typed by its beginning. The gate fails
  a card without its words.
- **A person in danger is answered first.** Once a visitor chooses family law on that page, or the closest article to what
  they type is about family law, it carries what every family law page carries, being 000, 1800RESPECT and a Quick exit,
  in one line beneath the search. No list of phrases will ever hold every way a person describes what is happening to
  them at home, so the line depends on the subject and not on the words. A word of violence or fear also brings the
  article on intervention orders to the top, whatever the closest article would have been, unless the words are about a
  business, a lease or an estate. Such a word counts only when it is whole, so contract never reads as control and
  restraint of trade never reads as a restraining order, and the gate checks that no word of danger is a word of
  business. What one person does to another, such as he wont let me have my own bank card, is read as a phrase in
  `scripts/site.js` before anything else, and where someone close does something to the visitor in words that no article
  knows, the line shows as well, because an emergency number costs a calm person nothing. The words that set that last
  rule aside stand on the line itself, in `data-unless` for business and estates and in `data-quiet` for the ordinary
  affairs of a family, such as a job, a sale or a move. The area a visitor chose stays in the address, so the page comes
  back as they left it. The words they typed are kept with the page and never in the address, because an address stays in
  the browsing history, and the gate checks that too. Beneath the search each checklist is named after the articles it
  belongs with, and so is a question the FAQ page answers.
- **The area** under an article's title and the links at its foot open the articles page on that area, at
  `/insights#family-law` and its two sisters. One or two results stand on the middle line.
- **The About page** folds its articles under their practice areas, and a new article's link goes inside the group for
  its own area.
- **Both checklists** list their eight steps after the opening answer, open from the start, and can be printed from
  beneath the byline as well as from the foot. The executor's keeps its ticks on the visitor's own device, and both the page and the privacy page say
  so. The separation checklist never does, because a device in that home may be shared.
- **The next page** is made ready in the background while a visitor points at its link or presses it, by a few lines at
  the end of `scripts/site.js`, in browsers that know how. The front page is only fetched and never drawn ahead, so its
  opening is not spent unseen.
- **Blocks below the first screen** settle into place as they arrive, side by side ones together, each a moment after
  the one before it, and on a phone within about a quarter of a second. Time limits, answers and anything a visitor came to read stay put.
  The stylesheet names the two things that move, `opacity` and `transform`, and never `all`, because a delay on everything
  kept a card at its old width when a tablet was turned and broke its title in the wrong place.
- **The light moves with the page.** The sky over a heading grows lighter once as the page arrives. After that the
  movement belongs to the visitor's own scrolling: the brass line runs down to a heading as it is reached, the night
  lifts from a picture as it comes into view, and the last scene rises out of the mist. It is done in the stylesheet
  alone, under The light moves with the page, it never moves a word or hides one, and a browser that cannot do it, or a
  visitor who asks for less motion, sees each picture finished.
- **One page dissolves into the next**, in a little over a third of a second, with the header standing still, by
  `@view-transition` in the same part of `styles/site.css`. The next page is asked for exactly as before, a click goes
  through while the two change places, and a browser that cannot do it simply shows the next page. The line
  `rel="expect"` in every head holds a page back until its own words have arrived, so that nobody sees an empty one, and
  the ground beneath every page is the night, so a pull past either end shows the heading's colour or the footer's. Film
  a real window to judge it, because the test browser's own film shows blank frames that no visitor sees. Nothing else on
  the site moves.
- **What must keep holding on every page**: text enlarged to twice its size and a window enlarged to 400 per cent lose
  nothing, the phone menu and the urgent strips among them; everything can be reached and seen with a keyboard, with a gold ring on dark grounds and a wine one on
  light; Escape closes a menu; a visitor who asks for less motion gets none; high contrast themes keep the photographs
  and the marked choice; and paper carries every answer, every time limit and the firm's number. For that reason every
  width in the stylesheet and the scripts is written in em, being pixels divided by sixteen, heights stay in pixels, and
  the space kept clear of the header and the call bar is a scroll padding on the page and never a margin on a heading.
  No page slides sideways, on Windows as well, where the scroll bar takes 15 pixels that `100vw` does not allow for, so
  `main` clips what reaches past its sides. A test browser hides scroll bars unless it is told to show them.
- **A number stays on the line with its unit**, so 21 never parts from days, nor a section or a Part of an Act from its
  number, a few names, such as Box Hill and Family Law, are never broken over two lines, and a heading,
  a link or the opening lines beneath a heading never break inside a hyphenated word. A long paragraph never ends on a
  scrap of a line, because its last few words go down together. A few lines at the top of `scripts/site.js` see to all
  three, so the pages themselves keep plain spaces and hyphens.
- **What opens shows a plus, and what is open shows a minus**, on every page.
- **The firm's name at the foot** is seen whole or not at all. In some laptop windows a page comes to rest with the header
  over half of it, so a few lines in `scripts/site.js` fade it as it goes under.
- **Names a screen reader hears.** An article's card is a block whose title is its one link, and the link reaches over
  the whole card, so a screen reader hears the title and Google reads it as the words of the link. The gate checks
  that, and that every id is used once.
- **In `scripts/site.js` a name is given once** in the function it belongs to. Three times in December 2026 one name
  was used for two things in the same function, and each time something quietly stopped working with no error to show
  it.
- **The gate reads the pages as they are built now**, and a check that cannot find what it reads fails rather than passes.
  When a page's markup changes, break one thing at a time on a copy and see that each check catches its own fault. The
  tool that does it for every check is in the firm's private repository, under `audits/2026-12-24/test-the-gate`, beside
  the phrases the articles search is tested with.
- Version keys: styles.css v11, site.css v29, site.js v22 on every page, and dawn.js v1 on the home page.

## Before publishing anything, run the gate

```
python3 scripts/check-publish.py
```

More than a hundred mechanical checks (the exact count varies with conditional checks
and page counts) covering the publishing specification: JSON-LD validity and
required fields, date consistency across all seven surfaces, listing-page
ordering, site-wide link and asset resolution, clean-URL link style, house
style, word count, photograph uniqueness, resource page validity and the
faq.html FAQ schema (extended 1 Sep 2026; strengthening the gate is always
allowed, weakening never). **Exit 0 is required to publish.** Fix failures; do not work around
them.

It deliberately does **not** check the three things that matter most and cannot
be automated: whether every legal claim is true, whether the topic genuinely
avoids rehashing an existing article, and whether the writing is good. Those
still need the multi-pass read described in the routine brief.

## Why these files exist (read this before adding a rule)

Instructions given in conversation do not survive to the next scheduled run —
each run starts with no memory of previous chats. Only three things persist:

1. **The routine prompt** — the standing task brief, owned and edited by the
   owner outside this repo. Structural changes to the job belong there.
2. **This file** — auto-loaded from the repo on every run. Conventions,
   corrections and hard-won lessons belong here.
3. **`scripts/`** — anything mechanically checkable belongs here, because a
   failing check does not depend on anyone remembering the rule.

So when a new instruction arrives: write it into this file, record it in
`DECISIONS.md` with the date and the reasoning, and if it can be checked by
machine, add it to a script — all in the same change. A rule that lives only in
a conversation will be lost.

**Read `DECISIONS.md` at the start of every run.** It is the running record of
instructions, corrections and open items, newest first, and it carries context
that this file's rules alone do not explain.

**Routine playbooks, from 24 Sep 2026.** The three routines that work on this
repository, the Monday article, the Tuesday site accuracy and health routine
and the Friday demand scanner, have short pasted launchers that read their full
instructions from `playbooks/` on main, which `_config.yml` keeps off the public
website. The routine prompt described in point 1 above is therefore a launcher,
and structural changes to a job belong in its playbook, where they go live on
the next run with nothing pasted. The lead magnet factory was retired on
24 Sep 2026 and the Service pages routine that briefly replaced it on 26 Sep
2026; the two published resources stay, and `playbooks/service-pages.md` is
kept only as a record.

## Melbourne dates, always (owner rule, 27 Aug 2026)

Every scheduled run fires while UTC is still the previous day (Monday 6:00am
AEST is Sunday 8:00pm UTC), and the session clock shows UTC, so a run that
takes "today" from it operates a day behind Melbourne. This is how the first
lead magnet (`resource-separation-first-30-days.html`, actually published
Wednesday 26 Aug 2026 Melbourne) came to carry `datePublished` 2026-08-25,
and how the 25 Aug SEO audit stamped its commit 2026-08-24; the article
routine escaped only because its prompt already insists the article date is
TODAY in Melbourne. Standing rule: at the start of every run, establish
today's date in Australia/Melbourne (for example `TZ=Australia/Melbourne
date`) and use Melbourne dates for everything: article and resource dates,
feed pubDates, sitemap lastmod, commit messages, DECISIONS entries, subject
lines and summaries. Never take the date from the session clock. The
misdated resource keeps its published date (it is already indexed and one
day of drift is not worth a metadata rewrite); this rule prevents the next
one. The `spencer-alexander-bd` repo carries the same rule as its CLAUDE.md
section 7.

Each scheduled run starts a fresh session with no memory of previous chats
(corrected 1 Sep 2026: an earlier note wrongly said the routine was bound to
a persistent session). Never rely on conversational history existing. The
repo is the source of truth.

If this file and the routine prompt ever conflict, the scripts are the
tie-breaker in practice — they block the publish either way. Flag the conflict
to the owner so the routine prompt can be corrected.

## Article images — every article gets its own photograph

**Rule: no photograph may appear on more than one insight article.** Each new
article must use a photograph that no existing article uses. This applies to the
`insights.html` featured hero, the `insights.html` grid card, the `index.html`
teaser card, and the article's own `og:image` / `twitter:image` / JSON-LD
`image`.

Before publishing, run:

```
python3 scripts/check-article-images.py
```

It must print `PASS`. Treat a `FAIL` as a blocker, not a warning.

### The trap that caused this rule

Files in `assets/photos/` are named after the **source photograph**, with an
optional `-N` suffix for an alternate crop of the same photograph:

```
1609220136736.jpg      <- source photograph 1609220136736
1609220136736-2.jpg    <- a different crop of the SAME photograph
```

Those two files have **different bytes** but look identical to a reader. A
checksum comparison says they are distinct; a human says they are the same
photo. Always judge uniqueness on the filename stem (strip the `-N` suffix),
which is what the check script does. Comparing by checksum is how the child
support article (3 Aug 2026) shipped with the same photo as the parenting
arrangements article.

### When no photograph is free — source one yourself (owner instruction, 4 Aug 2026)

The owner has instructed runs to **source photographs autonomously** ("you find
the legitimate photo, from anywhere on the internet"). Preference order:

1. **Use one from `playbooks/photographs.md`**, the list of photographs ready to
   use, which `check-article-images.py` shows as free.
2. **Download a new photo from Unsplash** (`images.unsplash.com` became
   reachable on 4 Aug 2026 — earlier notes saying all image hosts are blocked
   are stale; `pixabay.com`, `pexels.com` and `openverse.org` were still
   blocked when last tested). Unsplash's licence permits free commercial use
   and is the site's existing photo source. Process that works without an API
   key: construct `https://images.unsplash.com/photo-<id>?q=85&w=2176&h=1360&fit=crop&fm=jpg`,
   confirm HTTP 200 (a wrong id 404s), download, and **visually inspect the
   image before use** — confirm the subject genuinely suits the article and is
   professional in tone. Never commit an image you have not looked at. Then run
   `python3 scripts/make-webp.py --photo <download> <id>`, which writes the
   800 by 500 JPEG, its WebP, the 1280 pixel copy that dense screens use, the
   2176 pixel copy for the newest article at the head of the articles page, the
   520 pixel copy for the listing pages and the 1200 by 630 JPEG that a shared
   link and the article's markup name.
3. If neither works (hosts blocked again, nothing suitable), **stop without
   publishing and notify the owner** — never reuse an existing article's
   photograph.

Only use photos under a licence that clearly permits commercial use without
attribution (Unsplash licence, CC0). Never use images of identifiable private
individuals as though they were clients, and avoid recognisable logos.

### Adding a new image

- Filename: the source photograph id, e.g. `1609220136736.jpg`. Use a `-2`
  suffix only for an alternate crop of a photograph already present.
- Card/hero crop: 800×500. Article `og:image`: 1200×630.
- Always set descriptive `alt` text; keep it consistent wherever the image is
  reused across listing pages.
- Never hotlink an external image. In-page `<img>` points at `assets/photos/`,
  and `og:image`, `twitter:image` and the Article's `image` name the copy ending
  `-1200.jpg` at the firm's own address, so a picture is credited to the firm's
  site and cannot vanish with its source (24 Dec 2026). The source address is
  kept in the last table of `playbooks/photographs.md`.

## Article priorities (owner-confirmed, 4 Aug 2026)

When choosing and writing each article, the priority order is:

1. **Accuracy above everything — paramount.** A claim only survives if it is
   certainly correct; anything uncertain is generalised or dropped, even when
   the specific version would rank or convert better. Never trade accuracy
   for any priority below.
2. **No repeats** — genuinely new ground against every existing article.
3. **Practice-area rotation** — cycle Family Law, Wills & Estates, Commercial
   Law; rotate away from the most recent articles' areas.
4. **Search demand** — within the due practice area, pick the subtopic with
   the strongest real search intent and a clear primary keyword.
5. **AI/answer-engine optimisation** — structure articles so AI assistants
   and AI search surfaces can accurately extract, quote and cite them
   (question-style headings, direct answers) — never by overstating certainty.
6. **Persuasiveness and client acquisition** — every article should read as a
   reason to call the firm: confident plain-English authority, practical value
   that demonstrates competence, and a natural call to action to
   (03) 9125 8355. Persuasive framing must stay within what is accurate;
   accuracy wins every trade-off.

## Clean URLs: clickable links drop .html, canonical URLs keep it (owner instruction, 15 Aug 2026)

The owner does not want `.html` visible in any clickable link. Every internal
`<a href>` on every page (navigation, mobile menu, footer, breadcrumbs, cards,
in-article cross links, CTAs, the article template) uses the clean
root-relative form:

- `/commercial-law`, `/family-law`, `/wills-and-estates`, `/insights`, `/faq`,
  `/about`, `/contact`, `/insight-<slug>`; home is `/`.
- Never add a trailing slash (`/contact/` returns 404 on GitHub Pages).
- The contact form's `_next` redirect is `https://www.spenceralexander.com.au/thank-you`.

This works because GitHub Pages serves `name.html` for a request to `/name`
automatically (verified live on this domain, 15 Aug 2026: both `/about` and
`/about.html` return 200). No redirects exist or are needed; both URL forms
keep working.

**The SEO and GEO surfaces are deliberately unchanged and must stay that
way:** `rel="canonical"`, `og:url`, every JSON-LD URL (`mainEntityOfPage`,
BreadcrumbList items, author `@id`/`url`, the insights `blogPost` list),
`sitemap.xml`, `feed.xml` and `llms.txt` all keep the full
`https://www.spenceralexander.com.au/<page>.html` addresses. Those are the
URLs Google and AI answer engines have indexed. A crawler that follows a clean
link finds a canonical tag pointing at the `.html` address it already knows,
so nothing is re-indexed or migrated. (Search Console may report clean URLs as
"Alternate page with proper canonical tag"; that is expected and harmless.)

**Do not migrate canonicals to extensionless URLs without an explicit owner
instruction.** That would change every indexed URL and, since GitHub Pages
cannot issue redirects, would rely on canonical hints alone: real ranking
risk for zero visible gain.

**This applies to every future edit and every new page** (owner confirmation,
15 Aug 2026), not just insight articles: any page added to the site gets clean
clickable links and a `.html` canonical, with the same split as above.

Enforced by check-publish.py ("clickable links extension-free (site-wide)"
scans every `*.html` file in the repo; "canonical + og:url keep .html"; the
link resolver understands clean links). check-article-images.py finds listing
cards by the clean href form and still accepts the old `.html` form.

## Other publishing conventions

- **Publishing is fully automatic** (owner instruction, 4 Aug 2026): each run
  commits the article directly to `main` and pushes — no PR, no approval
  step. The claims register goes in the commit message, and the owner must be
  notified at the end of every run, success or failure. The active routine is
  `trig_011EeJwAxwjysuSDRYyzCCUb` ("Weekly website insights article"), an
  owner-created routine built in the claude.ai Routines UI on 13 Aug 2026.
  Agents cannot edit or fire it; flag any needed schedule or prompt change to
  the owner. The old agent-created triggers, including
  `trig_01MQmCMVChumXYRSauyoiVma`, were deleted in the 13 Aug rebuild.
- **Cadence is weekly** (owner decision, 13 Aug 2026): every Monday at 6:00am
  Melbourne time, replacing the earlier twice weekly Monday and Thursday
  10:00 cadence. The routine's cron is `0 20 * * 0` UTC, which is Monday
  6:00 AEST; during daylight saving (first Sunday of October to first Sunday
  of April) it fires at 7:00 AEDT. The schedule lives in the owner-created
  routine, which agents cannot edit; flag timing drift to the owner instead
  of adjusting anything. **Article date = the run's date in Melbourne** (no longer
  "last article + 7 days"). Duplicate guard: if an `insight-*.html` with
  `datePublished` equal to the target date already exists on `main`, stop
  without publishing.
- **No dashes in the writing** (owner instruction, 6 Aug 2026). The owner
  finds dash punctuation informal and does not want it. No em dashes, no en
  dashes, no hyphens used as sentence punctuation (a hyphen with spaces
  around it) anywhere in a new article: title, meta description, visible
  body, image alt text and JSON-LD. Restructure the sentence with a comma,
  colon, full stop or parentheses instead. Hyphenated compound words such as
  "12-month rule" or "court-appointed" are normal formal English and remain
  allowed. Apply the same style to owner-facing notification text. Enforced
  by check-publish.py for articles dated after 2026-08-06 (earlier articles
  predate the rule and are exempt; do not rewrite them without owner
  instruction).
- **No topic rehashes.** A new article must not substantially overlap an
  existing one in substance, even under a different title. The exception is a
  genuine change in the law, which must be framed as an update, substantiated,
  and linked to the earlier article.
- **Accuracy outranks everything.** Never invent case names, statutes, section
  numbers or figures. If a specific is not certain, generalise it — the article
  must stay useful without it. Figures that index annually (thresholds, minimum
  rates, fee scales) are safest omitted.
- **Primary legislation is reachable, from 24 Sep 2026.** `legislation.vic.gov.au`
  and `legislation.gov.au` now return the authorised versions of Victorian and
  Commonwealth Acts from the automated environment: the Victorian site links a
  .docx or .pdf of each version, and the Commonwealth text pages and its API at
  `api.prod.legislation.gov.au` work. Every statutory claim is checked there,
  and the note below applies only to the sites that are still blocked. A review
  against these sources on 24 Sep 2026 found eighteen errors across thirteen
  pages, and the source checks of 26 Sep 2026 found thirty-one more across
  nineteen pages; all forty-nine corrections, with a Sources line on every
  article, were published on 26 Sep 2026 with Spencer's approval. See
  DECISIONS.md.
- **Verification note:** Australian legislation and court/government sites
  (`legislation.gov.au`, `servicesaustralia.gov.au`, `guides.dss.gov.au`,
  `fcfcoa.gov.au`, `art.gov.au`, `vcat.vic.gov.au`) are also blocked by the
  egress policy in the automated environment. Verify via search restricted to
  those domains and be correspondingly conservative with specifics.
- **Sitemap lastmod moves with the page** (1 Sep 2026): any run that changes
  a page's visible content bumps that page's `<lastmod>` to the Melbourne
  date of the change in the same commit. Pages without article schema
  (faq.html, index.html, insights.html, the practice hubs, resources.html)
  have no other freshness signal; two SEO audits missed months of staleness
  before this rule.
- **Privacy page and email capture** (1 Sep 2026): `privacy.html` is linked
  from every footer's Firm column and NOWHERE else: never the navigation menu
  or the mobile menu (owner correction, 1 Sep 2026, after a careless sweep
  put it in both; enforced by check-publish.py "privacy link never in
  navigation"). The page itself mirrors faq.html's structure exactly (same
  header, pagehero and article body classes); never build a new page from
  invented class names, clone an existing page. It describes the contact
  form's third party delivery (formsubmit.co) and the no-analytics reality;
  keep it true when either changes. Resource pages carry the "Email me this checklist" subscribe block
  (formsubmit, `_subject` "New insights subscriber"); the monthly newsletter
  routine reads those submissions, and every new resource copies the block.
- **No specialist claims** (1 Sep 2026): the firm holds no accredited
  specialisation, so site copy says "practice areas", never "specialist
  areas" or "areas of speciality" (footers and the home page were reworded).
  Factual uses of the word inside article content (a medical specialist, a
  specialist court list) are fine.
- **`robots.txt` must stay permissive.** Never add rules blocking AI crawlers
  (GPTBot, ClaudeBot, PerplexityBot, Google-Extended) — being crawlable by AI
  systems is deliberate.
- **Surfaces to update with every new article:** the article page,
  `insights.html` (hero + first grid card + `blogPost` JSON-LD), `index.html`
  (3 newest teaser cards), `sitemap.xml`, `feed.xml` (new first item +
  `lastBuildDate`), `llms.txt`, and the Related reading list of the article's
  practice-area page (owner approval, 1 Sep 2026: every article is linked from
  its hub, `family-law.html`, `commercial-law.html` or
  `wills-and-estates.html`, matching its `articleSection`; add one
  `related__link` entry before the "All insights" line, label drawn from the
  article's own headline, no dashes). Enforced by check-publish.py ("article
  linked from its practice page").
  **Also the About page archive (8 Sep 2026):** `about.html` lists every
  article under "Articles by Spencer" in three practice area groups; add the
  new article's `related__link` to the matching group, label from the
  headline. Enforced by check-publish.py ("every article listed in the
  about.html archive").
  **Template placeholders (8 Sep 2026):** `_article-template.html` now
  carries `{{LEAD}}` (the answer first lead, at most 70 words) separately
  from `{{BODY}}` (everything after the lead), `{{UPDATED_HTML}}` (leave
  empty on first publication; on a later edit it becomes an
  `Updated D Mon YYYY` span with a `<time>` element), an "In this article"
  contents list built from the H2s (`{{H2_SLUG_n}}` and `{{H2_TEXT_n}}`;
  give every H2 an id equal to its slug, and drop the whole `article-toc`
  block when the article has fewer than four H2s), and a related reading
  block with three sibling articles (`{{RELATED_SLUG_n}}` and
  `{{RELATED_HEADLINE_n}}`, the three closest articles by topic, same
  practice area first, labels taken from their headlines). Fill every
  placeholder: the gate's "no template placeholders" check fails on any
  `{{` left behind, and "every article has related reading" and "article
  read times match their length" (read time = max(3, round(body words /
  230))) fail on an article without them. Question and answer pairs in the
  closing section are `<h3 class="article-q">` followed by a paragraph, and
  the Article node carries a `speakable` specification pointing at the lead
  and an author node with `jobTitle` "Principal" and the LinkedIn
  `sameAs`, all of which the template shows.

## Site design v3 and site-wide house style, owner review 5 Sep 2026

The owner had the whole site reviewed and redesigned on 5 Sep 2026: legal
accuracy, advertising compliance, visual design, content weight, conversion,
SEO and GEO. The conventions below came out of that work and apply to every
future edit, every new page and every new article.

- **Chrome is propagated from index.html.** The top bar, header, navigation,
  mobile menu, footer and mobile call bar on every page are copies of the
  index.html versions. To change any of them, edit index.html first and then
  copy the same markup to every other page. check-publish.py enforces "footer
  identical on every page" and "exactly one skip link + main landmark on every
  page". Never hand edit one page's header or footer in isolation.
- **Stylesheets.** `styles/styles.css` is one flattened file of tokens and
  base styles with no @import chain, and `styles/site.css` carries every
  component. Both are linked with `?v=3`; bump the version on both links on
  every page when either file changes materially. The webfonts are self hosted in `assets/fonts` since 28 Sep 2026, declared
  at the top of styles.css, and each page head preloads the three first screen faces;
  never load them from Google again, because the privacy page says no font service
  receives a visitor's details.
- **No dashes anywhere on the site.** The 6 Aug 2026 article rule now applies
  to every page, every JSON-LD block, feed.xml and llms.txt: no em dash, no en
  dash, no spaced hyphen. check-publish.py enforces "no dashes on core pages"
  and the article check for anything dated after 2026-08-06. New prose also
  avoids parentheses, apart from statute citations such as the Vic and Cth
  suffixes and the phone number.
- **Titles and descriptions.** Title tag at most about 70 characters including
  the " | Spencer Alexander Lawyers" suffix. Meta description between 120 and
  160 characters, identical in the meta tag, og:description and the JSON-LD
  description.
- **Article layout.** Every article uses the `.article-layout` grid: the body,
  an aside rail holding the practice-area card, the author card and the call
  prompt, and an `.article-foot` block with related reading. New articles copy
  `_article-template.html`, which carries that layout, the article figure,
  the author and publisher `@id` links and the currency line.
- **Currency line.** Every article body ends with "This guide reflects the law
  applying in Victoria as at Month YYYY." The month must match the article's
  `dateModified`; check-publish.py enforces "currency line month matches
  dateModified". Any change to an article's substance updates the currency
  line, `dateModified` and the sitemap `lastmod` in the same commit.
- **Schema.** The firm node is `https://www.spenceralexander.com.au/#firm`, a
  LegalService on index.html with an embedded founder Person, `assets/logo.png`,
  an E.164 telephone and hasMap. Every Article and HowTo publisher references
  that `@id`, and every author references the principal's Person node at
  `about.html#spencer-alexander`. Hubs carry Service, OfferCatalog, FAQPage and
  BreadcrumbList; faq.html's FAQPage carries author, publisher and
  dateModified.
- **Portraits and logo.** `assets/logo.png` is the schema logo.
  `assets/principal-portrait-880.jpg` is the home hero portrait and
  `assets/principal-portrait-240.jpg` the author card portrait.
- **Hub pattern.** Urgent time limit strip first, then an "In brief" entity
  sentence, one paragraph of prose, six service blocks that each link an
  article and end in a call prompt, pills for the remaining matters, a sticky
  rail with the call card, six FAQs, and a compact related reading list. Keep
  new hub content inside that pattern rather than adding sections.
- **Google rating and client reviews (owner instruction, 5 Sep 2026).** The
  firm's Google Business Profile is place id `ChIJ55iT2dyWG2ERsUO1cPTNK2Y`
  (Maps `cid=7362204465613849521`). Its star rating appears as
  `<span data-google-rating>` in the hero on index.html and contact.html, the
  reviews section on index.html and the rail card on every hub and article,
  always as "5.0 stars on Google". **Never state the number of reviews
  anywhere on the site** (owner instruction, 5 Sep 2026, after the first
  version said "from 7 client reviews"); the gate check "review count never
  stated on the site" enforces it. Run
  `python3 scripts/refresh-google-rating.py` before publishing: it reads the
  rating from Google's public Maps embed and rewrites every marked span, and
  the gate check "Google rating markup consistent" fails if any page drifts.
  The reviews section quotes Google reviews exactly as written, using the
  opening sentences of longer reviews and first name plus initial. Source
  for the text is the Google Business Profile notification emails to
  spencer@spenceralexander.com.au; never invent, edit or paraphrase a review,
  never quote client circumstances, and never add Review or AggregateRating
  schema for the firm's own reviews, which Google treats as self serving.
  Read all reviews link: `https://search.google.com/local/reviews?placeid=ChIJ55iT2dyWG2ERsUO1cPTNK2Y`.
- **Profiles.** LinkedIn company page
  `https://www.linkedin.com/company/spenceralexander` and the Maps listing are
  the firm's `sameAs`; the principal's Person node carries
  `https://www.linkedin.com/in/spenceralexanderlawyer`. The footer links
  LinkedIn and the Google reviews page on every page, so any change goes
  through index.html and chrome propagation.
- **Free first call (owner confirmed, 5 Sep 2026).** The first call is free.
  The site says so in the home and contact heroes, the hub hero meta, the
  process steps and every rail card, in the form "Your first call is free,
  and you speak with a lawyer". Keep that wording; do not extend it to a free
  consultation or free advice.
- **Experience wording (owner correction, 5 Sep 2026).** The firm is not ten
  years old; the principal has more than ten years of experience. Every
  experience claim names Spencer, never the firm, for example "Spencer has
  more than ten years of legal experience". Spencer was admitted as a lawyer
  in 2018 (owner, 26 Sep 2026), so no page says he has practised as a lawyer
  for more than ten years; the ten years is legal experience. He is a Law
  Institute of Victoria member, and about.html and its Person schema say both.
- **Entity name.** The firm is "Spencer Alexander Lawyers" everywhere,
  including privacy.html; never "Pty Ltd".
- **Home page film (owner instruction, 5 Sep 2026, placement 6 Sep 2026).**
  The owner's 58 second introduction is the `.film` section, a dark band
  after the practice areas titled "A minute with Spencer Alexander" and
  nothing else: no lead, no rating line, no buttons (the hero above already
  carries them), no meta line, no transcript disclosure. The home page runs
  dark, light, dark, light: hero, proof bar and practice areas, film,
  reviews, how we work on the sunken tone, the principal statement band,
  time limits, insights on the sunken tone, then the call to action. Keep
  that rhythm when adding sections. The film is
  click to play, never autoplay, self hosted in `assets/video/` because the
  owner does not want YouTube. `spencer-alexander-intro-1080.mp4` and the 720p
  version are graded to match the hero portrait up to the end card cut, and
  the end card keeps its true colours. `poster-1920.jpg` is a graded still
  from an engaged moment of the film, never the first frame (the owner found
  the standing start awkward, 6 Sep 2026); the film itself is trimmed by a
  quarter second and fades in from the wine colour so play opens on him
  speaking. (The film was rebuilt on 8 Sep 2026 without a reshoot; see
  "Second enhancement round" below. The captions and end card rules here
  still apply.) `end-card.jpg` the contact card with the QR code and
  `end-card-small.jpg` a phone sized recomposition of it; the script fades
  the right one over the player when playback ends so the code stays on
  screen, and a "Watch again" and call bar appears beneath. The video
  carries native controls in the markup for visitors without script; the
  script removes them and uses the play overlay, then the play event alone
  sets the playing state so a restart from fullscreen, picture in picture
  or a media key never leaves the card over a running film.
  The master's own burned in captions stay exactly as the owner edited them.
  Two attempts to remove them were rejected on 5 and 6 September 2026: a
  crop to 2 to 1 lost too much of the frame, and frame by frame filling left
  captions flashing white where the mask missed them. Never crop them, fill
  them, add a caption track over them, or add a meta line under the heading.
  `preload="none"`
  means no video bytes load until play; the script picks the 720p file on
  handheld or slow connections. A VideoObject JSON-LD block on index.html
  carries the transcript for search and AI answer engines; nothing textual
  sits under the player (the owner removed the visible transcript
  disclosure and the meta line as clutter that does not convert). The copy
  band carries the heading and the player, nothing more. To replace
  the video, run `python3 scripts/prepare-home-video.py <master.mp4> [cut
  seconds]`, then update the duration and
  uploadDate in the schema and the "58 seconds" copy. The spoken line "if you need that expert advice" was flagged to the
  owner as close to a specialist claim and the owner chose to keep it; do not
  reopen it without a new instruction. Never add a second video, an autoplay
  loop, or a review count to this section.
- **Home page details fixed by the 6 Sep 2026 review fleet, keep them.** The
  hero portrait uses a `<picture>` with a 4 by 3 phone crop
  (`assets/principal-portrait-880x660.jpg`) and the caption sits below the
  image on phones, never over the face. The film's play control sits bottom
  left on the dark gradient so it never covers the presenter, and the poster
  is set from `data-poster` by an IntersectionObserver as the band nears, so
  it does not compete with the first paint. Practice card labels are h3s.
  The proof bar's fourth slot states the one business day reply and after
  hours contact rather than repeating the location. Focus rings are a
  3 pixel wine outline on light grounds and brass on every dark ground
  (field-dark, field-wine, topbar, footer), never a box shadow that a
  component can override. Smooth scrolling is wrapped in
  prefers-reduced-motion: no-preference. Home page photographs on the
  practice cards use the 800 by 500 crops. The gate checks JSON-LD blocks
  for duplicate keys.
- **Confirmed firm facts (owner, 5 Sep 2026).** The firm is an active member
  of the Law Institute of Victoria and its liability is limited by the
  Institute's scheme approved under Professional Standards Legislation, cover
  the firm has purchased (Spencer, 28 Sep 2026), so the footer statement stays; the
  first call is free; enquiries are answered within one business day and
  after hours contact is available for urgent matters. Do not add any further
  service promise, and never a specialist claim. The site is in English
  only and offers no translator or interpreter, on Spencer's instruction of
  28 Sep 2026, which replaced his translator line of 26 Sep 2026; see
  "English only" below. The admission year, 2018, and the Law Institute
  membership are on about.html and in every article's author card.

## Second enhancement round, owner request 8 Sep 2026

The owner asked for an honest view of the site, accepted the assessment,
could not reshoot the film and asked for every other enhancement. These
conventions came out of that round.

- **Firm voice: a firm of lawyers with Spencer as its face (owner instruction,
  8 Sep 2026, twice repeated).** The site speaks of "lawyers", "senior
  lawyers" and "exceptional lawyers", never of one lawyer, a sole
  practitioner, or "the principal handling every matter". Spencer is the
  face: the portrait, the film, the About profile, the author of every
  article and the principal who oversees every matter, and quotes in his
  voice are welcome, but nothing may state or imply that he is the only
  lawyer. The h1 is "Exceptional Melbourne lawyers, for when it matters
  most." (the owner's chosen register); a singular headline was tried on
  8 Sep 2026 and rejected the same day. This supersedes the 5 Sep 2026
  caution about "our lawyers": the owner has confirmed the firm has
  lawyers, so the plural is the accurate form. On phones the text block
  comes before the portrait so the promise is on the first screen.
  Confirmed a third time on 9 Nov 2026, after a full site audit flagged the
  plural against the description of the firm in AGENTS.md: "No, the wording
  on the website is to refer to lawyers, not to myself, this is important
  to always remember." So no audit, routine or session flags "lawyers",
  "our lawyers", "senior lawyers" or the h1 as misleading, and none proposes
  wording that refers to Spencer alone as the firm's lawyer; AGENTS.md
  governs how agents work for the firm, and this rule governs the website's
  wording. The gate's "firm voice" check fails any page that calls the firm
  a sole practice or Spencer its only lawyer.
  Fixed forms that carry the voice (9 Sep 2026): the rail card bullet on
  every hub, article and resource page is "Every matter overseen by the
  principal", never a promise of access to him; the proof bar names its
  subject, "Spencer has more than ten years of legal experience"; the home
  description is "Box Hill, Melbourne lawyers for Family Law, Wills and
  Estates and Commercial Law. Free first call with a lawyer, and a fee
  estimate before substantive work." (corrected 28 Sep 2026: a fee is
  disclosed before substantive work, which is what the Uniform Law and the
  rest of the site say); FAQ question one and the About sign
  off say you speak with a lawyer; the founder Person nodes on index.html
  and about.html say "Principal", matching every article author node. Only
  three service promises exist: the free first call, the one business day
  reply and after hours contact for urgent matters. Do not add a fourth.
- **Box Hill first, Melbourne second.** Hub titles and h1s lead with Box
  Hill ("Family Lawyers Box Hill, Melbourne | Spencer Alexander Lawyers", h1
  "Family Lawyers in Box Hill, Melbourne"); the locality sentence on each hub
  names the office, the station and the eastern suburbs; the firm's
  `areaServed` lists Box Hill, Blackburn, Doncaster, Burwood, Balwyn, Surrey
  Hills, Mont Albert and Ringwood alongside Melbourne and Victoria. The wills
  hub title is "Wills & Estates Lawyers Box Hill, Melbourne | Spencer
  Alexander Lawyers" at 71 characters, accepted as within "about 70" so all
  three hubs share one pattern. Do not build suburb doorway pages. Office facts in use: Suite 10, 1 Main Street is
  a short walk from Box Hill station, with parking at Box Hill Central.
- **Article leads answer first.** The `article__lead` is at most 70 words,
  its first sentence answers the H1 question directly, it names any deadline
  the body states, and every fact in it must already be in the body. All 28
  leads were rewritten to this rule on 8 Sep 2026. Enforced by
  check-publish.py ("article lead at most 70 words (site-wide)").
- **Page descriptions 120 to 160 characters on every indexable page**, not
  only articles. Enforced by check-publish.py ("page descriptions 120-160
  chars (site-wide)"); noindex pages are exempt.
- **Contact form** carries one extra field, "Best time for a call back",
  beside the email field; it posts to the same formsubmit address. Labels
  stay to one line at the paired field width, and `.form-row` bottom aligns
  its fields so a wrapped label cannot misalign the inputs.
  `assets/spencer-alexander-lawyers.vcf` is the firm's contact card, linked
  from the film's after bar on phones and from the contact page.
- **Home page film: the office master (owner's second cut, 8 Sep 2026).**
  The film is the owner's second recording, made in the firm's Box Hill
  offices on a locked off camera with no burned in captions. Nothing is
  matted or composited: the presenter and the room are one shot, which is
  the standard the owner set after a matted rebuild of the first cut read as
  fake. `scripts/prepare-home-video.py` takes the master and, in about four
  minutes, replaces the master's own serif cards with the room behind them
  (a clean frame of the same take, or inpainting where the card is on for
  the whole take), applies a light grade only (warmth, a soft vignette, a
  little contrast; never the heavier portrait grade, which turned the room
  pink), overlays lower thirds in Spectral and Libre Franklin with airy
  spacing over a feathered scrim (name card at the start; from 41.6 seconds
  the phone number as the site writes it, "Your first call is free" and the
  web address), fades in from wine, dips to wine before the owner's contact
  card and fades the card in from wine. Overlays on looped images must carry
  shortest=1 and both branches must be 30 fps before concat, or the card
  never appears. The film is 54 seconds; VideoObject duration PT54S,
  uploadDate 2026-09-09, transcript on index.html. The poster is the 14.6
  second frame. No captions are burned into the picture: the owner rejected
  added subtitles on 5 Sep 2026. Since 23 Nov 2026 the player carries a
  caption track that a visitor switches on, as the audit section below sets out. The first cut and its matting pipeline are in git history
  at f106992.
- **Top tier design conventions (8 Sep 2026).** The site is judged against
  the best firm sites in the world, so the component vocabulary is type,
  hairline rules and whitespace: radii are 4 and 6 pixels, no card carries a
  shadow or a hover lift, buttons are flat with a 2 pixel radius, the header
  call button is the outline style so the brass hero button is the one
  emphatic call, the top bar carries hours and email but not the phone
  number, body text is 17 pixels at a 1.6 line height, sections breathe at
  64 to 128 pixels, the reviews band is hairline rules with the rating badge
  and no per card stars, icon chips are not used, every stock photograph
  takes one shared muted grade in CSS, and metric matched font fallbacks are
  declared so the page holds its shape before the webfonts load. The header
  carries a practice menu under each hub link listing its six services
  (anchors to the `svc-` ids on the hub), built from index.html and
  propagated to every page by `scripts/propagate-chrome.py`; longer
  articles open with an "In this article" contents list; every article ends
  with related reading and shows its updated date. Keep new work inside
  this vocabulary.
- **Verification round conventions (9 Sep 2026).** The propagation script
  asserts six services per hub and the gate checks every page's practice
  menus carry them; FAQ schema must equal the visible question and answer
  pairs on every article and hub, not only faq.html; every "as at Month
  YYYY" inside an article must match its currency line; every JSON-LD
  object carrying the #firm @id must agree with the index.html node; the
  FAQ page's visible reviewed date, the FAQPage nodes' dateModified and the
  llms.txt Last updated line must match the sitemap; Open Graph article
  dates must equal the Article schema dates. Article nodes carry @id
  (`<url>#article`), url, isPartOf the website node and wordCount, and
  the insights listing uses the same @ids typed Article. Home title
  "Lawyers in Box Hill, Melbourne | Spencer Alexander Lawyers". Form focus
  is a 3 pixel wine outline, never a box shadow; every id has a 100 pixel
  scroll margin; smooth scrolling applies to `html:focus-within` only;
  the reveal effect never touches first screen content; the phone call
  bar hides while the hero call button is visible (`body.cta-visible`) and
  while the menu is open (`body.menu-open`); a print stylesheet lives in
  site.css; `.mobile-menu a.mobile-menu__call` carries the button colours
  because the menu's link rule outranks `.btn--primary`. Keys: site.css
  v18, styles.css v7, site.js v12.
- **WebP for every inline photograph (9 Sep 2026).** Each in-page
  `<img src="assets/....jpg">` sits inside
  `<picture><source type="image/webp" srcset="assets/....webp"><img ...></picture>`,
  the JPEG staying the canonical file for og:image, the schema image and
  the uniqueness check. After adding a photograph run
  `python3 scripts/make-webp.py` to write the sibling; the gate check
  "every in-page photograph has a WebP sibling" blocks a publish without
  it. The film's poster and end cards stay JPEG (they load through
  script, not through a picture element).

## Third round, owner approval 26 Sep 2026

Spencer approved the website review's recommendations on 26 Sep 2026, apart from
recording each enquiry's source page, making the repository private and
re-dating the early articles, and asked for a list of fixed fees at the low end
of the market. These conventions came out of that round.

- **Enquiry links go to the form.** Every "Send an enquiry" button and link
  points at `/contact#enquiry`, and on contact.html at `#enquiry`. The header,
  menu and footer Contact links stay `/contact`. The template carries the
  anchor, so every new article and page does too.
- **The form takes a phone number or an email.** Neither field is required on
  its own; a few lines in `scripts/site.js` stop a submission that has
  neither. Keep both fields and that check.
- **The design stays as it is (Spencer, 26 Sep 2026): "Make sure the site
  layout, design remains untouched. I believe it looks very good, also the SEO
  and GEO on the site are pretty much as strong as they can possibly be."**
  This round therefore added no new components, styles or layout: every change
  is text, links, schema or behaviour inside the existing components, and
  site.css is unchanged. Proof blocks on the hubs, a portrait in the rail cards,
  quotes on the contact and About pages and a rating strip under article
  bylines were built and then removed on that instruction; do not bring them
  back without his say so. Any later change that would alter how a page looks
  goes to Spencer as a recommendation first.
- **Mid article call prompt.** Every article has one straight after the section
  that states a time limit, or where there is none, where a reader is most
  likely to realise they need help, as well as the closing one.
- **Sources.** Every article ends its body with a Sources line,
  `<p class="article-sources">` in the currency line's own inline style, placed
  before the currency line, naming each Act and the sections or Part its
  statements rely on, linked to the authorised version, and mirrors it in the
  Article schema as `citation` entries of type Legislation. Legislation only,
  never cases, and every provision read in the authorised version first. The
  gate requires it for articles dated from 28 Sep 2026, and every older
  article has carried one since 26 Sep 2026.
  Where an Act is relied on for more than eight provisions, its Sources line names the Act alone, with no
  section list, so no line becomes a wall of numbers: Spencer's condition when he approved Sources lines on
  26 Sep 2026, recorded in DECISIONS.md, written here on 9 Nov 2026 after the playbook's omission of it let
  twelve live lines drift past it, and checked by the gate's "Sources lines name an Act alone past eight
  provisions". The service pages follow the same rule.
- **Fixed fees.** fees.html publishes the firm's fixed fees, set on 26 Sep 2026
  at the low end of what Melbourne firms publish, on Spencer's instruction
  "I want everything to be very affordable. Like on the lowest end of the
  range." Every price is a single figure including GST, as section 48 of the
  Australian Consumer Law requires, with its scope, its assumptions and what
  it excludes, and court, registry and government fees are stated as separate
  and passed on at cost. Only Spencer changes a price. The page is built from
  the privacy page's structure with the article body's own list style, and the
  hub fee notes, the FAQ and the contact page link to it.
- **Maps.** Every map link, the footer address and the contact page's
  directions, opens the firm's own Google listing through the
  `query_place_id` form, never a bare street address pin, which a neighbouring
  firm shares.
- **404.** The 404 page carries the call button, the enquiry button, the three
  hubs and the mobile call bar, and a few lines of script send an address
  typed with a trailing slash to the same address without it.
- **IndexNow.** The key file `25747fcf3f9fd2bc54bf5ee54d16b678.txt` at the site
  root proves the site to Bing and the other IndexNow engines; never delete or
  rename it. After a push that changes pages, `python3 scripts/indexnow.py`
  with their .html paths tells those engines the same day.
- **Firm schema.** The firm's `sameAs` lists the Google listing, the LinkedIn
  company page and the Yellow Pages listing.
- **About.** The articles are described as published under Spencer's name, not
  as written by him each week. About lists no earlier roles, on Spencer's instruction of 28 Sep 2026:
  they are not relevant, because he works at this firm.
- Keys after this round: site.css v18, unchanged, styles.css v7, site.js v13.

## Fourth round, owner request of 28 Sep 2026

Spencer asked for the site to be the strongest it can be for search, AI answers,
conversion, design, layout and content, assessed against a brief he supplied, with
nothing left that would stop an honest yes on each. Six audits ran that day. What
came out of them and is settled:

- **Corrections and fixes publish straight away**, on the same footing as the site
  accuracy and health routine's corrections under Spencer's rules of 24 and 26 Sep
  2026: legal corrections read against the authorised legislation and checked a
  second time, faults in the build such as an unreadable button or a clipped
  header, phone numbers that could not be tapped, claims that were no longer true,
  and wording that contradicted what Spencer had already confirmed. Everything
  else the audits recommended, new pages, copy rewrites, photographs and anything
  that changes how a page looks, goes to Spencer as one preview for his approval.
- **Experience wording** is one form everywhere: more than ten years of legal
  experience, admitted as a lawyer in 2018, member of the Law Institute of
  Victoria, and the two degrees. The author card on every article carries it.
- **The desktop navigation starts at 1100 pixels**, not 960, so the header call
  button is never cut off on a tablet held landscape.
- **Poster.** The film's poster is `assets/video/poster-1920.jpg`, the same 14.6
  second frame exported at full width so it is sharp on high density screens.
- **Prices stay in step.** Wherever a page other than fees.html quotes a fixed
  fee, the figure must be one fees.html carries; the gate's "prices quoted
  elsewhere match fees.html" check fails any other, so a price Spencer changes on
  fees.html must change everywhere it is quoted in the same commit.
- **Lastmod never trails the schema.** The gate fails any page whose sitemap
  lastmod is older than a dateModified in its own schema. Boilerplate such as the
  author card does not move a page's dates; a change to what the page says does.
- **Accessibility fixes that change nothing visible**: on phones a control reached
  by keyboard scrolls clear of the call bar, the top bar and the call bar sit in
  labelled regions, and the enquiry hint is tied to the phone and email fields.
- **Hub hero photographs** offer 800 and 1200 pixel WebP files, so phones take the
  smaller one; `scripts/make-webp.py` writes a WebP for every width in an image's
  srcset. `scripts/propagate-chrome.py` now works in whatever checkout it sits in.
- **Article rail card.** The template's quiet rail card is a generic "Our practice
  areas" card; every article replaces it with its own practice area's card, copied
  from a sibling article in the same area, and the gate's "article rail card
  matches its practice area" check fails an article that keeps the generic one.
- **llms.txt** carries the admission year, the Law Institute membership and
  "published under his name", matching about.html.
- Keys after this round: site.css v19.

## Preview and final round of 28 Sep 2026, published the same day

Spencer asked for a final review so that every category is the best it can be and gave full rein to
implement it: "You have full rein to implement evrything you see fit accordingly". The preview below and
the final round were published to main on 28 Sep 2026; DECISIONS.md records both.

- **Service pages.** Eight `service-*.html` pages, the playbook's cap, built by
  `scripts/build-service-page.py` from content files in `playbooks/service-content/`, which hold the
  words while the script holds the design: head, header, menus, footer, call bar and rail call card
  come from the practice hub, and the body uses only the hubs' own components. To change a page, edit
  its content file and rebuild; never hand edit the page. Each hub service block that has a page ends
  with a "Read more about" link to it, the header practice menus link that page instead of the hub
  anchor, and the hub's OfferCatalog item carries the page's @id and url. The gate's service page
  checks come from `playbooks/service-pages.md`, whose fee rule is replaced: a page quotes the fixed
  fees fees.html carries, in the same figures, and says everything else is estimated in writing.
- **Fees in the chrome.** Fees sits between FAQ and About in the navigation, in the mobile menu and in
  the footer's Firm column as "Fixed fees". The navigation is compact from 1100 to 1279 pixels so the
  header call button always keeps its 24 pixel margin.
- **Prices where people decide.** Each hub hero meta line links its section of the fees page with one
  price, each hub service block ends with its published price, and the family hub's cost question
  replaces what to bring, which the family service pages carry. fees.html sets each price on a
  hairline row, price aligned right, with the hero call buttons, jump links and a closing band.
- **Phones.** The fixed bar offers Call and Enquire side by side; the menu button shows a close mark
  while the menu is open; hub photographs are hidden under 640 pixels so the call to action and the
  urgent strip come first.
- **Quick exit** on the family hub, every Family Law article, the separation checklist and the family
  service pages, leaving for the Bureau of Meteorology site and replacing the page in the history; the
  gate checks it is present. It has no keyboard shortcut, because Escape already closes the menus.
- **Look.** Links inside running text carry a fine underline; the home hero is shorter on laptops so
  its call button sits above the fold; brass text is one step deeper for contrast (`--text-seal` is
  brass 800); resource cards are text cards; the home page shows six reviews; the home hero
  portrait overlay matches About.
- **Enquiries.** The contact form asks, optionally, whether it is safe to email or leave a message,
  in the field `safe_to_contact` whose four answers the auto reply in the bd repository reads, and the
  message is optional. `scripts/site.js` adds the Melbourne date and time to the enquiry's `_subject` on submit, so
  Gmail never groups two enquiries in one thread. Keep the field name and its four answers exactly as
  they are, or change the auto reply's `emailSafe_` in the same change.
- **Paths to a call.** Every fee on fees.html has an id, `fee-<slug>`, and its name links the matching
  service page; faq.html answers carry ids, `q-<slug>`, and a link to one opens it; hub pills link their
  service pages; the commercial hub's urgent strip and a FAQ say what to do the day a statutory demand
  arrives, with an email link for a photo of it.
- **Trust.** The firm node carries the ABN as `taxID`; About links the Register of Lawyers; each hub
  names Melbourne's eastern suburbs.
- **Letters of administration** is always quoted as where there is no will, as fees.html prices it. Since 9 Nov 2026 every page that touches who pays for a grant uses the verified rule 9.01
  wording in the audit round below, and none says the fee for obtaining a grant comes from the estate.
- **Listing read times** on insights.html and index.html must equal each article's own; the gate
  checks it.
- Keys after this round: site.css v21, styles.css v9, site.js v17.

## Spencer's instructions of the evening of 28 Sep 2026

- **His voice is the standard for everything written for the site.** Every article, FAQ answer,
  correction and page is written as the spencer-alexander-voice skill sets out, and AGENTS.md at the
  root carries his writing rules and exemplar for any session without the skill. `scripts/check_style.py`
  is the skill's checker, the same one the bd repository uses; run it on the visible text of anything
  written and fix every failure other than the (Vic) and (Cth) of Act titles and the phone number.
- **Nothing about AI.** "I don't want any comments re AI on the website." No page, article, FAQ,
  schema, llms.txt, feed or contact card mentions AI, artificial intelligence or any AI product, and no
  article is ever about AI. llms.txt keeps its name and its job but no longer says it is for AI systems.
  The gate's "no mention of AI anywhere on the site" check fails any mention.
- **No photo shoots and no new video.** The photographs and the film were assessed that evening: the
  film's titles, colour, loudness at about minus 16 LUFS, fast start and end card QR code, which scans
  to the firm's correct contact card, are right, and every photograph suits its page apart from the
  dying without a will article's, a newspaper chart whose alt text wrongly described a ledger, now a
  family in silhouette on a beach. The handshake, toy house, Lady Justice, motivational sign and office
  laptop spares were deleted so no routine uses them. Never recommend a shoot or a reshoot again.
- **Professional Standards.** The firm is an active Law Institute of Victoria member covered by its
  scheme, which it purchased, so the limitation statement in every footer is correct.
- **ABN.** The firm's main business location is Box Hill 3128, the office address the site uses. The
  public ABN register still showed VIC 3106 on 28 Sep 2026 until Spencer updates it; the site is right.
- **About** lists no earlier roles.
- **Prices, Spencer's instruction of 28 Sep 2026.** A single will is $450 plus GST, $495 in total, and
  wills for a couple $800 plus GST, $880 in total; every other price stayed as it was. fees.html shows
  each price as the total including GST, the prominent figure, with the amount before GST beneath it in
  smaller type, because section 48 of the Australian Consumer Law requires the total to be at least as
  prominent as any part of it. The company set up row states instead that its ASIC fee carries no GST.
  Every other page, the schema, llms.txt and the Business Profile quote the total including GST. The
  gate's "fees page amounts before GST match the totals" check keeps the two figures in step.

- **Prices, Spencer's instruction of 29 Sep 2026.** "I do want somethings like power of attorney and
  medical attorney document to be 450 (excluding gst) 495 total to be charged. The minimum any work should
  be is 1 hour of my time on a fixed fee being 495 including GST. From there, it scales up depending on
  the work involved. I think the rest of the prices should be bumped by 10 percent across the board." So
  the enduring power of attorney and the medical treatment decision maker appointment are each $495, and
  every other price rose by exactly 10 per cent, apart from the two wills prices he set the day before,
  which stay at $495 and $880; the letter of demand, which 10 per cent would have left at $484, is $495.
  Company set up was $1,210 including the ASIC registration fee until 9 Nov 2026, when it became $660 with
  ASIC's fee at cost; see the audit round below. fees.html says no piece of work costs less
  than $495 including GST, and no price, estimate or quote anywhere may go below it.

## English only, Spencer's instruction of 28 Sep 2026

"We are an Australian law firm based in English and should only provide English content / services, so
let's scrap the mandarin or other language considerations." The seven Simplified Chinese pages built on
26 Sep 2026 were never published and have been deleted, with their review notes, and the line "A Mandarin
translator is available" has been removed from every page, the rail card, the contact form and llms.txt.
Every page is `lang="en-AU"`, with no hreflang, no page in another language and no offer of a translator
or interpreter. Never add one without a new instruction from Spencer. The gate's English only check fails
a `zh/` directory, a page in another language, an hreflang link, text in a non Latin script, any mention of Mandarin or Cantonese,
and any offer of a translator or interpreter; a statement of law about translating documents stays allowed. Keys: site.js v17, English only.

## Audit round of 9 Nov 2026, approved by Spencer and published the same day

Spencer asked for a full audit of the site and a fee survey, saw the recommendations, and asked for a final
audit, with every change implemented if it made the key aspects of the site better. The record is `playbooks/audit-2026-11-09/`. What came out of it and is settled:

- **Prices, Spencer's approval of 9 Nov 2026.** A probate application for a straightforward estate is $1,980
  including GST, and letters of administration where there is no will $2,178, each including the fee for
  publishing the notice of intention to apply. The audit proposed passing that fee on at cost, but section 48(7)(a)
  of the Australian Consumer Law counts any known, compulsory charge payable to the firm as part of the single
  price for a consumer service, so it stays inside the fixed fee; a probate filing fee scaled to an estate's value
  is not known in advance and stays separate. Company set up is $660 including GST, with ASIC's registration fee
  passed on at cost, replacing the $1,210 all in price of 29 Sep 2026; company set up is a business service, which
  section 48(1) does not reach, so the separate government fee is permissible there. Two prices are
  new: consent orders for property and parenting together $3,850, and advice and a certificate on a binding
  financial agreement the other party drafted, from $1,100. Every other price is unchanged, the $495 minimum
  stands, and only Spencer changes a price.
- **What an estate pays for a grant.** Rule 9.01 of the Supreme Court's probate rules limits what may be paid
  from an estate for a lawyer's ordinary work in obtaining a grant to the scale in their Appendix, and any
  excess falls on the executor unless the beneficiaries who would bear it agree in writing. No page says the
  grant fee is paid from the estate; the wording in `playbooks/audit-2026-11-09/legal-corrections.md` is the
  form to use.
- **Calls.** Wherever a page said a call tells you "where you stand", it now says a call tells you "plainly
  whether and how we can help". The article and resource rail cards say "a short call tells you plainly whether
  and how we can help", and the rating line is "Rated 5.0 stars on Google", without "by clients", because the
  firm cannot know that every Google reviewer was a client. Under the home page badge it reads "Google rating
  for Spencer Alexander Lawyers".
- **Bylines.** Articles and resources read "Published by Spencer Alexander, Principal", and the FAQ hero
  "Published by Spencer Alexander, Principal", because the routines write and publish without a human reading
  each piece first. If Spencer later reads each article on the day it goes live, he can restore "By".
- **The answer before the photograph.** Every article opens its body with the lead, then the photograph, then
  the contents list. The photograph carries no fetchpriority. `_article-template.html` shows the order.
- **Quick exit on phones** is a slim strip at the very top of the page, above the top bar and the sticky header,
  so it never covers a call or enquiry button; on wider screens it stays at the bottom right.
- **Checklist requests** land on `thank-you-subscribe.html`, a noindex page, and enquiries on `thank-you.html`,
  so the two can be told apart. A printed checklist carries the firm's address and number and not the subscribe
  box.
- **Referrals page.** `referrals.html`, cloned from the privacy page, explains to accountants, planners and
  other advisers how to refer a client. The footer's Firm column links it as "For referrers". It quotes no
  price, and says nothing about payment for referrals.
- **Service pages.** The cap was twelve, raised from eight on Spencer's approval; the four added on 9 Nov 2026
  are powers of attorney, binding financial agreements, debt recovery and shareholder agreements. It is thirteen
  from 24 Nov 2026, as the section on that day's remaining recommendations sets out.
- **The footer** is now copied from index.html by `scripts/propagate-chrome.py` along with the header.
- **Gate.** The currency phrase check is case insensitive, the service page cap was twelve and is now thirteen, fees.html,
  referrals.html and thank-you-subscribe.html are core pages for the dash and specialist checks, and only the
  template's photograph placeholder is exempt from the WebP check.
- Keys after this round: site.css v24, styles.css v9, site.js v18.

## Prices at four out of ten, Spencer's instruction of 16 Nov 2026

"All fixed fee prices must be 4/10 - that is, just very slightly below average (10 percent below the average
price)." The average is the plain mean of the published fees of at least ten to twenty Victorian firms for the same
work, or of as many as publish one, and four out of ten is that average less 10 per cent. Work that is not on
fees.html is priced the same way, by the spencer-alexander-pricing skill. This replaces the low end of the market
rule of 26 Sep 2026 and the 10 per cent rise of 29 Sep 2026.

- **The survey.** `playbooks/fees-2026-11-16/` holds the method, every firm counted with its link, and the firms
  left out and why. A firm counts when it is a law practice with an office in Victoria. Prices are brought to the
  firm's own scope, including GST, with court and government fees removed and the $38 probate notice fee added
  where a firm leaves it out, because the firm's probate and administration fees include it.
- **Rounding**, Spencer's instruction of 16 Nov 2026: each published total including GST is four out of ten rounded
  down to the nearest amount five dollars under a hundred, so a single will at four out of ten of $523.72 is $495,
  and no fee sits above four out of ten. The amount before GST shown beneath it on fees.html is the total divided by
  1.1, to the cent, such as $813.64 plus GST under $895, which the gate's check of the two figures expects.
- **The range**, Spencer's instruction of 16 Nov 2026: no listed fee is under $495 including GST, and listed fees run
  from $495 to $5,000, at four out of ten where they can be, so the highest a listed fee can be is $4,995. The
  enduring power of attorney, the medical treatment decision maker appointment and the letter of demand, which four
  out of ten would put at $295, $295 and $395, stay at $495, and fees.html still says no piece of work costs less.
- **Resurveys.** A price is reset only from a fresh survey read on the day, never from memory or an old survey,
  and only Spencer changes a price. A change touches fees.html, its OfferCatalog, every page and service content
  file that quotes it, llms.txt and feed.xml in one commit, with the page dates and sitemap lastmod moved. The
  Google Business Profile's services quote the same totals, in the price field and in the description, so a
  change is made there too, through Chrome on the Mac mini once Spencer says yes; a service that covers work at
  more than one price shows From before the lowest published fee it covers, as Probate and letters of
  administration shows From before the probate application fee.

## Audit round of 23 Nov 2026, released on 24 Nov 2026

Spencer asked for a full audit and for the fees that changed in the release of 16 Nov 2026 to go back to the amounts
published immediately before it. The work was done on the branch
`claude/affectionate-einstein-xytjjz` and went to main on 24 Nov 2026 as commit 7766814, on his word. The record is
`playbooks/audit-2026-11-23/`, and the parts of it that are about the business are in the private business development
repository at `audits/2026-11-23/`, because this repository is public. Nothing about enquiries, calls, matters or
income is ever written into this repository, in a record, a commit message or a comment. These are the
conventions.

- **One fee source.** `playbooks/fees.json` holds each fee once: its total including GST, whether it is a from price,
  its scope and the phrases that identify it in a sentence. Never type or edit a price on a page. To change one, edit
  the source, run `python3 scripts/fees.py apply`, read the diff and run the gate. apply regenerates the rows, the at a
  glance list, the four prices in the hero, the charges table and the OfferCatalog on fees.html, rewrites every
  sentence, meta description and JSON-LD string that quotes the fee, llms.txt, feed.xml and the service content files,
  rebuilds the service pages and moves the dates of the pages it changed, to today in Melbourne unless a day is given.
  It works every file out before it writes any, and it stops, writing nothing, where one figure stands for two fees
  that have come to differ, so that sentence is reworded by hand, where the pages and the record of sentences differ,
  where a total is not a whole number of dollars from the $495 minimum to the $4,995 ceiling, which are `minimum` and
  `maximum` in the source, where a price has been typed into a scope, a note or a label in the source, and where the
  charges' first day has not yet come. No dollar sign is written in the source outside the label of a court charge's
  band, which states the thresholds listed there. A from price is said with from, or starts at, right before its
  figure. A fee that changes between a fixed price and a from price fails the check until each sentence that quotes
  it the old way has been reworded, and snapshot then records the sentences and the change together. A new fee needs
  its row added to fees.html by hand, as an empty `<div class="fee" id="fee-its-id"></div>`, before apply fills it.
  To retire a fee, take out the sentences that quote it and run snapshot first, and only then take the fee and its
  row out, because the check cannot read a record that names a fee the source no longer has.
  A page that states a minimum other than the source's fails the check too, after apply has written the pages, so
  the sentences that state it are reworded and recorded last. Every price in a page's markup must be the total of
  the fee its Offer is named for, read as markup, whatever the order or spacing of its keys. A figure is written as $1,234
  and nowhere else: the check refuses one split by a tag, written with AUD or as a character reference, or placed in
  the script, the contact card or the film's caption file. It cannot read a figure written in words or with no
  dollar sign, so none is written that way. apply is for a change meant to stand: a price tried and changed back
  through apply leaves its pages dated the day of the trial, so a trial that was never published is dropped with
  `git checkout`. `python3 scripts/fees.py where` lists every place each fee is quoted.
- **Every sentence that quotes a figure is on record.** `playbooks/fees-renditions.json` holds each such sentence with
  its figures replaced by the fee or charge each belongs to. `python3 scripts/fees.py check`, which the gate runs, fails
  when a sentence that quotes a figure is new, has changed or has gone, and prints it with each figure beside the fee
  it was tied to. Read each against the source, and when every one is right run `python3 scripts/fees.py snapshot` and
  commit the record. A new article or answer that quotes a fee needs this step, and so does a reworded sentence. A
  sentence on record keeps the tie the record gives each of its figures, whatever the amounts become, so two fees that
  come to share an amount are never confused, the whole earlier schedule applies cleanly, and a change of price
  through apply needs no new snapshot. Where a sentence gives one figure for two fees, the record says so, and each
  fee otherwise has its own figure: no sentence says one fee is the same as another. The words that tell a reader
  which fee a figure belongs to are often outside its sentence, so the record holds every sentence with the paragraph
  it stands in and the heading or question above it, amounts apart, and a change to any of the three is read again
  like a change to the sentence. A change to a heading therefore reports every fee sentence under it, which is right.
  The record is written by snapshot and never by hand, because a tie changed by hand between two fees
  at the same amount cannot be told from a true one. In a merge, take one side's record whole and run the check,
  which then reports each sentence that differs from the pages. The record is what catches two fees' figures swapped inside one sentence, a court charge that is right for another
  court, and a worked total that no longer adds up. A dollar figure that is no fee or charge, such as a statutory
  threshold or an amount in an example, is added to `other_amounts` in the source in the same commit.
- **Six fees restored, fourteen held.** The release of 16 Nov 2026 raised six fees and lowered fourteen. On Spencer's
  instruction of 23 Nov 2026 the six that rose are back at the amounts fees.html carried at commit 759a5e9, live from
  9 Nov 2026 to 16 Nov 2026: probate application $1,980, letters of administration $2,178, wills for a couple $880,
  consent orders for an agreed property settlement $3,025, consent orders for property and parenting together $3,850
  and advice on a binding financial agreement the other party drafted from $1,100. The four out of ten rule above does
  not apply to those six: no routine, skill or session raises them to four out of ten, and the Growth desk's monthly
  recheck leaves them alone, until Spencer says otherwise. The fourteen that fell on 16 Nov 2026 stay at their four
  out of ten amounts until he decides whether any returns to its earlier amount. The whole earlier schedule is a list
  of totals in `playbooks/audit-2026-11-23/fees-full-earlier-schedule.json`, and `python3 scripts/fees.py use` with
  that file applies it. The Firm Register's Fees tab was copied from the new fees page on the day of release. The
  Business Profile's services keep the amounts of 16 Nov 2026 until they are changed through Chrome on the Mac mini,
  once he says yes.
- **What the courts and ASIC charge.** The fees page carries a table of the Supreme Court's probate filing fee by the
  gross value of the assets in Victoria, the notice fee, the Federal Circuit and Family Court's divorce and consent
  orders filing fees and ASIC's company registration fee, and the probate, divorce, property, parenting and company
  pages quote the charge that applies. They live in `playbooks/fees.json` under `charges`, with the day they were read
  and `valid_to`, the last day they are current. They are not the firm's prices, and they are set by regulation. The
  gate shows a notice from three weeks before `valid_to` and fails a fortnight after it. In June each year the Tuesday
  site accuracy and health routine reads each body's schedule for the year that follows, and at the first run on or
  after the day the new amounts take effect it updates the amounts, `valid_from`, `valid_to` and `read`, replaces the
  label and address of any source named by its year, runs `scripts/fees.py apply` with the date and publishes it as a
  correction, with the sources in DECISIONS.md. apply refuses amounts whose first day has not yet come, and the check
  fails a source whose label names another year. A sentence that quotes a charge and dates it gives the day in
  `valid_from`, which the check enforces and apply moves. apply does not rewrite a band's thresholds, so a change to
  where a band begins is reworded by hand. This replaces the earlier caution against quoting figures that index each
  year, for these charges only, because they are now dated, sourced and checked.
- **Every price carries its date.** One sentence does it: These are the fees of Spencer Alexander Lawyers in Box Hill,
  Victoria, in Australian dollars, as at the day, published by Spencer Alexander, Principal, at
  spenceralexander.com.au/fees. It opens the lead of fees.html, where the at a glance band repeats the day, a WebPage
  node carries it as dateModified and the sitemap agrees. The page builder opens every service page's fee note that
  quotes a price with it, and in every answer on a service page that quotes one of the firm's fees it puts the
  sentence straight after the last of those fees, in the page and in its markup, with the page's own date. An answer
  therefore gives the firm's fees first and any court or ASIC charge after them, and the builder stops where a charge
  comes first, because the sentence must not be read as covering the charge. None of that is typed in a content
  file. On the hubs and the FAQ page the answers to the questions about cost end with the same sentence, typed once
  as plain words with no link or time element so that the page and its markup stay word for word the same, and stamp
  and apply move its day with the page. Those answers are listed by page and question under `dated_answers` in the
  fee source, so a question that is reworded takes the list with it in the same commit. The fee check fails a listed
  answer that does not end with the sentence, a listed question that is no longer on its page, any other answer to a
  question that begins How much and quotes a fee without it, a copy that is not word for word, and a page whose fee
  sentences give different days or a day later than the page's own. Paragraphs in articles, on the hubs and elsewhere that mention
  a fee in passing do not carry it. The
  reason is what the answer engines showed on 23 Nov 2026: two of them quoted a probate price the site had not
  carried since 9 Nov 2026, one gave a Victorian fee in American dollars, and nothing in the passage they lifted
  said whose price it was, in what currency or how current.
- **Dates.** apply and stamp refuse a day that is not real, has not yet come or is in a month that has passed, and
  both refuse a day earlier than the latest a page carries, in its markup, its fee sentences or the sitemap, because
  a date never moves backwards. A page's currency line says when its
  law was read, and the gate now ties it to dateModified on every article, checklist and service page, so apply and
  stamp refuse to date a page into a month other than the one its currency line names unless `--law-read` is given.
  Give it only when the law on those pages has been read again, and never give a day in an earlier month to get
  past it. So a change of price made in a later month than the pages that quote it were last read costs that reading
  as well. A practice hub is the one exception, because the Monday article routine adds a link to a hub every week
  without reading its law: a hub's closing line gives the day it was updated and the month its law was read as two
  statements, stamp and apply move the day and leave the month, and the month moves only when the hub's law has been
  read again and the hub is dated by name with stamp and `--law-read`. `--law-read` on apply, or on stamp with
  `--since`, speaks only for the pages the stop named, which never include a hub. The gate holds the day in the closing line to the hub's FAQPage date and
  the sitemap, and the month to no later than that day. The FAQ page's Last reviewed line moves with any change to
  the page, as it always has. A stop that wrote nothing exits 2, and apply exits 1 when it wrote the pages and the
  check that follows reports something left to do by hand. `python3 scripts/fees.py stamp YYYY-MM-DD --since REF`
  moves the dates of the pages whose own words changed since a git ref, and leaves alone a page that differs only in
  its header, footer, rail cards, version keys or dates.
- **Service pages are what their content files build.** The fee check builds each one afresh and fails a page that
  differs, so a page edited by hand, or left behind by a change to its hub or to the builder, cannot be published.
- **Passages that stand alone.** A sentence an answer engine is likely to lift names its country, its court or its Act
  inside the sentence, because engines filled each gap wrongly at least once on 23 Nov 2026, with British law for a
  statutory demand and American dollars for a Victorian fee. The statutory demand statements name the Corporations Act
  2001 (Cth), the divorce and property time limits the Family Law Act 1975 (Cth), the wills hub Victoria and the
  probate pages the Supreme Court of Victoria. Every urgent strip on a service page opens with the name of its Act,
  and each answer on the divorce page names the Federal Circuit and Family Court of Australia the first time it
  mentions the Court. New pages and articles follow the same habit, adding a name the page already states elsewhere
  and never a new statement of law.
- **In brief.** The In brief block on every service page ends with one line: Published by Spencer Alexander,
  Principal, the day the page was updated, and after the word Legislation the Acts, Regulations and Rules the block
  cites. The label is Legislation and not Sources because a block can also state general law or practice. The page builder
  writes it from the page's date and from `sources` under `brief` in the content file, and stops if a name there is
  not in the page's own Sources line. Whenever a statement in a page's In brief block is added or changed, set
  `brief.sources` from the claims register row for that statement, naming legislation only. The reason is the
  acceptance test for answer engines: a summary lifted by itself must carry its jurisdiction, scope, exceptions,
  author, date and source.
- **Fees page.** The hero carries four prices above its two buttons, so a price is on the first screen of a short
  phone, and a band beneath it lists every fee at a glance, one short row each, with per person or per party where the
  fee is charged that way. A note under a row belongs to that row: the Supreme Court's separate filing fee under the
  probate application, and under each estate plan what its documents come to bought separately, a figure derived in
  the fee source. All of it is generated or checked, and none is edited by hand.
- **Enquiry form.** Once a valid enquiry is on its way the button reads Sending your enquiry and a second press does
  nothing, so one enquiry sends one message. If the send has not finished after twenty seconds the button frees itself
  and a line gives the telephone number. The lasting error is tied to the phone and email fields while it shows. Keep
  all three when the form changes.
- **Family law pages** say beside their closing call buttons that the enquiry form lets a visitor say it is not safe
  to email or leave a message, and that we reply only in the way they tell us is safe. It is the contact page's own
  promise and no new one. The contact page carries the Quick exit, because it is where a family law visitor types a
  name and a number. The family hub's urgent strip names 000 and 1800RESPECT on 1800 737 732 as numbers that can be
  tapped.
- **Reply time.** The rail card on every hub, service page, article and checklist, and the closing band of the fees
  page, say that enquiries are answered within one business day, the home page's own sentence. It is one of the three
  service promises and no fourth.
- **Keyboard.** The page carries a scroll padding of 100 pixels, 134 on a phone where the Quick exit strip shows, in
  place of scroll margins on some elements, so a control reached with Tab or with Shift and Tab never sits under the
  sticky header. Focus entering a block that has yet to fade in shows it at once, and a call bar control that takes
  focus comes back into view.
- **Wordmarks.** Below 400 pixels the header and footer wordmarks scale with the screen, so the menu button stays
  inside the gutter and the footer wordmark is not cut off. The word Lawyers under the header wordmark is brass 800.
- **Home hero.** One line under the rating says fixed fees are published in full and gives two of them, a single will
  and a straightforward probate application, each linking its row on the fees page. Its figures come from the fee
  source like every other. From 768 to 900 pixels the hero sets its text beside the portrait, with the heading sized
  to fall in three lines.
- **Phones.** The fixed call bar stays until the hero's call button is wholly on screen. The paragraphs a reader
  decides by, being the service blocks, the fee note and the time limit cards on the home page, are 16 pixels on
  phones; notes, sources and captions stay at 14.
- **Desktops.** From 1100 pixels the running text, the In brief summary and the answers on hubs, service pages and the
  FAQ page keep to a measure of 40rem, about 62 to 84 characters a line, where the text ran to 92 and the answers to
  123. The measure is set in rem, because a first rule in ch was wider than the column and did nothing. The fee note
  is 16 pixels at every size and keeps the same measure, where it was 14 pixels and ran to about 115 characters.
- **Hubs.** Each practice hub ends its questions with a Sources line and a closing line that says who published the
  page, when it was updated and the month its law was read, in the service pages' form. Each hub's In brief block
  ends with the line the service pages' summaries end with, written in the page itself, and the legislation it
  names is taken only from the hub's own Sources line and only for the statements in the block. stamp moves its day
  with the page. The Monday article routine
  never types a date on a hub: once its link is added it runs `python3 scripts/fees.py stamp` with the day and the
  hub's file name, which moves the day and leaves the month, as Dates above sets out.
- **Film captions.** The home page film carries a caption track, `assets/video/spencer-alexander-intro.en.vtt`, which a
  visitor switches on in the player's own controls. Nothing is burned into the picture and nothing shows unless it is
  switched on, so the film looks as it did. The words are the transcript in the page's schema, and the timings were
  taken from the film's own sound. Speech in a video without captions fails a level A accessibility rule, which is why
  the track exists. If the film is ever replaced, the captions are made again from the new sound.
- **Release.** Released on 24 Nov 2026 as one commit on main, 7766814, by the steps in
  `playbooks/audit-2026-11-23/README.md`. To undo it, revert the commit that recorded the release and then 7766814,
  which `git revert --no-edit` does in one command when given both in that order. Left for Spencer's word after the
  release: the Business Profile's prices, and bringing the scoreboard change into main of the business development
  repository.
- Keys after this round: site.css v25, styles.css v9, site.js v19.

## Review of 24 Nov 2026, after the release

On 24 Nov 2026 Spencer said the core of the brief is that every criterion is at the highest standard it can reach, and
then implemented. Four assessors looked at the live site itself for design, conversion, search and answer engines, and
the writing, each returning specific changes with evidence. What stood up was built, tested and published the same day
as one commit. These are the conventions that came out of it.

- **The side rail on laptops.** On a window too short to hold both rail cards, the call card alone rides beneath the
  header and the second card rests at the foot of the column, so nothing that rides is cut by the fold. The rules turn
  on the window's height, in `styles/site.css` under Review of 24 Nov 2026, and a few lines at the end of
  `scripts/site.js` set the space kept under the call card. Windows tall enough for both cards keep them together.
- **Page headings keep Box Hill together.** The h1 of each hub, each service page and the contact page wraps the two
  words in `<span class="nowrap">`. The hubs and the contact page carry it in the page, and the page builder adds it
  to a service page's h1, so the content files stay as they are. On phones the page heading is 2.2rem.
- **The eyebrow that repeats the breadcrumb** carries the class `eyebrow-light--repeat` and is left out on phones, on
  the hubs, the service pages, the fees page, the contact page and the insights page. An eyebrow that says something
  the breadcrumb does not keeps the plain class.
- **Closing bands say how soon an enquiry is answered.** Under the two buttons, in `cta__meta`: Enquiries are answered
  within one business day, with the free first call before it where the band's own lead does not say so. It is in
  `_article-template.html`, in the page builder and in the pages. It is the same on every page, like the rail card,
  so the page reader in `scripts/fees.py` skips it and it never moves a page's date.
- **The paragraphs a reader decides by are 16 pixels at every width**: service descriptions, the steps on the hubs,
  the fee note and the time limit cards. Question rows on hubs and service pages keep the FAQ page's width of 812
  pixels and answer to the pointer, and a related list with an odd number of links ends on one full row.
- **The enquiry form.** Its opening line says a lawyer replies within one business day, in the way the visitor says
  is safe, and gives the number to tap. The Enter key moves to the next field and never sends the form, a phone number
  that is too short gets one plain sentence, and on the contact page the bar's Enquire button steps aside while the
  form is on screen. These join the three behaviours of 23 Nov 2026, the sending label, the lock against a second
  press and the lasting error, and all are kept when the form changes. Both thank you pages carry the Quick exit.
- **Emergency numbers can be tapped wherever a family page names them**, and the two urgent strips on family pages
  say that urgent calls are taken after hours, which is one of the three service promises and no new one.
- **Referrals.** The referrals page hero offers Email a referral, which opens an email with the details to give
  already set out, and Call. It still quotes no price and says nothing about payment for referrals.
- **Titles and names.** A service page's title may lead with the word clients search under while the h1 keeps the
  service's own, as the parenting page does with custody and the financial agreements page with prenup. The habit of
  23 Nov 2026 of naming the Act, the court or the State inside a sentence likely to be lifted now reaches the home
  page's time limit cards and the answers on the FAQ page, the hubs and the service pages. Each name added is one the
  page's own Sources line or the matching page already carries, and no statement of law was added.
- **New articles are linked from the pages that discuss their subject**, by the Monday routine, wrapping words those
  pages already carry. `playbooks/article.md` has the step.
- **The fee is named Shareholder agreement** everywhere, with its id unchanged.
- **Left for Spencer**, because each is his wording, a fee's terms or a statement of law: the scope of wills with
  testamentary trusts for a couple, which says the same things cost more as for one person; when an enduring power of
  attorney starts, which the wills hub says two ways; the FAQ sentence that a straightforward estate is commonly
  finalised within six to 12 months; and the About page's sentence on his years in law. The FAQ page's Sources line
  stays queued for the Tuesday routine, which reads each answer against its Act first.
- Keys after this review: site.css v26, styles.css v9, site.js v20.

## Remaining recommendations of 24 Nov 2026, built on Spencer's word

The review of that morning left four points of wording for Spencer and named what sat above it: his portrait on the
service pages, a thirteenth service page, a booking link, the Business Profile, reviews and three months of counts.
That afternoon he said: "can you implement every single change you recommended within your ability", apart from the
Business Profile, which needs his Mac mini. What was within a session's ability was built and published the same day.
These are the conventions that came out of it.

- **The principal beside the buttons on service pages.** Every service page's hero carries, after its two buttons,
  his small portrait with the words Spencer Alexander and Principal, overseeing every matter. The page builder writes
  it, so no content file carries it, and it is the same on every page, so the page reader in `scripts/fees.py` skips
  it and it never moves a page's date. On phones it sits on a line of its own under the buttons. This is the say so
  the rule of 26 Sep 2026 asked for, and it reaches the service pages only: the hubs, the articles and the rail cards
  stay as they were, and no other portrait, proof block or rating strip is added without his word.
- **Thirteen service pages.** `service-intervention-orders.html` is the page for the family hub's block on family
  violence and intervention orders, so every family service except child support and spousal maintenance has one.
  The cap is thirteen, and only Spencer raises it. The page quotes no fee, because that work is charged on a written
  estimate, and its statements of law follow the Family Violence Protection Act 2008 (Vic) as read that day in
  version 071, which carries the changes of 10 November 2026. The intervention orders article links it, as do the
  hub's block, its OfferCatalog and the practice menu on every page.
- **How long an estate takes.** The site says a straightforward or typical estate takes nine to 12 months, which is
  the range State Trustees publishes for Victoria and the only public figure that could be read. It was six to 12
  months, which nothing supported. It is a statement of practice, no Act sets it, and no page promises it.
- **When an enduring power of attorney starts** is said one way everywhere: from the day it is made unless the
  document says otherwise, effective for each attorney only once they have signed a witnessed acceptance, with a later
  time, circumstance or occasion open to the person making it.
- **Experience wording** on the About page now uses the one form the rest of the site uses, more than ten years of
  legal experience.
- **A booking link is still Spencer's.** The Firm Register's Settings row for it was blank on 24 Nov 2026, so there is
  nothing to link. When he creates one and says so, it goes beside the enquiry button and the privacy page says where
  it leads.
- Keys after this round: site.css v27, styles.css v9, site.js v20.

## Permission prompts (owner wants zero — see DECISIONS.md 2026-08-06)

The owner has asked that runs never require their input. Two facts every run
must know:

- A run **cannot** write `.claude/settings.json` or otherwise grant itself
  permissions — the Auto Mode classifier hard-blocks it. Do not retry or work
  around it. The owner has activated the allowlist as `.claude/settings.json`,
  and the older staged copy was removed on 28 Sep 2026. Never edit or weaken
  it without owner instruction.
- If a run is blocked waiting on a permission the owner has not granted,
  proceed with whatever else is possible; if publishing itself is blocked,
  stop without degrading and tell the owner exactly which approval was missing
  (per the standing notify-on-every-run rule).

## Environment note

As of 4 Aug 2026 the GitHub API **is** available to automated sessions via the
GitHub MCP tools (earlier notes saying it was disabled are stale). `git push`
over the git proxy also works. Publishing is nonetheless direct-push to `main`
by owner instruction — see "Other publishing conventions" and DECISIONS.md.
Photos pasted into the chat UI arrive view-only, not as files: new images must
reach the repo via GitHub (web upload or a local clone) or the owner's Google
Drive, never via chat. The Drive path (proven 1 Sep 2026 with the new
principal portrait): the owner uploads the photo to Drive; a session holding
the Drive connector can download files under 10 MB with
`download_file_content`. For larger files, ask the owner to set the file to
"Anyone with the link", then fetch
`https://drive.google.com/uc?export=download&id=<fileId>` directly
(drive.google.com egress works). Remind the owner to set the file back to
Restricted afterwards. Gmail attachments are not downloadable; do not promise
that route.

Egress (last verified 4 Aug 2026): `images.unsplash.com`, `unsplash.com`,
Wikimedia and `live.staticflickr.com` are reachable; `pixabay.com`,
`pexels.com` and `openverse.org` still 403. Australian legislation and
court/government sites remain blocked — verify legal specifics via search
restricted to official domains and stay conservative.
