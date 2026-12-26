/* Spencer Alexander Lawyers, small site behaviours. The front page's opening is separate, in dawn.js. */
(function () {
  "use strict";
  document.documentElement.classList.add("js");
  // A number stays on the line with its unit, so 21 never parts from days, and so does a section or a Part of an Act with its
  // number, a heading, a link or the opening lines beneath a heading never break inside a hyphenated word, and a few names and
  // phrases, such as Box Hill, de facto and Family Law, are never broken over two lines.
  // The pages keep plain spaces, so the words stay the same for search and for whoever edits them.
  var body = document.getElementById("main");
  if (body && document.createTreeWalker) {
    var units = /(\d) (?=(?:business )?(?:days?|weeks?|months?|years?|hours?|minutes?|per cent|million|Main|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|January|February|March|April|June|July|August|September|October|November|December)\b)/g;
    var texts = function (el, test) {
      var walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null, false), n, found = [];
      while ((n = walk.nextNode())) if (test.test(n.data)) found.push(n);
      return found;
    };
    texts(body, /\d | \d|\bde facto\b|\bBox Hill\b|\bPart [IVX]|\b(?:Family|Commercial) Law\b|\bEstates\b|\bno win\b/i).forEach(function (n) {
      var kept = n.data.replace(units, function (all, digit) { return digit + "\u00a0"; }).replace(/\b(sections?|rules?|regulations?|clauses?|items?|parts?|schedule|suite) (?=\d)/gi, function (all, word) { return word + "\u00a0"; }).replace(/\bPart (?=[IVX]+[A-Z]?\b)/g, "Part\u00a0").replace(/\b(?:de (?=facto\b)|Box (?=Hill\b))/gi, function (all) { return all.trim() + "\u00a0"; }).replace(/\b(?:(?:Family|Commercial) Law|Wills (?:and|&) Estates|no win, no fee)\b/g, function (all) { return all.replace(/ /g, "\u00a0"); });
      if (kept !== n.data) n.data = kept;
    });
    Array.prototype.forEach.call(body.querySelectorAll("h1:not(.dawn__title), h2, h3, summary"), function (el) {      // nor does a small word stand alone at the end of a line in a heading
      texts(el, /\S/).forEach(function (n) { n.data = n.data.replace(/(^|[\s(])(a|an|the|my|our|your|we|it|I|who)\s(?=\S)/g, function (all, before, word) { return before + word + "\u00a0"; }); });
      if (/[.?]\s+[^\s.?][^.?]{2,15}\?\s*$/.test(el.textContent)) texts(el, /[^\s.?][^.?]{2,15}\?\s*$/).forEach(function (n) { n.data = n.data.replace(/[^\s.?][^.?]{2,15}\?\s*$/, function (last) { return last.replace(/ (?=\S)/g, "\u00a0"); }); });      // and a short question at the end of one, such as What can I do, keeps its words together
    });
    // A title in two parts, such as Retail leases in Victoria: what tenants must check before signing, breaks between them
    // wherever that takes no more lines, so that no line ends on the first word of the second part. A title that is folded away
    // when the page opens is measured the moment it is shown.
    var parted = [], unfold = window.ResizeObserver ? new ResizeObserver(function () { part(); }) : null;
    Array.prototype.forEach.call(body.querySelectorAll("h1:not(.dawn__title), h2, h3, .related__link"), function (el) {
      var n = texts(el, /[:.?]\s+\S/)[0], first = n && /^\s*\S[^]{10,}?[:.?]\s+(?=\S)/.exec(n.data);
      if (!first) return;
      var home = n.parentNode, second = n.splitText(first[0].length), line = document.createElement("span"), half = [document.createElement("span"), document.createElement("span")], i = 0;
      while (home.firstChild) { if (home.firstChild === second) i = 1; half[i].appendChild(home.firstChild); }
      line.appendChild(half[0]); line.appendChild(half[1]); home.appendChild(line); parted.push(line);
    });
    var part = function () {
      var tall = function (line) { return line.getBoundingClientRect().height; };
      parted.forEach(function (line) { line.className = "parts"; });
      var before = parted.map(tall);
      parted.forEach(function (line) { line.className = "parts is-parted"; });
      parted.map(tall).forEach(function (now, i) {
        if (now > before[i] + 6) parted[i].className = "parts";
        if (unfold) unfold[now ? "unobserve" : "observe"](parted[i]);
      });
    };
    if (parted.length) {
      var again = null; part();
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(part);
      window.addEventListener("resize", function () { clearTimeout(again); again = setTimeout(part, 150); });
    }
    // A long paragraph never ends on a scrap of a line: its last few short words go down together.
    var few = window.innerWidth < 700 ? 13 : 22;
    Array.prototype.forEach.call(body.querySelectorAll("p, li, dd, .step__d"), function (el) {
      var end = el.lastChild; if (!end || end.nodeType !== 3 || el.textContent.length < 140) return;
      var said = end.data.replace(/\s+$/, ""), cut = said.indexOf(" ", Math.max(said.length - few, 0));
      if (cut >= 0) end.data = said.slice(0, cut + 1) + said.slice(cut + 1).replace(/ /g, "\u00a0");
    });
    Array.prototype.forEach.call(document.querySelectorAll(".btn[href^='tel:']"), function (el) {
      texts(el, /\d/).forEach(function (n) { n.data = n.data.replace(/\(0\d\) \d{4} \d{4}/, function (all) { return all.replace(/ /g, "\u00a0"); }); });
    });
    Array.prototype.forEach.call(body.querySelectorAll("h1, h2, h3, summary, main a, .pagehero__lead, .article__lead, .lead, .brief > p:not(.brief__by), .post-card__excerpt"), function (el) {
      texts(el, /[a-z]-[a-z]/i).forEach(function (n) {
        var line = document.createElement("span");
        n.data.split(/([a-z]+(?:-[a-z]+)+)/i).forEach(function (part, i) {
          if (i % 2) { var whole = document.createElement("span"); whole.className = "nowrap"; whole.textContent = part; line.appendChild(whole); }
          else if (part) line.appendChild(document.createTextNode(part));
        });
        n.parentNode.replaceChild(line, n);
      });
    });
  }
  // On a phone the two lists under each practice area fold beneath their own headings, so all three areas are in reach within
  // a few swipes. Without scripts, and on wider screens, every service simply shows.
  var sides = document.querySelectorAll(".area__side");
  if (sides.length) {
    var narrow = window.matchMedia("(max-width: 56.1875em)"), opened = [];
    try { opened = JSON.parse(sessionStorage.getItem("lists")) || []; } catch (err) { /* no-op */ }
    var fold = function () {
      Array.prototype.forEach.call(sides, function (side, i) {
        var head = side.querySelector("h4"), list = side.querySelector("ul"), button = head.querySelector("button");
        if (narrow.matches && !button) {
          button = document.createElement("button");
          button.type = "button";
          button.className = "area__fold";
          while (head.firstChild) button.appendChild(head.firstChild);
          head.appendChild(button);
          list.id = "services-" + (i + 1);
          list.hidden = opened.indexOf(list.id) < 0;
          button.setAttribute("aria-controls", list.id);
          button.setAttribute("aria-expanded", list.hidden ? "false" : "true");
          button.addEventListener("click", function () {
            var open = list.hidden;
            list.hidden = !open;
            button.setAttribute("aria-expanded", open ? "true" : "false");
            opened = opened.filter(function (id) { return id !== list.id; }).concat(open ? [list.id] : []);
            try { sessionStorage.setItem("lists", JSON.stringify(opened)); } catch (err) { /* no-op */ }
          });
        } else if (!narrow.matches && button) {
          while (button.firstChild) head.appendChild(button.firstChild);
          head.removeChild(button);
          list.hidden = false;
        }
      });
    };
    fold();
    if (narrow.addEventListener) narrow.addEventListener("change", fold);
  }
  // Mobile menu toggle
  var toggle = document.querySelector("[data-nav-toggle]");
  var menu = document.getElementById("mobile-menu");
  if (toggle && menu) {
    // The menu covers the page, so nothing behind it can be reached while it is open
    var behind = document.querySelectorAll("main, .site-footer, .mobile-bar, .skip-link");
    var setMenu = function (open) {
      menu.classList.toggle("is-open", open);
      document.body.classList.toggle("menu-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      Array.prototype.forEach.call(behind, function (el) { el.inert = open; });
    };
    // The open menu is a step in the history, so the phone's Back button closes it and leaves the page where it was.
    // A page chosen from the menu takes that step's place, so one Back returns to where the visitor was reading.
    var stepped = function () { return !!(history.state && history.state.menu); };
    var shutMenu = function () { if (stepped()) history.back(); else setMenu(false); };
    toggle.addEventListener("click", function () {
      if (menu.classList.contains("is-open")) { shutMenu(); return; }
      setMenu(true);
      try { history.pushState({ menu: 1 }, ""); } catch (err) { /* no-op */ }
    });
    window.addEventListener("popstate", function () { setMenu(false); });
    menu.addEventListener("click", function (e) {
      var a = e.target.closest("a");
      if (!a) return;
      // A call or an email leaves the menu as it is, so nothing here can get in the way of the phone, and Back still closes it
      if (/^(tel|mailto):/.test(a.href)) return;
      setMenu(false);
      if (a.origin === location.origin && !e.defaultPrevented && !e.metaKey && !e.ctrlKey && !e.shiftKey && stepped()) { e.preventDefault(); location.replace(a.href); }
    });
    // A window widened past the phone layout closes it
    window.matchMedia("(min-width: 68.75em)").addEventListener("change", function (e) { if (e.matches && menu.classList.contains("is-open")) shutMenu(); });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      if (menu.classList.contains("is-open")) { shutMenu(); toggle.focus(); return; }
      // A practice menu closes whether the pointer or the keyboard opened it. The keyboard stays on the area's name, and the
      // menu opens again once the pointer or the keyboard has left it and come back.
      var on = document.activeElement, group = document.querySelector(".site-nav__group:hover") || (on && on.closest && on.closest(".site-nav__group"));
      if (!group) return;
      if (group.contains(on)) group.querySelector("a").focus();
      group.classList.add("is-shut");
      var again = function (ev) {
        if (ev.type === "focusout" && group.contains(ev.relatedTarget)) return;
        group.classList.remove("is-shut"); group.removeEventListener("mouseleave", again); group.removeEventListener("focusout", again);
      };
      group.addEventListener("mouseleave", again); group.addEventListener("focusout", again);
    });
  }
  // The header lies clear over a page's opening picture, then comes back as a slim bar once that picture has passed, or on a
  // phone as soon as the headline has, because the Menu is how a phone finds its way
  var head = document.querySelector(".site-header--over"), first = document.querySelector(window.matchMedia("(max-width: 43.6875em)").matches ? "main h1" : ".dawn, .masthead");
  if (head && first && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      var now = entries[entries.length - 1], past = !now.isIntersecting && now.boundingClientRect.top < 0; // the latest word, where two arrive together
      head.classList.toggle("site-header--over", !past);
      head.classList.toggle("site-header--bar", past);
    }, { rootMargin: "-68px 0px 0px 0px" }).observe(first);
    // The bar is dark while a dark part of the page passes beneath it and ivory while a light one does
    var dark = document.querySelectorAll(".dawn, .masthead, .area__pic, .limits, .reviews, .reach--urgent, .sunup, .site-footer"), under = [], eye = null;
    var look = function () {
      if (eye) eye.disconnect();
      under = [];
      eye = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          var i = under.indexOf(e.target);
          if (e.isIntersecting && i < 0) under.push(e.target);
          if (!e.isIntersecting && i > -1) under.splice(i, 1);
        });
        head.classList.toggle("site-header--night", under.length > 0);
      }, { rootMargin: "-36px 0px " + (38 - window.innerHeight) + "px 0px" });
      Array.prototype.forEach.call(dark, function (d) { eye.observe(d); });
    };
    look();
    var size = window.innerHeight;
    window.addEventListener("resize", function () { if (Math.abs(window.innerHeight - size) > 120) { size = window.innerHeight; look(); } });
    // On a phone it slides away as the page is read down and is back at the first movement up. The call bar and the Quick exit stay.
    var small = window.matchMedia("(max-width: 43.6875em)"), last = window.pageYOffset, turn = last;
    window.addEventListener("scroll", function () {
      var y = Math.max(0, window.pageYOffset), down = y > last;
      if (down !== (last > turn)) turn = last;
      last = y;
      if (!small.matches || Math.abs(y - turn) < (down ? 48 : 10)) return;
      head.classList.toggle("site-header--away", down && !head.contains(document.activeElement) && !document.body.classList.contains("menu-open"));
    }, { passive: true });
    head.addEventListener("focusin", function () { head.classList.remove("site-header--away"); });
  }
  // The fixed call bar on phones steps aside while one of the page's own call buttons is on screen, and while the menu is open
  var calls = document.querySelectorAll("main .btn[href^='tel:'], .reach--urgent > a[href^='tel:'], .close__call");
  if (calls.length && "IntersectionObserver" in window) {
    var shown = [];
    var watch = new IntersectionObserver(function (entries) {
      // The whole button must be on screen: a button cut off at the bottom edge never hides the bar (23 Nov 2026,
      // when a short phone screen showed three quarters of the button and no bar)
      entries.forEach(function (e) {
        var i = shown.indexOf(e.target), whole = e.isIntersecting && e.intersectionRatio >= 0.98;
        if (whole && i < 0) shown.push(e.target);
        if (!whole && i > -1) shown.splice(i, 1);
      });
      document.body.classList.toggle("cta-visible", shown.length > 0);
    }, { threshold: [0, 0.5, 0.98, 1] });
    Array.prototype.forEach.call(calls, function (c) { watch.observe(c); });
  }
  // Current year in footer
  var y = document.querySelector("[data-year]");
  if (y) { y.textContent = new Date().getFullYear(); }

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // One page dissolves into the next by a rule in the stylesheet. A browser that skips the change reports it as an error, which it is not
  window.addEventListener("unhandledrejection", function (e) {
    var msg = e.reason && (e.reason.message || e.reason);
    if (msg && /Transition was (skipped|aborted)/.test(String(msg))) { e.preventDefault(); }
  });

  // Scroll reveal, a progressive enhancement; content is never hidden without JS + IO
  if ("IntersectionObserver" in window && !reduceMotion) {
    // Headings, lists and pictures only. Prices, time limits, answers and anything a visitor came to read stay put.
    var revealSel = [
      ".section-head", ".practice__open > *", ".principal__quote", ".principal__row > *", ".review-card", ".work .axis > *", ".work .step", ".process-row .step", ".process .step",
      ".home-insights .axis > *", ".post-card", ".featured", ".bio__media", ".bio__body", ".cred", ".author-card", ".close .axis > *"
    ].join(",");
    var revealEls = Array.prototype.slice.call(document.querySelectorAll(revealSel));
    if (revealEls.length) {
      document.documentElement.classList.add("js-reveal");
      var finish = function (el) {
        if (el.classList.contains("is-inview")) { return; }
        el.classList.add("is-inview");
        // Hand transitions back to the original styles once the entrance is done
        setTimeout(function () {
          el.classList.remove("reveal", "is-inview");
          el.style.transitionDelay = "";
        }, 980);
      };
      var vh = window.innerHeight || document.documentElement.clientHeight;
      // Anything already on the first screen paints complete; only what sits below gets the entrance
      revealEls = revealEls.filter(function (el) {
        var r = el.getBoundingClientRect();
        return !(r.top < vh * 0.96 && r.bottom > 0);
      });
      // Blocks side by side in a row arrive together, each a moment after the one before it, and never one without the
      // others. Blocks stacked down a phone come with the scroll.
      var tops = revealEls.map(function (el) { return el.offsetTop; }), row, rows = [];
      revealEls.forEach(function (el, n) {
        el.classList.add("reveal");
        if (!n || revealEls[n - 1].parentNode !== el.parentNode || tops[n - 1] !== tops[n]) { row = []; }
        el.style.transitionDelay = Math.min(row.length, 3) * 70 + "ms";
        row.push(el);
        rows.push(row);
      });
      var slim = window.matchMedia("(max-width: 39.9375em)").matches;
      var ioFired = false;
      var io = new IntersectionObserver(function (entries) {
        ioFired = true;
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          rows[revealEls.indexOf(entry.target)].forEach(function (el) {
            if (!el.classList.contains("reveal")) { return; }
            io.unobserve(el);
            finish(el);
          });
        });
      }, slim ? { threshold: 0 } : { rootMargin: "0px 0px -4% 0px", threshold: 0 });
      revealEls.forEach(function (el) { io.observe(el); });
      // A control reached by keyboard is never left transparent. The observer ignores the lowest strip of the
      // screen, so a link there could hold focus while still invisible; focus entering a block shows it at once
      // (23 Nov 2026).
      document.addEventListener("focusin", function (e) {
        var el = e.target && e.target.closest ? e.target.closest(".reveal") : null;
        while (el) {
          io.unobserve(el);
          el.classList.remove("reveal", "is-inview");
          el.style.transitionDelay = "";
          el = el.parentElement ? el.parentElement.closest(".reveal") : null;
        }
      });
      // Canary: if IO never fires (hidden or throttled contexts), drop the effect entirely
      setTimeout(function () {
        if (!ioFired) {
          io.disconnect();
          document.documentElement.classList.remove("js-reveal");
          revealEls.forEach(function (el) {
            el.classList.remove("reveal", "is-inview");
            el.style.transitionDelay = "";
          });
        }
      }, 1200);
    }
  }

  // Same-page anchor scrolling, explicit so it works even in embedded previews
  // that block native hash-jump scrolling. Never uses scrollIntoView.
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a) return;
    var id = a.getAttribute("href").slice(1);
    if (!id) return;
    var el = document.getElementById(id);
    if (!el) return;
    e.preventDefault();
    if (el.tagName === "DETAILS") el.open = true;
    // On phones the Quick exit strip sits above the sticky header, so the landing point moves down by its height
    var off = parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 84;
    var top = el.getBoundingClientRect().top + (window.pageYOffset || document.documentElement.scrollTop) - off;
    if (top < 0) top = 0;
    try { history.pushState(null, "", "#" + id); } catch (err) { /* no-op */ }
    window.scrollTo({ top: top, behavior: reduceMotion ? "auto" : "smooth" });
    if (!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "-1");
    try { el.focus({ preventScroll: true }); } catch (err) { el.focus(); }
  });


  // The articles page: a search, the practice areas and Show more. The area a visitor chose is kept in the address, so the page
  // comes back as it was left. The words typed are kept with the page and never in the address, because an address stays in the
  // browsing history and a person may be typing about someone at home. The grid is complete without any of it.
  (function () {
    var filters = document.querySelector("[data-filters]"), grid = document.querySelector("[data-insights-grid]");
    var more = document.querySelector("[data-load-more]"), find = document.getElementById("find"), told = document.querySelector(".find__count");
    if (!filters || !grid || !find || !told) return;
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".post-card")), was = new URLSearchParams(location.search);
    // The newest article stands above the grid, so it joins the grid whenever a visitor searches or chooses an area
    var top = document.querySelector(".featured"), lead = null, head = document.querySelector(".section-head--filters");
    if (top && cards.length) {
      lead = cards[0].cloneNode(true);
      lead.classList.remove("reveal", "is-inview"); lead.style.transitionDelay = "";      // the copy is made after the blocks that settle into place are marked, so it would wait for ever
      [["picture", "picture"], [".post-cat", ".post-cat"], [".post-card__title", ".featured__title"], [".post-card__excerpt", ".featured__excerpt"], [".post-card__meta", ".post-meta"]].forEach(function (p) {
        var to = lead.querySelector(p[0]), from = top.querySelector(p[1]);
        if (to && from) to.innerHTML = from.innerHTML;
      });
      ["data-first", "data-words"].forEach(function (a) { lead.querySelector(".post-card__body").setAttribute(a, top.querySelector(".featured__body").getAttribute(a) || ""); });
      lead.querySelector(".post-card__meta").insertAdjacentHTML("afterbegin", '<span class="post-card__area">' + top.querySelector(".post-cat").innerHTML + '<span class="dot"> \u00b7 </span></span>');
    }

    // What a visitor types is read the way people speak. The words clients use for a subject stand on the card of the article
    // about it, in data-words, and the few it should come first for in data-first, so a new article brings its own.
    var little = " a an and are as at be been by can could do does for from had has have how i if in is it me my of on or our should that the their them they to was what when where which who whom whose why with would you your lawyer lawyers solicitor solicitors about all did co get gets got getting he her him he his just new out over she so step still up us we non not no never wont cant dont didnt doesnt hasnt havent isnt wasnt im ive id theyre theres hes shes strange stranger fiance bf gf uncle aunt cousin flatmate housemate stepdad stepfather stepmum stepmother away need needs want wants wanted treat treats treated help please advice someone something somebody anyone any see seen today legal law legally keeps coming goes going go went now after before then than there here this these those but because back also only really very many more some too under into off down through between while without vs am were done doing make made says said say tell told asking ask question happens happen happened best good right rights way thing things give gives gave given let lets take takes long lose losing every second other talking one against alone melbourne victoria box hill australia australian ";
    var plain = function (t) { return " " + t.toLowerCase().replace(/['\u2019]/g, "").replace(/[^a-z0-9]+/g, " ") + " "; };
    // The part a word shares with its other forms, so hits and hitting are read as hit, and refused and refusing as refuse
    var root = function (w) {
      if (w.length < 4 || w === "parenting" || w === "police") return w;
      w = /ie[sd]$/.test(w) ? (w.length > 4 ? w.slice(0, -3) + "y" : w.slice(0, -1)) : /[^sui]s$/.test(w) ? w.slice(0, -1) : w;
      var cut = w.replace(/(?:ing|ed)$/, "");
      if (cut !== w && cut.length > 2 && !/eed$/.test(w) && /[aeiouy]/.test(cut)) w = /([bdgmnprt])\1$/.test(cut) ? cut.slice(0, -1) : cut;
      return w.length > 4 ? w.replace(/e$/, "") : w;
    };
    var word = function (w) { return { w: w, r: root(w) }; };
    var words = function (t) { return plain(t || "").split(" ").filter(Boolean).map(word); };
    var like = function (q, k) { return q.w === k.w || q.r === k.r || ((q.open || q.w.length > 4) && k.w.indexOf(q.w) === 0) || (k.r.length > 4 && q.w.indexOf(k.r) === 0); };
    var within = function (q, all) { return all.some(function (k) { return like(q, k); }); };
    // A word of danger, or one that shows it is about something else, must be whole, so that contract never reads as control
    var same = function (q, all) { return all.some(function (k) { return q.w === k.w || (!q.open && q.r === k.r); }); };
    // Someone close to the person typing
    var close = / (?:he|she|hes|shes|exs?|husband|hubby|wife|missus|partner|boyfriend|girlfriend|bf|gf|fiance|stepdad|stepfather|flatmate|housemate|roommate) | (?:father|dad|mother|mum|brother|sister|son|daughter|uncle|aunt|cousin|nephew|niece|in law|neighbou?r) (?:\w+ ){1,6}?(?:me|us|my|our|the kids|the children) /;
    // Phrases that mean one thing. In will he the first word is a verb and never a document, and hit me is violence whoever did it.
    var said = [
      [/ will (?=(?:it|i|he|she|they|we|you|be|not|this|that|a|an|my|the|our|his|her|their|there|police|court|child|children|kids|people|someone|anyone|have|take|kill|hurt|get|go|cost|happen|lose) )/, " "],
      [/ (he|she|it|they|we|you|i|who|what|when|where|how|why|which|long|much|that|ex|husband|wife|partner|boyfriend|girlfriend|brother|sister|nobody|someone|everyone|court|police|judge|children|kids|child|son|daughter) will /, function (all, who) { return " " + who + " "; }],
      // A bill, a claim and a letter also hit and threaten, and a police check is only a check
      [/ hit (?:me |us )?with (?:an? |the )?(?:\w+ ){0,2}?(?=lawsuit|bill|claim|demand|invoice|fine|costs?|fees?|tax|notice)/, " "],
      [/ (?:hit and run|(?:hit|knocked over|run over) by a (?=car|truck|bus|van)) ?/, " accident "],
      [/ (?:threatening|threatened|threatens|threaten|threats?)(?: me| us)?(?: with| of| to take (?:me|us) to)? (?=legal|court|letter|to sue|solicitor)| letter threatening | police (?=check)/, " letter "],
      // What one person does to another at home is read before the rest, because whoever types it may type only once
      [/ (?:he|she|husband|wife|ex|spouse|boyfriend|girlfriend) (?:has |just )?(?:locked|kicked|threw|thrown) me out /, " violence separated "],
      [/ (?:hits?|hitting|beats?|beaten|beating|punch(?:ed|es|ing)?|kick(?:ed|s|ing)?|chok(?:e[ds]?|ing)|strangl(?:e[ds]?|ing)|slap(?:ped|s|ping)?|bash(?:ed|es|ing)?|smack(?:ed|s)?|scratch(?:ed|es)?|grab(?:bed|s|bing)?|shov(?:e[ds]?|ing)|push(?:ed|es|ing)?|hurt(?:s|ing)?|rap(?:e[ds]?|ing)|grop(?:e[ds]?|ing)|touch(?:ed|es|ing)?|molest(?:ed|s|ing)?|kill(?:ed|s|ing)?|stab(?:bed|s|bing)?|burn(?:t|ed|s)?|bit|bites?|threw|lock(?:s|ed)?|follow(?:ed|s|ing)?|chas(?:e[ds]?|ing)|sh(?:ook|akes?|aking)|bel(?:t|ts|ted)|smother(?:ed|s)?|drug(?:ged|s)) (?:(?:me|us) (?!out |into |to it )|(?:my|our|the|his|her) (?=kids?|children|child|son|daughter|baby|mum|mother|sister|dog|cat|pets?|animals?))/, " assaulted "],
      [/ (?:broke|broken|fractured|twist(?:ed|s)|pull(?:ed|s)|grab(?:bed|s)|squeez(?:ed|es)|bit|bruised|scratched|slapped|punched|hit) my (?=arm|nose|jaw|rib|finger|hand|leg|wrist|hair|face|neck|throat|head|eye|mouth|teeth|shoulder)/, " assaulted "],
      [/ (?:hit|beaten|punched|kicked|slapped|bashed|choked|strangled|grabbed|pushed|bitten|burnt|locked in) by (?:my|his|her|our|the) /, " assaulted "],
      [/ (?:hands?|arms?|knife|gun|pillow) (?:around|round|on|over|to|against|at) my (?=neck|throat|mouth|face|head)| by (?:the|my) (?:throat|neck|hair|arm|wrists?) | hands off me | stop when i (?:say|said) (?:no|stop) /, " assaulted "],
      [/ (?:swings?|swung|lash(?:es|ed)(?: out)?|lung(?:es|ed)|came|comes|went|goes|flew|chuck(?:s|ed)|hurl(?:s|ed)|dr(?:ove|ives)|point(?:s|ed)|aim(?:s|ed)) (?:\w+ ){0,3}?(?:at|for) (?:me|us|my (?:kids|son|daughter|mum)) /, " assaulted "],
      [/ (?:pin(?:s|ned)|held|holds|knock(?:s|ed)|tie[sd]|drag(?:s|ged)|threw|throws|pushe[sd]|put|st(?:ood|ands|anding)) (?:me |us )?(?:down|over me|out of|across|along|over|up against|against|up against the wall|by the|to the|in (?:the )?hospital) /, " assaulted "],
      [/ (?:forc(?:e[sd]?|ing)|makes?|made|making|taking) me (?:\w+ ){0,3}?(?:to |into )?(?:marry|marriage) | forced marriage | marks on (?:them|him|her|me|my) | (?:scard|skared|scaird) /, " assaulted "],
      [/ (?:forc(?:e[sd]?|ing)|makes?|made) me (?:to |into )?(?:have |having )?sex | forc(?:e[sd]?|ing) (?:himself|herself|themselves) on /, " assaulted "],
      [/ (?:shouts?|shouting|yells?|yelling|screams?|screaming|swears?|swearing|spits?|spitting|spat|(?:throws?|threw|throwing)(?: \w+){1,3}) (?:at|on|in) (?:me|us|my face|(?:the|my|our) (?:kids|children|baby)) /, " assaulted "],
      [/ (?:breaks?|broke|breaking|smash(?:ed|es|ing)?|punch(?:ed|es|ing)?|kick(?:ed|s|ing)?|throws?|threw|throwing|trash(?:ed|es)?|wreck(?:ed|s)?|damaged|destroy(?:ed|s)?|burnt?|cut up|ripped|slash(?:ed|es)|busted|set fire to|setting fire to) (?:up |down |in )?(?:my |our |the |a |his )?(?:holes? in (?:the |my |our )?)?(?=things|stuff|wall|door|window|phone|tv|clothes|furniture|plates|belongings|house|car |laptop|computer|glasses|tyres|front door|photos)/, " violence "],
      [/ (?:broke|breaks|broken|breaking|barged|hacked|hacks) (?:into |in to )?(?:my|our) (?=house|home|flat|unit|apartment|place|room|car|phone|email|facebook|accounts?)/, " violence "],
      [/ (?:keeps|keep|always|constantly|wont stop|stop) (?:texting|calling|ringing|messaging|emailing|contacting|coming|turning up|showing up|driving past|following|sending|watching|asking where) /, " stalking "],
      [/ (?:shows?|showed|showing|turns?|turned|turning|comes?|came|coming)(?: up)?(?: drunk| angry| unannounced| uninvited)? (?:(?:at|to|outside) (?:my|our) (?:work|house|home|door|place|school)|near (?:me|us|(?:the|my|our) (?:kids|children|house))) /, " stalking "],
      [/ (?:wait(?:s|ing|ed)?|park(?:s|ed|ing)?|sit(?:s|ting)?|hang(?:s|ing)|stand(?:s|ing)|lurk(?:s|ing)) (?:\w+ ){0,3}?outside (?=my|our|the (?:house|school))/, " stalking "],
      [/ (?:watch(?:es|ing|ed)?|spy(?:ing)?|spies|track(?:s|ed|ing)?|film(?:s|ed|ing)?|follow(?:s|ed|ing)?) (?:on )?(?:me |us |my (?=house|home|phone|kids|children|car|every)|our (?=house|home)|the (?=house|kids))/, " stalking "],
      [/ (?:cameras?|tracker|gps|airtag|spyware) (?:on|in|inside|around|outside) (?:my|our|the (?=house|home|car|bedroom|bathroom)) ?| (?:drives?|drove|driving|walks|walked) past (?:me|my|our) /, " stalking "],
      [/ (?:found|find|finds|finding|knows?|checks?|checking|asks?|asking) (?:out |me )?where (?:i|we|ive) (?=live|work|am|go|was|have been|been|moved)| checks? (?:the |my )?(?:kms?|odometer|mileage|receipts) /, " stalking "],
      [/ (?:naked|nude|intimate|sexual|private) (?:photos?|pics?|pictures?|images?|videos?) | (?:shar(?:e[ds]?|ing)|sen(?:d|ds|t|ding)|post(?:s|ed|ing)?|leak(?:s|ed|ing)?) my (?=photos|pictures|pics|nudes|videos)| (?:photos?|pics?|pictures?|videos?) of me | black eye | (?:his|her) fists? /, " assaulted "],
      [/ leave (?:me|us|her|him) alone | i know its (?:him|her) | (?:horrible|nasty|abusive|vile|disgusting|creepy|threatening) (?:messages?|texts?|emails?|calls?|voicemails?) | sen(?:t|ds|ding) (?:someone|people|(?:his|her) (?:mates?|friends?|brothers?|family)) (?:to|round|around|over) /, " stalking "],
      [/ (?:wont|will not|doesnt|does not|didnt|never|not) let (?:me|us) (?:leave|out|go|work|sleep|eat|drive|call|study|see (?:my |any |the |a )?(?:family|friends?|anyone|mum|mother|parents|sister|brother|doctor)|(?:have|use|spend|get) (?:any |a |my |the |own |bank )*(?:money|phone|car|friends|job|card|account|keys|medication)|(?:talk|speak) to (?:my |our )?(?:family|friends?|anyone|anybody|people|mum|mother|parents|sister|brother|doctor)) /, " coercive "],
      [/ (?:prove|proove) (?:to him |to her )?where i | i have to ask (?:before|him|her|permission|to|if) | my (?:pay|wages|salary|pension|money) (?:goes|gets paid|is paid|went|has to go) (?:in)?to (?:his|her) | (?:ran up|racked up|took out) (?:\w+ ){1,4}?in my name | (?:in|into) a home if i | so (?:that )?i (?:cant|cannot|couldnt) (?:leave|get out|get away|go|call|contact|drive|see|work|sleep) | on eggshells | (?:im|i am) not allowed (?!to see (?:my |the |our )?(?:kids|children|child|son|daughter))| (?:makes?|made|making) me (?:ask|beg|account for|show him|show her|hand over|quit) | forc(?:e[sd]?|ing) me to | (?:gives?|giving|leaves?) (?:me|us) (?:with )?no money /, " coercive "],
      [/ (?:takes?|took|taking|hides?|hid|hiding|stole|keeps|kept|has|holds|controls?|cut up|wont give me|wont give) (?:all )?(?:of )?my (?:\w+ and )?(?:phone|keys|passport|medication|medicine|insulin|inhaler|pills|tablets|hearing aids?|glasses|wheelchair|licence|pay|wages|bank cards?|cards?) | takes? all (?:of )?my money /, " coercive "],
      [/ (?:checks?|checking|goes through|going through|went through|reads?|reading|monitors?|monitoring|can see) (?:all )?(?:of )?my (?=phone|messages|emails?|texts|bag|purse|wallet|things|computer|mail|location|bank|facebook|every )| from (?:a |his |her )?(?:fake|blocked|private|unknown) (?:accounts?|numbers?|profiles?) /, " coercive "],
      [/ (?:he|she|husband|wife|partner|ex|boyfriend|girlfriend) (?:has )?(?:controls?|controlled) | controls (?:me|us|everything|my (?:money|life)|what i|who i|where i) | controlling (?=husband|wife|partner|ex|boyfriend|girlfriend|man|woman|behaviou?r|relationship|father|dad|mother|mum|me|my|parent)| (?:he|she|hes|shes|is|very|so|too|being) controlling /, " coercive "],
      [/ ask(?:ing)? (?:him|her|my (?:husband|wife|partner)) for (?:money|permission|everything) | (?:puts?|putting) me down | (?:calls?|calling|called) me (?:names|stupid|crazy|fat|useless|worthless|ugly) | (?:im|i am) (?:worthless|useless|crazy|stupid|ugly|fat|mental|a prisoner)| prisoner in | isolat(?:e[ds]?|ing) (?:me|us) /, " coercive "],
      [/ (?:id|ill|i would|i will|make me) regret | (?:he|she|hell|shell|ex) (?:says? |said )?(?:he |she |hell |shell )?(?:will |can |might |going to |gonna )?(?:find|hunt|come for|come after|coming for|coming after) (?:me|us) | make sure i never see | (?:ill|i will|id|i would) never see (?:my|the|our) (?=kids|children|child|son|daughter)/, " threatening "],
      [/ (?:not|dont feel|do not feel|never|isnt|no longer) safe | might come back | safe (?:to|for me to) (?=call|email|text|contact|leave|go )/, " unsafe "],
      [/ (?:somewhere|anywhere) safe | safe (?:house|place|home|accommodation|room|way) | (?:womens?|crisis|emergency) (?:shelter|housing|accommodation) | (?:leave|leaving|get out|escape) (?:him |her |home |the house )?safely | nowhere (?:else )?to (?:go|stay|sleep) | (?:im|i am|we are|were|ive been|been) hiding (?!money|assets|cash|income) | where can (?:i|we) (?:go|stay|sleep) (?:tonight|now|safely|with (?:my|the) (?:kids|children)) /, " refuge "],
      [/ (?:get|getting|got) (?:out|away) (?:tonight|now|safely|of here) | (?:ran|run|running|escaped?|escaping|get|getting|got|flee|fled|hiding|hide|away) (?:away )?from (?:him|her|them|(?:my |the )?(?:husband|wife|partner|ex|boyfriend|girlfriend)) | (?:i|we|ive|weve) (?:just |have )?(?:ran away|fled|escaped) /, " refuge "],
      [/ (?:keep|get|stop) (?:my |the )?(?:ex|husband|wife|partner|boyfriend|girlfriend|him|her) (?:away|(?:from )?(?:contacting|calling|messaging|texting|coming|following|harassing|bothering|abusing|hurting|hitting|threatening)) /, " intervention "],
      [/ (?:dont|do not) want (?:him|her|my (?:ex|husband|wife|partner)) (?:near|around|anywhere near) /, " unsafe "],
      [/ (?:make|get|getting|want|force|forcing) (?:him|her|my (?:husband|wife|partner|ex|boyfriend|girlfriend)) (?:to leave|leave|out) /, " unsafe separated "],
      [/ restraining (?:orders? )?| protection (?:orders? |(?=from (?:my|him|her)))| need protection | protect (?:me|us|(?:my|the) (?:kids|children)) from (?=my|him|her|the|their)| (?:drop|withdraw|cancel|remove|lift) (?:the |my |this )?(?:order|ivo|avo) | order (?:dropped|withdrawn|cancelled|removed|lifted) | (?:if|when) (?:theres|there is|he has|she has|i have) an order | face (?:him|her) in court | exclusion (?:order|from|condition) /, " intervention "],
      [/ orders? (?:out )?against (?:me|my|him|her|us) /, " violence "],
      [/ (?:scared|afraid|frightened|terrified|worried|fear) (?:of|about) (?=losing|probate|court|going to court|paying|the cost|being sued|(?:the |my )?(?:divorce|will) )/, " "],
      [/ (?:wont|refuses to|refusing to|refused to|didnt|not|hasnt|never) (?:give|given|gave|bring|brought|hand|return|returned|send|sent)(?: me| us)?(?: back)?(?: the| my| our| his| her)? (?=kids|children|child|son|daughter|baby)/, " withheld "],
      [/ (?:left|leaves|leaving|moved|gone|ran away|disappeared) with (?:the |my |our |his |her )?(?=kids|children|child|son|daughter|baby)/, " withheld "],
      [/ (?:left|leaving|walked out on) (?:me|us) (?=for |after |with |$)|^ (?:my |the )?(?:husband|wife|partner|boyfriend|girlfriend|spouse) (?:has |just |is )*(?:left|leaving)(?: me| us)? $/, " separated "],
      [/ (?:leave|leaving|left|want out of) (?:my |our |the )?(?=husband|wife|spouse|marriage|relationship)/, " separated "],
      [/ (?:break|broke|broken|breaking|split|splitting) up /, " separated "],
      [/ before (?:we|i) (?:met|got together|moved in together) /, " property separated "],
      [/ (?:cheat(?:s|ed|ing)?|cheater|affair|unfaithful|infidelity) /, " separated divorce "],
      [/ chang(?:e|ed|ing) (?:the |my |our )?locks? /, function (all, at, text) { return / (?:landlord|tenant|lease|shop|business|company|premises|office|director|shareholder) /.test(text) ? " locks " : " locks separated "; }],
      [/ (?:changed|altered|rewrote) (?:his|her|their|the) will /, " changed contesting will "],
      [/ (?:not|never) (?:named |mentioned |included )?in (?:the |my |his |her |our |mums |dads |fathers |mothers )*will /, " left will "],
      [/ (?:no|without|without a|never (?:made|had|left|did|wrote) a|(?:didnt|did not) (?:leave|have|make) a|hasnt got a|has no) will /, " intestate "],
      [/ passed(?: away| on)? (?!out )/, " died "],
      [/ (?:father|dad|mother|mum|parent|parental)s? rights /, " custody "],
      [/ (?:(?:shared|equal|joint|full|sole) (?:care|custody|parenting)|(?:co )?parenting) /, " custody "],
      [/ pre nup(?:s|tial)? /, " prenup "],
      [/ (?:moving|move|moved|moves) in(?: with me| with us| together)? /, " defacto prenup "],
      [/ de ?facto /, " defacto "],
      [/ (?:no|without|without a|never made a) (?:enduring )?powers? of attorney /, " guardianship "],
      [/ powers? of attorney /, " attorney "],
      [/ (?:family|domestic) violence /, " violence "],
      [/ family trusts? /, " trust "],
      [/ estate plan(?:s|ning)? /, " will "],
      [/ make good /, " makegood "],
      [/ w(?:ou|i)nd(?:ing)? up /, " winding "],
      [/ (?:going|go|get|getting|start|starting|set up|setting up) (?:into |in |a |up )*(?:business|company) with /, " shareholders company start "],
      [/ (?:owner|owned|owners) /, " owner "],
      [/ how much /, " cost "],
      [/ (?:cant|cannot) afford to live /, " maintenance "],
      [/ (?:cant|cannot|unable to|struggling to) (?:pay|afford) /, " insolvent pay "],
      [/ (?:wont|refuses to|refusing to|refused to|hasnt|havent|has not|have not|didnt|not|never|not been|get|getting) (?:pay|paid|paying)(?: me| us)?(?: back)? /, " unpaid "]
    ];
    var pool = (lead ? [lead] : []).concat(cards).map(function (c) {
      var body = c.querySelector(".post-card__body"), area = c.querySelector(".post-cat").textContent.replace(/\s+/g, " ").trim();
      return { card: c, area: area, page: c.querySelector("a").getAttribute("href").replace("/insight-", ""), first: words(body.getAttribute("data-first")),
        title: words(c.querySelector(".post-card__title").textContent), words: words(body.getAttribute("data-words")), rest: words(c.querySelector(".post-card__excerpt").textContent + " " + area) };
    });
    // The lines beneath the search: one for a person who may be in danger, which also brings its article to the top, one for each
    // checklist, shown after the articles it belongs with, one for a question the FAQ page answers and one for a search that finds nothing
    var lines = Array.prototype.map.call(document.querySelectorAll(".find__also"), function (p) {
      var line = { p: p, words: words(p.getAttribute("data-words")), unless: words(p.getAttribute("data-unless")), quiet: words(p.getAttribute("data-quiet")), first: p.getAttribute("data-article"), after: (p.getAttribute("data-after") || "").split(" ").filter(Boolean) };
      if (line.first) pool.forEach(function (c) { if (c.page === line.first) { c.danger = line; c.words = c.words.concat(line.words); } });
      return line;
    });
    // A long word that is on no card is read as the nearest one that is, so seperation and divorse are understood
    var apart = function (a, b) {
      var before = [], row = [], i, j, next;
      for (j = 0; j <= b.length; j++) row[j] = j;
      for (i = 1; i <= a.length; i++) {
        next = [i];
        for (j = 1; j <= b.length; j++) {
          next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
          if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) next[j] = Math.min(next[j], before[j - 2] + 1);
        }
        before = row; row = next;
      }
      return row[b.length];
    };
    var known = function (q) { return pool.some(function (c) { return within(q, c.first) || within(q, c.title) || within(q, c.words) || within(q, c.rest); }); };
    var mend = function (q) {
      if (q.w.length < 6 || known(q)) return q;
      var near = null, least = q.w.length > 9 ? 2.5 : 1.5;
      pool.forEach(function (c) {
        c.first.concat(q.w.length > 6 ? c.title.concat(c.words) : []).forEach(function (k) {
          var gap = k.w.length > 4 && k.w[0] === q.w[0] ? apart(q.w, k.w) : 9;
          if (gap < least) { least = gap; near = k; }
        });
      });
      return near || q;
    };

    var hash = location.hash, asked = { "#commercial-law": "Commercial Law", "#wills-and-estates": "Wills & Estates", "#family-law": "Family Law" }[hash];
    var area = was.get("area") || asked || "all", every = was.has("every");
    if (!Array.prototype.some.call(filters.querySelectorAll("button"), function (b) { return b.getAttribute("data-cat") === area; })) area = "all";
    find.value = (history.state && history.state.find) || was.get("find") || "";
    var rest = null, show = function (rested) {
      var text = plain(find.value);
      said.forEach(function (s) { text = text.replace(s[0], s[1]).replace(s[0], s[1]); });
      var typed = text.split(" ").filter(function (w, i, a) { return w && little.indexOf(" " + w + " ") < 0 && a.indexOf(w) === i; }).map(word);
      // The last word may still be on its way, so it is read by its beginning, and until it has three letters it waits
      var last = typed[typed.length - 1];
      if (last && last.w === plain(find.value).trim().split(" ").pop() && !/\s$/.test(find.value) && !known(last)) {
        if (last.w.length < 3 || little.indexOf(" " + last.w) > -1) typed.pop(); else last.open = true;
      }
      typed = typed.map(mend);
      // Words of danger used about a business, a lease or an estate are not about a person's safety
      var all = words(text), risk = false, about = function (kind) { return lines.some(function (l) { return l.first && all.some(function (q) { return same(q, l[kind]); }); }); };
      var calm = !/ (?:assaulted|husband|wife|exs?|boyfriend|girlfriend) /.test(text) && about("unless");
      // What someone close does, told in words that no article knows, brings the line about danger too, unless it is about a death, an
      // illness or money, and where nothing else is found it brings the article as well
      var odd = close.test(text) && !about("unless") && !about("quiet") ? typed.filter(function (q) { return !known(q); }) : [];
      var care = odd.some(function (q) { return rested || !q.open || q.w.length > 4; });
      // A short last word may still be on its way, so it is read once more when the typing rests
      clearTimeout(rest);
      if (odd.length && !care) rest = setTimeout(function () { show(true); }, 900);
      // An article scores four for a word it comes first for, three for one in its title, two for one of its own words and one for
      // one in its description, and a word that few articles carry counts for more than a word that many do
      pool.forEach(function (c) { c.hits = c.score = 0; });
      typed.forEach(function (q) {
        var will = /^wills?$/.test(q.w), marks = pool.map(function (c) {
          return will && !/Wills/.test(c.area) ? 0 : within(q, c.first) ? 4 : within(q, c.title) ? 3 : within(q, c.words) ? (calm && c.danger && same(q, c.danger.words) ? 1 : 2) : within(q, c.rest) ? 1 : 0;
        });
        var some = marks.filter(Boolean).length;
        pool.forEach(function (c, i) { if (marks[i]) { c.hits++; c.score += marks[i] * Math.log(1 + pool.length / some); } });
        if (!calm) risk = risk || lines.some(function (l) { return l.first && same(q, l.words); });
      });
      var best = 0, most = 0, any = typed.length > 0, chosen = area !== "all" || any, n = 0, n2 = 0, none = !pool.some(function (c) { return c.score; });
      var here = function (c) { return area === "all" || c.area === area; };
      pool.forEach(function (c) { if (here(c)) { best = Math.max(best, c.score); most = Math.max(most, c.hits); } });
      pool.forEach(function (c, i) {
        c.shown = !any || (none ? care && !!c.danger : c.score > 0 && (c.score >= best / 2 || c.hits === most || (risk && !!c.danger)));
        c.order = (risk && c.danger ? -1000 : 0) - c.score + i / 1000;
        if (c.shown && !here(c)) n2++;
        c.shown = c.shown && here(c) && (c.card !== lead || chosen);
        if (c.shown) n++;
      });
      grid.classList.toggle("is-expanded", chosen || every);
      if (more) more.parentNode.hidden = chosen || every;
      if (top) top.hidden = chosen;
      if (head) head.hidden = chosen;
      if (lead && !chosen && lead.parentNode) grid.removeChild(lead);
      var row = pool.filter(function (c) { return c.card !== lead || chosen; }).sort(function (a, b) { return a.order - b.order; });
      row.forEach(function (c) { grid.appendChild(c.card); c.card.classList.toggle("is-hidden", !c.shown); });
      row = row.filter(function (c) { return c.shown; });
      Array.prototype.forEach.call(filters.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cat") === area ? "true" : "false"); });
      told.textContent = !chosen ? "" : any && most < typed.length && n ? (n === 1 ? "The closest article" : "The " + n + " closest articles") : n ? n + (n === 1 ? " article" : " articles") :
        n2 ? "No article under " + area.replace("&", "and") + " matches those words. Choose All articles to search every area." : "No article matches those words. Try other words, or call (03) 9125 8355.";
      // Every family law page carries the numbers for a person in danger and the Quick exit, and this page is one while family law is chosen or found
      var family = chosen && (area === "Family Law" || (any && row[0] && row[0].area === "Family Law"));
      lines.forEach(function (l) {
        var need = l.first ? risk || care || family : l.after.length ? row.slice(0, 2).some(function (c) { return l.after.indexOf(c.page) > -1; }) : l.words.length ? typed.some(function (q) { return within(q, l.words); }) && !all.some(function (q) { return same(q, l.unless); }) : !n && !n2;
        l.p.hidden = !need || !(any || l.first);
      });
      var u = new URLSearchParams();
      if (area !== "all") u.set("area", area);
      if (every && !chosen) u.set("every", "1");
      try { history.replaceState(find.value ? { find: find.value } : null, "", location.pathname + (u.toString() ? "?" + u : "") + (asked && area !== asked ? "" : hash)); } catch (err) { /* no-op */ }
    };
    filters.addEventListener("click", function (e) { var b = e.target.closest("button[data-cat]"); if (b) { area = b.getAttribute("data-cat"); hash = ""; show(); } });
    // Show more hands the keyboard to the first article it reveals, rather than dropping it at the top of the page
    if (more) more.addEventListener("click", function () {
      var next = cards.filter(function (c) { return !c.offsetHeight; })[0];
      every = true; show();
      if (next) next.querySelector("a").focus({ preventScroll: true });
    });
    find.addEventListener("input", function () { hash = ""; show(); });
    // The keyboard's own Search key puts the keyboard away and brings the articles up
    find.addEventListener("keydown", function (e) {
      if (e.key !== "Enter" || e.isComposing) return;
      e.preventDefault();
      if (window.matchMedia("(pointer: coarse)").matches) find.blur();
      window.scrollTo({ top: find.parentNode.getBoundingClientRect().top + window.pageYOffset - (parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 84), behavior: "auto" });
    });
    show(true);
  }());

  // On the FAQ page the section menu marks the section being read
  var jump = document.querySelector(".faq-page .jump");
  if (jump && "IntersectionObserver" in window) {
    var marks = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var link = jump.querySelector('a[href="#' + e.target.id + '"]');
        if (link) { if (e.isIntersecting) link.setAttribute("aria-current", "true"); else link.removeAttribute("aria-current"); }
      });
    }, { rootMargin: "-32% 0px -67% 0px" });
    Array.prototype.forEach.call(document.querySelectorAll(".faq-group[id]"), function (g) { marks.observe(g); });
  }

  // The firm's name at the foot is seen whole or not at all: in some laptop windows a page comes to rest with the header over half of it
  var name = document.querySelector(".site-footer .sa-logo");
  if (name && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { name.classList.toggle("is-under", e.intersectionRatio < 1 && e.boundingClientRect.top < 84 && window.matchMedia("(min-width: 43.75em)").matches); });
    }, { rootMargin: "-84px 0px 0px 0px", threshold: [0, .5, 1] }).observe(name);
  }

  // FAQ answer entrance on open
  document.addEventListener("toggle", function (e) {
    var d = e.target;
    if (!d || !d.classList || !d.classList.contains("faq-item") || !d.open || document.documentElement.classList.contains("on-paper")) return;
    var a = d.querySelector(".faq-a");
    if (a && a.animate && !reduceMotion) {
      a.animate(
        [{ opacity: 0, transform: "translateY(-6px)" }, { opacity: 1, transform: "none" }],
        { duration: 240, easing: "cubic-bezier(0.32,0.08,0.24,1)" }
      );
    }
  }, true);
})();

  // Contents list: open on wide screens, collapsed on phones so the answer comes first
  if (window.matchMedia("(min-width: 55em)").matches) {
    Array.prototype.forEach.call(document.querySelectorAll("details.article-toc"), function (d) { d.open = true; });
  }

// Enquiry form: a phone number or an email is enough, but the form needs one of them, and one that fits what the visitor says
// is safe. Each fault is one lasting sentence between a field's label and the field, never a browser bubble that fades.
(function () {
  var form = document.querySelector('form[name="contact"]');
  if (!form) return;
  var phone = form.querySelector("#phone");
  var email = form.querySelector("#email");
  if (!phone || !email) return;
  // The keyboard's Enter key moves to the next field. It used to send the enquiry from the phone or email field,
  // before the safety question and the message, and to raise the error from the name field.
  var fields = Array.prototype.slice.call(form.querySelectorAll('input:not([type="hidden"]):not([name="_honey"]), select, textarea'));
  form.addEventListener("keydown", function (e) {
    if (e.key !== "Enter" || e.isComposing || !e.target || e.target.tagName !== "INPUT") return;
    e.preventDefault();
    var next = fields[fields.indexOf(e.target) + 1];
    if (next) next.focus();
  });
  // The bar's Enquire button steps aside while the form is on screen
  var card = form.closest(".form-card") || form;
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      document.body.classList.toggle("form-in-view", entries[entries.length - 1].isIntersecting);
    }).observe(card);
  }
  // The sentence stands above the field it is about, where neither the call bar nor a phone's own keyboard can cover it, and
  // is tied to that field, so a screen reader reads the two together. It goes as soon as the fault is mended.
  var name = form.querySelector("#name"), safe = form.querySelector("#safe"), lines = {};
  var checked = [name, phone, email].filter(Boolean);
  form.noValidate = true;
  checked.forEach(function (f) {
    var p = document.createElement("p");
    p.className = "form__error"; p.id = f.id + "-needs"; p.hidden = true;
    f.parentNode.insertBefore(p, f); lines[f.id] = p;
  });
  function fault(f) {
    var p = phone.value.trim(), m = email.value.trim(), s = safe ? safe.value : "";
    if (f === name) return name.value.trim() ? "" : "Please tell us your name.";
    if (f === phone) {
      if (!p && s.indexOf("Phone") === 0) return "You asked us to phone you, so please leave a phone number.";
      if (!p && !m && s !== "Email only") return "Please leave a phone number or an email address, so we can reply.";
      if (phone.validity.patternMismatch) return "Please check the phone number. It needs at least eight digits.";
      var d = p.replace(/^\+\s*61\D*0?/, "0").replace(/\D/g, "");
      return d && /^0[23478]/.test(d) && d.length < 10 ? "Please check the phone number. A digit seems to be missing." : "";
    }
    if (!m && s === "Email only") return "You asked us to reply by email only, so please leave an email address.";
    return email.validity.typeMismatch || (m && !/@[^@\s]+\.[^@\s.]{2,}$/.test(m)) ? "Please check the email address. It should look like name@example.com." : "";
  }
  function say(f) {
    var line = lines[f.id], words = fault(f);
    var ids = (f.getAttribute("aria-describedby") || "").split(/\s+/).filter(function (x) { return x && x !== line.id; });
    line.textContent = words; line.hidden = !words;
    if (words) { ids.unshift(line.id); f.setAttribute("aria-invalid", "true"); } else f.removeAttribute("aria-invalid");
    if (ids.length) f.setAttribute("aria-describedby", ids.join(" ")); else f.removeAttribute("aria-describedby");
  }
  var mend = function () { checked.forEach(function (f) { if (!lines[f.id].hidden) say(f); }); };
  form.addEventListener("input", mend);
  form.addEventListener("change", mend);
  form.addEventListener("submit", function (e) {
    checked.forEach(say);
    var first = checked.filter(fault)[0];
    if (first) { e.preventDefault(); first.focus(); }
  });
  // One enquiry, one message: once a valid enquiry is on its way the button says so and a second press does
  // nothing. On a slow connection a second press used to send the same enquiry twice (23 Nov 2026).
  var button = form.querySelector('button[type="submit"]');
  var buttonText = button ? button.textContent : "";
  var sending = false, stalled = null;
  // If the send has not finished after twenty seconds the lock lets go and a line says so, with the number to
  // call. A visitor whose connection stalled used to be left with a button that would never send (23 Nov 2026).
  var slow = document.createElement("p");
  slow.className = "form__error";
  slow.id = "contact-slow";
  slow.setAttribute("role", "alert");
  slow.hidden = true;
  slow.innerHTML = 'This is taking longer than it should. Please press Send enquiry again, or call us on <a href="tel:+61391258355">(03) 9125 8355</a>.';
  if (button) { button.parentNode.insertBefore(slow, button.nextSibling); }
  var unlock = function () {
    sending = false;
    if (stalled) { clearTimeout(stalled); stalled = null; }
    form.classList.remove("is-sending");
    if (button) { button.removeAttribute("aria-disabled"); button.textContent = buttonText; }
  };
  form.addEventListener("submit", function (e) {
    if (e.defaultPrevented) return;
    if (sending) { e.preventDefault(); return; }
    sending = true;
    slow.hidden = true;
    form.classList.add("is-sending");
    if (button) { button.setAttribute("aria-disabled", "true"); button.textContent = "Sending your enquiry"; }
    stalled = setTimeout(function () { unlock(); slow.hidden = false; }, 20000);
  });
  window.addEventListener("pageshow", function () { unlock(); slow.hidden = true; });
  // Each notification's subject carries the time it was sent, so Gmail never groups two enquiries into one conversation
  var subject = form.querySelector('input[name="_subject"]');
  var baseSubject = subject ? subject.value : "";
  form.addEventListener("submit", function (e) {
    if (!subject || e.defaultPrevented) return;
    try {
      var when = new Intl.DateTimeFormat("en-AU", { timeZone: "Australia/Melbourne", day: "numeric", month: "short", year: "numeric", hour: "numeric", minute: "2-digit", second: "2-digit" }).format(new Date());
      subject.value = baseSubject + ", " + when;
    } catch (err) {}
  });
})();

// Quick exit: leave at once for a neutral site, replacing this page in the history. It is the tab on the pages that carry it, and
// a link in the line the articles page shows for words of danger.
(function () {
  var ways = document.querySelectorAll("[data-quick-exit]");
  if (document.querySelector(".exit")) document.documentElement.classList.add("has-quick-exit");
  Array.prototype.forEach.call(ways, function (q) {
    q.addEventListener("click", function (e) {
      e.preventDefault();
      try { sessionStorage.setItem("left", "1"); } catch (err) { /* no-op */ }      // read at the top of every page, should Back be pressed
      try { window.open("https://www.google.com.au/", "_blank", "noopener"); } catch (err) {}
      window.location.replace(q.href);
    });
  });
})();

// A link to one question on the FAQ page opens its answer (28 Sep 2026)
(function () {
  function openFromHash() {
    var id = location.hash.slice(1);
    if (!id) return;
    var d = document.getElementById(id);
    if (d && d.tagName === "DETAILS") { d.open = true; }
  }
  openFromHash();
  window.addEventListener("hashchange", openFromHash);
})();

// Paper shows every answer, whatever was open on the screen. The stylesheet does this alone in newer browsers.
(function () {
  var shut = [];
  if (window.CSS && CSS.supports && CSS.supports("selector(::details-content)")) return;
  // The mark stops an answer from fading in as it opens, because paper would catch it before it had begun
  window.addEventListener("beforeprint", function () { document.documentElement.classList.add("on-paper"); shut = Array.prototype.slice.call(document.querySelectorAll("details:not([open])")); shut.forEach(function (d) { d.open = true; }); });
  window.addEventListener("afterprint", function () { shut.forEach(function (d) { d.open = false; }); shut = []; setTimeout(function () { document.documentElement.classList.remove("on-paper"); }, 300); });
})();

// The executor's checklist remembers its ticks on the visitor's own device, because the first steps take weeks. The
// separation checklist never does, since a device in that home may be shared.
(function () {
  if (!/resource-executor-first-steps/.test(location.pathname)) return;
  var boxes = Array.prototype.slice.call(document.querySelectorAll('main input[type="checkbox"]')), key = "sa-executor-ticks", kept = [];
  try { kept = JSON.parse(localStorage.getItem(key)) || []; } catch (err) { /* no-op */ }
  try {
    localStorage.setItem(key + "-try", "1"); localStorage.removeItem(key + "-try");
    var note = document.createElement("p"); note.className = "tick-note";
    note.textContent = "Your ticks stay on this device, so you can come back to the list.";
    boxes[0].closest("ul").insertAdjacentElement("beforebegin", note);
  } catch (err) { /* no-op */ }
  boxes.forEach(function (box, i) {
    if (kept.indexOf(i) > -1) box.checked = true;
    box.addEventListener("change", function () {
      var on = boxes.map(function (x, n) { return x.checked ? n : -1; }).filter(function (n) { return n > -1; });
      try { if (on.length) localStorage.setItem(key, JSON.stringify(on)); else localStorage.removeItem(key); } catch (err) { /* no-op */ }
    });
  });
})();

// A page is made ready in the background while the visitor is still pointing at its link or pressing it, so it opens
// almost at once. Only browsers that know the instruction do it, and they leave it out when the visitor is saving data.
// The front page is fetched and never drawn ahead, so its opening is not spent before anyone sees it.
(function () {
  if (!(window.HTMLScriptElement && HTMLScriptElement.supports && HTMLScriptElement.supports("speculationrules"))) return;
  var rules = document.createElement("script"), page = { href_matches: "/*" }, file = { href_matches: "/*.*" }, home = { href_matches: "/" };
  rules.type = "speculationrules";
  rules.textContent = JSON.stringify({
    prerender: [{ where: { and: [page, { not: file }, { not: home }] }, eagerness: "moderate" }],
    prefetch: [{ where: home, eagerness: "moderate" }]
  });
  document.body.appendChild(rules);
})();
