/* Spencer Alexander Lawyers: the film at the top of the front page, about a minute long. The page opens by itself, in its styles alone:
   the view comes down out of the night clouds onto Melbourne, and a gold window opens round the firm's name above the towers. This script
   takes over as the view goes through the window and the name rises to the head of the page. The lights of the city go out, a match is
   struck, and the screen divides into the page's own three columns: the business you built, the home you made, the family you raised. The
   law is old, and the way we work is new, fast where it helps and careful where it counts. The principal stands behind it. You tell us what
   happened, and we find what matters. Then the smallest print of all comes up to fill the screen, every page is read, every word is
   weighed, and one word is left. A single gold line comes down into it, and the word becomes a world. The view passes through its letter o
   and out over Melbourne, where the lights come on and the same gold window opens once more round the firm's name.
   The footage is real, in the page's own wine and gold, and is one silent file. The words, the lines and the plain wine are drawn by the
   page itself, so they are sharp on every screen and exactly the page's colour. The two buttons and the number never leave the screen.
   Where a phone refuses to play a film because it is saving its battery, the same footage is painted picture by picture instead.
   The film begins again by itself. It never holds up the page, and wherever it cannot play well the city and the headline stand instead. */
(function () {
  "use strict";
  var hero = document.querySelector(".hero"), root = document.documentElement, asks = window.matchMedia.bind(window);
  if (!hero || !hero.animate || !hero.getAnimations || !("IntersectionObserver" in window) || !window.CSS || !CSS.supports("width", "hypot(1cqw, 1px)")) return;
  // Each question about the window is asked afresh, because Safari answers one it was asked before with the shape the window had until that moment
  var SIDE = "(max-height: 30em) and (orientation: landscape)", UP = "(max-aspect-ratio: 1/1)";
  var low = function () { return asks(SIDE).matches; }, upright = function () { return asks(UP).matches; };
  if (low() || asks("(forced-colors: active)").matches) root.classList.add("opened");
  if (asks("(forced-colors: active)").matches) return;

  var LONG = 58.9, REST = 8.5;                   // seconds the film lasts, and seconds the headline then has to itself before the film comes round again
  var ROLL = .9, CUT = 37.2;                 // when the footage begins, in the dark, and when the last of it has been covered
  var SCENES = [[3.15, 5.35], [6.05, 8.3], [9.7, 11.9]];      // when each practice area has its name on the screen
  var LEFT = 46.2, THROUGH = [53.2, 54.5], CLOSE = 54.4;        // when one word is left, when the view passes through its letter, and when the window is drawn again for the firm's name
  var JOIN = .05, TURN = parseFloat(getComputedStyle(hero).getPropertyValue("--turn")), LAG = .55, LATE = 10;      // the second of the film that meets the opening, the second of the opening at which the view goes through the window and the name leaves, how soon after that the film begins, and the second of the opening at which the headline comes if the footage has not
  var OUT = "cubic-bezier(.16, .84, .24, 1)", SWING = "cubic-bezier(.7, 0, .2, 1)";
  var apple = /^Apple/.test(navigator.vendor), list = function (nodes) { return Array.prototype.slice.call(nodes); };
  var pic = hero.querySelector(".hero__pic"), lead = hero.querySelector(".film--lead"), logo = list(document.querySelectorAll(".site-header .sa-logo > *")), words = list(hero.querySelectorAll(".hero__words > *"));
  var stage, video, stop, word, face, tracks = [], parts = [], mine = null, tall, wide, lit = -1, frame = 0, timer = 0;
  var wanted = true, ready = false, seen = true, playing = false, once = false, away = false, back = false, spent = 0, last = 0, drawn = 0, waiting = 0, spare = 0, mended = 0, moved = 0, at = 0;

  /* 1. THE STAGE ----------------------------------------------------------- */
  var make = function (tag, name, parent, text) {
    var e = document.createElement(tag); if (name) e.className = name; if (text) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  };
  // In Safari from version 26.2 an animation that has been held may start from a moment long past when it is let go, and the film would leap ahead by as long as it was held. So there each one is told when it began
  var play = function (a) { if (apple) a.startTime = performance.now() - a.currentTime; else a.play(); };
  // A track is one element and what it looks like at each second. It keeps that look until the next. Every track is as long as the film
  var keep = function (a) { a.pause(); (mine || tracks).push(a); };
  var track = function (el, keys) {
    var all = keys.slice(), end = keys[keys.length - 1];
    if (keys[0][0] > 0) all.unshift([0, keys[0][1]]);
    if (end[0] < LONG) all.push([LONG, end[1]]);
    keep(el.animate(all.map(function (k) {
      var f = { offset: k[0] / LONG, easing: k[2] || "linear" };
      for (var p in k[1]) f[p] = k[1][p];
      return f;
    }), { duration: LONG * 1000, fill: "both" }));
  };
  // The stage is divided along its longer side, in thirds or in halves. A move is a share of the thing that moves, so it is right in every window
  var move = function (along, across, s) {
    var x = (along * 100).toFixed(2) + "%", y = ((across || 0) * 101).toFixed(2) + "%";
    return { transform: "translate3d(" + (tall ? y + "," + x : x + "," + y) + ",0)" + (s === undefined ? "" : tall ? " scale(" + s + ",1)" : " scale(1," + s + ")") };
  };
  var gone = { opacity: 0 }, there = { opacity: 1 }, still = { transform: "none" }, HALF = "inset(0 0 50%)";
  var two = function (f) { f("a", -1); f("b", 1); };
  var on = function (el, from, to) { track(el, [[from, gone], [from, there], [to, there], [to, gone]]); };
  // A line of words rises out of nothing, stands, and fades
  var rise = function (el, from, to, how) { track(el, [[from, { transform: "translateY(115%)", opacity: 1 }, OUT], [from + .85, { transform: "none", opacity: 1 }], [to, { transform: "none", opacity: 1 }, "ease-in"], [to + (how || .3), { transform: "none", opacity: 0 }]]); };
  var line = function (name, pieces, parent) {
    var p = make("p", "film__line film__line--" + name, parent);
    return pieces.map(function (text) { return make("b", "", make("span", "", p), text); });
  };
  // Whatever belongs to one passage only stands on the stage for that passage, and is taken away after it
  var during = function (from, to, build) { parts.push({ from: from, to: to, build: build }); };
  var say = function (name, pieces, from, to) {
    during(from - .6, to + .5, function (place) { line(name, pieces, place).forEach(function (b, i) { rise(b, from + i * .16, to); }); });
  };

  // Three pages of the kind the firm works on, one from each practice area. They pass behind the words, and were made up for the film
  var PAGES = [
    "The Seller sells and the Buyer buys the Business, free from every encumbrance, on the Completion Date. The Price is adjusted at Completion for the Stock, for prepaid rent and for the accrued leave of each Transferring Employee. Each Seller Warranty is true on the date of this Agreement and will be true at Completion. The Seller must carry on the Business in its ordinary course until then, and must not, without the Buyer’s written consent, dispose of an Asset or vary the Lease. If a Condition Precedent is not satisfied or waived by the Sunset Date, either party may end this Agreement by notice. For two years after Completion the Seller must not carry on a business that competes with the Business within the Restraint Area. ",
    "This is my last will. I revoke every will I have made before it. I appoint my husband as my executor and trustee and, if he does not survive me by thirty days, I appoint my sister in his place. I give my whole estate to my trustee, to pay my debts, my funeral expenses and the costs of administering my estate, and to hold what remains for my children in equal shares. If a child of mine dies before me and leaves children who survive me, those children take, in equal shares, the share their parent would have taken. My trustee may apply income and capital for the maintenance, education and advancement of a beneficiary who is under twenty five. ",
    "By consent, the Court orders that the parents have joint decision making responsibility for the major long term issues of the children. The children live with their parents in alternate weeks, and change homes at the end of school each Friday. Each parent must keep the other informed of an address, a telephone number and an email address, and must tell the other as soon as practicable of any illness or injury that needs treatment. The parents share the long summer holidays equally. Neither parent may take a child outside Australia without the written consent of the other or an order of the Court. Each party has leave to apply on seven days’ notice. "
  ];

  // His portrait is asked for with the footage and never before it, so that on a slow line neither stands beside the photograph of the city
  var show = function () { if (!face.srcset) face.srcset = [768, 1200, 1536].map(function (w) { return "/assets/principal-portrait-" + w + ".webp " + w + "w"; }).join(); };
  var build = function () {
    tall = upright(); wide = root.clientWidth; parts = [];
    stage = make("div", "film"); stage.setAttribute("aria-hidden", "true");
    // Until it is seen the footage is kept to half its height, or Chrome on a phone takes its first picture for the largest thing on the page and times the page by it
    video = video || (function () {
      var v = make("video", "film__shot");
      v.muted = true; v.playsInline = true; v.preload = "auto"; v.style.clipPath = HALF;
      ["muted", "playsinline", "disablepictureinpicture", "disableremoteplayback"].forEach(function (n) { v.setAttribute(n, ""); });
      return v;
    }());
    // The lights go down. On a computer the city's own windows go out, one by one, and elsewhere the whole picture sinks into the dark
    track(make("i", "film__dim", stage), [[.08, gone], [.9, { opacity: .9 }], [THROUGH[0], { opacity: .9 }], [THROUGH[0] + 3.2, gone]]);
    track(make("i", "film__dark", stage), [[.45, gone, "ease-in"], [1.1, there], [THROUGH[0] - .2, there], [THROUGH[0] - .2, gone]]);
    stage.appendChild(video);
    [video, make("i", "film__shade", stage)].forEach(function (e) { track(e, [[ROLL, gone], [ROLL + .25, there], [CUT, there], [CUT, gone]]); tracks[tracks.length - 1].late = true; });      // these two stand still until the footage moves, or a busy phone shows the first picture, takes it away and shows it again
    // The principal, by his portrait from the About page, above the footage and its shade, so that no colour of theirs falls on him. The view comes a little nearer while the words stand either side of him
    var him = make("div", "film__him", stage); face = make("img", "", him);
    face.alt = ""; face.decoding = "async"; face.sizes = tall ? "102vw" : "46vw"; if (video.getAttribute("src")) show();
    on(him, 25.646, 30.96); track(face, [[25.646, { transform: "scale(1)" }], [30.96, { transform: "scale(1.04)" }]]);
    track(make("i", "film__foot", stage), [[5.5, gone], [5.5, there], [8.3, there, "ease-out"], [8.75, gone]]);
    // A little depth behind the words that stand on a picture: in the clouds above the lake, in the night above the road and over the piano, and at the foot of the dome
    track(make("i", "film__deep", stage), [[9.15, gone, "ease-in"], [9.6, there], [12.6, there], [12.6, gone], [16.2, gone], [16.6, there], [19.35, there], [19.65, gone], [22.05, gone], [22.6, there], [25.646, there], [25.646, gone]]);
    track(make("i", "film__base", stage), (tall ? [[.5, gone], [1.1, there]] : [[9.15, gone, "ease-in"], [9.5, there]]).concat(tall ? [[12.6, there], [12.6, gone]] : [[15.4, there], [16, gone]]));

    // The doors of plain wine, one to each third of the stage, and two that meet in the middle
    two(function (side, way) {
      var late = side === "a" ? 0 : .16, over = tall && side === "a";       // on an upright screen the principal has the upper two thirds, so two doors open on him
      track(make("i", "film__door film__door--" + side, stage), [[5.4, move(0, 1), SWING], [5.95, move(0)], [8.3, move(0), SWING], [9.15, move(way * 1.01)], [17, move(way * 1.01)], [17, move(0, 1)]]
        .concat(over ? [[25.23, move(0, 1), SWING], [26.13, move(0, -1)], [30.45, move(0, -1), SWING], [30.95, move(0)]] : [[25.15 + late, move(0, 1), SWING], [25.65 + late, move(0)]], [[30.96, move(0)], [30.96, move(0, 1)]]));
    });
    // The middle one lifts on the house while the other two still rise, and passes over the last of the piano without stopping, with the principal behind it
    track(make("i", "film__door film__door--m", stage), [[2.45, move(0, 1), SWING], [3, move(0)], [5.55, move(0), SWING], [6.1, move(0, -1)], [17, move(0, -1)], [17, move(0, 1)], [25.23, move(0, 1), SWING], [26.13, move(0, -1)],
      [30.45, move(0, -1), SWING], [30.95, move(0)], [30.96, move(0)], [30.96, move(0, 1)]]);
    track(make("i", "film__door film__door--half-a", stage), [[12.05, move(-1.01), SWING], [12.6, move(0)], [12.7, move(0), SWING], [13.3, move(-1.01)], [30.96, move(-1.01)], [30.96, move(0), SWING], [31.52, move(0, -1)], [36.6, move(0, -1)], [36.6, move(.996, 1), SWING], [37.15, move(.996)], [CUT, move(.996)], [CUT, move(-1.01)]]);
    track(make("i", "film__door film__door--half-b", stage), [[12.05, move(1.01), SWING], [12.6, move(0)], [12.7, move(0), SWING], [13.3, move(1.01)], [30.96, move(1.01)], [30.96, move(0)], [33.8, move(0), SWING], [34.5, move(-.996)], [CUT, move(-.996)], [CUT, move(1.01)]]);
    // One level line is drawn across the road, and opens into a band. The quick pictures run above it and beneath it
    track(make("i", "film__band", stage), [[19.35, { transform: "scaleY(0)" }, SWING], [19.85, still], [21.95, still, SWING], [22.4, { transform: "scaleY(0)" }]]);
    two(function (side, way) {
      var level = function (y, x) { return { transform: "translateY(" + y * way * -50 + "%) scaleX(" + x + ")" }; };
      track(make("i", "film__level film__level--" + side, stage), [[18.85, level(1, 0), SWING], [19.35, level(1, 1), SWING], [19.85, level(0, 1)], [21.95, level(0, 1), SWING], [22.4, level(1, 1), SWING], [22.85, level(1, 0)]]);
    });
    track(make("i", "film__plain", stage), [[CUT - .04, gone], [CUT - .04, there], [THROUGH[0] - .3, there], [THROUGH[0] - .3, gone]]);
    // Behind the last of the words a light moves slowly across the wine, as a lamp does over a page that is being read
    var lamp = function (t, on) { var p = (t - CUT) / (THROUGH[0] - CUT); return [t, { opacity: on, transform: "translate(" + (18 * p - 9).toFixed(1) + "%," + (5 - 10 * p).toFixed(1) + "%) scale(" + (1.05 + .2 * p).toFixed(3) + ")" }]; };
    track(make("i", "film__glow", stage), [lamp(CUT, 0), lamp(CUT + .85, 1), lamp(THROUGH[0] - .9, 1), lamp(THROUGH[0] - .35, 0)]);
    var acts = make("div", "film__acts", stage);
    var ground = make("i", "film__ground", stage); track(ground, [[.5, gone], [1.1, there], [THROUGH[0] + .1, there], [THROUGH[0] + 1.2, gone]]);      // whatever moves above it, the foot of the stage melts into the page
    if (!tall) track(ground, [[25.68, { "--him": 1 }], [25.95, { "--him": 0 }], [30.6, { "--him": 0 }], [30.9, { "--him": 1 }]]);      // but never over the principal, whose shirt and coat keep their own colours
    // The two gold lines. They divide the sparks in three, open the curtains and the dome, frame the principal, and pass over between the one who
    // tells and the ones who listen. Neither is ever drawn at the head of the page, so neither runs through a word there
    var rules = make("i", "film__rules", stage);
    two(function (side, way) {
      var edge = way * 1.018, meet = way * -.5, frames = tall && side === "a" ? edge : 0;
      track(make("i", "film__rule film__rule--" + side, rules), [[2.2, move(0, 0, 0), SWING], [3, move(0, 0, 1)], [8.3, move(0, 0, 1), SWING], [9.15, move(edge, 0, 1)], [12.05, move(edge, 0, 1), SWING], [12.6, move(meet, 0, 1)], [12.7, move(meet, 0, 1), SWING], [13.3, move(edge, 0, 1)],
        [25.2, move(edge, 0, 1), SWING], [25.85, move(frames, 0, 1)], [30.62, move(frames, 0, 1), SWING], [31.12, move(meet, 0, 1)]]
        .concat(side === "a" ? [[33.8, move(meet, 0, 1), SWING], [34.5, move(edge, 0, 1)]] : [[33.8, move(meet, 0, 1)], [33.8, move(way * 1.002, 0, 1), SWING], [34.5, move(meet, 0, 1)], [36.6, move(meet, 0, 1), SWING], [37.15, move(meet, 0, 0)]]));
    });
    stage.appendChild(acts);

    during(0, LONG + 1, function () { words.forEach(function (e) { track(e, [[0, back ? gone : there, "ease-in"], [.4, gone], [CLOSE + TURN + 1.1, gone, "ease-out"], [CLOSE + TURN + 2, there]]); }); });      // straight after the opening there is no headline to take away. In section 5 is what holds it back
    say("one", ["The business", "you built."], 2.95, 5.35);
    say("two", ["The home", "you made."], 5.85, 8.15);
    say("three", ["The family", "you raised."], 9.5, 11.9);
    say("old", ["The law is old."], 13.15, 15.3);
    say("new", ["The way we", "work is new."], 16.3, 19.15);
    say("fast", ["Fast where", "it helps."], 19.7, 21.85);
    say("care", ["Careful where", "it counts."], 22.55, 25.05);
    say("led", ["Principal", "led."], 25.85, 27.5);
    say("pride", ["Our name is", "on the line."], 27.7, 30.45);
    say("tell", ["You tell us", "what happened."], 31.2, 33.7);
    say("find", ["We find", "what matters."], 34.35, 36.5);
    during(2.6, 12.6, function (place) {
      var areas = make("p", "film__area", place);
      ["Commercial Law", "Wills and Estates", "Family Law"].forEach(function (text, i) { var s = SCENES[i]; track(make("span", "", areas, text), [[s[0], gone, "ease-out"], [s[0] + .6, there], [s[1], there, "ease-in"], [s[1] + .3, gone]]); });
    });
    during(25.4, 30.7, function (place) {
      var who = make("p", "film__who", place); make("span", "", who, "Spencer Alexander, Principal"); make("small", "", who, "More than ten years of legal experience");
      track(who, [[25.75, gone, "ease-out"], [26.3, there], [30.3, there, "ease-in"], [30.55, gone]]);
    });
    // The smallest print there is, in a small gold window of its own. It comes up to fill the screen, and the window opens past the edges with it
    during(36.6, 41.8, function (place) {
      place.classList.add("film__act--print");
      var text = make("p", "film__small", place), keys = [[37.15, { transform: "scale(.035)", opacity: 0 }], [37.4, { transform: "scale(.036)", opacity: 1 }]], sizes = [];
      ["To us, there is", "no small print."].forEach(function (t, i) { if (i) text.appendChild(document.createTextNode(" ")); make("span", "", text, t); });
      for (var i = 0; i <= 18; i++) { var p = i / 18, e = p * p * (3 - 2 * p); sizes.push([37.8 + p, Math.pow(.037, 1 - (.3 * p * (2 - p) + .7 * e))]); }
      sizes.forEach(function (s) { keys.push([s[0], { transform: "scale(" + s[1].toFixed(4) + ")", opacity: 1 }]); });
      keys.push([40.8, { transform: "scale(1.035)", opacity: 1 }, "ease-in"], [41.1, { transform: "scale(1.045)", opacity: 0 }]); track(text, keys);
      ["line--t", "line--b", "side--l", "side--r"].forEach(function (name, i) {
        var up = i > 1, out = (i % 2 ? 1 : -1) * (up ? tall ? 43.24 : 36.49 : tall ? 59.46 : 16.89);      // half the window's width or height once the words are at half their size, as the styles give them, so that its corners meet at every size
        var side = function (n, long, on) { return { transform: "translate" + (up ? "X(" : "Y(") + (out * (n - 1)).toFixed(2) + "cqw) scale" + (up ? "Y(" : "X(") + (n * long).toFixed(3) + ")", opacity: on }; };
        track(make("i", "lead__" + name.slice(0, 4) + " lead__" + name, place), [[36.9, side(.074, 0, 1), OUT], [37.35, side(.074, 1, 1)]].concat(sizes.map(function (s) { return [s[0], side(s[1] * 2, 1, 1 - share(.2, .46, s[1]))]; })));
      });
    });
    // Page after page runs by to be read. Then they slow, as each word is weighed
    during(40.4, 46.7, function (place) {
      var all = make("div", "film__pages", place);
      PAGES.forEach(function (_, i) {
        var way = i % 2 ? 1 : -1, off = way < 0 ? 0 : -.62;
        track(make("p", "", all, [0, 1, 2, 3, 4, 5].map(function (n) { return PAGES[(i + n) % 3]; }).join("")), [[40.6, move(0, off), "cubic-bezier(.3, 0, .5, 1)"], [44.2, move(0, off + way * .38)], [46.7, move(0, off + way * .42)]]);
      });
      make("i", "", all); track(all, [[40.65, gone], [41.2, there], [45.7, there, "ease-in"], [46.2, gone]]);
    });
    say("read", ["Every", "page", "read."], 41.2, 43.3);
    // One word is left, and the canvas takes it from exactly where it stands
    during(43.2, THROUGH[1] + .2, function (place) {
      var three = line("weighed", ["Every", "word", "weighed."], place); three.forEach(function (b, i) { rise(b, 43.55 + i * .22, i === 1 ? LEFT : LEFT - .4, i === 1 ? .001 : 0); });
      word = make("canvas", "film__word", place); word.from = three[1]; on(word, LEFT, THROUGH[1] + .03);
      rise(line("single", ["A single"], place)[0], LEFT + .95, LEFT + 2.95); rise(line("single", ["Your whole"], place)[0], LEFT + 3.95, THROUGH[0] - .3);      // neither is there while the gold line passes
    });
    // The gold window opens round the firm's name once more, as it did when the page opened. Then the name rises to its place at the head of the page
    during(CLOSE - .7, LONG, function (place) {          // it leaves the stage with the film's last moment, or a page printed while the headline stands would bring it back
      var again = lead.cloneNode(true); again.className = "film film--lead film--close"; place.appendChild(again);
      var closes = again.getAnimations({ subtree: true }); closes.forEach(function (a) {
        var is = a.effect.getComputedTiming(), delay = is.delay + CLOSE * 1000;
        a.effect.updateTiming({ delay: delay, endDelay: Math.max(LONG * 1000 - delay - is.activeDuration, 0) }); keep(a);
      });
      if (closes.length) logo.forEach(function (e) { track(e, [[CLOSE - .5, there], [CLOSE, gone]].concat(!tall && asks("(min-width: 68.75em)").matches ? [[CLOSE + TURN + .91, gone], [CLOSE + TURN + .97, there]] : [[CLOSE + TURN, gone, "ease-out"], [CLOSE + TURN + .45, there]])); });
    });
    hero.insertBefore(stage, lead);            // the name of the opening leaves above it
  };
  var clear = function (p) { if (!p.tracks) return; p.tracks.forEach(function (a) { a.cancel(); }); p.tracks = null; p.place.remove(); p.place = null; if (word && !word.isConnected) word = null; };      // the word's canvas is as large as the screen, and is let go
  var strike = function () {                   // the stage comes down and the page is as it was
    parts.forEach(clear); tracks.forEach(function (a) { a.cancel(); }); tracks = []; parts = []; light(-1); if (pic.lights) pic.lights(1);
    if (stage) stage.remove();
    stage = null; hero.classList.remove("is-covered");
  };
  var stands = function (t) {                  // each passage has its own things on the stage, only while it lasts
    parts.forEach(function (p) {
      if (t <= p.from || t >= p.to) return clear(p);
      if (p.tracks) return;
      mine = p.tracks = []; p.place = make("div", "film__act", stage.querySelector(".film__acts")); p.build(p.place); mine = null;
      p.tracks.forEach(function (a) { a.currentTime = t * 1000; if (playing && !waiting) play(a); });
    });
  };
  var each = function (f) { tracks.forEach(f); parts.forEach(function (p) { if (p.tracks) p.tracks.forEach(f); }); };

  /* 2. THE WORD ------------------------------------------------------------- */
  // Its letters are the outlines of the page's own typeface, in thousandths of its size, so that they stay sharp as the view passes through the o
  var W = "M192 2L42 -408L-23 -434V-450H197V-434L117 -410V-405L222 -99H225L367 -450H385L527 -102H530L633 -401V-406L557 -434V-450H745V-434L675 -406L517 2H500L357 -340L209 2Z";
  var O = "M264 10Q200 10 152 -21Q104 -52 77 -105Q50 -158 50 -225Q50 -292 77 -345Q104 -398 152 -429Q200 -460 264 -460Q328 -460 376 -429Q424 -398 451 -345Q478 -292 478 -225Q478 -158 451 -105Q424 -52 376 -21Q328 10 264 10Z";
  var HOLE = "M278 -25Q321 -25 349 -51Q377 -77 390 -118Q404 -159 404 -205Q404 -263 388 -314Q371 -364 338 -395Q304 -426 252 -426Q209 -426 180 -401Q152 -376 138 -335Q124 -294 124 -246Q124 -188 141 -138Q158 -87 192 -56Q226 -25 278 -25Z";
  var R = "M56 0V-16L119 -41V-373L54 -407V-418L171 -460H179L187 -365H189Q236 -419 266 -438Q297 -458 324 -458Q343 -458 355 -450Q367 -441 367 -424Q367 -421 366 -416Q366 -410 364 -402L359 -373L263 -390Q218 -369 187 -326V-41L260 -16V0Z";
  var L = "M48 0V-16L111 -41V-663L46 -702V-712L171 -750H179V-41L245 -16V0Z";
  var D = "M219 10Q169 10 130 -15Q91 -40 68 -86Q46 -133 46 -198Q46 -281 78 -340Q111 -399 165 -430Q219 -460 284 -460Q310 -460 332 -456Q354 -452 373 -445V-663L305 -702V-712L433 -750H441V-40L512 -16V0H383L375 -51H369Q332 -20 296 -5Q261 10 219 10ZM112 -218Q112 -158 133 -120Q154 -81 188 -63Q223 -45 263 -45Q291 -45 320 -54Q348 -63 373 -83V-381Q346 -400 320 -410Q294 -420 262 -420Q222 -420 188 -400Q153 -380 132 -336Q112 -291 112 -218Z";
  var share = function (a, b, t) { return Math.min(Math.max((t - a) / (b - a), 0), 1); }, ease = function (a, b, t) { var p = share(a, b, t); return p * p * (3 - 2 * p); };
  var glide = function (a, b, t) { var p = share(a, b, t); return p < .5 ? 4 * p * p * p : 1 - Math.pow(2 - 2 * p, 3) / 2; };
  var paint = function (t) {
    if (t > .4) hush(t < CLOSE + TURN + 2);
    video.style.clipPath = t < .8 ? HALF : ""; if (video.draw) video.draw();
    if (pic.lights) pic.lights(t < 10 ? 1 - ease(.05, 1.15, t) : share(THROUGH[0], THROUGH[0] + 3.6, t));
    if (!word || !word.isConnected || t < LEFT - .1 || t > THROUGH[1] + .1) return;
    var g = word.getContext("2d"), d = Math.min(window.devicePixelRatio || 1, 2), w = word.clientWidth, h = word.clientHeight, s = t - LEFT;
    // It is taken from the line it stood in, comes to the middle of the stage and grows. Then r and d part to let one more letter in
    var grown = glide(.05, 1.15, s), opens = glide(2.9, 3.65, s) * 267, falls = glide(3, 3.45, s), stem = ease(3.47, 3.82, s), feet = ease(3.78, 4.14, s), up = glide(3.5, 4, s), p = share(THROUGH[0], THROUGH[1], t);
    var now = [w, h, grown, falls, opens, stem, feet, up, share(THROUGH[0] - .75, THROUGH[1] + .1, t)].join();
    if (word.now === now) return;
    word.now = now;
    if (word.width !== Math.round(w * d) || word.height !== Math.round(h * d)) { word.width = Math.round(w * d); word.height = Math.round(h * d); }
    if (typeof W === "string") { W = new Path2D(W); O = new Path2D(O + HOLE); R = new Path2D(R); L = new Path2D(L); D = new Path2D(D); HOLE = new Path2D(HOLE); }
    var box = word.from.getBoundingClientRect(), own = word.getBoundingClientRect(), size = parseFloat(getComputedStyle(word.from).fontSize);
    var big = Math.min(w * (tall ? .345 : .27), h * .5) / 1000, em = size / 1000 * Math.pow(big * 1000 / size, grown);
    var x = box.left - own.left, y = box.top - own.top + size * .878; x += (w / 2 - (1027 + opens / 2) * big - x) * grown; y += (h * (tall ? .56 : .685) - y) * grown;
    // The view moves towards one point beside the o, so that by the time the letter is wider than the screen it is in the middle of it
    var toX = w / 2, toY = h * .47, inX = x + 964 * em, inY = y - 226 * em;
    var far = 1.1 * Math.sqrt(Math.pow(w / 2 / (140 * em), 2) + Math.pow((h - toY) / (200 * em), 2)), near = Math.pow(far, p * p), open = ease(THROUGH[0] - .2, THROUGH[0] + .15, t);
    var atX = inX + (inX - toX) / (far - 1), atY = inY + (inY - toY) / (far - 1), k = d * em * near, down = d * (atY + (y - atY) * near);
    var dyed = function (colour) {             // a letter goes through copper into wine where it passes the menu above and the buttons below, so that both can be read throughout
      var dye = g.createLinearGradient(0, -down / k, 0, (h * d - down) / k);
      [[0, "#5E1F2E"], [54 / h, "#64232F"], [82 / h, "#B4694F"], [122 / h, colour], [.68, colour], [.84, "#DDAE84"], [1, "#8A4240"]].forEach(function (c) { dye.addColorStop(c[0], c[1]); });
      return dye;
    };
    var ink = function (colour, alpha, path, by, how) {
      g.setTransform(k, 0, 0, k, d * (atX + (x + by * em - atX) * near), down); g.globalAlpha = alpha; g.fillStyle = colour; g.globalCompositeOperation = how || "source-over";
      if (alpha && path) g.fill(path, "evenodd");
    };
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.clearRect(0, 0, word.width, word.height);
    if (t > THROUGH[0] - .75) { g.globalAlpha = ease(THROUGH[0] - .75, THROUGH[0] - .4, t); g.fillStyle = "#621A2B"; g.fillRect(0, 0, word.width, word.height); g.globalAlpha = 1; }      // the wine comes up behind the word gently, or the dark foot of the stage would change in one picture
    if (open) ink("#000", open, HOLE, 700, "destination-out");
    var ivory = dyed("#FBF6EE"), others = [[W, 0], [R, 1206], [D, 1566 + opens]];
    others.forEach(function (l) { ink(ivory, 1, l[0], l[1]); });
    if (falls) {                               // one gold line comes down from the top of the page into the gap, widens into the stem of a letter, and is the letter
      var half = Math.max(.6 * d / k, 34 * stem), top = -down / k + (down / k - 700) * up;
      ink(dyed("#E9CF9F"), 1, null, 1566); g.fillRect(145 - half, top, 2 * half, -top * falls);
      if (stem === 1) { g.save(); g.beginPath(); g.rect(145 - 34 - 70 * feet, -800, 68 + 140 * feet, 900); g.clip(); g.fill(L); g.restore(); }
      others.push([L, 1566]);
    }
    // As the view moves in, every letter but the o cools like an ember and goes out. Bright strokes sweeping past one after another would flash
    [["#C98A5E", -.15, .12], ["#803A3A", .05, .45]].forEach(function (c) { var cool = ease(THROUGH[0] + c[1], THROUGH[0] + c[2], t); others.forEach(function (l) { ink(c[0], cool, l[0], l[1]); }); });
    ink(ivory, 1, O, 700);
  };

  /* 3. THE FOOTAGE, PAINTED ------------------------------------------------- */
  // While an iPhone saves its battery Safari lets no film start by itself, not even a silent one. So there the same footage is taken out of its own file, picture by picture, and
  // painted on a canvas. The canvas answers to the few names the film asks of its footage, and its clock runs only as far as there are pictures to show
  var reel = function () {
    var e = make("canvas", "film__shot"), g = e.getContext("2d"), from, data, have = 0, all = [], next = 0, inside = 0, shots = [], painted, maker, setup, faults, silent, nudge, base = 0, since = 0, last = 0, then, never;
    var u = function (p) { return new DataView(data.buffer).getUint32(p); }, half = function (p) { return data[p] * 256 + data[p + 1]; };
    var read = function () {                   // the table at the head of the file: where each picture lies, when it is shown, and which ones stand without the one before
      var at = function (name, p) { while (p < have && [0, 1, 2, 3].some(function (i) { return data[p + i] !== name.charCodeAt(i); })) p++; return p + 4; };
      var top = u(0) + 8, sizes = at("stsz", top), late = at("ctts", top), keys = at("stss", top), card = at("avcC", top), shape = at("avc1", at("stsd", top)), after = [], i, n;
      var scale = u(at("mdhd", top) + 12), step = u(at("stts", top) + 12), lead = u(at("elst", top) + 12), place = u(at("stco", top) + 8);
      for (i = 0; i < u(late + 4); i++) for (n = u(late + 8 + i * 8); n--;) after.push(u(late + 12 + i * 8));
      for (i = 0; i < u(sizes + 8); i++) { n = u(sizes + 12 + i * 4); all.push({ from: place, to: place += n, when: (i * step + after[i] - lead) / scale }); }
      for (i = 0; i < u(keys + 4); i++) all[u(keys + 8 + i * 4) - 1].key = true;
      e.width = half(shape + 24); e.height = half(shape + 26);
      setup = { codec: "avc1." + [1, 2, 3].map(function (i) { return ("0" + data[card + i].toString(16)).slice(-2); }).join(""), codedWidth: e.width, codedHeight: e.height, description: data.slice(card, card + u(card - 8) - 8) };
    };
    var wind = function (to) {                 // to the last picture before that second which stands by itself, and with a new decoder, which has no other picture in its hands. Those before that second are not shown again
      shots.forEach(function (f) { f.close(); }); shots = []; painted = to * 1e6 - 34e3; base = last = to; since = performance.now();
      if (maker && maker.state !== "closed") maker.close();
      maker = null; inside = silent = 0; if (!all.length) return;
      for (next = all.length - 1; next && !(all[next].key && all[next].when <= to);) next--;
      // Until version 26.4 Safari could hand the pictures over out of their order. They are put back into it while they wait, and one that comes too late is let go
      var own = maker = new VideoDecoder({
        output: function (f) { if (own === maker) { silent = 0; if (inside) inside--; } if (own !== maker || f.timestamp <= painted) f.close(); else { shots.push(f); shots.sort(function (a, b) { return a.timestamp - b.timestamp; }); } feed(); },
        error: function () { if (own === maker) lost(); }
      });
      try { maker.configure(setup); } catch (x) { return give(); }
      feed();
    };
    var give = function () { if (then) { then = null; never(); } };      // it cannot be painted here
    var lost = function () {                   // a phone takes the decoder away from a page that is out of sight. It is made again once the page is seen
      if (document.hidden) return;
      if (++faults < 5) setTimeout(function () { if (maker && maker.state === "closed") wind(e.currentTime); }, 60); else give();
    };
    var feed = function () {                   // Safari before version 18.4 takes in every picture it is given and says that none is waiting, and all of them at once would fill a phone's memory. So those in its hands are counted here
      if (!maker || maker.state !== "configured") return;
      while (next < all.length && shots.length + inside < 16 && all[next].to <= have) {
        var s = all[next++]; inside++;
        maker.decode(new EncodedVideoChunk({ type: s.key ? "key" : "delta", timestamp: Math.round(s.when * 1e6), data: data.subarray(s.from, s.to) }));
        if (next === all.length) maker.flush().catch(function () {});
      }
      // One that keeps more than that to itself, or has lost some of them, is given more. One that has had six times as many and never answers is given up
      if (!inside || shots.length) nudge = clearTimeout(nudge); else nudge = nudge || setTimeout(function () { nudge = 0; if (!document.hidden) { if (inside > 15) silent++; inside = 0; } if (silent < 6) feed(); else give(); }, 600);
      if (then && shots.length && !dry(have / all[all.length - 1].to * (CUT - ROLL), true)) { var f = then; then = null; f(); }
    };
    e.open = function (src, ready, no) {       // the footage is painted as soon as enough of it is here, and the rest of it follows. A line that breaks is taken up where it broke
      var tries = 0, into, ask = function () {
        if (data !== into) return;
        fetch(src, have ? { headers: { Range: "bytes=" + have + "-" } } : {}).then(function (r) {
          if (data !== into) return r.body.cancel();      // a phone turned away and back has asked for the same footage again
          if (!r.ok) throw r;
          if (r.status !== 206) have = 0;
          var pipe = r.body.getReader(), more = function () {
            return pipe.read().then(function (x) {
              if (data !== into) return pipe.cancel();
              if (x.done) { if (!all.length || have < all[all.length - 1].to) throw x; return; }
              data.set(x.value, have); have += x.value.length;
              if (!all.length && have > 64 && have > u(0) + u(u(0))) { read(); wind(0); }
              feed(); return more();
            });
          };
          return more();
        }).catch(function () { if (data !== into) return; if (++tries < 9) return setTimeout(ask, 600 * Math.pow(1.5, tries)); from = null; give(); });
      };
      e.pause(); then = ready; never = no; faults = 0;
      if (from === src) return wind(0);
      all = []; wind(0); fresh();
      e.setAttribute("src", src); from = src; into = data = new Uint8Array(9e6); have = 0; ask();
    };
    e.paused = true;
    e.play = function () {
      if (e.paused) { e.paused = false; since = performance.now(); }
      e.wake();
    };
    e.wake = function () { if (maker && maker.state === "closed") { faults = 0; wind(base); } };
    e.pause = function () { base = e.currentTime; e.paused = true; };
    e.draw = function () {
      var t = e.currentTime * 1e6 + 1, f;
      while (shots.length && shots[0].timestamp <= t) { if (f) f.close(); f = shots.shift(); }
      if (f) { painted = f.timestamp; last = painted / 1e6; g.clearRect(0, 0, e.width, e.height); g.drawImage(f, 0, 0, e.width, e.height); f.close(); }      // Safari 16 showed a new picture only where something else had been painted too
      feed();
    };
    Object.defineProperty(e, "currentTime", { set: wind, get: function () {
      if (e.paused) return base;
      var now = performance.now(), t = base + (now - since) / 1000, end = (shots.length ? shots[shots.length - 1].timestamp / 1e6 : last) + .04;
      if (t > end) { base = t = Math.max(base, end); since = now; }
      return t;
    } });
    return e;
  };

  /* 4. THE FILM ------------------------------------------------------------- */
  var clock = function () { return tracks.length ? (tracks[0].currentTime || 0) / 1000 : 0; };
  var set = function (t) { stands(t); each(function (a) { a.currentTime = t * 1000; }); paint(t); };
  var light = function (n) {                   // the practice area on the screen is underlined in the menu above it
    if (n === lit) return;
    lit = n; list(document.querySelectorAll(".site-nav__group > a")).forEach(function (e, i) { e.classList.toggle("is-lit", i === n); });
  };
  var roll = function () { var p = video.play(); if (p) p.catch(function () {}); };
  // How many seconds of the footage have arrived, and whether the film would run dry. It may begin with seven of them, or as soon as the browser is sure of the rest. On a slow line it
  // waits until what is still to come will be in time. The beginning of the footage weighs more than the rest of it, so a line must bring a third more than the film shows, or the film
  // waits for more: for 14 seconds of it where the line is only as quick as the film, and for 24 where it is half as quick. After a stop it waits for ten more than it had
  var asked = 0, got = 0, grew = 0, need = 7, fails = 0, WHOLE = CUT - ROLL - .2;
  var fresh = function () { asked = grew = performance.now(); got = 0; need = 7; };
  var dry = function (seconds, coming, sure) {
    var now = performance.now(); if (seconds > got) { got = seconds; grew = now; }
    return got < WHOLE && (got < need && !sure || coming && now - grew < 2000 && got < 34 - 20 * got * 1000 / (now - asked));
  };
  var hindered = function () { return !stage || !wanted || !seen || document.hidden || document.body.classList.contains("menu-open"); };
  var tick = function (now) {
    frame = 0;
    if (!playing) return;
    if (hindered()) return hold();
    var t = clock(), n = -1; drawn++; spent += now - last; last = now;
    if (video.currentTime !== at) { at = video.currentTime; moved = now; }
    if (video.error && t < CUT - .1) return fail();      // the line broke, and it will not go on by itself. Before the first picture the city has not gone dark yet
    // The page keeps the footage's time. It waits in the dark for the first frame and wherever the line runs dry, and if nothing comes it gives the city back
    if (waiting) { if (moved > waiting) { if (t > ROLL + 1) spare -= now - waiting; waiting = 0; each(play); } else if (now - waiting > Math.max(spare, 400)) return fail(); }
    else if (t >= ROLL - .03 && t < CUT - .1) {
      if (video.paused || t > ROLL + .4 && now - moved > 300) { waiting = now; each(function (a) { a.pause(); }); set(Math.max(ROLL - .03, at + ROLL)); roll(); }
      else if (at > .3 && now - mended > 400 && Math.abs(at + ROLL - t) > .08) { mended = now; set(at + ROLL); }      // and never while the first picture is still coming up
    }
    if (t >= CUT && !video.paused) video.pause();
    SCENES.forEach(function (s, i) { if (t > s[0] && t < s[1]) n = i; }); light(n); stands(t); paint(t);
    hero.classList.toggle("is-covered", t > ROLL + .3 && t < THROUGH[0] - .3);
    if (t >= LONG - .02) return end();
    frame = requestAnimationFrame(tick);
  };
  var go = function () {                       // from the beginning, or from where it was held
    clearTimeout(timer); timer = 0;
    if (!ready || playing || hindered()) return;
    var t = clock();
    if (t >= LONG - .02) { t = 0; set(0); }
    if (t <= JOIN) { drawn = spent = 0; if (video.currentTime) video.currentTime = 0; stage.classList.toggle("has-lights", !!pic.lights && pic.classList.contains("is-live")); }
    clearTimeout(held); held = 0; playing = true; waiting = mended = 0; spare = 3000; moved = last = performance.now();
    each(function (a) { if (t >= ROLL || !a.late) play(a); });
    if (t >= ROLL && t < CUT) roll();
    frame = requestAnimationFrame(tick);
  };
  var hold = function () {                     // where it stands. Left in its last seconds it is over, because by then the firm's name is on the stage and no longer in the header
    var t = clock(); playing = false; waiting = 0; cancelAnimationFrame(frame); if (video) video.pause(); light(-1);
    each(function (a) { a.pause(); a.currentTime = t * 1000; });      // Safari lets a pause asked for as the page is hidden wait until it is seen again, and the film would have run on
    if (t > CLOSE - .5) over();
  };
  var over = function () {                     // the city, the wordmark and the headline. It is shown once to a visitor who asked for it
    set(LONG); hero.classList.remove("is-covered"); video.currentTime = 0;
    if (once) { once = wanted = false; label(); }
  };
  var never = function () { wanted = once = false; label(); due(); };
  var fail = function () {                     // the footage has stopped for three seconds in all. An iPhone has a second way to show it, and elsewhere it is begun again once ten seconds more of it are here
    hold(); strike(); raise(); ready = false; need = Math.min(got + 10, WHOLE);
    if (touch && codecs && !video.open) return instead(again);
    if (video.error && video.error.code > 2 && kinds.length > 1) kinds.shift();      // a picture in that form could not be read, and the next form is asked for
    if (++fails > 3) { never(); return touched(again); }
    if (aside()) return;
    build(); set(0); bring(again);
  };
  var end = function () {
    var smooth = drawn / spent > (video.draw ? .018 : .024);      // twenty four pictures a second or better, or eighteen where Safari saves power and draws thirty at the most
    hold(); if (!smooth) { wanted = false; label(); }      // and not shown again unasked where the machine cannot keep up
    if (wanted) timer = setTimeout(go, REST * 1000);
  };
  var again = function () {                    // whatever held it has passed: the page is back in view, or the menu is shut
    if (playing || timer || hindered()) return;
    if (!ready) return due();
    var t = clock(); if (t > 0 && t < LONG - .02) go(); else timer = setTimeout(go, back || t ? 1800 : Math.max(shown + REST * 1000 - performance.now(), 1800));      // a headline that came before the film has its time first
  };

  /* 5. WHEN IT PLAYS -------------------------------------------------------- */
  // The opening is the page's own and needs no script. The film joins it as the view goes through the window. The name leaves when it is ready to, whatever has
  // arrived. Where the footage has not, the whole city stands lit, with no words on it, and the film begins the moment it can
  var opening = [], since = 0, limit = 0, held = 0, shown = 0, broken = 0;
  var run = function () { opening.forEach(function (a) { if (a.currentTime < a.effect.getComputedTiming().endTime) play(a); }); };      // one that has run to its end would start again
  // The opening is shown once. When it is over, or the window changes its shape and breaks it off, its rules leave the page, and nothing can bring it back
  var past = function () { root.classList.add("opened"); opening = []; since = -Infinity; shown = Math.min(shown, performance.now()); };
  // The headline belongs to the end of the film. Its styles raise it as the opening ends, for a page that has no film, and where the footage was a moment late or the page was busy it was seen for a second
  // before the film took it away. So from the moment a film is on its way the headline is held back on the element itself, where no style and no browser brings it up. It comes at the end of the film, as
  // the opening ends where there will be no film, and where the footage is not here after ten seconds. Then it has as long to itself as at the end, before the film begins
  var hush = function (on) { if (on !== back) { back = on; words.forEach(function (e) { if (on) e.style.animation = "none"; e.style.opacity = on ? 0 : ""; }); } };
  var raise = function (gently) {
    clearTimeout(held); held = 0; if (!back || playing || clock() > .4) return;
    if (stage) set(0);                         // a film stopped in its first instant has not begun
    hush(false); shown = performance.now() + (gently ? 900 : 0);
    if (gently) words.forEach(function (e) { e.animate([gone, there], { duration: 900, easing: "ease-out" }); });
  };
  var due = function () {
    clearTimeout(held); held = 0; if (!back || since === Infinity) return;
    held = setTimeout(function () { held = 0; if (!wanted || !timer && !hindered()) raise(true); }, Math.max((wanted ? limit : since + (TURN + 1.1) * 1000) - performance.now(), 0));      // whoever is elsewhere has not seen it, and on coming back is shown the film, or this where the footage is still missing
  };
  var meet = function () {                     // the footage is here, and the name has left
    if (!back) return again();
    clearTimeout(timer); timer = setTimeout(function () { timer = 0; if (hindered()) return; set(JOIN); go(); }, Math.max((TURN + LAG) * 1000 - (performance.now() - since), 0));
  };
  var turn = function () { timer = 0; if (ready) meet(); };      // the name leaves
  var begin = function () { if (performance.now() - since > TURN * 1000 - 9) meet(); };      // the footage is here. Before the name leaves, the turn will find it ready
  var label = function () { stop.firstChild.nodeValue = wanted ? "Pause" : "Play"; };
  var KINDS = [["av1", 'video/mp4; codecs="av01.0.08M.10"'], ["hevc", 'video/mp4; codecs="hvc1.2.4.L120.90"'], ["h264", 'video/mp4; codecs="avc1.640028"']];
  var kinds = KINDS.filter(function (k) { return make("video").canPlayType(k[1]); });
  var touch = apple && navigator.maxTouchPoints > 1, codecs = window.VideoDecoder && window.EncodedVideoChunk;
  var bound = asks("not all and (-webkit-video-playable-inline)").matches;      // an application that shows pages on an iPhone and would open a film over the whole of its screen
  var drop = function (film) { film.removeAttribute("src"); film.load(); };      // nothing more of it is fetched
  var aside = function () { if (away) tall = undefined; return away; };      // a phone on its side has no room for a stage, and whatever was about to be put there is begun afresh once it is turned back
  var instead = function (then) { drop(video); strike(); video = reel(); if (aside()) return; build(); set(0); bring(then); };      // painted, and not played
  // Safari refuses a film that nobody has touched while it saves power, and then it also draws half as many pictures a second, so the page takes the time between its first pictures. A refusal
  // at full speed is the visitor's own setting, there and in every other browser, and the city stands. Inside an application it is that application's rule, and the film is painted all the same
  var pace = [], before = 0;
  requestAnimationFrame(function next(t) { if (before) pace.push(t - before); before = t; if (pace.length < 24) requestAnimationFrame(next); });
  var touched = function (then) {              // an iPhone plays a film at the first touch, whatever it refused before. That is left where it cannot paint, being older, or where the painting fails
    if (touch && !bound) document.addEventListener("touchend", function () {
      if (wanted) return;
      wanted = true; label(); if (video.open) { strike(); video = null; }
      if (aside()) return;
      if (!stage) { build(); set(0); }
      due(); bring(then);
    }, { once: true, passive: true });
  };
  var refused = function (then) {
    var film = video;
    if (!apple || !codecs) { never(); return touch ? touched(then) : drop(film); }
    (function judge() {
      if (film !== video) return;
      if (pace.length < 14) return requestAnimationFrame(judge);
      var full = pace.filter(function (ms) { return ms < 25; }).length > pace.length * .6, browser = /(Version|CriOS|FxiOS|EdgiOS)\//.test(navigator.userAgent);
      if (full && (browser || !touch)) { never(); drop(film); } else instead(then);
    }());
  };
  var bring = function (then) {                // the footage in the form this browser plays best, in the shape of this screen
    var film = video, file = function (k) { return "/assets/film/film-" + (tall ? "tall" : "wide") + "-" + k + ".mp4?v=4"; }, src = file(kinds[0][0]);
    show();
    if (film.open) return film.open(file("h264"), function () { ready = true; then(); }, function () { never(); touched(then); });
    if (bound) return codecs ? instead(then) : never();
    if (film.getAttribute("src") !== src || film.error) { fresh(); film.src = src; film.load(); }
    // It is played unseen for a moment first. Some phones fetch nothing until then, and some let nothing play until they are asked, which is better learned before the city is covered
    var enough = function () {
      if (film !== video) return;
      if (film.error) return fail();
      var n = film.buffered.length;
      if (dry(n ? film.buffered.end(n - 1) : 0, film.networkState === 2, film.readyState > 3 && !fails)) return void setTimeout(enough, 150);
      film.currentTime = 0; ready = true; then();
    };
    film.play().then(function () { film.pause(); enough(); }, function (e) {
      if (film !== video) return;
      if (e.name === "NotAllowedError") return refused(then);
      if ((e.name === "NotSupportedError" || film.error) && ++broken < 7) {      // it cannot play that form after all, or the line broke. The next form is asked for, or the same one where only the line broke, at once and then more and more patiently
        if (!film.error || film.error.code !== 2) kinds.push(kinds.shift());
        return void setTimeout(function () { if (film === video) bring(then); }, 300 * (broken * broken - 1));
      }
      if (e.name !== "AbortError" || ++broken > 5) return never();      // it may not play here at all. Otherwise it was only broken off, by another window or another page, and is asked again
      if (!document.hidden) return bring(then);
      document.addEventListener("visibilitychange", function () { bring(then); }, { once: true });
    });
    if (touch && codecs) setTimeout(function () { if (film === video && wanted && !ready && !film.buffered.length && !document.hidden) instead(then); }, 6000);      // nothing at all has come, and the visitor has not turned such films off
  };
  var control = function () {                  // no button is seen. This one is for a keyboard or a screen reader, and shows itself only when a keyboard reaches it
    stop = make("button", "film-stop", null, wanted ? "Pause" : "Play"); stop.type = "button"; make("span", "", stop, " the film");
    stop.addEventListener("click", function () {
      wanted = !wanted; label();
      if (!wanted) { clearTimeout(timer); timer = 0; hold(); }
      else if (ready) go();
      else { once = true; if (!stage) build(); bring(go); }
      due();
    });
    hero.querySelector(".acts").insertAdjacentElement("afterend", stop);
    stop.insertAdjacentElement("afterend", make("p", "unseen", null, "A silent film of about a minute plays here. We see the business you built, the home you made and the family you raised. The law is old, and the way we work is new, fast where it helps and careful where it counts. The firm is led by its principal, Spencer Alexander, and our name is on the line. You tell us what happened, and we find what matters. To us, there is no small print. Every page is read and every word is weighed, because a single word can be your whole world. It ends on the firm's name above Melbourne at night."));
  };
  var able = function () {                     // where there is no graphics card the film would come in jerks
    try {
      var gl = document.createElement("canvas").getContext("webgl", { failIfMajorPerformanceCaveat: true }), told = gl.getExtension("WEBGL_debug_renderer_info");
      var card = String(gl.getParameter(told ? told.UNMASKED_RENDERER_WEBGL : gl.RENDERER)), over = gl.getExtension("WEBGL_lose_context");
      if (over) over.loseContext();
      return !/swiftshader|llvmpipe|softpipe|software|basic render/i.test(card);
    } catch (e) { return false; }
  };
  var start = function () {
    var first = lead.getAnimations()[0];
    if (!able()) { root.classList.add("still"); return setTimeout(past, 600); }      // the finished page stands at once
    if (first) first.finished.then(past, past); else past();
    if (!kinds.length) return;
    var net = navigator.connection || {}, sent = false, photo = pic.querySelector("img");
    wanted = !(net.saveData || /2g/.test(net.effectiveType || "") || asks("(prefers-reduced-motion: reduce)").matches);
    if (low()) { away = true; wide = root.clientWidth; return past(); }      // a phone held on its side has no room for the film until it is turned
    control();
    if (!wanted) return;                       // where less motion or less data is asked for nothing of the film is fetched, unless a keyboard asks for it
    [lead, hero.querySelector(".hero__view")].concat(logo).forEach(function (e) { opening = opening.concat(e.getAnimations({ subtree: true })); });
    opening = opening.filter(function (a) { return /^lead-/.test(a.animationName); });
    var done = function () { return opening.length ? Math.max.apply(null, opening.map(function (a) { return a.currentTime || 0; })) : 9000; };
    build(); set(0);
    if (document.hidden || done() < (TURN + 1.1) * 1000) hush(true);      // where this script comes so late that the headline has begun to rise, it is left to stand
    var opened = function () {
      var t = done(); since = performance.now() - t; limit = since + LATE * 1000; shown = since + (TURN + 2) * 1000; clearTimeout(timer); timer = 0;
      if (t < TURN * 1000) timer = setTimeout(turn, TURN * 1000 - t);
      due();
    };
    if (document.hidden) {                     // a page opened behind another waits to be looked at
      opening.forEach(function (a) { a.pause(); }); since = Infinity;
      document.addEventListener("visibilitychange", function () { if (since === Infinity) { run(); opened(); } }, { once: true });      // unless its window has been changed in the meantime
    } else opened();
    var footage = function () { if (!sent) { sent = true; bring(begin); } };
    if (photo.complete) footage(); else { photo.addEventListener("load", footage); setTimeout(footage, 1200); }      // the photograph comes first
  };
  new IntersectionObserver(function (e) {
    seen = e[e.length - 1].intersectionRatio > .45; if (seen) return again();
    if (playing) hold();
    if (!root.classList.contains("opened")) { clearTimeout(timer); timer = 0; past(); }      // whoever scrolls on during the opening has the firm's name in the header at once
  }, { threshold: [0, .45, .5] }).observe(hero);
  new MutationObserver(function () { if (!document.body.classList.contains("menu-open")) again(); }).observe(document.body, { attributes: true, attributeFilter: ["class"] });
  document.addEventListener("visibilitychange", function () { if (document.hidden) { if (playing) hold(); } else { if (video && video.open) video.wake(); again(); } });
  // Safari, up to version 26 at least, asks which styles a turned window takes only when it lays the whole page out. A stage is a box that others are measured by, and such a box
  // makes it lay the page out without asking, so a phone turned back kept the styles of its other shape. The page is therefore laid out once more here, while no stage stands on it
  var settle = function () { var was = hero.offsetHeight; hero.style.paddingBottom = "1px"; was = hero.offsetHeight; hero.style.paddingBottom = ""; return was; };
  var turned = function () {                   // a window of another width or shape is another stage, and a phone turned on its side has no room for one. A page drawn larger with two fingers keeps its width here
    if (!stage && !away || root.clientWidth === wide && upright() === tall && low() === away) return;
    var was = tall, side = away; broken = 0; past(); hold(); clearTimeout(timer); timer = 0; if (stage) strike();
    wide = root.clientWidth; away = low(); if (away) return raise();
    if (apple) settle();
    if (!stop) { control(); if (!wanted) return; }
    build(); if (side && wanted) hush(true);      // on its side the phone had the headline, and the film begins without it
    limit = performance.now() + LATE * 1000; due();
    if (was === undefined || was !== tall && video.getAttribute("src")) { ready = false; bring(again); } else again();
  };
  window.addEventListener("resize", turned);
  [UP, SIDE].forEach(function (shape) { asks(shape).addEventListener("change", turned); });      // an iPhone tells a page nothing else of a turn while the page is still loading
  window.addEventListener("beforeprint", function () { past(); if (playing) { hold(); set(LONG); again(); } });
  start();
}());
