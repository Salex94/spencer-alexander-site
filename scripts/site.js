/* Spencer Alexander Lawyers: the behaviours every page shares. Each page is complete without them. The articles search is in
   insights.js and the enquiry form in enquiry.js, loaded only by the pages that use them. */
(function () {
  "use strict";
  var each = function (list, fn) { Array.prototype.forEach.call(list, fn); };
  var all = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  var seen = "IntersectionObserver" in window;
  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var keep = function (key, value) { try { if (value === undefined) return JSON.parse(sessionStorage.getItem(key)); sessionStorage.setItem(key, JSON.stringify(value)); } catch (err) { return null; } };

  // A number stays on the line with its unit, so 21 never parts from days, a section or a Part of an Act with its number, and a few
  // names are never broken over two lines. The pages keep plain spaces, so the words stay the same for whoever searches or edits them
  var main = document.getElementById("main");
  if (main && document.createTreeWalker) {
    var walk = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, null, false), node, found = [];
    var worth = /\d | \d|[.,?] (?:and )?(?:[Ww]e|A) |\bde facto\b|\bBox Hill\b|\bPart [IVX]|\b(?:Family|Commercial) Law\b|\bEstates\b/i;
    while ((node = walk.nextNode())) if (worth.test(node.data)) found.push(node);
    var tied = function (whole, word) { return word + "\u00a0"; };
    found.forEach(function (n) {
      var kept = n.data
        .replace(/(\d) (?=(?:business )?(?:days?|weeks?|months?|years?|hours?|minutes?|per cent|million|Main|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|January|February|March|April|June|July|August|September|October|November|December)\b)/g, tied)
        .replace(/\b(sections?|rules?|regulations?|clauses?|items?|parts?|schedule|suite) (?=\d)/gi, tied)
        .replace(/\bPart (?=[IVX]+[A-Z]?\b)/g, "Part\u00a0")
        .replace(/([.,?] (?:and )?(?:[Ww]e|A)) (?=\w)/g, tied)     // a sentence that opens on We or A never leaves it alone at the end of a line
        .replace(/\b(?:de (?=facto\b)|Box (?=Hill\b))/gi, function (w) { return w.trim() + "\u00a0"; })
        .replace(/\b(?:(?:Family|Commercial) Law|Wills (?:and|&) Estates)\b/g, function (w) { return w.replace(/ /g, "\u00a0"); });
      if (kept !== n.data) n.data = kept;
    });
    // A long paragraph never ends on a scrap of a line: its last few short words go down together
    // and fewer of them in a narrow column, where they would leave a hole in the line above. Every width is read before a word is set
    var small = window.innerWidth < 700, last = [];
    each(main.querySelectorAll("p, li, dd"), function (el) {
      var end = el.lastChild;
      if (end && end.nodeType === 3 && el.textContent.length >= 140) last.push([end, small ? 16 : el.clientWidth < 480 ? 14 : 22]);
    });
    last.forEach(function (one) {
      var said = one[0].data.replace(/\s+$/, ""), cut = said.indexOf(" ", Math.max(said.length - one[1], 0));
      if (cut >= 0) one[0].data = said.slice(0, cut + 1) + said.slice(cut + 1).replace(/ /g, "\u00a0");
    });
    // A heading, or the opening lines beneath one, never breaks inside a word such as co-owner
    each(main.querySelectorAll("h1, h2, h3, .top__lead, .lead, .brief__say"), function (head) {
      var words = document.createTreeWalker(head, NodeFilter.SHOW_TEXT, null, false), t;
      while ((t = words.nextNode())) if (/[a-z]-[a-z]/i.test(t.data)) t.data = t.data.replace(/[a-z]-(?=[a-z])/gi, function (w) { return w + "\u2060"; });
    });
    // On a wide screen a title in two parts, such as Probate in Victoria: a step-by-step guide, breaks between them wherever that
    // takes no more lines
    if (window.matchMedia("(min-width: 56.25em)").matches) each(main.querySelectorAll(".top__h, .featured__title a, .reads__t a"), function (title) {
      var plain = title.textContent, parts = /^([^:?]+[:?]) (.+)$/.exec(plain), box = title.closest("h1, h2, h3"), tall = box.offsetHeight;
      if (!parts || title.children.length) return;
      title.textContent = "";
      [parts[1], " ", parts[2]].forEach(function (part, i) {
        var piece = i === 1 ? document.createTextNode(part) : document.createElement("span");
        if (i !== 1) { piece.className = "whole"; piece.textContent = part; }
        title.appendChild(piece);
      });
      if (box.offsetHeight > tall) title.textContent = plain;
    });
  }

  // On a phone the lists under each practice area, and the pieces of work on a service page, fold beneath their own headings, so that
  // a visitor sees everything the firm does before reading any of it. What was opened stays open while the visit lasts
  var heads = all(".area h4, .work .items__t");
  if (heads.length) {
    var narrow = window.matchMedia("(max-width: 56.1875em)"), here = location.pathname, opened = keep("open" + here) || [];
    var part = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
    var fold = function () {
      heads.forEach(function (head, i) {
        var under = head.nextElementSibling, button = head.querySelector("button.fold");
        if (narrow.matches && !button && under) {
          button = document.createElement("button");
          button.type = "button"; button.className = "fold"; button.innerHTML = "<span>" + head.innerHTML + "</span>";
          head.textContent = ""; head.appendChild(button);
          under.id = under.id || "part-" + (i + 1);
          under.hidden = opened.indexOf(under.id) < 0 && !(part && part.contains(head) && part !== main);
          button.setAttribute("aria-controls", under.id);
          button.setAttribute("aria-expanded", String(!under.hidden));
          button.addEventListener("click", function () {
            under.hidden = !under.hidden;
            button.setAttribute("aria-expanded", String(!under.hidden));
            opened = opened.filter(function (id) { return id !== under.id; }).concat(under.hidden ? [] : [under.id]);
            keep("open" + here, opened);
          });
        } else if (!narrow.matches && button) { head.innerHTML = button.firstChild.innerHTML; under.hidden = false; }
      });
    };
    fold();
    narrow.addEventListener("change", fold);
  }

  // One decision, seen from three sides: five tabs on a computer and five folds on a phone. All five are open without scripts
  each(all("[data-sides]"), function (box) {
    var tabs = all(".sides__tab", box), wide = window.matchMedia("(min-width: 56.25em)");
    var set = function (tab, open) { tab.setAttribute("aria-expanded", String(open)); document.getElementById(tab.getAttribute("aria-controls")).classList.toggle("is-shown", open); };
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var open = tab.getAttribute("aria-expanded") === "true";
        if (wide.matches) tabs.forEach(function (t) { set(t, t === tab); }); else set(tab, !open);
        box.setAttribute("data-view", tabs.indexOf(tab) + 1);      // the room behind the windows moves a little, as it does for someone who takes a step
      });
    });
    wide.addEventListener("change", function () {      // turned to a wide window, exactly one of them stands open
      if (!wide.matches) return;
      var first = tabs.filter(function (t) { return t.getAttribute("aria-expanded") === "true"; })[0] || tabs[0];
      tabs.forEach(function (t) { set(t, t === first); });
    });
  });

  // The menu on a phone covers the page, so nothing behind it can be reached while it is open. It is a step in the history, so the
  // phone's Back button closes it and leaves the page where it was, and a page chosen from it takes that step's place
  var toggle = document.querySelector("[data-nav-toggle]"), menu = document.getElementById("mobile-menu"), head = document.querySelector(".site-header");
  if (toggle && menu) {
    var behind = all("main, .site-footer, .mobile-bar, .skip-link");
    var setMenu = function (open) {
      menu.classList.toggle("is-open", open);
      document.body.classList.toggle("menu-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      behind.forEach(function (el) { el.inert = open; });
    };
    var stepped = function () { return !!(history.state && history.state.menu); };
    var shut = function () { if (stepped()) history.back(); else setMenu(false); };
    toggle.addEventListener("click", function () {
      if (menu.classList.contains("is-open")) { shut(); return; }
      setMenu(true);
      try { history.pushState({ menu: 1 }, ""); } catch (err) { /* no step is kept */ }
    });
    window.addEventListener("popstate", function () { setMenu(false); });
    menu.addEventListener("click", function (e) {
      var a = e.target.closest("a");
      if (!a || /^(tel|mailto):/.test(a.href)) return;      // a call or an email leaves the menu as it is, and Back still closes it
      setMenu(false);
      if (a.origin === location.origin && !e.defaultPrevented && !e.metaKey && !e.ctrlKey && !e.shiftKey && stepped()) { e.preventDefault(); location.replace(a.href); }
    });
    window.matchMedia("(min-width: 68.75em)").addEventListener("change", function (e) { if (e.matches && menu.classList.contains("is-open")) shut(); });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      if (menu.classList.contains("is-open")) { shut(); toggle.focus(); return; }
      // A practice menu closes whether the pointer or the keyboard opened it, and opens again once either has left it and come back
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

  // On the front page the header stands on the photograph, and takes a ground of its own as soon as the page moves
  if (head && document.body.classList.contains("home")) {
    var moved = function () { head.classList.toggle("is-moved", window.pageYOffset > 30); };
    moved(); window.addEventListener("scroll", moved, { passive: true });
  }

  // On a phone the header slides away as the page is read down and is back at the first movement up
  if (head) {
    var small = window.matchMedia("(max-width: 68.6875em)"), last = window.pageYOffset, turn = last;
    window.addEventListener("scroll", function () {
      var y = Math.max(0, window.pageYOffset), down = y > last;
      if (down !== (last > turn)) turn = last;
      last = y;
      if (!small.matches || Math.abs(y - turn) < (down ? 48 : 10)) return;
      head.classList.toggle("site-header--away", down && y > 200 && !document.body.classList.contains("menu-open"));
    }, { passive: true });
  }

  // The call bar on a phone steps aside while one of the page's own call buttons is wholly on screen
  var calls = all("main .btn[href^='tel:'], .close__call");
  if (calls.length && seen) {
    var shown = [], watch = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var i = shown.indexOf(e.target), whole = e.isIntersecting && e.intersectionRatio >= 0.98;
        if (whole && i < 0) shown.push(e.target);
        if (!whole && i > -1) shown.splice(i, 1);
      });
      document.body.classList.toggle("cta-visible", shown.length > 0);
    }, { rootMargin: "-108px 0px 0px 0px", threshold: [0, 0.98, 1] });     // one behind the header or the Quick exit is not on screen
    calls.forEach(function (c) { watch.observe(c); });
  }

  // Blocks below the first screen settle into place once as they arrive, and those side by side arrive together. The class that hides
  // a block is put on here and nowhere else, so nothing is ever hidden without the means to show it
  if (seen && !still) {
    var blocks = all(".section .h2, .section .lead, .section .bays:not(.sides__p) > *, .how__in .h2, .how__say, .how dl > *, .happened, .sides__pics, .post-card, .featured, .bio > *, .close__in > *").filter(function (el) {
      return el.getBoundingClientRect().top > window.innerHeight * 0.94;
    });
    var show = function (el) { io.unobserve(el); el.classList.add("is-in"); setTimeout(function () { el.classList.remove("reveal", "is-in"); }, 900); };
    var io = new IntersectionObserver(function (entries) { entries.forEach(function (e) { if (e.isIntersecting) show(e.target); }); }, { rootMargin: "0px 0px -5% 0px" });
    blocks.forEach(function (el) { el.classList.add("reveal"); io.observe(el); });
    document.addEventListener("focusin", function (e) { var el = e.target.closest && e.target.closest(".reveal"); if (el) show(el); });
  }

  // On the FAQ page the section menu marks the section being read
  var jump = document.querySelector(".faq-page .jump");
  if (jump && seen) {
    var marks = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var link = jump.querySelector('a[href="#' + e.target.id + '"]');
        if (link) { if (e.isIntersecting) link.setAttribute("aria-current", "true"); else link.removeAttribute("aria-current"); }
      });
    }, { rootMargin: "-32% 0px -67% 0px" });
    all(".faq-group[id]").forEach(function (g) { marks.observe(g); });
  }

  // A link to one question or one kind of work opens it
  var open = function () { var d = location.hash.length > 1 && document.getElementById(location.hash.slice(1)); if (d && d.tagName === "DETAILS") d.open = true; };
  open();
  window.addEventListener("hashchange", open);

  // An article's contents stand open on a wide screen, and on a phone the answer comes first
  if (window.matchMedia("(min-width: 55em)").matches) all("details.article-toc").forEach(function (d) { d.open = true; });

  // Quick exit: leave at once for a neutral site, replacing this page in the history
  if (document.querySelector(".exit")) document.documentElement.classList.add("has-quick-exit");
  all("[data-quick-exit]").forEach(function (q) {
    q.addEventListener("click", function (e) {
      e.preventDefault();
      try { sessionStorage.setItem("left", "1"); } catch (err) { /* nothing is kept */ }      // read at the top of every page, should Back be pressed
      try { window.open("https://www.google.com.au/", "_blank", "noopener"); } catch (err) { /* the exit below still happens */ }
      window.location.replace(q.href);
    });
  });

  all("[data-print]").forEach(function (b) { b.addEventListener("click", function () { window.print(); }); });

  // Paper shows every answer, whatever was open on the screen. The stylesheet does this alone in newer browsers
  if (!(window.CSS && CSS.supports && CSS.supports("selector(::details-content)"))) {
    var closed = [];
    window.addEventListener("beforeprint", function () { closed = all("details:not([open])"); closed.forEach(function (d) { d.open = true; }); });
    window.addEventListener("afterprint", function () { closed.forEach(function (d) { d.open = false; }); closed = []; });
  }

  // The executor's checklist remembers its ticks on the visitor's own device, because the first steps take weeks. The separation
  // checklist never does, since a device in that home may be shared
  if (/resource-executor-first-steps/.test(location.pathname)) {
    var boxes = all('main input[type="checkbox"]'), key = "sa-executor-ticks", kept = [];
    try {
      kept = JSON.parse(localStorage.getItem(key)) || [];
      localStorage.setItem(key + "-try", "1"); localStorage.removeItem(key + "-try");
      var note = document.createElement("p"); note.className = "tick-note";
      note.textContent = "Your ticks stay on this device, so you can come back to the list.";
      boxes[0].closest("ul").insertAdjacentElement("beforebegin", note);
    } catch (err) { /* the list works without it */ }
    boxes.forEach(function (box, i) {
      if (kept.indexOf(i) > -1) box.checked = true;
      box.addEventListener("change", function () {
        var on = boxes.map(function (x, n) { return x.checked ? n : -1; }).filter(function (n) { return n > -1; });
        try { if (on.length) localStorage.setItem(key, JSON.stringify(on)); else localStorage.removeItem(key); } catch (err) { /* nothing is kept */ }
      });
    });
  }

  var year = document.querySelector("[data-year]");
  if (year) year.textContent = new Date().getFullYear();

  // One page dissolves into the next by a rule in the stylesheet. A browser that skips the change reports it as an error, which it is not
  window.addEventListener("unhandledrejection", function (e) { if (/Transition was (skipped|aborted)/.test(String(e.reason && (e.reason.message || e.reason)))) e.preventDefault(); });

  // The head asks once the page has loaded. Where this file never arrived, the page returns to its plain and complete form
  window.saRan = true;
}());
