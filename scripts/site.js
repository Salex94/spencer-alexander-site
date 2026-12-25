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
      var narrow = window.matchMedia("(max-width: 39.9375em)").matches;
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
      }, narrow ? { threshold: 0 } : { rootMargin: "0px 0px -4% 0px", threshold: 0 });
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


  // The articles page: a search, the practice areas and Show more. What a visitor chose is kept in the address, so the
  // page comes back as it was left. The grid is complete without any of it.
  var filters = document.querySelector("[data-filters]"), grid = document.querySelector("[data-insights-grid]");
  var more = document.querySelector("[data-load-more]"), find = document.getElementById("find"), told = document.querySelector(".find__count");
  if (filters && grid && find && told) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".post-card")), was = new URLSearchParams(location.search);
    // The newest article stands above the grid, so it joins the grid whenever a visitor searches or chooses an area
    var top = document.querySelector(".featured"), lead = null, head2 = document.querySelector(".section-head--filters");
    if (top && cards.length) {
      lead = cards[0].cloneNode(true);
      lead.classList.remove("reveal", "is-inview"); lead.style.transitionDelay = "";      // the copy is made after the blocks that settle into place are marked, so it would wait for ever
      [["picture", "picture"], [".post-cat", ".post-cat"], [".post-card__title", ".featured__title"], [".post-card__excerpt", ".featured__excerpt"], [".post-card__meta", ".post-meta"]].forEach(function (p) {
        var to = lead.querySelector(p[0]), from = top.querySelector(p[1]);
        if (to && from) to.innerHTML = from.innerHTML;
      });
      lead.querySelector(".post-card__meta").insertAdjacentHTML("afterbegin", '<span class="post-card__area">' + top.querySelector(".post-cat").innerHTML + '<span class="dot"> \u00b7 </span></span>');
    }
    // The words clients use beside the words the articles use. Each word is looked for at the start of a word, so ivo
    // no longer finds divorce, a word of two letters only whole, so ex no longer finds executor, and the small words of a
    // question are left out.
    var small = " a an and are as at be been by can could do does for from had has have how i if in is it me my of on or our should that the their they to was what when where which who whom whose why with would you your lawyer lawyers about all as did everything get gets got he her him his just new out over she so step still up us we non ",
      same = { custody: "parenting children", kids: "children", kid: "children", child: "children child", access: "parenting", avo: "intervention", dvo: "intervention", ivo: "intervention", avos: "intervention", ivos: "intervention", violence: "intervention", violent: "intervention", abuse: "intervention misuse", unsafe: "intervention", separated: "separation", separating: "separation", separate: "separation", split: "separation divided", breakup: "separation", ex: "ex separation", husband: "divorce separation", wife: "divorce separation", alimony: "maintenance", prenuptial: "prenup binding", bfa: "binding", house: "property", home: "property", mortgage: "property",
        intestate: "dying", intestacy: "dying", died: "dying executor probate", dies: "dying", die: "dying", death: "death dying executor", deceased: "executor probate dying", administration: "administration dying probate", letters: "letter dying probate", undue: "contesting calumny", influence: "contesting calumny", capacity: "guardianship valid", dementia: "guardianship attorney contesting", caveat: "contesting calumny", challenge: "challenge contesting contest", challenging: "contesting", unfair: "contesting contest", left: "left contesting", stepmother: "contesting", stepfather: "contesting", stepchild: "contesting", disinherited: "contesting", inherit: "contesting dying", inheritance: "inheritance contesting", beneficiary: "beneficiaries", estate: "estate probate executor", planning: "valid testamentary prepare enduring advance super", served: "intervention demand", trustees: "trustee", poa: "attorney", epoa: "attorney", nursing: "aged", carer: "attorney guardianship", medical: "care", super: "superannuation super",
        landlord: "lease leases", tenant: "lease leases tenants", tenancy: "lease leases", rent: "lease leases", lease: "lease leases", insolvent: "restructuring", insolvency: "restructuring", bankrupt: "restructuring", bankruptcy: "restructuring", liquidation: "restructuring demand", liquidator: "restructuring", winding: "demand", owed: "debts", owe: "debts", owes: "debts", invoice: "debts", invoices: "debts", unpaid: "debts unpaid", debt: "debts debt", debtor: "debts", partnership: "partner partnership", shareholders: "shareholder", cofounder: "shareholder partner", founder: "shareholder", contract: "contracts terms", contracts: "contracts terms", sell: "buying", selling: "buying", sale: "buying", franchise: "buying", startup: "structure", abn: "structure",
        oppression: "shareholder falling", oppressive: "shareholder falling", oppressed: "shareholder falling", minority: "shareholder falling", shut: "shareholder falling", locked: "shareholder falling", squeezed: "shareholder falling", frozen: "shareholder falling", excluded: "shareholder falling contesting", deadlock: "falling shareholder", codirector: "shareholder falling", director: "directors shareholder falling", buyout: "shareholder falling", dispute: "dispute falling contesting", disputes: "dispute falling contesting", valuation: "divided shareholder", valuer: "divided shareholder",
        mum: "executor probate contesting aged", mums: "executor probate contesting aged", dad: "executor probate contesting aged", dads: "executor probate contesting aged", mother: "executor probate contesting aged", mothers: "executor probate contesting aged", father: "executor probate contesting aged", fathers: "executor probate contesting aged", parents: "contesting aged",
        shareholder: "falling partner", settlement: "divided split", litigation: "dispute contesting court", builder: "debts contracts", builders: "debts contracts", building: "debts contracts", construction: "debts contracts", stepmum: "contesting", stepdad: "contesting", brother: "contesting", sister: "contesting", sibling: "contesting", siblings: "contesting", suspicious: "calumny contesting", forged: "calumny contesting", forgery: "calumny contesting", fake: "calumny contesting", pressured: "calumny contesting", pressure: "calumny contesting", manipulated: "calumny contesting", changed: "calumny contesting", lied: "calumny", invalid: "invalidate valid", copy: "executor",
        hidden: "divided reforms", hiding: "divided reforms", hide: "divided reforms", assets: "property divided", divide: "divided split", spying: "intervention", threatened: "intervention", threatening: "intervention", threats: "intervention", scared: "intervention", hit: "intervention", hurt: "intervention", restraining: "intervention", unmarried: "facto", price: "cost", much: "cost", pay: "cost pays", evict: "lease", eviction: "lease", sue: "dispute debts", sued: "dispute debts", suing: "dispute debts",
        restraint: "restraints contracts buying", restraints: "restraints contracts buying", noncompete: "restraints contracts buying", compete: "restraints contracts buying", competing: "restraints contracts buying", competitor: "restraints contracts buying", poaching: "restraints contracts", poached: "restraints contracts" };
    var plain = function (t) { return " " + t.toLowerCase().replace(/['\u2019]/g, "").replace(/[^a-z0-9]+/g, " ") + " "; };
    // "will it", "will I" and "will not" are the verb, and never a document
    var noVerb = function (t) { return t.replace(/ will (?=(?:it|i|he|she|they|we|you|be|not|this|that|a|an) )/g, " "); };
    var hash = location.hash, asked = { "#commercial-law": "Commercial Law", "#wills-and-estates": "Wills & Estates", "#family-law": "Family Law" }[hash];
    var area = was.get("area") || asked || "all", every = was.has("every"), also = document.querySelectorAll(".find__also");
    if (!Array.prototype.some.call(filters.querySelectorAll("button"), function (b) { return b.getAttribute("data-cat") === area; })) area = "all";
    find.value = was.get("find") || "";
    var show = function () {
      // family violence is one thing, so its first word does not bring up everything else about families
      var words = noVerb(plain(find.value)).replace(" family violence ", " violence ").replace(/ family trusts? /, " trust ").replace(/ estate plans? /, " estate planning ").split(" ").filter(function (w) { return w && small.indexOf(" " + w + " ") < 0; });
      var some = area !== "all" || words.length > 0, n = 0;
      // A word in an article's title counts for three, a word the list above ties to it for two and one in its description for one,
      // and the articles stand in that order, the newer first where two are level. A word of four letters or fewer counts only when
      // it stands whole, so avo no longer finds avoid.
      var has = function (text, x) { return text.indexOf(" " + x + (x.length < 5 ? " " : "")) > -1 || (x.length === 4 && text.indexOf(" " + x + "s ") > -1); };
      var pool = (lead ? [lead] : []).concat(cards), fit = pool.map(function (c) {
        var title = plain(c.querySelector(".post-card__title").textContent), text = plain(c.textContent);
        var estates = /Wills/.test(c.querySelector(".post-cat").textContent);
        // Will is also a small word, as in what will it cost, so it counts only on the articles about wills
        return words.map(function (w) {
          if (w === "will" || w === "wills") return !estates ? 0 : / wills? /.test(noVerb(title)) ? 3 : 1;
          var tied = same[w] ? same[w].split(" ") : [];
          return has(title, w) ? 3 : tied.some(function (x) { return has(title, x); }) ? 2 : has(text, w) || tied.some(function (x) { return has(text, x); }) ? 1 : 0;
        });
      });
      var hits = fit.map(function (f) { return f.filter(Boolean).length; }), score = fit.map(function (f) { return f.reduce(function (a, b) { return a + b; }, 0); });
      var inArea = pool.map(function (c) { return area === "all" || c.querySelector(".post-cat").textContent.replace(/\s+/g, " ").trim() === area; });
      var best = Math.max.apply(null, hits.map(function (h, i) { return inArea[i] ? h : 0; }));
      grid.classList.toggle("is-expanded", some || every);
      if (more) more.parentNode.hidden = some || every;
      if (top) top.hidden = some;
      if (head2) head2.hidden = some;
      if (lead && !some && lead.parentNode) grid.removeChild(lead);
      pool.map(function (c, i) { return i; }).filter(function (i) { return pool[i] !== lead || some; }).sort(function (a, b) { return score[b] - score[a] || a - b; }).forEach(function (i) { grid.appendChild(pool[i]); });
      pool.forEach(function (c, i) {
        var ok = (c !== lead || some) && inArea[i] && (!words.length || (best > 0 && hits[i] === best));
        c.classList.toggle("is-hidden", !ok);
        if (ok) n++;
      });
      Array.prototype.forEach.call(filters.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cat") === area ? "true" : "false"); });
      told.textContent = !some ? "" : !n ? "No article matches those words. Try other words, or call (03) 9125 8355." :
        (words.length && best < words.length ? "No article has all of those words. The closest " + (n === 1 ? "is below." : n + " are below.") : n + (n === 1 ? " article" : " articles"));
      Array.prototype.forEach.call(also, function (p) {
        var suits = p.getAttribute("data-words").split(" ");
        p.hidden = !words.some(function (w) { return [w].concat(same[w] ? same[w].split(" ") : []).some(function (x) { return suits.indexOf(x) > -1; }); });
      });
      var u = new URLSearchParams();
      if (area !== "all") u.set("area", area);
      if (words.length) u.set("find", find.value.trim());
      if (every && !some) u.set("every", "1");
      try { history.replaceState(history.state, "", location.pathname + (u.toString() ? "?" + u : "") + (asked && area !== asked ? "" : hash)); } catch (err) { /* no-op */ }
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
    show();
  }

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

// Quick exit on family law pages: leave at once for a neutral site, replacing this page in the history
(function () {
  var q = document.querySelector("[data-quick-exit]");
  if (!q) return;
  document.documentElement.classList.add("has-quick-exit");
  q.addEventListener("click", function (e) {
    e.preventDefault();
    try { sessionStorage.setItem("left", "1"); } catch (err) { /* no-op */ }      // read at the top of every page, should Back be pressed
    try { window.open("https://www.google.com.au/", "_blank", "noopener"); } catch (err) {}
    window.location.replace(q.href);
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
