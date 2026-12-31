/* Spencer Alexander Lawyers: the film at the top of the front page. It tells one story, which is the client's and not the firm's. The
   lights of the city go down and a match is struck. Sparks fly, and the screen divides into the page's own three columns: the business
   you built, the home you made, the family you raised. Then one word fills it, ours, and a single gold letter makes it yours. The view
   passes through the letter o and out over Melbourne, where the lights come on again beneath the firm's name.
   The footage is real, in the page's own wine and gold, and is one small silent file. The words, the lines and the plain wine are drawn
   by the page itself, so they are sharp on every screen and exactly the page's colour. The film begins and ends on the city and the
   headline. The two buttons and the number never leave the screen, and one press stops it or starts it again.
   It never holds up the page. It is fetched only once everything else has arrived, and wherever it cannot play well the city stays. */
(function () {
  "use strict";
  var hero = document.querySelector(".hero"), root = document.documentElement, asks = window.matchMedia.bind(window);
  if (!hero || !hero.animate || !("IntersectionObserver" in window) || !window.CSS || !CSS.supports("width", "1cqw")) return;
  var low = asks("(max-height: 30em) and (orientation: landscape)"), upright = asks("(max-aspect-ratio: 1/1)");
  if (low.matches || asks("(forced-colors: active)").matches) return;

  var LONG = 22.2, REST = 9;                   // seconds the film lasts, and seconds the headline then has to itself before the film comes round again
  var ROLL = 1.1, CUT = 15.05;                 // when the footage begins, in the dark, and when the last of it has been covered
  var SCENES = [[4.05, 6.5], [7.85, 9.8], [11.95, 14.15]];      // when each practice area has its name on the screen
  var THROUGH = [17.5, 18.8];                  // when the view passes through the letter
  var OUT = "cubic-bezier(.16, .84, .24, 1)", SWING = "cubic-bezier(.7, 0, .2, 1)";
  var pic = hero.querySelector(".hero__pic"), stage, video, stop, word, tracks = [], tall, wide, lit = -1, frame = 0, timer = 0;
  var wanted = true, ready = false, seen = true, playing = false, once = false, away = false, spent = 0, last = 0, drawn = 0, waiting = 0, mended = 0, moved = 0, at = 0;

  /* 1. THE STAGE ----------------------------------------------------------- */
  var make = function (tag, name, parent, text) {
    var e = document.createElement(tag); if (name) e.className = name; if (text) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  };
  // A track is one element and what it looks like at each second. It keeps that look until the next. Every track is as long as the film
  var track = function (el, keys) {
    var all = keys.slice(), last = keys[keys.length - 1];
    if (keys[0][0] > 0) all.unshift([0, keys[0][1]]);
    if (last[0] < LONG) all.push([LONG, last[1]]);
    var a = el.animate(all.map(function (k) {
      var f = { offset: k[0] / LONG, easing: k[2] || "linear" };
      for (var p in k[1]) f[p] = k[1][p];
      return f;
    }), { duration: LONG * 1000, fill: "both" });
    a.pause(); tracks.push(a);
  };
  // The stage is divided in three along its longer side. A move is a share of the thing that moves, so it is right in every window
  var along = function (n) { n = (n * 100).toFixed(2) + "%"; return { transform: tall ? "translate3d(0," + n + ",0)" : "translate3d(" + n + ",0,0)" }; };
  var across = function (n) { n = n * 101 + "%"; return { transform: tall ? "translate3d(" + n + ",0,0)" : "translate3d(0," + n + ",0)" }; };
  var drawnTo = function (n, s) { var f = along(n); f.transform += tall ? " scale(" + s + ",1)" : " scale(1," + s + ")"; return f; };
  var gone = { opacity: 0 }, there = { opacity: 1 };
  var two = function (f) { f("a", -1); f("b", 1); };

  var say = function (name, pieces, from, to) {
    var line = make("p", "film__line film__line--" + name, stage);
    pieces.forEach(function (text, i) {
      var t = from + i * .16;
      track(make("b", "", make("span", "", line), text), [[t, { transform: "translateY(115%)", opacity: 1 }, OUT], [t + .85, { transform: "none", opacity: 1 }], [to, { transform: "none", opacity: 1 }, "ease-in"], [to + .3, { transform: "none", opacity: 0 }]]);
    });
  };

  var build = function () {
    tall = upright.matches; wide = window.innerWidth;
    stage = make("div", "film"); stage.setAttribute("aria-hidden", "true");
    video = video || (function () {
      var v = make("video", "film__shot");
      v.muted = true; v.playsInline = true; v.preload = "auto";
      ["muted", "playsinline", "disablepictureinpicture", "disableremoteplayback"].forEach(function (n) { v.setAttribute(n, ""); });
      return v;
    }());
    stage.appendChild(video);
    // The lights go down. On a computer the city's own windows go out, one by one, and elsewhere the whole picture sinks into the dark
    track(make("i", "film__dim", stage), [[.1, gone], [.7, { opacity: .9 }], [17.5, { opacity: .9 }], [20.6, gone]]);
    track(make("i", "film__dark", stage), [[.45, gone, "ease-in"], [1.05, there], [17.3, there], [17.3, gone]]);
    stage.appendChild(video);
    [video, make("i", "film__shade", stage)].forEach(function (e) { track(e, [[1.06, gone], [1.06, there], [CUT, there], [CUT, gone]]); });
    track(make("i", "film__foot", stage), [[7.25, gone], [7.25, there], [9.95, there, "ease-out"], [10.45, gone]]);
    track(make("i", "film__deep", stage), [[11, gone, "ease-in"], [11.5, there], [CUT, there], [CUT, gone]]);
    track(make("i", "film__base", stage), tall ? [[1.06, gone], [1.06, there], [CUT, there], [CUT, gone]] : [[11, gone, "ease-in"], [11.4, there], [CUT, there], [CUT, gone]]);

    // The doors of plain wine: one to each third of the stage, and two that meet in the middle. The outer two draw apart as he opens his curtains
    two(function (side, way) {
      track(make("i", "film__door film__door--" + side, stage), [[6.5, across(1), SWING], [7.15, across(0)], [9.95, across(0), SWING], [10.95, along(way * 1.01)]]);
    });
    track(make("i", "film__door film__door--m", stage), [[2.95, across(1), SWING], [3.5, across(0)], [7.25, across(0), SWING], [7.9, across(-1)]]);
    two(function (side, way) {
      var half = make("i", "film__door film__door--half-" + side, stage);
      track(half, [[14.35, along(way * 1.01), SWING], [15.02, along(0)]]); track(half, [[15.2, there], [15.2, gone]]);
    });
    word = make("canvas", "film__word", stage); track(word, [[CUT, gone], [CUT, there], [THROUGH[1] + .03, there], [THROUGH[1] + .03, gone]]);
    track(make("i", "film__ground", stage), [[1.06, gone], [1.06, there], [17.6, there], [18.7, gone]]);      // whatever moves above it, the foot of the stage melts into the page
    // The two gold lines. They divide the sparks in three, widen to the edges with the curtains, and meet as the doors close
    two(function (side, way) {
      var line = make("i", "film__rule film__rule--" + side, stage), edge = way * 1.018, meet = way * -.5;
      track(line, [[2.7, drawnTo(0, 0), SWING], [3.5, drawnTo(0, 1)], [9.95, drawnTo(0, 1), SWING], [10.95, drawnTo(edge, 1)], [14.35, drawnTo(edge, 1), SWING], [15.02, drawnTo(meet, 1)]]);
      track(line, [[15.1, there, "ease-out"], [15.45, gone]]);
    });

    say("one", ["The business", "you built."], 3.6, 6.35);
    say("two", ["The home", "you made."], 7.4, 9.65);
    say("three", ["The family", "you raised."], 11.4, 14.15);

    // The firm's name, which then rises to its place at the head of the page
    var name = make("p", "film__name", stage); make("span", "", name, "SPENCER"); name.appendChild(document.createTextNode(" ")); make("span", "", name, "ALEXANDER"); make("small", "", name, "LAWYERS");
    var areas = make("p", "film__area", stage);
    ["Commercial Law", "Wills and Estates", "Family Law"].forEach(function (text, i) {
      var s = SCENES[i]; track(make("span", "", areas, text), [[s[0], gone, "ease-out"], [s[0] + .6, there], [s[1], there, "ease-in"], [s[1] + .3, gone]]);
    });
    hero.insertBefore(stage, hero.querySelector(".hero__words"));

    var logo = document.querySelector(".site-header .sa-logo"), small = { opacity: 0, transform: "scale(1.05)" }, stands = { opacity: 1, transform: "none" };
    if (logo.offsetWidth && asks("(min-width: 68.75em)").matches) {
      // It is the header's own wordmark at a larger size, so it comes to rest exactly upon it: left edge to left edge and line to line
      var top = function (e) { return e.getBoundingClientRect(); }, big = top(name), a = top(name.firstChild), b = top(logo.querySelector(".sa-logo__name"));
      var k = parseFloat(getComputedStyle(logo.querySelector(".sa-logo__name")).fontSize) / parseFloat(getComputedStyle(name).fontSize), midX = big.left + big.width / 2, midY = big.top + big.height / 2;
      var home = { opacity: 1, transform: "translate(" + (b.left - midX - (a.left - midX) * k) + "px," + (b.top + b.height / 2 - midY - (a.top + a.height / 2 - midY) * k) + "px) scale(" + k + ")" };
      track(name, [[18.78, small, OUT], [19.7, stands], [20.55, stands, SWING], [21.4, home], [21.5, home], [21.6, { opacity: 0, transform: home.transform }]]);
      Array.prototype.forEach.call(logo.children, function (e) { track(e, [[17.9, there, "ease-in"], [18.3, gone], [21.4, gone], [21.5, there]]); });
    } else track(name, [[18.78, small, OUT], [19.7, stands], [20.9, stands, "ease-in"], [21.25, { opacity: 0, transform: "none" }]]);
    Array.prototype.forEach.call(hero.querySelectorAll(".hero__title, .hero__lead"), function (e) { track(e, [[0, there, "ease-in"], [.4, gone], [21.3, gone, "ease-out"], [22.15, there]]); });
  };
  var strike = function () {                   // the stage comes down and the page is as it was
    tracks.forEach(function (a) { a.cancel(); }); tracks = []; light(-1); if (pic.lights) pic.lights(1);
    if (stage) stage.remove();
    stage = null; hero.classList.remove("is-covered");
  };

  /* 2. THE WORD ------------------------------------------------------------- */
  // Its letters are the outlines of the page's own typeface, in thousandths of its size, so that they stay sharp as the view passes through the o
  var Y = "M-23 -450L197 -450L197 -434L117 -409L117 -405L250 -93L253 -93L369 -401L369 -406L292 -434L292 -450L480 -450L480 -434L410 -407L194 124Q168 189 140 214Q111 240 70 240Q47 240 40 234Q33 227 33 203L33 169L127 169Q143 148 158 119Q173 90 199 31L217 -9L42 -408L-23 -434Z";
  var O = "M676 10Q612 10 564 -21Q516 -52 489 -105Q462 -158 462 -225Q462 -292 489 -345Q516 -398 564 -429Q612 -460 676 -460Q740 -460 788 -429Q836 -398 863 -345Q890 -292 890 -225Q890 -158 863 -105Q836 -52 788 -21Q740 10 676 10Z";
  var URS = "M1125 10Q1066 10 1027 -22Q989 -53 989 -115L989 -409L923 -434L923 -450L1057 -450L1057 -154Q1057 -103 1086 -76Q1115 -50 1162 -50Q1189 -50 1222 -61Q1255 -72 1275 -94L1275 -409L1200 -434L1200 -450L1343 -450L1343 -40L1414 -16L1414 0L1275 0L1275 -62L1271 -62Q1234 -25 1200 -8Q1166 10 1125 10ZM1454 0L1454 -16L1517 -41L1517 -373L1452 -407L1452 -418L1569 -460L1577 -460L1585 -365L1587 -365Q1634 -419 1664 -438Q1695 -458 1722 -458Q1741 -458 1753 -450Q1765 -441 1765 -424Q1765 -421 1764 -416Q1764 -410 1762 -402L1757 -373L1661 -390Q1616 -369 1585 -326L1585 -41L1658 -16L1658 0ZM1935 10Q1893 10 1861 2Q1830 -5 1798 -22L1798 -131L1811 -131L1836 -80Q1849 -51 1873 -36Q1898 -21 1937 -21Q1980 -21 2004 -42Q2028 -63 2028 -100Q2028 -141 2001 -160Q1975 -180 1921 -204Q1866 -228 1838 -256Q1810 -283 1810 -334Q1810 -369 1829 -398Q1849 -426 1880 -443Q1911 -460 1945 -460Q1982 -460 2013 -451Q2043 -442 2070 -428L2070 -322L2057 -322L2032 -371Q2018 -401 1995 -414Q1972 -428 1947 -428Q1911 -428 1891 -408Q1870 -389 1870 -356Q1870 -321 1893 -302Q1917 -283 1965 -262Q1999 -247 2027 -232Q2055 -216 2071 -191Q2088 -166 2088 -122Q2088 -82 2066 -52Q2044 -23 2009 -6Q1974 10 1935 10Z";
  var HOLE = "M690 -25Q733 -25 761 -51Q789 -77 802 -118Q816 -159 816 -205Q816 -263 800 -314Q783 -364 750 -395Q716 -426 664 -426Q621 -426 592 -401Q564 -376 550 -335Q536 -294 536 -246Q536 -188 553 -138Q570 -87 604 -56Q638 -25 690 -25Z";
  var share = function (a, b, t) { return Math.min(Math.max((t - a) / (b - a), 0), 1); }, ease = function (a, b, t) { var p = share(a, b, t); return p * p * (3 - 2 * p); };
  var paint = function (t) {
    if (pic.lights) pic.lights(t < 10 ? 1 - ease(.05, 1.05, t) : share(THROUGH[0], 21, t));
    if (t < CUT - .1 || t > THROUGH[1] + .1) return;
    var g = word.getContext("2d"), d = Math.min(window.devicePixelRatio || 1, 2), w = word.clientWidth, h = word.clientHeight;
    if (word.width !== Math.round(w * d) || word.height !== Math.round(h * d)) { word.width = Math.round(w * d); word.height = Math.round(h * d); }
    if (typeof Y === "string") { Y = new Path2D(Y); O = new Path2D(O + HOLE); URS = new Path2D(URS); HOLE = new Path2D(HOLE); }
    // Ours stands in the middle by itself, then moves aside for one more letter
    var em = Math.min(w * (tall ? .39 : .34), h * .62) / 1000, aside = Math.pow(1 - share(16.1, 16.85, t), 4), x = w / 2 - (1032 + 243 * aside) * em, y = h * .44 + 230 * em;
    // The view moves towards one point beside the o, so that by the time the letter is wider than the screen it is in the middle of it
    var toX = w / 2, toY = h * .47, inX = x + 676 * em, inY = y - 226 * em, p = share(THROUGH[0], THROUGH[1], t);
    var far = 1.1 * Math.sqrt(Math.pow(w / 2 / (140 * em), 2) + Math.pow((h - toY) / (200 * em), 2)), near = Math.pow(far, p * p), open = ease(THROUGH[0] - .2, THROUGH[0] + .15, t);
    var atX = inX + (inX - toX) / (far - 1), atY = inY + (inY - toY) / (far - 1), k = d * em * near;
    // Each letter is ivory or gold, and goes through copper into wine where it passes the menu above and the buttons below, so that both can be read throughout
    var ink = function (colour, alpha, path, by, how, plain) {
      if (!alpha) return;
      var down = d * (atY + (y - atY) * near), dye = g.createLinearGradient(0, -down / k, 0, (h * d - down) / k);
      [[0, "#5E1F2E"], [54 / h, "#64232F"], [82 / h, "#B4694F"], [122 / h, colour], [.62, colour], [.82, "#DDAE84"], [1, "#8A4240"]].forEach(function (c) { dye.addColorStop(c[0], c[1]); });
      g.setTransform(k, 0, 0, k, d * (atX + (x + by * em - atX) * near), down);
      g.globalAlpha = alpha; g.fillStyle = plain ? colour : dye; g.globalCompositeOperation = how || "source-over"; g.fill(path, "evenodd");
    };
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.fillStyle = "#551629"; g.fillRect(0, 0, word.width, word.height);
    if (open) ink("#000", open, HOLE, 0, "destination-out");
    var up = ease(15.1, 15.65, t);
    ink("#FBF6EE", up, URS, 0); ink("#E9CF9F", share(16.1, 16.5, t), Y, -200 * aside);
    // As the view moves in, every letter but the o cools like an ember and goes out. Bright strokes sweeping past one after another would flash
    [["#C98A5E", 17.35, 17.62], ["#803A3A", 17.55, 17.95]].forEach(function (c) { [[URS, 0], [Y, -200 * aside]].forEach(function (l) { ink(c[0], ease(c[1], c[2], t), l[0], l[1], "", true); }); });
    ink("#FBF6EE", up, O, 0);
  };

  /* 3. THE FILM ------------------------------------------------------------- */
  var clock = function () { return tracks.length ? (tracks[0].currentTime || 0) / 1000 : 0; };
  var set = function (t) { tracks.forEach(function (a) { a.currentTime = t * 1000; }); paint(t); };
  var light = function (n) {                   // the practice area on the screen is underlined in the menu above it
    if (n === lit) return;
    lit = n; Array.prototype.forEach.call(document.querySelectorAll(".site-nav__group > a"), function (e, i) { e.classList.toggle("is-lit", i === n); });
  };
  var roll = function () { var p = video.play(); if (p) p.catch(function () {}); };
  var hindered = function () { return !stage || !wanted || !seen || document.hidden || document.body.classList.contains("menu-open"); };
  var tick = function (now) {
    frame = 0;
    if (!playing) return;
    if (hindered()) return hold();
    var t = clock(), n = -1; drawn++; spent += now - last; last = now;
    if (video.currentTime !== at) { at = video.currentTime; moved = now; }
    // The page keeps the footage's time. It waits in the dark for the first frame and wherever the line runs dry, and if nothing comes it gives the city back
    if (waiting) { if (moved > waiting) { waiting = 0; tracks.forEach(function (a) { a.play(); }); } else if (now - waiting > 3000) return fail(); }
    else if (t >= ROLL - .03 && t < CUT - .1) {
      if (video.paused || t > ROLL + .4 && now - moved > 300) { waiting = now; tracks.forEach(function (a) { a.pause(); }); set(Math.max(ROLL - .03, at + ROLL)); roll(); }
      else if (now - mended > 400 && Math.abs(at + ROLL - t) > .08) { mended = now; set(at + ROLL); }
    }
    if (t >= CUT && !video.paused) video.pause();
    SCENES.forEach(function (s, i) { if (t > s[0] && t < s[1]) n = i; }); light(n); paint(t);
    hero.classList.toggle("is-covered", t > ROLL && t < THROUGH[0] - .3);
    if (t >= LONG - .02) return end();
    frame = requestAnimationFrame(tick);
  };
  var go = function () {                       // from the beginning, or from where it was held
    clearTimeout(timer); timer = 0;
    if (!ready || playing || hindered()) return;
    var t = clock();
    if (t >= LONG - .02) { t = 0; set(0); }
    if (!t) { drawn = spent = 0; if (video.currentTime) video.currentTime = 0; stage.classList.toggle("has-lights", !!pic.lights && pic.classList.contains("is-live")); }
    playing = true; waiting = mended = 0; moved = last = performance.now();
    tracks.forEach(function (a) { a.play(); });
    if (t >= ROLL && t < CUT) roll();
    frame = requestAnimationFrame(tick);
  };
  var hold = function () { playing = false; waiting = 0; cancelAnimationFrame(frame); tracks.forEach(function (a) { a.pause(); }); if (video) video.pause(); };
  var fail = function () { hold(); strike(); wanted = once = ready = false; label(); };
  var end = function () {
    var smooth = drawn / spent > .024;                     // twenty four pictures a second or better
    hold(); set(LONG); light(-1); hero.classList.remove("is-covered"); video.currentTime = 0;
    if (once || !smooth) { once = wanted = false; return label(); }      // shown once to a visitor who asked for it, and not shown again unasked where the machine cannot keep up
    timer = setTimeout(go, REST * 1000);
  };
  var again = function () {                    // whatever held it has passed: the page is back in view, or the menu is shut
    if (!ready || playing || timer || hindered()) return;
    var t = clock(); if (t > 0 && t < LONG - .02) go(); else timer = setTimeout(go, 1800);
  };

  /* 4. WHEN IT PLAYS -------------------------------------------------------- */
  var label = function () { stop.firstChild.nodeValue = wanted ? "Pause" : "Play"; };
  var KINDS = [["av1", 'video/mp4; codecs="av01.0.08M.10"'], ["hevc", 'video/mp4; codecs="hvc1.2.4.L120.90"'], ["h264", 'video/mp4; codecs="avc1.640028"']];
  var kind = KINDS.filter(function (k) { return make("video").canPlayType(k[1]); })[0];
  var bring = function (then) {                // the footage in the form this browser plays best, in the shape of this screen
    var from = "/assets/film/film-" + (tall ? "tall" : "wide") + "-" + kind[0] + ".mp4?v=1";
    if (video.getAttribute("src") !== from) { video.src = from; video.load(); }
    // It is played unseen for a moment first. Some phones fetch nothing until then, and some let nothing play until they are asked, which is better learned before the city is covered
    var enough = function () {
      if (video.readyState < 4 && !(video.buffered.length && video.buffered.end(0) > 7)) return void setTimeout(enough, 300);
      video.currentTime = 0; ready = true; then();
    };
    video.play().then(function () { video.pause(); enough(); }, function () { wanted = once = false; label(); });
  };
  var control = function () {
    stop = make("button", "film-stop", null, wanted ? "Pause" : "Play"); stop.type = "button"; make("span", "", stop, " the film");
    stop.addEventListener("click", function () {
      wanted = !wanted; label();
      if (!wanted) { clearTimeout(timer); timer = 0; hold(); }
      else if (ready) go();
      else { once = true; if (!stage) build(); bring(go); }
    });
    hero.querySelector(".acts").insertAdjacentElement("afterend", stop);
    stop.insertAdjacentElement("afterend", make("p", "unseen", null, "A short silent film plays here. A match is struck, and we see a business at work, a home being built, a man at his window and a family beside a lake. The word ours becomes the word yours, and the firm's name stands over Melbourne at night."));
  };
  var able = function () {                     // where there is no graphics card the film would come in jerks
    try {
      var gl = document.createElement("canvas").getContext("webgl", { failIfMajorPerformanceCaveat: true }), told = gl.getExtension("WEBGL_debug_renderer_info");
      var card = String(gl.getParameter(told ? told.UNMASKED_RENDERER_WEBGL : gl.RENDERER)), over = gl.getExtension("WEBGL_lose_context");
      if (over) over.loseContext();
      return !/swiftshader|llvmpipe|softpipe|software|basic render/i.test(card);
    } catch (e) { return false; }
  };
  var soon = function () {                     // on a first visit the city lights up before the film begins
    var first = root.classList.contains("first") && !pic.hasAttribute("data-lit");
    var on = function () { pic.removeEventListener("lit", on); clearTimeout(timer); if (pic.getAttribute("data-lit") === "late") { wanted = false; label(); } timer = setTimeout(go, first ? 1300 : 1800); };
    if (first) { pic.addEventListener("lit", on); timer = setTimeout(on, 6000); } else on();
  };
  var start = function () {
    if (low.matches || !kind || !able()) return;
    var line = navigator.connection || {}, spare = line.saveData || /2g|3g/.test(line.effectiveType || "") || asks("(prefers-reduced-motion: reduce)").matches;
    wanted = !spare; control();
    if (!spare) { build(); bring(soon); }      // where less motion or less data is asked for, the film is there to be asked for, and nothing of it is fetched until then
  };
  new IntersectionObserver(function (e) { seen = e[e.length - 1].intersectionRatio > .45; if (seen) again(); else if (playing) hold(); }, { threshold: [0, .45, .5] }).observe(hero);
  new MutationObserver(function () { if (!document.body.classList.contains("menu-open")) again(); }).observe(document.body, { attributes: true, attributeFilter: ["class"] });
  document.addEventListener("visibilitychange", again);
  window.addEventListener("resize", function () {        // a window of another width is another stage, and a phone turned on its side has no room for one
    if (!stage && !away || window.innerWidth === wide) return;
    var was = tall; hold(); clearTimeout(timer); timer = 0; if (stage) strike();
    wide = window.innerWidth; away = low.matches; if (away) return;
    build(); if (was !== tall && video.getAttribute("src")) { ready = false; bring(again); } else again();
  });
  window.addEventListener("beforeprint", function () { if (playing) { hold(); set(LONG); again(); } });
  var after = function () { (document.fonts && document.fonts.ready || Promise.resolve()).then(function () { setTimeout(start, 200); }); };
  if (document.readyState === "complete") after(); else window.addEventListener("load", after);
}());
