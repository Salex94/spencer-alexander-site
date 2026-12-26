# The new design of December 2026, and how it is published

Spencer asked for the site to be made new in December 2026, and for the firm's prices to come off it. The work was done
on the branch `claude/amazing-euler-2b1liv` and published on 26 December 2026, on his word that day. CLAUDE.md carries the
conventions, under the design, the front page and the fees, and DECISIONS.md records the decisions. This file keeps the
steps by which it was published, as a record, and the steps for undoing it, which still apply.

## Before publishing

1. Fetch main and merge it into the branch. The routines go on working on main while the branch waits, so the merge may
   bring an article, answers on the FAQ page, a corrected page or a new backlog.
   - A page changed only on main is taken as main has it, then converted: for an article or a checklist run
     `python3 playbooks/redesign-2026-12/convert-article.py` with its file name. Take out any sentence that gives a
     price of the firm's, reword its two call prompts as callouts, and see that no line Spencer withdrew on 25 December
     2026 is left, all as `playbooks/article.md` now sets out. The gate names any that is.
   - `index.html` and `insights.html` keep the branch's version, and the new article's cards are added by hand, the
     newest first, each copied from the card beside it, whose last line has the area and the dot after it in
     `<span class="post-card__area">` and the day and the reading time each in `<span class="nowrap">`. The card is given
     the words clients would type for its subject, as `playbooks/article.md` sets out, and the gate names any without them.
   - `about.html` keeps the branch's version, and the new article's link goes inside the folded group for its area.
   - A photograph that came with an article from main has only its 800 pixel files. Download it again at 2176 by 1360
     from the address in the article's `og:image`, look at it, and run `python3 scripts/make-webp.py --photo` with the
     download and its number, which writes every size. Take its row out of `playbooks/photographs.md` if it is there.
   - `faq.html`, a hub or a service page changed on both sides keeps the branch's markup and gains main's words. A
     service page is changed in its content file and rebuilt with `scripts/build-service-page.py`.
   - `playbooks/fees.json` and `playbooks/fees-renditions.json` keep the branch's version, and
     `python3 scripts/fees.py snapshot` is run once every sentence the check prints has been read.
   - `scripts/content-backlog.md` keeps main's version. Any row whose angle asks for the firm's prices is reworded to
     ask what moves the cost and how the fee is settled. Three subjects the FAQ page answers only in a paragraph are
     added to it as article items: leaving a commercial lease early, a landlord changing the locks over unpaid rent, and
     changing the locks at home after separation.
2. Run `python3 scripts/propagate-chrome.py`, then `python3 scripts/check-publish.py`,
   `python3 scripts/check-article-images.py` and `python3 scripts/refresh-google-rating.py`. All must pass.
3. Read the merged pages once more for law and for price, and look at the front page, a hub, a service page, an article
   and the contact page on a phone and a laptop.

## Publishing

1. Run `python3 playbooks/redesign-2026-12/release-dates.py`, which moves the dates of every page to the day in
   Melbourne, and run the gate again. Never add `--law-read`: the law on these pages was not read again for the design.
2. Set the day in the heading of the DECISIONS.md entry, commit, and push the branch to main as one merge.
3. When GitHub Pages has finished, open the front page, a hub, a service page, an article, the fees page and the
   contact page on the live address, on a phone width and a laptop width, and send no form.
4. Run `python3 scripts/indexnow.py --both` with the .html path of every page that changed, and `/sitemap.xml`.

What changes the same day outside this repository is listed in the firm's private repository, in `fees/README.md`.

## Undoing it

`git revert -m 1` of the merge commit titled "Publish the new design of December 2026" puts the whole site back as it was,
prices, film and design together. An article published since then was written for the new design, so its page, its cards
and its links are looked at after the revert. To put only
the prices back, follow `fees/README.md` in the private repository. The film's files are still in `assets/video`, and
the front page as it stood before the change is in the history at commit a0b84b6.
