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
   The film begins again by itself. It never holds up the page, and wherever it cannot play well the city and the headline stand instead. */
(function () {
  "use strict";
  var hero = document.querySelector(".hero"), root = document.documentElement, asks = window.matchMedia.bind(window);
  if (!hero || !hero.animate || !hero.getAnimations || !("IntersectionObserver" in window) || !window.CSS || !CSS.supports("width", "hypot(1cqw, 1px)")) return;
  var low = asks("(max-height: 30em) and (orientation: landscape)"), upright = asks("(max-aspect-ratio: 1/1)");
  if (low.matches || asks("(forced-colors: active)").matches) return root.classList.add("opened");

  var LONG = 58.9, REST = 8.5;                   // seconds the film lasts, and seconds the headline then has to itself before the film comes round again
  var ROLL = .9, CUT = 37.2;                 // when the footage begins, in the dark, and when the last of it has been covered
  var SCENES = [[3.15, 5.35], [6.05, 8.3], [9.7, 11.9]];      // when each practice area has its name on the screen
  var LEFT = 46.2, THROUGH = [53.2, 54.5], CLOSE = 54.4;        // when one word is left, when the view passes through its letter, and when the window is drawn again for the firm's name
  var JOIN = .05, TURN = parseFloat(getComputedStyle(hero).getPropertyValue("--turn")), LAG = .55, WAIT = 1.4;      // the second of the film that meets the opening, the second of the opening at which the view goes through the window and the name leaves, how soon after that the film begins, and how long the headline is held back for the footage
  var OUT = "cubic-bezier(.16, .84, .24, 1)", SWING = "cubic-bezier(.7, 0, .2, 1)";
  var list = function (nodes) { return Array.prototype.slice.call(nodes); };
  var pic = hero.querySelector(".hero__pic"), lead = hero.querySelector(".film--lead"), logo = list(document.querySelectorAll(".site-header .sa-logo > *")), words = list(hero.querySelectorAll(".hero__words > *"));
  var stage, video, stop, word, face, tracks = [], parts = [], mine = null, tall, wide, lit = -1, frame = 0, timer = 0;
  var wanted = true, ready = false, seen = true, playing = false, once = false, away = false, joined = false, spent = 0, last = 0, drawn = 0, waiting = 0, mended = 0, moved = 0, at = 0;

  /* 1. THE STAGE ----------------------------------------------------------- */
  var make = function (tag, name, parent, text) {
    var e = document.createElement(tag); if (name) e.className = name; if (text) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  };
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
    tall = upright.matches; wide = window.innerWidth; parts = [];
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
    [video, make("i", "film__shade", stage)].forEach(function (e) { track(e, [[ROLL, gone], [ROLL + .25, there], [CUT, there], [CUT, gone]]); });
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

    during(0, LONG + 1, function () { words.forEach(function (e) { track(e, [[0, joined ? gone : there, "ease-in"], [.4, gone], [CLOSE + TURN + 1.1, gone, "ease-out"], [CLOSE + TURN + 2, there]]); }); });      // straight after the opening there is no headline to take away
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
    stage = null; joined = false; hero.classList.remove("is-covered");
  };
  var stands = function (t) {                  // each passage has its own things on the stage, only while it lasts
    parts.forEach(function (p) {
      if (t <= p.from || t >= p.to) return clear(p);
      if (p.tracks) return;
      mine = p.tracks = []; p.place = make("div", "film__act", stage.querySelector(".film__acts")); p.build(p.place); mine = null;
      p.tracks.forEach(function (a) { a.currentTime = t * 1000; if (playing && !waiting) a.play(); });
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
    video.style.clipPath = t < .8 ? HALF : "";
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

  /* 3. THE FILM ------------------------------------------------------------- */
  var clock = function () { return tracks.length ? (tracks[0].currentTime || 0) / 1000 : 0; };
  var set = function (t) { stands(t); each(function (a) { a.currentTime = t * 1000; }); paint(t); };
  var light = function (n) {                   // the practice area on the screen is underlined in the menu above it
    if (n === lit) return;
    lit = n; list(document.querySelectorAll(".site-nav__group > a")).forEach(function (e, i) { e.classList.toggle("is-lit", i === n); });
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
    if (waiting) { if (moved > waiting) { waiting = 0; each(function (a) { a.play(); }); } else if (now - waiting > 3000) return fail(); }
    else if (t >= ROLL - .03 && t < CUT - .1) {
      if (video.paused || t > ROLL + .4 && now - moved > 300) { waiting = now; each(function (a) { a.pause(); }); set(Math.max(ROLL - .03, at + ROLL)); roll(); }
      else if (now - mended > 400 && Math.abs(at + ROLL - t) > .08) { mended = now; set(at + ROLL); }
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
    playing = true; waiting = mended = 0; moved = last = performance.now();
    each(function (a) { a.play(); });
    if (t >= ROLL && t < CUT) roll();
    frame = requestAnimationFrame(tick);
  };
  var hold = function () {                     // where it stands. Left in its last seconds it is over, because by then the firm's name is on the stage and no longer in the header
    playing = false; waiting = 0; cancelAnimationFrame(frame); each(function (a) { a.pause(); }); if (video) video.pause(); light(-1);
    if (clock() > CLOSE - .5) over();
  };
  var over = function () {                     // the city, the wordmark and the headline. It is shown once to a visitor who asked for it
    set(LONG); joined = false; hero.classList.remove("is-covered"); video.currentTime = 0;
    if (once) { once = wanted = false; label(); }
  };
  var fail = function () { hold(); strike(); wanted = once = ready = false; label(); };
  var end = function () {
    var smooth = drawn / spent > .024;                     // twenty four pictures a second or better
    hold(); if (!smooth) { wanted = false; label(); }      // and not shown again unasked where the machine cannot keep up
    if (wanted) timer = setTimeout(go, REST * 1000);
  };
  var again = function () {                    // whatever held it has passed: the page is back in view, or the menu is shut
    if (!ready || playing || timer || hindered()) return;
    var t = clock(); if (t > 0 && t < LONG - .02) go(); else timer = setTimeout(go, 1800);
  };

  /* 4. WHEN IT PLAYS -------------------------------------------------------- */
  // The opening is the page's own and needs no script. The film joins it as the view goes through the window. The name leaves when it is ready to, whatever has
  // arrived. Where the footage has not, the whole city stands lit and the headline is held back a moment. After that it stands there, and the film begins once it can
  var opening = [], since = 0, held = 0, shown = 0, broken = 0;
  var next = function () { return opening.filter(function (a) { return a.effect.target === lead || words.indexOf(a.effect.target) > -1; }); };      // the headline, and the end of the opening with it
  var run = function () { opening.forEach(function (a) { if (a.currentTime < a.effect.getComputedTiming().endTime) a.play(); }); };      // one that has run to its end would start again
  // The opening is shown once. When it is over, or the window changes its shape and breaks it off, its rules leave the page, and nothing can bring it back
  var past = function () { root.classList.add("opened"); opening = []; clearTimeout(held); held = 0; since = -Infinity; shown = Math.min(shown, performance.now()); };
  var join = function () {
    held = 0; next().forEach(function (a) { if (a.playState === "paused") a.play(); });
    timer = setTimeout(function () { timer = 0; if (hindered()) return; joined = true; set(JOIN); go(); }, Math.max((TURN + LAG) * 1000 - (performance.now() - since), 0));
  };
  var turn = function () {                     // the name leaves
    timer = 0; if (ready || !wanted) return ready && join();
    next().forEach(function (a) { a.pause(); });
    held = setTimeout(function () { held = 0; shown = performance.now() + 2100; next().forEach(function (a) { a.play(); }); }, WAIT * 1000);
  };
  var begin = function () {                    // the footage is here
    if (held) { clearTimeout(held); return join(); }
    if (performance.now() - since < TURN * 1000) return;       // the turn will find it ready
    clearTimeout(timer); timer = setTimeout(go, Math.max(shown + 4000 - performance.now(), 800));
  };
  var label = function () { stop.firstChild.nodeValue = wanted ? "Pause" : "Play"; };
  var KINDS = [["av1", 'video/mp4; codecs="av01.0.08M.10"'], ["hevc", 'video/mp4; codecs="hvc1.2.4.L120.90"'], ["h264", 'video/mp4; codecs="avc1.640028"']];
  var kind = KINDS.filter(function (k) { return make("video").canPlayType(k[1]); })[0];
  var bring = function (then) {                // the footage in the form this browser plays best, in the shape of this screen
    var from = "/assets/film/film-" + (tall ? "tall" : "wide") + "-" + kind[0] + ".mp4?v=4";
    if (video.getAttribute("src") !== from) { video.src = from; video.load(); }
    show();
    // It is played unseen for a moment first. Some phones fetch nothing until then, and some let nothing play until they are asked, which is better learned before the city is covered
    var enough = function () {
      if (video.readyState < 4 && !(video.buffered.length && video.buffered.end(0) > 7)) return void setTimeout(enough, 150);
      video.currentTime = 0; ready = true; then();
    };
    video.play().then(function () { video.pause(); enough(); }, function (e) {
      if (e.name !== "AbortError" || ++broken > 5) { wanted = once = false; return label(); }      // it may not play here at all. Otherwise it was only broken off, by another window or another page, and is asked again
      if (!document.hidden) return bring(then);
      document.addEventListener("visibilitychange", function () { bring(then); }, { once: true });
    });
  };
  var control = function () {                  // no button is seen. This one is for a keyboard or a screen reader, and shows itself only when a keyboard reaches it
    stop = make("button", "film-stop", null, wanted ? "Pause" : "Play"); stop.type = "button"; make("span", "", stop, " the film");
    stop.addEventListener("click", function () {
      wanted = !wanted; label();
      if (!wanted) { clearTimeout(timer); timer = 0; hold(); }
      else if (ready) go();
      else { once = true; if (!stage) build(); bring(go); }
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
    if (!kind) return;
    var net = navigator.connection || {}, asked = false, photo = pic.querySelector("img");
    wanted = !(net.saveData || /2g|3g/.test(net.effectiveType || "") || asks("(prefers-reduced-motion: reduce)").matches); control();
    if (!wanted) return;                       // where less motion or less data is asked for nothing of the film is fetched, unless a keyboard asks for it
    [lead, hero.querySelector(".hero__view")].concat(logo, words).forEach(function (e) { opening = opening.concat(e.getAnimations({ subtree: true })); });
    opening = opening.filter(function (a) { return /^lead-/.test(a.animationName); });
    build(); set(0);
    var opened = function () {
      var done = opening.length ? Math.max.apply(null, opening.map(function (a) { return a.currentTime || 0; })) : 9000;
      since = performance.now() - done; shown = since + (TURN + 2) * 1000; clearTimeout(timer); timer = 0;
      if (done < TURN * 1000) timer = setTimeout(turn, TURN * 1000 - done);
    };
    if (document.hidden) {                     // a page opened behind another waits to be looked at
      opening.forEach(function (a) { a.pause(); }); since = Infinity;
      document.addEventListener("visibilitychange", function () { if (since === Infinity) { run(); opened(); } }, { once: true });      // unless its window has been changed in the meantime
    } else opened();
    var footage = function () { if (!asked) { asked = true; bring(begin); } };
    if (photo.complete) footage(); else { photo.addEventListener("load", footage); setTimeout(footage, 1200); }      // the photograph comes first
  };
  new IntersectionObserver(function (e) {
    seen = e[e.length - 1].intersectionRatio > .45; if (seen) return again();
    if (playing) hold();
    if (!root.classList.contains("opened")) { clearTimeout(timer); timer = 0; past(); }      // whoever scrolls on during the opening has the firm's name in the header at once
  }, { threshold: [0, .45, .5] }).observe(hero);
  new MutationObserver(function () { if (!document.body.classList.contains("menu-open")) again(); }).observe(document.body, { attributes: true, attributeFilter: ["class"] });
  document.addEventListener("visibilitychange", function () { if (!document.hidden) again(); else if (playing) hold(); });
  window.addEventListener("resize", function () {        // a window of another width or shape is another stage, and a phone turned on its side has no room for one
    if (!stage && !away || window.innerWidth === wide && upright.matches === tall && low.matches === away) return;
    var was = tall; broken = 0; past(); hold(); clearTimeout(timer); timer = 0; if (stage) strike();
    wide = window.innerWidth; away = low.matches; if (away) return;
    build(); if (was !== tall && video.getAttribute("src")) { ready = false; bring(again); } else again();
  });
  window.addEventListener("beforeprint", function () { past(); if (playing) { hold(); set(LONG); again(); } });
  start();
}());
