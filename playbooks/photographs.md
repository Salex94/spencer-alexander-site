# Photographs

Every photograph on the site is a real one that the firm has the right to use, and most show Melbourne's own buildings. Each
is brought to the colours of the site, its blacks to the night and its whites to the ivory of the page, by the one treatment
in `scripts/make-webp.py`. This file says which are ready for a new article, which are in use and where each came from.

## Ready to use

Each of these has every size a page asks for, so an article that takes one needs no download and no image tool. Take the one
that suits the subject and use its alt text word for word. `scripts/add-article.py` moves its row to Used, with the article's
title. `python3 scripts/check-article-images.py` lists the ones still free. When three or fewer are left, say so in the
report and add more in the way set out below.

| Photograph | Suits | Alt text |
|---|---|---|
| melbourne-reports | Any dispute, a claim on an estate, the law itself | Shelves of law reports on either side of a tall window in the Supreme Court Library in Melbourne |
| melbourne-window | Courts, orders, procedure | The stained glass window set into the dome of the Supreme Court Library in Melbourne |
| melbourne-fitzroy | Family law, the home, property | The iron lace balcony of a Victorian terrace house in North Fitzroy, Melbourne |
| melbourne-block | Leases, buying a business, companies | The carved upper floors of the Block Arcade on Collins Street in Melbourne |
| melbourne-skylight | Contracts, business, wills | The glass roof of the Block Arcade in Melbourne, with one lamp hanging beneath it |
| melbourne-river | Companies, disputes between owners | Melbourne and the Yarra River at night, seen from above the south bank |
| melbourne-yarra | Any area | The towers of Melbourne reflected in the Yarra River at night |
| melbourne-night | Any area | Melbourne at night, from its towers to the lights of the suburbs |
| melbourne-tower | Commercial law, companies, leases | A Melbourne tower seen from the foot of its steps |

## How to add one

1. **Look for a real place in Melbourne**, a building, a room or a detail of one, with no face anyone could recognise, no
   sign or brand that takes the eye, and no gavel, scales, handshake, chess piece, sunset or office scene posed for a stock
   library. Never use a drawing, and never a picture made by a computer.
2. **Use only a licence that has been read on the photograph's own page**, being CC0, CC BY or CC BY-SA of any version, or
   the Unsplash licence. Wikimedia Commons has thousands of Melbourne, and its file pages can be read with the web fetch
   tool, which also saves the picture. Ask for the 3840 pixel copy, one file at a time. unsplash.com refuses automated
   reading, so never try it, and nor do the other stock libraries. A photograph with no licence shown is never used.
3. **Look at it before it is used**, first as it came and then in the site's colours.
4. **Write its files** with `python3 scripts/make-webp.py --photo DOWNLOAD.jpg melbourne-NAME`, which cuts it to the shape,
   gives it the site's colours and writes the six sizes. It must be at least 2176 pixels wide. A part of a picture is chosen
   with `--from LEFT,TOP,RIGHT`, each as a part of the whole, such as `.1,.2,.9`.
5. **Record it here**, with a row in Ready to use and a row in Where each came from. A CC BY or CC BY-SA photograph also
   needs its credit on `privacy.html` under Picture credits, in the form the others take, in the same commit. That page is
   linked from the foot of every page, so the credit and the link both stay.

Two articles never share a photograph, and two crops of one photograph count as the same one.

## Used

| Photograph | Article | Alt text |
|---|---|---|
| 1569727712467 | Advance care directives in Victoria: who decides if you cannot | A cup and saucer on a stack of books by a window |
| 1709422889872 | We have agreed how to split everything. Do we still need lawyers? | Papers and a pen on a kitchen bench at home |
| 1513694203232 | Binding financial agreements in Australia: what makes a prenup hold | A plain room with a dark sofa, a chest of drawers, a lamp and a potted tree |
| 1517502884422 | Falling out with a business partner: what happens when the owners of a company cannot agree | An empty meeting room with a timber table and chairs in soft daylight |
| 1499744349893 | Choosing a business structure in Victoria: sole trader, partnership, company or trust | Hand tools on the walls and shelves of a small workshop |
| 1771797573158 | Buying a business in Victoria: what to check before you sign | Handwritten price cards on the window counter of a small bakery |
| melbourne-roof | My ex will not return the children. What can I do? | The glazed octagon in the roof of the Block Arcade in Melbourne |
| 1726726192148 | How is child support calculated in Australia? | Coloured pencils in a wire pot against white tiles |
| 1521587760476 | Contesting a will in Victoria: your rights and the time limits | Tall shelves of old books in a law library |
| melbourne-cone | The contracts every Victorian business should have | The glass cone above the brick shot tower at Melbourne Central, seen from below |
| melbourne-dome | What does it cost to contest a will in Victoria, and who pays? | The glass eye at the top of the dome of the State Library in Melbourne |
| 1680612213541 | De facto separation in Victoria: your property and parenting rights | Two empty cups and a cleared plate on a wooden table beside an empty chair |
| 1479839672679 | Recovering unpaid debts in Victoria: from letter of demand to statutory demand | The upper floors of a pale stone building in clear light |
| 1554469384 | Directors' duties in Victoria: what every business owner must know | A glass fronted corporate office building viewed from below |
| 1454418747937 | Getting divorced in Victoria: the process, the 12-month rule and what happens next | A person sitting quietly by a lake in soft light |
| melbourne-windows | What happens if you die without a will in Victoria? | Shuttered windows and an iron fence at the front of a white house in East Melbourne |
| 1584515933487 | Enduring powers of attorney in Victoria: who needs one and how they work | A younger person's hands gently holding an older relative's hands |
| melbourne-porch | My ex will not comply with our property orders. What can I do? | The iron lace and columns of an old Melbourne veranda |
| 1516979187457 | An executor's duties in Victoria: the complete checklist | A stack of old books at the edge of a table |
| 1524995997946 | What can beneficiaries do when an executor will not distribute the estate? | A curved library walkway lined with shelves of books |
| melbourne-stair | What happens at a first meeting with a family lawyer? | A stair between two floors of a Melbourne building, seen from above |
| 1479142506502 | Fraudulent calumny in Victoria: can a lie invalidate a will? | Antique leather bound law books behind glass on a shelf |
| 1505691938895 | Grandparents' rights in Victoria: can you apply to see your grandchildren? | A sitting room with two windows and a sofa between them |
| 1444427169197 | Guardianship and administration orders in Victoria: what happens without a power of attorney | Reading glasses resting on a printed document |
| 1563417994968 | Intervention orders in Victoria: protection, process and your options | A brass security chain beside a closed door in soft light |
| 1497366216548 | What do I have to do to make good when my commercial lease ends? | A quiet fitted out office floor with pale concrete floors, timber shelving and a long glass walled corridor |
| 1455390582262 | How to make a valid will in Victoria: requirements, witnesses and common mistakes | A fountain pen resting on a handwritten page |
| melbourne-terraces | Parenting arrangements after separation: how the law decides what is best | The balconies of two Victorian terrace houses side by side in Melbourne |
| melbourne-glass | We agree on the children. Do we need a lawyer for consent orders? | The corner of a Melbourne tower under moving cloud |
| melbourne-shelves | Can you use a parent's power of attorney to move them into aged care? | A balcony of books above the reading room of the State Library in Melbourne |
| 1521791055366 | Misuse of a power of attorney in Victoria: what can you do? | A hand signing a formal legal document with a fountain pen |
| melbourne-court | Probate in Victoria: a step-by-step guide for executors and families | The main entrance of the Supreme Court of Victoria behind a plane tree |
| 1757742690834 | How is property divided after separation? | An empty room with a wooden floor and sunlight from a tall window |
| 1516156008625 | The 2025 family law property reforms: what separating couples need to know | An aerial view of suburban houses in afternoon light |
| 1554118811 | Retail leases in Victoria: what tenants must check before signing | A warmly lit café interior with timber furniture and plants |
| 1497366754035 | Safe harbour and small business restructuring: what to do when your company is struggling | A corridor between glass and steel partitions in an office |
| melbourne-station | Served with a statutory demand: what your company must do in 21 days | Flinders Street Station in Melbourne beneath a dark sky |
| 1517048676732 | Shareholder agreements: what they settle, and why to sign one early | A discussion around a warm timber meeting table |
| 1497366811353 | Do I need a lawyer for a shareholder dispute, and what will it cost? | A table and empty chairs in a sunlit room with tall steel windows |
| 1631010233091 | Spousal maintenance in Victoria: when you can claim support from a former partner | A brown envelope and a white envelope on a wooden table |
| 1473186578172 | Superannuation death benefits: why your super does not follow your will | Two empty deck chairs facing a calm sea |
| 1488972685288 | Can I use a template for my terms and conditions, or do I need a lawyer? | Folded metal panels on the face of a modern building |
| 1615447099572 | Testamentary trusts: protecting an inheritance in Victoria | A broad old fig tree spreading its branches over a park |
| melbourne-bank | Should a trustee company or a lawyer prepare your will? | The stone front of a former bank that now stands at the University of Melbourne |

## Where each came from

The first column names what was cut from it. A name on its own is a picture in `assets/melbourne` or, where it begins with
melbourne, in `assets/photos`.

| Used for | Photograph | By | Licence | Its page |
|---|---|---|---|---|
| The front page, `tower-face`, `tower-floors`, `melbourne-tower` | A Melbourne tower from below | Sebastian Spindler | CC0 1.0 | Unsplash DiMNZvrKy7c, published there in the years when Unsplash used CC0, on Wikimedia Commons |
| The front page, `facade`, `melbourne-bank` | University of Melbourne autumn, the front of the old Bank of New South Wales by Joseph Reed | Fabian Mardi | CC0 1.0 | Unsplash, on Wikimedia Commons |
| The front page, `library`, `galleries`, `shelves`, `reading-room`, `melbourne-shelves` | State Library of Victoria, Melbourne | Geraldine Lewa | CC0 1.0 | Unsplash, on Wikimedia Commons |
| `edge` | The edge of a Melbourne building | Arnaud Mesureur | CC0 1.0 | Unsplash SQRY9FjmPKw, on Wikimedia Commons |
| `shot-tower` | The shot tower beneath the cone of Melbourne Central | Alex Knight | CC0 1.0 | Unsplash 4NJoYCuWDok, on Wikimedia Commons |
| The front page, `glass`, `melbourne-glass` | The corner of a glass building | Josh Calabrese | CC0 1.0 | Unsplash Ca8r0PSWg9Q, on Wikimedia Commons |
| `stair`, `melbourne-stair` | A stair seen from above | Ran Gu | CC0 1.0 | Unsplash -BNqQ3m1XI, on Wikimedia Commons |
| `melbourne-cone` | The cone of Melbourne Central | Geraldine Lewa | CC0 1.0 | Unsplash ud_dIspqeeA, on Wikimedia Commons |
| `melbourne-station` | Flinders Street Station | Kieren Andrews | CC0 1.0 | Unsplash oQmLvPaQg2U, on Wikimedia Commons |
| `melbourne-river` | Urban river banks | Tim McCartney | CC0 1.0 | https://commons.wikimedia.org/wiki/File:Urban_river_banks_(Unsplash).jpg |
| `melbourne-yarra` | The Yarra at night | Linda Xu | CC0 1.0 | Unsplash 09eoscPYdHU, on Wikimedia Commons |
| `melbourne-night` | Melbourne, Australia | Graham Holtshausen | CC0 1.0 | https://commons.wikimedia.org/wiki/File:Melbourne,_Australia_(Unsplash_HN5Vf-aCD34).jpg |
| The front page, `house`, `windows`, `cornice`, `melbourne-windows` | Townhouse 179 Gipps Street, East Melbourne | Canley | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Townhouse_179_Gipps_Street.jpg |
| `octagon` | Interior of the State Library of Victoria on 19 July 2025 | Yu Chu Chin | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Interior_of_the_State_Library_of_Victoria_on_19_July_2025_-_02.jpg |
| `dome`, `arches`, `melbourne-dome` | State Library Victoria, La Trobe Reading Room Dome | BindiS | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:State_Library_Victoria,_La_Trobe_Reading_Room_Dome.jpg |
| `court` | Supreme Court of Victoria Front Entrance | Nickbenanh | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Supreme_Court_of_Victoria_Front_Entrance.jpg |
| `melbourne-court` | Front facade of the Supreme Court of Victoria | Nickbenanh | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Front_facade_of_the_Supreme_Court_of_Victoria.jpg |
| `spokes`, `melbourne-roof` | Melbourne Block Arcade Interior 03 | Ymblanter | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Melbourne_Block_Arcade_Interior_03.jpg |
| `melbourne-skylight` | Melbourne Block Arcade Interior 02 | Ymblanter | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Melbourne_Block_Arcade_Interior_02.jpg |
| `terraces`, `verandah`, `melbourne-terraces` | Victorian terrace on Canterbury Road, Middle Park | Donaldytong | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Victorian_terrace_on_canterbury_road,_Middle_Park.jpg |
| `terraces-high`, `melbourne-porch` | Old Terraces in Melbourne | Alex Proimos | CC BY 2.0 | https://commons.wikimedia.org/wiki/File:Old_Terraces_in_Melbourne_(6760448705).jpg |
| `melbourne-reports` | Supreme Court of Victoria Library shelves | Stephen Bain | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Supreme_Court_of_Victoria_Library_shelves.jpg |
| `melbourne-window` | Supreme Court of Victoria Library dome window | Stephen Bain | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Supreme_Court_of_Victoria_Library_dome_window.jpg |
| `melbourne-fitzroy` | Victoria Terrace House, North Fitzroy, Melbourne | Rohanstorey | CC BY-SA 4.0 | https://commons.wikimedia.org/wiki/File:Victoria_Terrace_House,_North_Fitzroy,_Melbourne.jpg |
| `melbourne-block` | The Block Arcade facade, Melbourne | jwbenwell | CC BY-SA 2.0 | https://commons.wikimedia.org/wiki/File:The_Block_Arcade_facade,_Melbourne.jpg |

The photographs beside the older articles whose names are numbers are under the Unsplash licence, and each one's address is
`https://images.unsplash.com/photo-` followed by the whole name below.

| Photograph | Article |
|---|---|
| 1569727712467-b23e2dc54c7a | Advance care directives in Victoria: who decides if you cannot |
| 1709422889872-49b1d6aa77b5 | We have agreed how to split everything. Do we still need lawyers? |
| 1513694203232-719a280e022f | Binding financial agreements in Australia: what makes a prenup hold |
| 1517502884422-41eaead166d4 | Falling out with a business partner: what happens when the owners of a company cannot agree |
| 1499744349893-0c6de53516e6 | Choosing a business structure in Victoria: sole trader, partnership, company or trust |
| 1771797573158-82da8bfe7497 | Buying a business in Victoria: what to check before you sign |
| 1726726192148-af52008ff663 | How is child support calculated in Australia? |
| 1521587760476-6c12a4b040da | Contesting a will in Victoria: your rights and the time limits |
| 1680612213541-6c71b18cb074 | De facto separation in Victoria: your property and parenting rights |
| 1479839672679-a46483c0e7c8 | Recovering unpaid debts in Victoria: from letter of demand to statutory demand |
| 1554469384-e58fac16e23a | Directors' duties in Victoria: what every business owner must know |
| 1454418747937-bd95bb945625 | Getting divorced in Victoria: the process, the 12-month rule and what happens next |
| 1584515933487-779824d29309 | Enduring powers of attorney in Victoria: who needs one and how they work |
| 1516979187457-637abb4f9353 | An executor's duties in Victoria: the complete checklist |
| 1524995997946-a1c2e315a42f | What can beneficiaries do when an executor will not distribute the estate? |
| 1479142506502-19b3a3b7ff33 | Fraudulent calumny in Victoria: can a lie invalidate a will? |
| 1505691938895-1758d7feb511 | Grandparents' rights in Victoria: can you apply to see your grandchildren? |
| 1444427169197-de497742b62d | Guardianship and administration orders in Victoria: what happens without a power of attorney |
| 1563417994968-13665a6ff908 | Intervention orders in Victoria: protection, process and your options |
| 1497366216548-37526070297c | What do I have to do to make good when my commercial lease ends? |
| 1455390582262-044cdead277a | How to make a valid will in Victoria: requirements, witnesses and common mistakes |
| 1521791055366-0d553872125f | Misuse of a power of attorney in Victoria: what can you do? |
| 1757742690834-aa581b9f53b2 | How is property divided after separation? |
| 1516156008625-3a9d6067fab5 | The 2025 family law property reforms: what separating couples need to know |
| 1554118811-1e0d58224f24 | Retail leases in Victoria: what tenants must check before signing |
| 1497366754035-f200968a6e72 | Safe harbour and small business restructuring: what to do when your company is struggling |
| 1517048676732-d65bc937f952 | Shareholder agreements: what they settle, and why to sign one early |
| 1497366811353-6870744d04b2 | Do I need a lawyer for a shareholder dispute, and what will it cost? |
| 1631010233091-43e8de2f9581 | Spousal maintenance in Victoria: when you can claim support from a former partner |
| 1473186578172-c141e6798cf4 | Superannuation death benefits: why your super does not follow your will |
| 1488972685288-c3fd157d7c7a | Can I use a template for my terms and conditions, or do I need a lawyer? |
| 1615447099572-367b9a26d3ff | Testamentary trusts: protecting an inheritance in Victoria |
