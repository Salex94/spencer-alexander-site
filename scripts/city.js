/* Spencer Alexander Lawyers: the front page's photograph, brought to life. The picture is one real photograph of Melbourne by night,
   and everything that moves is the photograph itself. As the page opens the lights of the city come on window by window while the
   clouds pass over and the view settles, in about four seconds. Then the film begins, in film.js. It puts the lights out, and at its
   end they come on again beneath the firm's name. Whenever the city is on the screen it leans a little towards the pointer.
   It is drawn by the visitor's own graphics card, with no library, and stops altogether when nothing is moving. Where there is no
   graphics card or it cannot keep up, or the visitor asks for less motion or less data, the plain photograph stays, complete. */
(function () {
  "use strict";
  var pic = document.querySelector(".hero__pic"), img = pic && pic.querySelector("img"), root = document.documentElement;
  if (!img || window.matchMedia("(prefers-reduced-motion: reduce)").matches || (navigator.connection && navigator.connection.saveData)) return;
  var opening = root.classList.contains("first"), pointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (!opening && !pointer) return;

  var LONG = 5.2, PACE = 1.24;          // the opening's own seconds, and how fast they pass
  var canvas = document.createElement("canvas"), gl, prog, at = {}, chart, ready = false, began = 0, last = 0, asked = 0;
  var lean = [0, 0], want = [0, 0], drift = 0, life = 0, level = 1, from = 0;

  var VERTEX = "attribute vec2 q;varying vec2 v;void main(){v=vec2(q.x*.5+.5,.5-q.y*.5);gl_Position=vec4(q,0.,1.);}";
  var FRAGMENT = [
    "precision highp float;",
    "varying vec2 v;",
    "uniform sampler2D photo, chart;",
    "uniform vec2 lean;",               // where the pointer is, from the middle
    "uniform float t, drift, life, wide, line;",   // seconds since the opening began, how far the clouds have gone, how lively the water is, the shape of the picture, the height of the horizon
    "float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}",
    "vec3 shot(vec2 u){return texture2D(photo,vec2(clamp(u.x,.001,.999),clamp(abs(u.y),.001,.999))).rgb;}",
    "vec3 cloud(vec2 p,vec3 c){return mix(shot(p),c,smoothstep(.04,.42,texture2D(chart,clamp(vec2(p.x,abs(p.y)),.002,.998)).b));}",      // a tower is never carried off with the clouds
    "void main(){",
    // The view: it begins up in the clouds and a little closer, then settles. What is near moves more than what is far
    "  float s=1.-clamp(t/" + LONG.toFixed(1) + ",0.,1.);s=s*s*s;",
    "  float near=smoothstep(line,1.,v.y);",
    "  float zoom=1.+s*(.10+.10*near)+dot(lean,lean)*.010;",
    "  vec2 eye=vec2(.5,line);",
    "  vec2 u=eye+(v-eye)/zoom;",
    "  u.y-=s*.115;",
    "  u-=lean*vec2(.0075,.0045)*(.25+near*1.3);",
    "  vec3 k=texture2D(chart,clamp(u,.002,.998)).rgb;",
    "  float below=max(u.y-line,0.)/(1.-line);",
    // The river: its reflections shake, finely in the distance and broadly close by
    "  float run=drift*46.;",
    "  u.x+=k.g*life*(sin(u.y*900./(.35+below*2.2)-run*1.7)*.0010+sin(u.y*370./(.35+below)+run)*.0008)*(.4+below*1.6);",
    "  vec3 c=shot(u);",
    // The clouds: carried out from the horizon over the viewer's head, as they are on a windy night
    "  float open=(1.-smoothstep(.0,.55,k.b))*smoothstep(0.,.10,line-u.y);",
    "  if(open>.003){",
    "    vec2 go=(u-vec2(.5,line+.06))*vec2(.50,.34)*open;",
    "    float a=fract(drift+.5),b=fract(drift);",
    "    vec3 sky=mix(cloud(u-go*(b-.5),c),cloud(u-go*(a-.5),c),1.-abs(2.*a-1.));",
    "    c=mix(c,sky,1.-k.r);",
    "  }",
    // The lights: each few windows have a moment of their own, sooner near the heart of the city and later towards the viewer
    "  if(t<" + LONG.toFixed(1) + "){",
    "    float far=length((u-vec2(.52,line-.03))*vec2(wide,1.));",
    "    float lum=dot(c,vec3(.38,.48,.14));",
    "    float lamp=smoothstep(.30,.56,lum)*smoothstep(.4,.6,k.r);",
    "    vec2 cell=floor(u*vec2(330.,330./wide*1.5));",
    "    float r=hash(cell),when=.35+far*1.9+r*r*1.9;",
    "    float on=smoothstep(when,when+.12,t)*(1.-.55*step(.86,r)*step(when+.12,t)*step(t,when+.30));",
    "    float street=smoothstep(.2+far*1.4,2.3+far*2.0,t);",
    "    vec3 dusk=c*c*vec3(.40,.30,.36)+vec3(.010,.003,.006);",
    "    vec3 city=mix(dusk,c,mix(street*.92+.08*street*street,on,lamp));",
    "    float rise=smoothstep(.1,4.4,t-(line-u.y)*2.2);",
    "    vec3 sky=c*mix(vec3(.34,.30,.36),vec3(1.),rise);",
    "    c=mix(sky,city,k.r);",
    "  }",
    "  c+=(hash(gl_FragCoord.xy*.71+fract(t))-.5)*.012;",      // a trace of grain, so the dark sky never shows in steps
    "  gl_FragColor=vec4(c,1.);",
    "}"].join("\n");

  var compile = function (type, text) {
    var s = gl.createShader(type); gl.shaderSource(s, text); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s) || "shader");
    gl.attachShader(prog, s);
  };
  var hold = function (unit, source) {
    gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]].forEach(function (p) { gl.texParameteri(gl.TEXTURE_2D, p[0], p[1]); });
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, source);
  };
  var dense = Math.min(window.devicePixelRatio || 1, 2), late = 0, slow = 0, idle = false;       // points drawn to each point of the page: fewer where the graphics card falls behind
  var fit = function () {
    var w = Math.min(Math.round(pic.clientWidth * dense), 3200), h = Math.round(w * pic.clientHeight / pic.clientWidth);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; gl.viewport(0, 0, w, h); }
  };
  var draw = function (now) {
    asked = 0;
    var took = now - last, gap = Math.min(took / 1000 || .016, .05), t = opening ? (now - began) / 1000 * PACE : level * LONG; last = now;
    late = took > 30 && took < 400 ? late + 1 : Math.max(late - 1, 0);
    if (late > 5 && dense > 1) { dense = dense > 1.5 ? 1.5 : 1; late = 0; }
    slow = now - began > 400 && took > 120 ? slow + 1 : 0;
    if (slow > 3) { tell("late"); return rest(0); }       // hopelessly behind, so the finished photograph comes up at once
    lean[0] += (want[0] - lean[0]) * Math.min(gap * 3.2, 1); lean[1] += (want[1] - lean[1]) * Math.min(gap * 3.2, 1);
    if (opening || level < 1) {
      var left = Math.max(1 - t / LONG, 0);
      drift = from - left * left * (.55 + .45 * left);        // the clouds run at first, then slow, and end exactly where the photograph has them
      life = Math.min(1, left * 3);
      if (opening && t >= LONG) { opening = false; tell("yes"); }
    } else { life *= Math.pow(.25, gap); drift += gap * life * .012; }
    fit();
    gl.uniform1f(at.t, t); gl.uniform1f(at.drift, drift); gl.uniform1f(at.life, life); gl.uniform2f(at.lean, lean[0], lean[1]);
    gl.uniform1f(at.wide, pic.clientWidth / pic.clientHeight); gl.uniform1f(at.line, parseFloat(chart.getAttribute("data-line")));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    var moving = opening || level === 1 && life > .02 || !covered.contains("is-covered") && Math.abs(want[0] - lean[0]) + Math.abs(want[1] - lean[1]) > .002;
    if (moving && inView && !document.hidden) return ask();
    idle = true;
    if (!moving && !pointer) rest(1200);
  };
  // On a phone or a tablet nothing moves after the opening, so the sharper photograph beneath takes over and the graphics card is let go
  var tell = function (how) { pic.setAttribute("data-lit", how); pic.dispatchEvent(new Event("lit")); };      // the film waits for this
  var rest = function (wait) {
    ready = opening = false;
    setTimeout(function () {
      pic.classList.remove("is-live");
      setTimeout(function () { var end = gl.getExtension("WEBGL_lose_context"); canvas.remove(); if (end) end.loseContext(); }, 900);
    }, wait);
  };
  var ask = function () {
    if (asked || !ready) return;
    if (idle) { idle = false; last = performance.now(); }       // time spent at rest is not time the graphics card has fallen behind
    asked = requestAnimationFrame(draw);
  };
  var inView = true, covered = pic.parentNode.classList;
  // How far the lights have come on, from none to one, which is all of them. The film turns them down and up again
  if (pointer) pic.lights = function (n) {
    n = Math.min(Math.max(n, 0), 1);
    if (opening || n === level) return;
    if (level === 1) from = drift;
    level = n; ask();
  };

  // Some machines have no graphics card and let the processor stand in for one, which would hold up everything else on the page
  var pretends = function () {
    var name = String(gl.getParameter(gl.RENDERER)), told = /^webkit webgl$/i.test(name) && gl.getExtension("WEBGL_debug_renderer_info");
    return /swiftshader|llvmpipe|softpipe|software|basic render/i.test(told ? gl.getParameter(told.UNMASKED_RENDERER_WEBGL) : name);
  };
  var start = function (photo) {
    try {
      gl = canvas.getContext("webgl", { alpha: false, antialias: false, depth: false, stencil: false, preserveDrawingBuffer: true, powerPreference: "high-performance", failIfMajorPerformanceCaveat: true });
      if (!gl || pretends()) return;
      prog = gl.createProgram(); compile(gl.VERTEX_SHADER, VERTEX); compile(gl.FRAGMENT_SHADER, FRAGMENT); gl.linkProgram(prog); gl.useProgram(prog);
      gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      var q = gl.getAttribLocation(prog, "q"); gl.enableVertexAttribArray(q); gl.vertexAttribPointer(q, 2, gl.FLOAT, false, 0, 0);
      ["t", "drift", "life", "lean", "wide", "line", "photo", "chart"].forEach(function (n) { at[n] = gl.getUniformLocation(prog, n); });
      gl.uniform1i(at.photo, 0); gl.uniform1i(at.chart, 1);
      hold(0, photo); hold(1, chart);
      if (photo.close) photo.close();
    } catch (err) { return; }
    canvas.setAttribute("aria-hidden", "true");
    pic.appendChild(canvas);
    ready = true; began = last = performance.now();
    draw(began);
    pic.classList.add("is-live");
    ask();
  };
  var gather = function () {
    var upright = window.matchMedia("(max-aspect-ratio: 1/1)").matches;
    chart = new Image();
    chart.setAttribute("data-line", upright ? ".583" : ".635");
    chart.src = upright ? "/assets/melbourne/city-tall-map.webp" : "/assets/melbourne/city-map.webp";
    // The photograph is unpacked for the card away from the page's own work, where the browser can, so a tap is never kept waiting
    var plain = function () { start(img); };
    var both = 0, one = function () { if (++both === 2) { if (window.createImageBitmap) createImageBitmap(img).then(start, plain); else plain(); } };
    if (chart.decode) { chart.decode().then(one, function () {}); } else chart.onload = one;
    if (img.complete && img.naturalWidth) one(); else img.addEventListener("load", one, { once: true });
  };
  gather();

  if (pointer) window.addEventListener("pointermove", function (e) {
    if (window.pageYOffset > window.innerHeight || covered.contains("is-covered")) return;      // nothing is drawn beneath the film
    want = [e.clientX / window.innerWidth * 2 - 1, e.clientY / window.innerHeight * 2 - 1];
    if (!opening) life = Math.min(1, life + .06);
    ask();
  }, { passive: true });
  if ("IntersectionObserver" in window) new IntersectionObserver(function (e) { inView = e[0].isIntersecting; if (inView) ask(); }).observe(pic);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) { last = performance.now(); ask(); } });
  canvas.addEventListener("webglcontextlost", function (e) { e.preventDefault(); ready = false; pic.classList.remove("is-live"); });
}());
