/* Spencer Alexander Lawyers, small site behaviours. The home page's opening is separate, in engrave.js. */
(function () {
  "use strict";
  document.documentElement.classList.add("js");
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
    toggle.addEventListener("click", function () { setMenu(!menu.classList.contains("is-open")); });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    // A window widened past the phone layout closes it
    window.matchMedia("(min-width: 1100px)").addEventListener("change", function (e) { if (e.matches) setMenu(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape") return;
      if (menu.classList.contains("is-open")) { setMenu(false); toggle.focus(); return; }
      // Desktop practice menus open on focus within the group; blurring the link closes them
      var group = document.activeElement && document.activeElement.closest && document.activeElement.closest(".site-nav__group");
      if (group) document.activeElement.blur();
    });
  }
  // The home page's header lies clear over the first screen, then comes back as a slim bar once that screen has passed
  var head = document.querySelector(".site-header--over"), first = document.querySelector(".hero");
  if (head && first && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      var past = !entries[0].isIntersecting && entries[0].boundingClientRect.top < 0;
      head.classList.toggle("site-header--over", !past);
      head.classList.toggle("site-header--bar", past);
    }, { rootMargin: "-68px 0px 0px 0px" }).observe(first);
  }
  // A practice area's figure deepens as its room arrives
  if ("IntersectionObserver" in window) {
    var rooms = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("is-lit"); rooms.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -35% 0px" });
    Array.prototype.forEach.call(document.querySelectorAll("[data-room]"), function (r) { rooms.observe(r); });
  }
  // The fixed call bar on phones steps aside while the hero's own call button is on screen, and while the menu is open
  var heroCta = document.querySelector(".hero .btn--accent, .pagehero .btn[href^='tel:']");
  if (heroCta && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      // The whole button must be on screen: a button cut off at the bottom edge never hides the bar (23 Nov 2026,
      // when a short phone screen showed three quarters of the button and no bar)
      document.body.classList.toggle("cta-visible", entries[0].isIntersecting && entries[0].intersectionRatio >= 0.98);
    }, { threshold: [0, 0.5, 0.98, 1] }).observe(heroCta);
  }
  // Current year in footer
  var y = document.querySelector("[data-year]");
  if (y) { y.textContent = new Date().getFullYear(); }

  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // View transitions: some contexts skip the transition and fire an unhandled rejection, so silence it
  window.addEventListener("unhandledrejection", function (e) {
    var msg = e.reason && (e.reason.message || e.reason);
    if (msg && String(msg).indexOf("Transition was skipped") !== -1) { e.preventDefault(); }
  });

  // Opt in to cross-page view transitions only in top-level windows (embedded contexts skip
  // transitions and log noisy rejections before any guard can attach)
  if (window.self === window.top && !reduceMotion) {
    try {
      var vt = document.createElement("style");
      vt.textContent = "@view-transition { navigation: auto; }";
      document.head.appendChild(vt);
    } catch (err) { /* no-op */ }
  }

  // Scroll reveal, a progressive enhancement; content is never hidden without JS + IO
  if ("IntersectionObserver" in window && !reduceMotion) {
    // Headings, lists and pictures only. Prices, time limits, answers and anything a visitor came to read stay put.
    var revealSel = [
      ".section-head", ".facts > div", ".practice__title", ".close__title", ".review-card", ".work .step", ".process-row .step", ".process .step",
      ".post-card", ".featured", ".bio__media", ".bio__body", ".cred", ".author-card", ".principal__more > *"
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
      revealEls.forEach(function (el) {
        el.classList.add("reveal");
        var i = 0, sib = el;
        while ((sib = sib.previousElementSibling)) { if (sib.classList.contains("reveal")) i++; }
        el.style.transitionDelay = Math.min(i, 3) * 70 + "ms";
      });
      var ioFired = false;
      var io = new IntersectionObserver(function (entries) {
        ioFired = true;
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          io.unobserve(entry.target);
          finish(entry.target);
        });
      }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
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
    // On phones the Quick exit strip sits above the sticky header, so the landing point moves down by its height
    var qe = document.querySelector("body > .quick-exit");
    var off = 84 + (qe && getComputedStyle(qe).position === "sticky" ? qe.offsetHeight : 0);
    var top = el.getBoundingClientRect().top + (window.pageYOffset || document.documentElement.scrollTop) - off;
    if (top < 0) top = 0;
    try { history.pushState(null, "", "#" + id); } catch (err) { /* no-op */ }
    window.scrollTo({ top: top, behavior: reduceMotion ? "auto" : "smooth" });
    if (!el.hasAttribute("tabindex")) el.setAttribute("tabindex", "-1");
    try { el.focus({ preventScroll: true }); } catch (err) { el.focus(); }
  });


  // Insights category filter (progressive enhancement; the grid is complete without it)
  var filters = document.querySelector("[data-filters]");
  var grid = document.querySelector("[data-insights-grid]");
  var more = document.querySelector("[data-load-more]");
  if (more && grid) {
    more.addEventListener("click", function () { grid.classList.add("is-expanded"); more.parentNode.hidden = true; });
  }
  if (filters && grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".post-card"));
    filters.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("button[data-cat]") : null;
      if (!b) return;
      var cat = b.getAttribute("data-cat");
      grid.classList.add("is-expanded");
      if (more) { more.parentNode.hidden = true; }
      Array.prototype.forEach.call(filters.querySelectorAll("button[data-cat]"), function (x) {
        x.setAttribute("aria-pressed", x === b ? "true" : "false");
      });
      cards.forEach(function (c) {
        var el = c.querySelector(".post-cat");
        var own = el ? el.textContent.replace(/\s+/g, " ").trim() : "";
        c.classList.toggle("is-hidden", cat !== "all" && own !== cat);
      });
    });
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

  // FAQ answer entrance on open
  document.addEventListener("toggle", function (e) {
    var d = e.target;
    if (!d || !d.classList || !d.classList.contains("faq-item") || !d.open) return;
    var a = d.querySelector(".faq-a");
    if (a && a.animate && !reduceMotion) {
      a.animate(
        [{ opacity: 0, transform: "translateY(-6px)" }, { opacity: 1, transform: "none" }],
        { duration: 240, easing: "cubic-bezier(0.32,0.08,0.24,1)" }
      );
    }
  }, true);
  // Home page film: click to play, source chosen for the device, end card stays up when it ends
  var film = document.querySelector("[data-film]");
  if (film) {
    var video = film.querySelector("video");
    // The poster is fetched only as the band approaches, so it never competes with the first paint
    var posterSrc = video.getAttribute("data-poster");
    if (posterSrc) {
      if ("IntersectionObserver" in window) {
        var posterIo = new IntersectionObserver(function (entries) {
          if (entries.some(function (e) { return e.isIntersecting; })) { video.poster = posterSrc; posterIo.disconnect(); }
        }, { rootMargin: "1200px 0px" });
        posterIo.observe(film);
      } else {
        video.poster = posterSrc;
      }
    }
    var playBtn = film.querySelector("[data-film-play]");
    var card = film.querySelector("[data-film-card]");
    var after = film.querySelector("[data-film-after]");
    var replay = film.querySelector("[data-film-replay]");
    var chosen = false;
    var quiet = function (p) { if (p && p.catch) p.catch(function () {}); };
    // With script running, the overlay is the one control until play; without it the native controls stay
    video.removeAttribute("controls");
    var pickSource = function () {
      if (chosen) return;
      chosen = true;
      var small = video.getAttribute("data-src-720");
      var large = video.getAttribute("data-src-1080");
      var conn = navigator.connection || {};
      var slow = !!conn.saveData || /(^|-)(2g|3g)$/.test(conn.effectiveType || "");
      var handheld = window.matchMedia("(max-width: 760px), (pointer: coarse) and (max-width: 1024px)").matches;
      var pick = small && (slow || handheld) ? small : large;
      if (pick) video.src = pick;
    };
    var loadCard = function () {
      if (!card || card.hasAttribute("data-loaded")) return;
      var small = card.getAttribute("data-src-small");
      card.setAttribute("data-loaded", "");
      card.src = small && card.clientWidth < 700 ? small : card.getAttribute("data-src");
    };
    var leaveNativeSurfaces = function () {
      var fs = document.fullscreenElement || document.webkitFullscreenElement;
      if (fs === video) {
        quiet(document.exitFullscreen ? document.exitFullscreen() : (document.webkitExitFullscreen && document.webkitExitFullscreen()));
      } else if (video.webkitDisplayingFullscreen && video.webkitExitFullscreen) {
        video.webkitExitFullscreen();
      }
      if (document.pictureInPictureElement === video && document.exitPictureInPicture) quiet(document.exitPictureInPicture());
    };
    var start = function () {
      pickSource();
      video.setAttribute("controls", "");
      quiet(video.play());
      video.focus({ preventScroll: true });
    };
    // If the file cannot play, the overlay comes back so the visitor can try again
    video.addEventListener("error", function () {
      film.classList.remove("is-playing", "is-ended");
      video.removeAttribute("controls");
      if (after) after.hidden = true;
      chosen = false;
    });
    if (playBtn) playBtn.addEventListener("click", start);
    // The play event is the one place that sets the playing state, however playback was resumed
    video.addEventListener("play", function () {
      film.classList.add("is-playing");
      film.classList.remove("is-ended");
      video.setAttribute("controls", "");
      if (card) card.setAttribute("aria-hidden", "true");
      if (after) after.hidden = true;
    });
    video.addEventListener("playing", loadCard);
    video.addEventListener("ended", function () {
      var hadFocus = film.contains(document.activeElement);
      leaveNativeSurfaces();
      loadCard();
      film.classList.add("is-ended");
      video.removeAttribute("controls");
      if (card) card.removeAttribute("aria-hidden");
      if (after) after.hidden = false;
      if (hadFocus && replay) replay.focus({ preventScroll: true });
    });
    if (replay) replay.addEventListener("click", function () {
      video.currentTime = 0;
      start();
    });
  }
})();

  // Contents list: open on wide screens, collapsed on phones so the answer comes first
  if (window.matchMedia("(min-width: 880px)").matches) {
    Array.prototype.forEach.call(document.querySelectorAll("details.article-toc"), function (d) { d.open = true; });
  }

// Enquiry form: a phone number or an email is enough, but the form needs one of them.
// When neither is given, a lasting message appears under the two fields and both are marked, rather than a browser bubble that fades.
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
  // A short phone number gets one plain sentence in every browser
  phone.addEventListener("input", function () { phone.setCustomValidity(""); });
  phone.addEventListener("invalid", function () {
    if (phone.validity.patternMismatch) phone.setCustomValidity("Please check the phone number. It needs at least eight digits.");
  });
  // The bar's Enquire button steps aside while the form is on screen
  var card = form.closest(".form-card") || form;
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      document.body.classList.toggle("form-in-view", entries[0].isIntersecting);
    }).observe(card);
  }
  var msg = document.createElement("p");
  msg.className = "form__error";
  msg.id = "contact-needs";
  msg.setAttribute("role", "alert");
  msg.hidden = true;
  msg.textContent = "Please leave a phone number or an email address, so a lawyer can reply.";
  var row = email.closest(".form-row") || email.parentNode;
  row.parentNode.insertBefore(msg, row.nextSibling);
  function e_invalid() { return !phone.value.trim() && !email.value.trim(); }
  // The message is tied to both fields while it shows, so a screen reader reads it with the field (23 Nov 2026)
  var describe = function (on) {
    [phone, email].forEach(function (f) {
      var ids = (f.getAttribute("aria-describedby") || "").split(/\s+/).filter(function (x) { return x && x !== msg.id; });
      if (on) ids.push(msg.id);
      if (ids.length) f.setAttribute("aria-describedby", ids.join(" ")); else f.removeAttribute("aria-describedby");
    });
  };
  var clear = function () {
    if (!e_invalid()) { msg.hidden = true; phone.removeAttribute("aria-invalid"); email.removeAttribute("aria-invalid"); describe(false); }
  };
  phone.addEventListener("input", clear);
  email.addEventListener("input", clear);
  form.addEventListener("submit", function (e) {
    if (e_invalid()) {
      e.preventDefault();
      msg.hidden = false;
      phone.setAttribute("aria-invalid", "true");
      email.setAttribute("aria-invalid", "true");
      describe(true);
      phone.focus();
    }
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
    if (!subject || e.defaultPrevented || e_invalid()) return;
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

// The rail's call card stops above the second card: the space kept beneath it is that card's height and the gap
(function () {
  var rail = document.querySelector(".rail");
  if (!rail || rail.children.length < 2) return;
  function rest() { rail.style.setProperty("--rail-rest", (rail.lastElementChild.offsetHeight + 18) + "px"); }
  rest();
  window.addEventListener("load", rest);
  window.addEventListener("resize", rest);
})();
