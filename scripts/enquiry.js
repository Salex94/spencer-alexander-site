/* Spencer Alexander Lawyers: the enquiry form, on the contact page alone. */
"use strict";
// Enquiry form: a phone number or an email is enough, but the form needs one of them, and one that fits what the visitor says
// is safe. Each fault is one lasting sentence between a field's label and the field, never a browser bubble that fades.
(function () {
  var form = document.querySelector('form[name="contact"]');
  if (!form) return;
  var phone = form.querySelector("#phone");
  var email = form.querySelector("#email");
  if (!phone || !email) return;
  // A visitor who would like an appointment is asked how and when, and nobody else is. Those two questions are sent only with a
  // request for an appointment, and every link to /contact#appointment opens the form ready for one
  var asks = form.querySelectorAll('input[name="request"]'), more = form.querySelector("[data-appointment]"), title = document.querySelector("[data-form-title]");
  function choose() {
    var wants = asks.length > 1 && asks[1].checked;
    if (more) { more.hidden = !wants; more.querySelectorAll("select").forEach(function (s) { s.disabled = !wants; }); }
    if (title) title.textContent = wants ? "Request an appointment" : "Send an enquiry";
  }
  function arrive() { if (location.hash === "#appointment" && asks.length > 1) { asks[1].checked = true; choose(); } }
  asks.forEach(function (a) { a.addEventListener("change", choose); });
  window.addEventListener("hashchange", arrive);
  window.addEventListener("pageshow", choose);
  document.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest('a[href$="#appointment"], a[href$="#enquiry"]'); if (a && asks.length > 1) { asks[a.hash === "#appointment" ? 1 : 0].checked = true; choose(); } });
  arrive(); choose();
  // The keyboard's Enter key moves to the next field. It used to send the enquiry from the phone or email field,
  // before the safety question and the message, and to raise the error from the name field.
  var fields = Array.prototype.slice.call(form.querySelectorAll('input:not([type="hidden"]):not([type="radio"]), select, textarea'));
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
  // The enquiry leaves as an email of the visitor's own. An outside service used to carry it, and when that service failed an
  // enquiry was lost without a word (31 Dec 2026). The page writes the email out, the visitor presses send in their own email,
  // and a line beneath the button offers the words to copy where no email opened.
  var to = "contact@spenceralexander.com.au", ready = form.querySelector("[data-ready]"), copy = form.querySelector("[data-copy]"), cut = form.querySelector("[data-cut]");
  function words() {
    var wants = asks.length > 1 && asks[1].checked, out = [wants ? "I would like an appointment." : "I would like a reply.", ""];
    form.querySelectorAll("input:not([type='radio']), select").forEach(function (f) {
      var value = f.value.trim(), label = form.querySelector('label[for="' + f.id + '"]');
      if (f.disabled || !value || !label) return;
      var asked = label.firstChild.textContent.trim();      // a browser that translates the page wraps these words in a tag of its own
      out.push(asked + (asked.slice(-1) === "?" ? " " : ": ") + (f.tagName === "SELECT" ? f.options[f.selectedIndex].text : value));
    });
    var message = form.querySelector("#message").value.trim();
    return out.concat(message ? ["", message] : []).join("\n").replace(/\u00a0/g, " ");     // the names site.js keeps on one line go back to plain spaces
  }
  // Windows hands nothing on from a link of more than about two thousand characters, so there a long enquiry is cut and the page says so
  function link(text) {
    var most = /Windows/.test(navigator.userAgent) ? 1900 : 12000, start = "mailto:" + to + "?subject=" + encodeURIComponent("Website enquiry") + "&body=", say = "\n\nThe rest did not fit. Please paste the whole enquiry here.";
    var all = function (t) { return start + encodeURIComponent(t.replace(/\r?\n/g, "\r\n")); }, n = text.length;
    if (all(text).length <= most) return { href: all(text), whole: true };
    while (n > 0 && all(text.slice(0, n) + say).length > most) n = text.lastIndexOf(" ", n - 1);
    return { href: all(text.slice(0, Math.max(n, 0)) + say), whole: false };
  }
  form.addEventListener("submit", function (e) {
    if (e.defaultPrevented) return;
    e.preventDefault();
    var made = link(words()), a = document.createElement("a");
    a.href = made.href;
    a.hidden = true;
    document.body.appendChild(a);
    a.click();
    a.remove();
    copy.textContent = "Copy my enquiry";
    cut.hidden = made.whole;
    ready.hidden = false;
    ready.focus({ preventScroll: true });
    ready.scrollIntoView({ block: "nearest" });
  });
  copy.addEventListener("click", function () {
    var text = words(), done = function () { copy.textContent = "Copied"; };
    var byHand = function () {
      var box = document.createElement("textarea");
      box.value = text; box.readOnly = true; box.style.position = "fixed"; box.style.opacity = "0";
      ready.appendChild(box); box.select();
      try { if (document.execCommand("copy")) done(); } catch (err) { /* the address and the number stand beside the button */ }
      box.remove(); copy.focus();
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, byHand); else byHand();
  });
})();
