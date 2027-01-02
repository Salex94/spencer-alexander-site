# Decisions

What was decided about this website, when and why, newest first. `CLAUDE.md` holds the rules that followed, and wins where the
two differ. A conversation is lost with its session and this file is not, so a new instruction from Spencer is written here, with
the date and his own words, in the same change that carries it out.

Entries before December 2026 describe a site that no longer exists. They stand in this file's history, at
`git show e17d327:DECISIONS.md`, and word for word in the firm's private repository. They are history and never instructions. The
notes of the design of 26 December 2026 that an entry below calls `playbooks/redesign-2026-12` are there as well.

---

## 2027-01-02, midday: The headline is never seen before the end of the film

Late in the morning of 2 January 2027 Spencer called the site "genuinely great" and "easily the best version so far", and named one fault in the
film. "When it starts playing on any device, for a brief moment at the start, the end/hero line "a lifes work can turn on a word" appears for
like a brief second, 2-3 seconds into the video itself, when it's not supposed to be there until the end, it looks like an obvious bug / error
with the video." And then: "Change nothing else about the site or the video though, the rest is great, just fix that one bug." So only the script
that plays the film has changed, and what the film shows, what it says and how long it takes are what they were.

**The cause.** The headline belongs to the page, and the page's own styles raise it above the city three and a half seconds in, as the opening
ends, so that a visitor who has no film is never left without it. The film is meant to have begun by then. Where its footage took a little longer
to arrive, the page put the headline up on purpose, let it stand and then took it away for the film, which was wrong. And where the phone or the
computer was busy at that moment, as many are while a page is still loading, the styles brought it up at full strength for an instant before the
film could take its place. Both were made to happen here with the script then live, in the engine Safari uses and in Chrome. On a real Mac, iPad
or iPhone there is probably a third way, which would show it every time and for just under a second. The styles' own fade was still on the
headline while the film held it out of sight, and there the system draws such fades and lets the one that begins later win. The tests of the days
before had looked at the film from its first second on, and never asked what had been seen just before it.

**What was done.** From the moment a film is on its way the headline is held back on the element itself, where no style and no browser can bring
it up, and it is let go as the film ends. Where the footage is late the lit city stands with no words on it, with the firm's name, the number and
both buttons where they always are, and the film begins the moment it can, which is also sooner than it did. The headline stands before the film
only where no film can come, on a phone held sideways, where the footage breaks off on the way, and where none has come ten seconds after the
page opened. Then it has the same eight and a half seconds to itself as at the end of the film, and is never taken away after a moment. Whoever
scrolls on, opens the menu or turns to another page before the film has begun, and then comes back, meets the film and not the headline for a
moment.

**How it was tested.** In Chrome the front page was met in fifty one ways, on lines and machines of every kind, and by sixty made up visitors who
scroll, turn the phone, open the menu, print or look at another page at any moment of the first twelve seconds, and the headline was watched at
every picture. In the engine Safari uses it was opened in forty five ways, as an iPhone, an iPad and a Mac, with the battery being saved, the
page kept busy and the line slow, silent or broken. In none of them did the headline come up and go again after a moment, which is what he saw.
The film itself is, picture for picture, the one he approved. The publishing check has a new rule for this, and refuses each of seventeen ways of
undoing it.

**What could not be tried.** No real iPhone, iPad, Mac or Android phone was at hand.

## 2027-01-02, after midnight: The film on phones, and a banking hall for Commercial Law

Near midnight on 1 January 2027 Spencer wrote: "The video is very good, pretty much perfect. It works on desktop, but for some reason it is not
playing when I open it on my phone." He had seen a second thing there as well. The picture for Commercial Law, which comes straight beneath the
film on a phone, "has the cloudy red sky background", which "doubles up with the cloudy red sky section of the top of the homepage". He added
"leave the video itself, it's perfect, and everything else with the site looks good so far". So the words, the story, the look, the pace and the
footage of the film are what they were, and nothing on the site has changed but these two things.

**Why the film did not play.** Two causes were found. Each was made to happen here, and the script then live failed in both. Which of them it was
on his phone is not known, and no real phone was at hand to try. Safari on an iPhone that is saving its battery refuses every film that nobody
has touched, a silent one as well, and the script took the first refusal for the end of the matter. Chrome on an Android phone names a line by
how long an answer takes. GitHub keeps our files near the visitor for only ten minutes after somebody has asked for them, so the first visitor in
a quiet hour waits about three tenths of a second for each one. Chrome may then call a good line 3g, and the script did not fetch the footage on
such a line.

**What was done.** Where Safari refuses the film because it is saving power, the same footage is now taken out of its own file and painted on the
page, picture by picture, in step with the same words, so it is the same film. On a real iPhone its colours may differ a little, which nobody has
yet seen. Should the painting ever fail on a particular iPhone, the city stands there and the visitor's first touch starts the ordinary film.
Only a line that Chrome calls 2g holds the film back. On any other slow line the film waits until the rest of its footage will come in time,
which was measured on each of the six files, so that it does not begin only to stop again and again. Someone who has chosen that films shall not
start by themselves, or who asks for less motion or less data, still sees the city and the headline, because that is their own choice.

**What else the readers of this work found on phones, nearly all of it mended.** In Safari a phone turned on its side and back kept the styles of
its other shape, so the film did not return and the city stood too short. The cause lies in Safari itself, which weighs the styles again only
when it lays the whole page out, so the page is now laid out once more before the film's stage is put up again. A phone that was opened on its
side never had the film, and now has it once it is turned. A phone turned while the page was still loading kept the footage of the other shape. A
line that fell silent for more than three seconds, as in a lift or a tunnel, ended the film for good, and now the city comes back and the film
returns by itself. A phone that says it can play one form of the footage and then cannot is given the next, and a request that fails is made
again. An app that would open a film over the whole of its screen is given the painted one. And where the footage was late, the city stood for
six seconds before the film began, which to a visitor looks just like a film that does not play. There the headline now rises a second sooner,
and the film follows once it has stood for three seconds. Where a phone shows two apps at once and its text is twice the size, too little of the
top of the page is ever in view, so the film waits and the city stands. That is so rare that it was left alone.

**A flicker as the film began.** One reader recorded the first seconds again and again in the engine Safari uses, and in a good many openings a
band of plain burgundy stood across the phone for a moment, or the match came twice. The live site did the same. Two faults lay behind it. In
Safari from version 26.2 an animation that has been held may start from a moment long past when it is let go, so the film leapt ahead by three
seconds and was put back, and the lights of the city never went down. Every movement of the film is now told when it began. And a busy phone
showed the first picture of the footage before the footage moved, took it away and showed it again, so the footage now stands still until it is
seen to move. With both mended, twenty four openings out of twenty four were clean, half of them painted, and nine out of twelve recorded beside
them with the script then live were not.

**The picture for Commercial Law.** It is now the gilded ceiling of the old banking hall on Collins Street, in the same wine and gold, with one
column in the middle where the heading stands. The three practice areas show a banking hall, a library and the front of a house, and no two
pictures that follow one another show the same scene. It was found on 31 December among photographs of Collins Street that the firm has the right
to use, and was chosen over what four further searches brought. The heading over it reads at better than six to one against the brightest single
point behind it, and at more than seven to one on nearly every screen. Its photographer, Caroline Jones, is credited on the privacy page, as the
licence asks.

**How it was tried.** No real phone was at hand. In the engine Safari uses, under the rules of an iPhone and in a few cases of an iPad or a Mac,
the front page was opened in thirty nine different ways, most of them with the battery being saved. The film was watched there from its first
match to its end and into its second showing, and it was never more than about a tenth of a second from its words. The phone was turned, locked,
scrolled away from, covered by the menu, and left and come back to. Its line was cut, slowed, silenced and refused, and its decoder was taken
away, made to fail, and made to behave as those of older iPhones do. In Chrome the film was held still at sixty three moments on a computer and
at the same ones on a phone, and it was the film then live, picture for picture. A weak line was broken there in six ways while the film played,
and the film came back every time. Four independent readers went over the finished copy, and each of their lists was tested by another. What they
found was mended, and every one of these trials was run again on the version that was published. The tests stand in the firm's private
repository, in `audits/2026-12-31/phone`.

**On his own phone.** That morning Spencer answered that the film plays on his phone now. He was not asked which phone it is. So which of the
two causes had been his, and whether he saw the ordinary film or the painted one, is still not known, and the painted one still counts as unseen
on a real iPhone.

## 2027-01-01, late at night: An opening that fills the screen, a slightly quicker film, and nothing near black

Spencer watched the site as it stood that afternoon and wrote: "The site is very very good, good job. It's almost there, jsut a couple of
things." He liked all of the film and found that "it feels maybe just slightly slow". He asked for it to be measured against the film he admires,
and then for a decision on whether "the speed needs to be adjusted or it's best as currently is". The one part he did not love was the very
start, where "the name is in a box with the city", which "does look cool", "but the outside looks plain red and looks a bit underwhelming for the
intro, it is also a little slow so you don't know if it's going to transition straight into the film". It "just needs to not have the empty plain
red on the sides at the start and look more elegant as an opening, with the focus on the name of the firm though, like it is". And parts of the
site were too dark: "the burgundy and some of the photos need to be a bit lighter", "the footer is a very very dark red", and it needed to be "a
bit brighter, not overly bright". He then made that narrower. It was to be "just the very overly dark sections and the overly dark images",
because "the cream backgrounds for instance" are "the perfect colour".

**The opening fills the screen.** More than half of the old one was plain colour while the name was being read, hardly anything moved, it stood
still for a second and a half, and its best picture, the whole city, came last and for a moment. Three new ones were built and tried over the
real page. In the first the gold window brought a softened city into focus, which looked like a picture that had not finished loading. In the
second the view drew back out of the letters of the name, which is the other film's own idea and means little to a visitor who does not know the
firm yet. The third was kept. The first thing seen is Melbourne at night, sharp from edge to edge, with the tops of its towers standing in the
clouds. The view comes down and draws back, and the whole lit city rises into it. The gold window and the firm's name are as he liked them, and
open in the middle of that. The name is whole after about a second, the view goes through the window at 2.4 seconds in place of 3.5, the lights
of the city go out as the name settles at the head of the page, and the match is struck in the same breath. The sides of the window run down to
the roofs and the city closes it, so the firm's name still stands in a box with the city, and nothing beside the box is plain. This opening also
began out of focus until a second reader tried it on slower lines and with a fresh eye, and found that it too looked unfinished for its first
half second. So a softened copy of the photograph is now seen only by a visitor whose photograph is still on its way, and the photograph comes up
out of it as it arrives.

**The film is about a tenth shorter, and its words are not hurried.** Measured beside the other film, ours was slow because of what stood between
its lines and not because of the lines. The other gives something new to read every 1.7 seconds, with about a third of a second between one line
and the next. Ours gave something new about every three seconds with 1.3 between, stood for 3.3 seconds in all with nothing on the screen but
plain wine, held three lines longer than anyone needs and let six go too soon. Playing everything a tenth quicker would have left nine of its
sixteen lines too short for a slow reader, and the plain wine would still have been there. So the time came out of the pauses, the plain wine and
the lines that overstayed, and a little of it was given back to the lines that left too soon. The film is 58.9 seconds long in place of 65, the
usual pause is about three quarters of a second in place of 1.3, and the first line of the story comes two seconds sooner after the page opens.
The words and the story are what they were, and his portrait still stands for more than five seconds.

**Nothing on the site is near black.** The night, which is the ground of the footer, the three practice areas, the closing lines and the dark
passages of the inner pages, went from #26101A to #4A1222. The wine behind what clients say, and the plain ground of the film, went to #621A2B.
Both now read as burgundy. Gold words on the lighter of them stand at 8.2 to one, and a burgundy much lighter than that would take them below
seven. The ivory, the linen and the paper are the same to the last figure. Every photograph on the site was measured, and 77 of the 80 were
changed. Of those, 64 had gone murky or nearly so, the city at the head of the front page among them, and were made again from their originals
with more light and with burgundy where they had black. The other 13 had the right light already, and only their blacks were changed. The gate
refuses a ground that is near black, a cream that has changed and a photograph with more than a quarter of it near black.

**What the readers of this work found, and what now guards it.** Four readers who had no part in making it were asked to look for what was wrong,
and each list was then tested by another. In the copy they read, the new opening shared the name of one of its parts with the heads of twelve inner
pages, so those pages had lost their titles and nothing of ours had noticed. That never reached the site. The names used at the top of the
front page now belong to it alone, every page is set beside the live one before anything is published, and the gate refuses a shared name. They
also showed that a later line in the style sheet can overrule a right one while the gate reads only the right one, so the gate now counts every
rule that moves, colours or hides the opening, the grounds and the titles. It refuses a file that has changed under the number the live site has
for it, and one that git has not been given. The last of them found four smaller things, and all were mended: the sky dimming for a moment as the
name rises, the city being drawn again beneath the film at every movement of the mouse, the shade behind the headline showing as an oval on a
tablet held upright, and the call bar coming two seconds late on a phone held sideways. Three more then read the finished copy, and each said that it may be
published as it stood. The smaller things they saw were mended first. The dark glass of the tower at the head of the commercial law page was
still deeper than the new footer, and so were the dark parts of three more photographs. The burgundy at the foot of his portrait began in a band,
and it now comes up slowly behind the two buttons. The shade that rises with the firm's name could be made out as an oval. And in an upright
window as wide as a computer's, the head of the gold window passed through the words of the menu.

**How it was tried.** Every page was set beside the live one at two widths and on paper, and only the privacy page, whose words about one photograph
changed, differs in length. Nearly ten thousand links, buttons and fields were tried where they stand, on a computer and on a phone, and every one
answers. The film was met in forty three ways, among them no script, no footage, a slow line, less motion, a phone turned on its side, printing
and a window dragged to another shape, and the page was whole in all of them. Every word of the opening and the film was measured in pictures of
the page, and while it stands to be read it measures seven to one or better. No second of the film comes near the limit on flashing. The gate was
given 261 faults on purpose and caught every one. The opening and the film's drawing were looked at in Chrome and in the engine that Safari uses.
Neither has been seen on a real iPhone or iPad, in Safari on a Mac or in Firefox.

---

## 2027-01-01, night: The links beneath the three practice areas open their own pages again

From the evening of 31 December, when the top of the front page was made again, until tonight, a press on any service named beneath
Commercial Law, Wills and Estates or Family Law opened the area's own page in place of the service. On a phone the two headings in each
area, which fold and open their lists, did not open. A reader of this evening's work found it by asking every link what answers a press
where it stands. No test of ours had asked that. The one for dead links reads each address without pressing it, and a keyboard opened every
one of them rightly.

**The cause** is a cover that nobody sees, which makes each photograph part of the link above it. It was measured from the words when it
should have been measured from the whole area, because the words had been given a position of their own, so it lay over the links beneath
them and not over the picture. The words no longer have one, and the photograph answers too. The lower half of the email address beneath
Speak with the firm was covered in the same way by the faded head of its photograph, and it answers now.

**How it was tried.** All 24 links, the three photographs and the six folds were pressed with a real pointer and a real finger on a
computer, a tablet and a phone, and each opened what it names. Then every link, button and field on all 78 pages was asked the same on the
three, some fourteen thousand in all, and every one answers. Nothing on the page has moved. The gate refuses the fault, and six ways of
bringing it back were planted and caught.

---

## 2027-01-01, afternoon: A gold window round the firm's name, the portrait in the film, and a film that fills the screen

Spencer watched the longer film on the live site and wrote: "It's good, there are three things I think need fixing with the video." The gold
lines that ran in to the firm's name were "a bit too "flashy" for a law firm", and "need to be more elegant and in line with the site". They
need not be lines at all: "it can be squares or a shape/shapes that bring attention to the name". The photograph of him was to be "my
portrait", "the proper portrait I have", which is the one on the About page, and no "snippet from the video" was to be used. On a desktop
the three practice areas showed beneath the film, so it was to reach further down "so that it always fits the screen", and the sections were
to come "when someone scrolls down". Everything else stayed as it was: the words, the story, no button, and a film that begins again by
itself.

**A gold window took the place of the lines.** A square is drawn in one fine line on plain wine and clears, as a window does, onto Melbourne
by night. It slides open until it is three squares wide, one for each practice area, and the letters of the firm's name light from the
middle outwards as its sides pass them. The name rests there above the towers. Then the visitor goes through the window to the whole city,
which stands lit for a moment before its lights go out, and the film begins. On an upright screen the window opens upwards and downwards
instead, until it is taller than it is wide. The same window frames the smallest print in the middle of the film and opens as its words come
up. At the end it is drawn once more round the name, and has no line at its foot there, because the roofs are its sill. Nothing in it runs,
sparks or glows. Six other shapes were drawn and looked at, which were outlines turned one upon another, three squares that slide apart,
three panes that open like a triptych, a double line, frames standing one behind another, and a box in depth. The window was kept because it
is the only one of them that gives a visitor something to look at, which is the city the firm works in.

**The portrait is the one on the About page,** in its own colours, between the two gold lines, with his name, his role and more than ten
years of legal experience on its darkened foot. It fills its frame to clean edges, as it does on that page. On a computer the frame begins
where the gold lines do, beneath the header, so that the menu stands on one colour and no edge of the picture runs through its words. It was
made again twice before it was right. First it faded into the wall at its sides, and then the wine of the shade beneath his name tinted his
hair, his shirt and his coat, and each was close to the look of a memorial card. The shade is now a plain dark. Nothing in the photograph is
changed, and the plain wall behind him is carried on where the frame is larger than the picture. Every second of the earlier film of him is
gone from the footage, and so is the tool that cut him out of it. The gate knows the six files that held him and refuses them, and the tool
with them. It cannot see into a new cut, so the footage is looked at between the 28th and the 35th second of the film whenever it is made
again.

**The top of the front page fills the window,** on every computer, tablet and phone. Two things had kept it short. Its height was limited by
the width of the window, and on a computer the first lines of the page beneath were left showing on purpose, to say that there was more.
Both are gone. The photograph of the city is now sized by the height of the window as well as by its width, so that it always covers the
top, and the gate holds the measures and refuses a limit laid over them.

**How it was tried.** The film was played in all forty three ways a visitor can meet it. Four of them were written for faults that the last
reader found, which are a page printed while the headline stands, a visitor who scrolls on during the opening, a window whose edge is drawn
in by hand, and a page opened behind another and given another size there. In every one of the forty three the headline and the firm's name
stand where they should, and nobody meets a header with no name in it. The opening is shown once. A film left in its last seconds is over.
Forty two windows of a computer, a tablet and a phone showed nothing of the page beneath, and so did some 190 more that a reader tried.
Every word was measured in pictures of the page, over the city, the footage and the portrait, and the least of them stands at 7.4 to one.
Flashing was measured on every picture of both forms of the film and is never more than two and a half in a second, against a limit of
three. The page is timed by the photograph of the city on every screen tried. Spaced and larger text, the keyboard's ring, paper, a page
without scripts, browsers from before 2022 and the engine that Safari is built on were each looked at and put right. The gate was
strengthened for every fault that a machine can see, and a fault was planted for each rule, which are two hundred and sixteen in all, and
every one was caught. It has not been seen on a real iPhone, in Safari on a real Mac or in Firefox.

---

## 2027-01-01, morning: A longer film, moving from the first instant, whose lines lead to the firm's name

Spencer watched the first film on the live site early on 1 January. He called it "quite decent", though not yet as impressive as the one
he had admired, and asked for a good deal more. The button on it was to go, so that "the film just replays". The page was to move "the
second the site loads up". There were to be lines like those in the film he admired, which point the eye to the firm's name. The film was
to run "maybe three times as long". It was to be about being "modern, tech forward, principal lead, focusing on those three practice
areas, having a wealth of experience and that we take personal pride, care and focus in every matter we deal with", about paying "close
attention to what is really important", and about being "precise". It was to show him for a moment, without his voice, from the earlier
film of him. He liked the footage and "some of the copy", and both were kept. He did not love ours becoming yours, because "it makes it
sound too much like we're taking over their business", and asked for a punch line that was "something more powerful and a different
saying".

**It moves from the first instant.** Gold lines run in from every side of the screen to one place, where the firm's name lights up letter
by letter. On a computer the name then rises until it rests exactly upon the wordmark at the head of the page. The page's own styles draw
it, so it is moving before any script, photograph or footage has arrived. At the end of the film the same lines lead back to the name,
above Melbourne as its lights come on. The opening used to be shown once a visit. Now it is shown whenever the front page is opened, so
the note that remembered it is gone from the visitor's device and from the privacy page.

**The story runs for a little over a minute.** The match, the sparks and the three practice areas open it as before. Then the dome of the
State Library says that the law is old, and the view passes through its bright eye to a road at night, because the way we work is new.
Quick pictures run past for fast where it helps, and one finger comes down on a piano for careful where it counts. The principal stands
behind it, because our name is on the line. The client tells us what happened, and we find what matters. A line too small to read then
comes up until it fills the screen, and says that to us there is no small print. Page after page runs by, as every page is read and every
word is weighed.

**The punch line is A single word, and then Your whole world.** One word is left on the screen. A single gold line comes down into it,
becomes one more letter, and the word is a world. It says what the headline says in a way that needs no explaining, and everything in it
belongs to the client. The other one considered was Lawyers call it a matter, becoming It matters. A search of the web found no law firm
using the line chosen, which is not proof that none does.

**The principal is in it for five seconds,** without a word, between the two gold lines, with his name, his role and more than ten years
of legal experience beneath him. The moment comes from the firm's own film of him, made earlier in 2026. His face, his colour and his
movement are his own. The room behind him gave way to a plain wall in the firm's wine, and the moment was slowed so that it lasts. The
rule that the firm comes before the man stands everywhere else.

**No button is seen.** The film begins again by itself once the headline has stood alone for eight and a half seconds, and it waits
whenever the visitor is elsewhere on the page. One control is left for a visitor who works with a keyboard or a screen reader, straight
after the two buttons. It shows itself only when a keyboard reaches it. The Web Content Accessibility Guidelines ask for a way to stop
anything that moves by itself for more than five seconds, and some people cannot read a page while something on it moves.

**It was made safe to watch.** The steel first ran at twice the pace it was filmed, and each point of it went from light to dark more than
three times in a second, though the screen as a whole hardly changed, because its stripes cancel one another out. On a phone the white
keys of the piano did the same. Both were slowed. The film was then measured as a computer and a phone show it, over whole areas and point
by point, and no part of it flashes more than the three times in a second that the guidelines allow.

**Nobody else's words are in it.** Seen at its full size, the notebook in You tell us what happened held lines of a published poem, and
the licence of the footage cannot give the rights in a poem. Each word was turned the other way up in its own place, so a real hand is
still writing on a written page and nothing on it can be read. The privacy page says so.

**How it was tried.** The film was looked at, moment by moment, in windows from 320 pixels wide to 2560, and its words and lines in
Safari's own drawing engine as well. Every line of it was measured on the finished page against what stands behind it and reads at seven
to one or better. Thirty ways a visitor can meet it were played through, from a slow line and a refused film to a phone turned on its
side. They found three faults, all mended before it was published. The firm's name shrank to a speck in Safari's engine as it rose, a tab
opened behind another began its film before anyone could see it, and on short phones a caption stood behind the bar that carries Call and
Send an enquiry. The photograph beneath the film also came to fill the whole of a phone's screen, which Chrome takes for a background, and
it would have timed the page by the film instead. It is cut one pixel short at the top and counts again. How it looks on a real iPhone and
in Safari on a real Mac has not been proved, because the engine tried here plays none of the film's footage.

---

## 2027-01-01: A short film at the top of the front page, and the whole site a little lighter

Late on 31 December Spencer said of the site as it then stood that "I do really like the aesthetic of the design/most recent site you just
made that is currently live", and that he found it only "a little bit dark". He had seen the short video on the front page of a leading firm
and asked for "something like that, but better, a short video in the top page of the home page that blends into the rest like that". It was
to refer to the firm, have "relevant images and videos" and look "premium, top class, catchy and highly client converting". Near midnight he
added that he wanted "pretty much the entire site looking the same as the last one, except for the top of the home page". The film was to have
"an even stronger and more impressive visual appeal and theme", with "a modern stance and fresh perspective" or a powerful story. This
replaces the decision of 26 December to have no film on the site.

**The story is the client's.** The film he admired is about its firm and that firm's past, in one word. Ours is about the person watching,
and what they stand to lose. The lights of the city go down and a match is struck. Its sparks fill the screen and part into the page's own
three columns, for the business you built, the home you made and the family you raised, which are the three practice areas in their order.
Then the word ours takes one gold letter and becomes yours, and the view passes through its o to Melbourne, lighting up beneath the firm's
name. The headline returns, that a life's work can turn on a word, once the visitor has seen both the life's work and the word. It runs for 22
seconds, leaves the headline alone for nine and begins again. A first version, shorter and quieter, was finished that night and put aside
when he asked for something stronger.

**The footage is real**, nine clips from Coverr under a licence that allows it, and nothing in it is drawn or made by a computer.
`playbooks/photographs.md` records each clip and what was changed. Nobody can be known by their face, and the privacy page says that the
film shows neither our lawyers nor our clients.

**It was made safe to watch.** Flying sparks flicker, and at their own pace the bonfire flashed more than three times in a second, which can
harm a person with photosensitive epilepsy. That shot, the welding and some turning pages now run at half their pace, with each frame gathering
more light. The bright letters of the last word flashed as well when they swept past the edge of the screen, so all of them but the o now go out
like embers as the view moves in. Recorded as a computer and a phone show it, the film never flashes more than twice in a second, where the
Web Content Accessibility Guidelines allow three.

**It gives way to the visitor.** The words, the number and both buttons are in the page before the film is fetched, and the buttons stay in
view throughout it. One press stops it. It does not play by itself for a visitor who asks for less motion or less data, on a slow line, in a
high contrast theme, on a phone held sideways or on a machine with no graphics card, and it hands the page back if its footage stops arriving.

**The site is a little lighter.** The night went from #1B0A10 to #26101A, and every photograph was lifted by the same treatment that gave it its
colours. Nothing else in the look of the site changed, and none of its words did, except on the privacy page. The opening is about a second
shorter, because the film now follows it.

**How it was tried.** The film was looked at in fifteen windows, from a phone 320 pixels wide to a screen of 2560, and with text at one and a
half times and twice its size. Every word was measured against the footage moving behind it in five of them, and each reads at seven to one or
better, except for the twentieth of a second in which a line one pixel thick passes behind the firm's name on a phone. It was paused, scrolled
away from and come back to, covered by the menu, turned on its side, resized, printed and worked from the keyboard. Its footage was refused,
stopped halfway and never sent. Each time the page came back whole. In real playing it kept within a tenth of a second of its footage and
dropped fewer than one picture in a hundred, on a machine with no graphics card. The gate has a new check, its 141st, and caught all eleven faults
planted for it. Safari's engine here drew everything the page itself draws, but it can play none of the three forms of the footage, and no real
phone was tried, so the film has yet to be seen on an iPhone. No real visitor has been asked either, so the enquiries that follow are the test
that counts.

---

## 2026-12-31, evening: The top of the front page made again as Melbourne at night, and every photograph brought to that night

The same evening Spencer turned down the top of the new front page, which was a pale tower and the headline If a letter will do, we
send a letter. He found it worse than what it had replaced, and the headline without impact. The change was to be "Just the front page, top
part". From the three practice areas down, "the words are good, the copy is good and is less wordy than before", but that part "needs a
bit more design flare, a bit more imagery". He asked for "A MASSIVE WOW FACTOR, it needs to be the best you can possibly make a law firm
website".

**The headline** is A life's work can turn on a word, and beneath it, Choose your lawyers accordingly. A contract, a will, a trust deed and a
parenting order can each turn on a word, so it holds for all three areas. It gives a reason to choose with care and makes no claim about the
firm, and its can keeps it true. Ten were tried in the finished page in two separate readings, one with an owner's eye and one as five different
clients. This one came out of the first and was put first in the second. Two searches of the web found no other firm using it, which is not proof that none does. The two that came
closest were A lifetime's work can turn on a single afternoon, and Some things take a lifetime to build.

**The picture** is one real photograph of Melbourne at night from above the Yarra, by Tim McCartney, in the firm's wine and gold. The signs of
other companies and two cranes were taken off it and its sky was carried higher, which the privacy page says. On a first visit the city is
dark and its windows light one by one in about five seconds, while the headline, the number and both buttons are there from the first
paint. The visitor's own graphics card draws it from the photograph with `scripts/city.js`, which is 4 KB squeezed and uses no library.
Without a graphics card, without scripts or where less motion is asked for, the finished photograph stands there. Some machines let the
processor stand in for a graphics card, which held up everything else on the page, and Google's own checker runs on one of them. Such a
machine, or one whose card falls hopelessly behind, has the finished photograph as well, and the script gives way to it by itself.

**Beneath it the words did not change.** Each practice area now stands beneath its own photograph, one city runs behind three windows above
the five decisions, the dome of the State Library stands over How we run a matter, the three newest articles have their photographs, and the
Yarra at night closes the page. `scripts/add-article.py` puts a new article's photograph on the front page by itself.

**Every photograph on the site has the colours of that night**, the 22 across the inner pages, the pictures of their shared links and those
of all the articles, by one treatment in `scripts/make-webp.py`. A white room now looks lit by lamps, and a blue sky is wine. The clouds of the
night stand behind the one tower that had been photographed against a blank sky. `playbooks/photographs.md` records each change.

**How it was tried.** All 78 pages were opened at four widths, with no fault and no dead link. The front page was looked at in twelve windows from
320 pixels wide to 2560, in Safari's engine as well as Chrome's, with scripts off, with less motion, in high contrast, in forced colours, on
paper, by keyboard and with text at one and a half times and twice its size. Every word on the photograph reads at seven to one or better. On a
middling phone with a slow connection the first words show in about one second and the photograph in 1.1. The gate has 140 checks, and of 152
faults planted in a copy it caught every one. A stand-in article was published on a copy for each practice area. No real visitor was
asked, so the enquiries that follow are the test that counts.

**A warning on the enquiry form was found and taken away.** The form held an email address for the few visitors whose browser runs no script.
Chrome's published code shows that many of its versions, 146 among them, answer such a form with the words This form is not secure, beside the
field, and stop filling it in for the visitor. The address now stands on the form's button, which does the same work and raises no warning, and
the gate keeps it there.

---

## 2026-12-31: The site made new again, with real Melbourne buildings, shorter pages and the firm before the man

Spencer rated the site of 26 December at about seven and a half out of ten and asked for it to come "as close as realistically
possible to a 10/10 across design, branding, credibility, speed, SEO, GEO, AEO, usability and client conversion". His brief had
eighteen parts, and he gave authority to publish all of it "directly to the live website" with no preview. The work was done on a
branch and went to main in one merge, so reverting that merge with `git revert -m 1` puts the whole site back.

**What he asked for, in his words, and what was done.**

- "The homepage is currently too wordy." The front page is 40 per cent shorter on a phone, 30 per cent shorter on a computer, and
  says each thing once. It runs in this order: the three practice areas, each with its advice and its disputes, then twelve plain
  statements of what has happened to a person, four for each area and each leading to its page, then one decision seen from all
  three areas, how we run a matter, three reviews, the newest articles and one way to get in touch.
- "Replace Exceptional Melbourne Lawyers … with something genuinely original, memorable, sharp and understated." The headline is
  If a letter will do, we send a letter. Twenty-four were written. This one says what a client gains, which is a firm that weighs
  cost against result. Two searches of the web found no other firm saying it, which is not proof that none does. The line it replaced
  ended in words that a leading Melbourne firm
  already uses as its own headline.
- "Shift the website away from revolving around me personally." The site speaks as the firm. His portrait and profile are on the
  About page only, articles are published by the firm with him named as the principal responsible, and what his oversight means for
  a client is said in one settled sentence. "Remove my admission date throughout the entire website." It is gone from every page,
  the markup, the files and the contact card, and the gate now fails any page that brings it back.
- "Remove anything that feels cartoonish, artificial, generic or unfinished." The drawn city, tree, house and hills are gone, with
  every ornament that did no work. In their place are photographs of real Melbourne buildings, each with its licence read and
  recorded in `playbooks/photographs.md`. Two photograph libraries refused a machine's requests, so nothing new was
  taken from them.
- Reviews "without referring to me personally by name", "verbatim". Three were chosen after reading all of them, and they are in
  `playbooks/reviews.json`.
- "Maintain this exact order consistently", being Commercial Law, Wills and Estates, Family Law, with the three together as "a core
  competitive advantage". Every menu, list and page keeps the order, and the section One decision, seen from three sides shows five
  common decisions from each area in turn.
- "Develop dedicated, authoritative pages wherever commercially worthwhile." Five were added: commercial disputes, shareholder and
  partnership disputes, business succession, contested estates and complex property settlements. All eighteen service pages were
  written afresh. Each says how we approach the matter, gives an example made up to show the work, sets out the first steps and what a
  client receives, and weighs the cost against the result.
- "Remove prominent retail-style pricing menus." No page shows a price of the firm's own. Each service page says what a fixed fee
  covers, what adds to it, what is estimated and what the court or registry charges. "Do not independently change the firm's
  prices." None was changed.
- "Position Spencer Alexander Lawyers confidently as a premium Melbourne law firm based in Box Hill." The words are now a Melbourne
  law firm in Box Hill, acting throughout Melbourne and its eastern suburbs, with the office in one block so that it can be changed
  in one place.
- "Preserve existing contact form endpoints, email routing … click-to-call links, safe contact preferences and Quick Exit
  functionality." The form keeps its field names and its four safety answers and is shorter, a visitor can ask for an appointment as
  well as send an enquiry, and the Quick exit and the emergency numbers stand wherever they did. The endpoint itself could not be
  kept, as the next passage explains.

**The enquiry form no longer depends on an outside company.** While the finished site was being tested on 31 December, the service
that delivered the form, formsubmit.co, stopped answering. The public register of web addresses showed its address suspended by its
registrar at 1:39am that day, Melbourne time. Others had reported it down for days in early November and again between 6 and 16
December, and messages sent in an outage are not recovered. An enquiry could therefore be lost without a word to the visitor or to
the firm, and whoever next controls the address could receive what people write about their marriages and their safety. So the form
now writes the enquiry out as an email of the visitor's own to contact@spenceralexander.com.au, and nothing on the site sends
anything to an outside company. It takes one more press than before. A form that sends in a single press again needs a receiver in
the firm's own Google account, which is ready in the private repository and is Spencer's to switch on. The two checklists lost their
request form for the same reason and gained a button that asks for a copy by email, and the page that form landed on, which no
search engine held and nothing else linked to, went with it.

**What was added beyond the brief.** Every article now names the firm's own page on its subject straight beneath its opening, again
at its foot and beneath the search, so that a reader who arrives from Google is one step from the work itself. Below 1100 pixels a
time limit comes before the photograph, because on a phone the deadline is what the reader came for. `scripts/add-article.py` lists
a new article everywhere it belongs, so the Monday routine no longer does that by hand. The older records, the drawings and the
design files they describe were moved out of this public repository into the firm's private one.

**What was weighed and turned down.** A headline about standing, because a reader cannot test it. Words set over photographs on the
inner pages, because they were hard to read over a building, so a page opens with its title on ivory and the photograph beneath. A
film, a photo shoot and any further drawing. A page for each suburb. Prices on the service pages, which wait for Spencer's word. A
booking link, because nobody has yet said which calendar it should open.

**The law.** Every service page, the three practice pages, the questions page, the front page, all 44 articles and both checklists
were read whole against the Acts, Regulations and Rules in force on 31 December 2026, by readers who had not written them.
`scripts/accuracy-ledger.md` names what each page relies on and what was corrected. Forty of the 46 articles and checklists were
corrected, nearly always because a short sentence had dropped a condition. The most serious were that section 154A of the Property
Law Act 1958 governs a tenant's fixtures at the end of a lease, that a company's application to set aside a statutory demand must be
served as well as filed within the 21 days, that an intervention order can suspend an earlier parenting order, and that a creditor
has a debtor examined by a summons from the registrar.

**What the law will change next**, for the routines to watch.

- 1 July 2027: the ban on unfair trading practices begins under Act No. 64 of 2026, so the articles on contracts and terms speak of
  it in the present tense from that day, and Act No. 114 of 2026 changes when an application for child support can be refused.
- 1 July 2027 to 30 June 2030: the window for moving a business out of a discretionary trust, which the succession page covers and
  the business structures article does not.
- 1 July 2028: the minimum tax on discretionary trusts begins, under Acts No. 112 and 113 of 2026.
- No date yet: the draft bill of 7 September 2026 on clauses that stop a person competing.

**What could not be checked.** These statements rest on something other than legislation that could be read that day. The general
law, for which no Act can be cited and this site never cites a case: restraint of trade, guarantees, set-off, holding over, the
measure of loss on make good, beneficiaries agreeing to costs above the scale, a missing original will, who decides a funeral,
property held as joint tenants, testamentary capacity and the grounds on which a will fails, when terms join a contract, and
fraudulent calumny with the decision of 2026 its article describes. Practice: nine to 12 months for an estate, divorces listed
within a few months, hearings mostly online and how trustee companies charge for wills. And what the courts, ASIC, the Tax Office
and Services Australia publish on their own websites, most of which refuse to be read by machine and were seen only in the extracts
a search gives.

**What the host cannot do.** GitHub Pages sends no security or caching headers of our choosing and makes no permanent redirects, so
every address a search engine or a visitor could hold was kept, and the browser's security policy is set in each page instead. A header against framing, one that forces a
secure connection and longer caching would each need another host or a service in front of this one.

**How it was tested.** While it was being built, nine independent readers took the law of each area, the words, the design on a
computer and on a phone, the code and the experience of twelve kinds of client, and eight more took the articles and
checklists. Every finding was tested before it was used. Nine more, who had seen none of the work, then read the finished site
before it was published, and what stood up of what they found was mended. The publishing check, which now makes 139 checks,
passed. One fault at a time was then put into a copy, 152 in all, and it caught every one. Every page was opened on a computer
and on a phone with no error, no missing file and none of 9,711 links leading nowhere, and at seven widths with the scroll bar
a Windows computer shows no page slid sideways. The form, the Quick exit, the menus and the opening were worked as a visitor
would in Chrome's engine, the pages and the form again in Safari's, and the form with scripts switched off. On a middling phone
with a slow connection the first words show in about a second, the three pages timed against the site before them were each a
little quicker and carried up to 44 per cent less, and nothing moves while a page loads. The Monday routine's work was
rehearsed in all three practice areas. Not tried: a real telephone, a screen reader listened to by a person, and Firefox.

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
