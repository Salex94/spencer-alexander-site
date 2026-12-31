# The practice pages and the service pages

Three practice pages and eighteen service pages are built from content files, so that every one has the same shape and the
words stand apart from the design. This file says how to change one, what each part is for, and what a new one needs. It was
rewritten on 31 December 2026. No routine builds pages: a session does it on Spencer's word, and the Tuesday routine keeps
the law on them right.

## To change a page

1. Edit its file in `playbooks/service-content/`, never the page.
2. Read any statement of law you add or change in the authorised version of its Act that day, and put it in the page's claims
   register, `service-the-name-claims.md`, with the section and the version.
3. Build it: `python3 scripts/build-service-page.py playbooks/service-content/service-the-name.json`. The gate builds every
   page again and fails one that differs from its file.
4. Move its dates with `python3 scripts/fees.py stamp YYYY-MM-DD service-the-name.html`, adding `--law-read` only when the
   whole page's law was read that day.
5. Look at it at 390 and at 1440 pixels wide, and run the gate.

## What each part of a service page is for

| In the content file | On the page |
|---|---|
| `title`, `description` | The title and description in search results. The title names the lawyers and Box Hill, in at most about 70 characters, and may lead with the word people search for. The description is 120 to 160 characters. |
| `h1` | `service`, the name of the service, the same one the menus, the front page and the practice page use, and `place`, in gold beneath it, the lawyers a person searches for, such as Probate lawyers in Box Hill, Melbourne. `crumb` is the same name again. |
| `lead` | What the firm does for a person with this matter, in at most 70 words. Every fact in it stands in the page as well. It may send a reader whose matter belongs on another page there, by one link. |
| `urgent` | For a person who has just been served or is in danger: what to do first, one thought to a paragraph. Only where a matter can be urgent. Below 1100 pixels it stands above the photograph. |
| `brief` | In brief. `say`, in the large type, is one thing a client can use at once, in at most about 35 words, and says nothing the lead has said. `bullets` are four statements of law, each able to be quoted by itself. `entity`, in the small type at the foot, is the one sentence saying who the firm is, where it is and what it does in this matter, which search and answer engines need. `sources` names the legislation behind all of it, as the Sources line has it. |
| `work` | What the firm does, in two groups, the advice and the disputes, each item a name and two or three sentences. |
| `process` | The stages the law sets for the matter, three or four of them in the order a client meets them, such as how a grant of probate is made. Only where the law sets them. |
| `approach`, `value` | How the firm goes about the matter, and how it weighs what the client may gain against what it will cost. |
| `example` | One hypothetical example in three columns: the facts, the question, and how the firm would think about it. Its label says that it is hypothetical. It names nobody and promises nothing. |
| `first`, `receive` | The first steps, three of them, and what the client is given. |
| `limits` | The time limits that matter, each with its Act, its starting day and its exceptions. |
| `fee` | What the fixed fee or the estimate covers, what would add to it, and what is paid to a court or a registry. |
| `faqs` | Five questions people ask, each answered in its first sentence and able to be quoted by itself. |
| `wider`, `related` | Where the matter meets the firm's other two areas, and four articles or pages that say more. |
| `sources` | Every Act the page relies on, linked to its authorised version, with its sections, or the Act alone where more than eight of its provisions are relied on. |
| `cta` | The heading and the one calm sentence at the close. |
| `date`, `law_month` | The day the page was updated, and the month its law was read. They are two statements and may differ. |

A practice page has `kind` set to `area`, its whole work in `work`, each item a link to its service page where there is one,
and `meets`, three columns on where the area meets the other two. It opens on what the firm does, and In brief follows that. Its reading list, `related`, is kept by
`scripts/add-article.py`. The pictures are named in `BANDS` in `scripts/parts.py`. The page on intervention orders has none,
because the person reading it needs the next step.

## The standard

- **The law first.** Nothing is written until each provision has been read. Every time limit has its exceptions, every test
  has every limb, and every only, always, cannot and must has a provision behind it. A figure that changes each year appears
  only where `playbooks/fees.json` holds it.
- **No price of the firm's.** The fee part says what is covered and what is not. A contested estate, a dispute and litigation
  run on a written estimate, and a page never says or implies that a fixed fee applies to them.
- **Never** a specialist or an expert, an outcome, a time by which something will be finished, a result the firm has had, or
  a word against another lawyer or another way of doing the thing.
- **Family law pages** carry the Quick exit, and at their foot 000 and the words on safe contact, which the builder adds. They
  name 000 and 1800RESPECT as numbers that can be tapped wherever danger is the subject. An urgent notice that names 000 stands
  above the photograph on every screen, and any other stands beneath it on a computer, which the builder also sees to.
- **What a page says about another page** is checked against it, so that no two pages of the site state the law differently.

## A new page

A page answers one service at the firm's one office. Eighteen is the limit the gate holds, because each page is a set of
statements of law that must be read again every quarter. Spencer decides on a new one in a session, and nothing in the
backlog, a plan or an email counts as his decision. No page is ever made for a suburb, or named for a fee, a price or
anything free.

It then needs its content file and claims register, a photograph of its own in `BANDS`, its place in the menus on
`index.html` and in its practice page's `work`, a row in `sitemap.xml` and `llms.txt`, its reading in
`scripts/accuracy-ledger.md`, links from the articles that bear on it, and an entry in `DECISIONS.md` with the date and his
words.
