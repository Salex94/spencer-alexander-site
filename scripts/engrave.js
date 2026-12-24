/* The engraved opening on the home page, December 2026.
   Fine lines are ruled across the dark, swell into a portrait as a banknote engraver would cut it, and the photograph
   comes up through them. It runs once a visit, for three seconds, and hides nothing: the firm's name, the headline and
   the telephone number are in the page before this file is read, and they never move.

   The photograph stands beneath the canvas from the first paint, so it is what shows if anything here cannot run: no
   WebGL, no script, a slow phone, or a visitor who has asked for less motion, who sees the finished picture at once.
   scripts/make-plate.py writes the working picture this file reads. Add ?at=1400 to the address to hold the opening at
   that many milliseconds, which is how its frames are photographed, or ?play to see it move on a computer that has no
   graphics card, where a visitor is given the finished picture. */
(function (w, d) {
  'use strict';
  var art = d.querySelector('[data-plate]');
  if (!art) return;
  var canvas = art.querySelector('canvas'), img = art.querySelector('img'), title = d.getElementById('h1');
  var END = 3000;
  var HEAD = [.513, .37];                        /* the middle of the head, as a share of the picture */
  var query = new URLSearchParams(location.search), asked = query.get('at'), at = asked === null ? null : Math.max(0, +asked || 0);
  var still = w.matchMedia('(prefers-reduced-motion: reduce)').matches, calm = still;

  function plain() { img.style.opacity = ''; art.classList.add('is-plain'); d.documentElement.setAttribute('data-ready', ''); }
  function clamp(x, a, b) { return Math.max(a, Math.min(b, x)); }
  function ease(t, a, b) { var x = clamp((t - a) / (b - a), 0, 1); return x * x * x * (x * (x * 6 - 15) + 10); }
  function out(t, a, b) { var x = clamp((t - a) / (b - a), 0, 1); return 1 - Math.pow(1 - x, 1.55); }

  var VS = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
  var FS = [
    '#extension GL_OES_standard_derivatives : enable',
    'precision highp float;',
    'uniform sampler2D photo,plate;uniform vec2 res,head,foot,low;uniform vec4 box,lr,pr;',
    'uniform float lines,cut,swell,move,dev,shine,clock;',
    'const vec3 ground=vec3(.10196,.02745,.04706),ink=vec3(.8667,.7451,.5961);',
    'float S(float a,float b,float x){return smoothstep(a,b,x);}',
    'float P(vec2 p,float n){return texture2D(plate,vec2(p.x,(clamp(p.y,.003,.997)+n)/3.)).r;}',
    'void main(){',
    '  vec2 f=vec2(gl_FragCoord.x,res.y-gl_FragCoord.y),uv=(f-box.xy)/box.zw,cu=clamp(uv,0.,1.);',
    '  float asp=box.z/box.w,soft=P(cu,0.),man=S(.06,.94,P(cu,1.)),weight=P(cu,2.);',
    /* the line: ruled, then alive, then bent around the head and over the relief of the picture */
    '  vec2 q=(uv-head)/vec2(.29,.37);float round_=exp(-dot(q,q)*1.15);',
    '  float rest=sin(uv.x*3.1+.3)*.017+sin(uv.x*8.2+uv.y*3.1)*.0046;',
    '  float relief=(soft-.42)*.030+round_*(.040*(1.-.6*q.y*q.y)+.012*q.x*q.x);',
    '  float wave=(sin(uv.x*5.1-clock*5.2+uv.y*6.)*.015+sin(uv.x*11.-clock*7.+uv.y*3.)*.005)*move;',
    '  float n=(uv.y+rest*S(0.,1.,cut)+relief*swell+wave)*lines,k=floor(n),e=abs(fract(n)-.5);',
    '#ifdef GL_OES_standard_derivatives',
    '  float px=length(vec2(dFdx(n),dFdy(n)));',
    '#else',
    '  float px=lines/box.w;',
    '#endif',
    /* each line is cut from the right, its bright tip leading */
    '  float order=fract(sin(k*12.9898)*43758.5453)*.32+abs(k/lines-.42)*.34;',
    '  float reach=S(0.,1.,clamp((cut*1.66-order)/1.02,0.,1.));',
    '  float sx=f.x/res.x,tx=1.02-reach*1.06,drawn=S(tx-.002,tx+.02,sx);',
    '  float tip=exp(-pow(max(sx-tx,0.)*16.,1.3))*(1.-S(.80,1.,reach))*step(.001,reach);',
    /* tone, a little sharper than the photograph; the backdrop is a halo that falls away from the head */
    '  vec3 ph=texture2D(photo,cu).rgb;float g=dot(ph,vec3(.299,.587,.114)),c=clamp(g+(g-soft)*.38,0.,1.);',
    '  float far=length((uv-head)*vec2(asp,1.));',
    '  float back=(1.-S(.18,.70,far))*S(.06,.6,g)*.58;',
    '  float tone=mix(back,S(.02,.80,c)*weight,man);',
    '  float hair=man*(1.-S(.14,.34,soft))*(1.-S(.40,.50,uv.y));tone=max(tone,hair*S(.035,.20,g+(g-soft)*.8)*.52);',
    '  float edge=S(lr.x,lr.y,uv.x)*S(lr.z,lr.w,uv.y)*(1.-S(foot.x,foot.y,f.y/res.y)),body=swell*edge;',
    '  float th=max(mix(.10,.05+.83*pow(tone,1.08),body),1.05*px);',
    '  float line=1.-S(th*.5-px*.7,th*.5+px*.7,e);',
    /* the second cut, across the first, only in the lights */
    '  float n2=(uv.x*asp*.80-uv.y*.62+(soft-.4)*.05)*lines*.92,e2=abs(fract(n2)-.5);',
    '  float px2=lines*.92*1.01/box.w,t2=max(.34*S(.62,1.,tone),px2);',
    '  float cross_=(1.-S(t2*.5-px2*.7,t2*.5+px2*.7,e2))*S(.60,.92,tone)*man*body*.55*weight*(1.-S(.60,.74,uv.y));',
    '  float a=max(line,cross_)*drawn*mix(mix(.26+.30*edge,1.,body),1.,tip*(.35+.5*edge));',
    '  a*=mix(1.,mix(.17,1.,edge),swell);',
    '  vec3 lit=mix(ink,vec3(1.,.97,.92),.22*tone*body);',
    '  lit=mix(lit,vec3(1.,.985,.95),exp(-pow((uv.x+uv.y*.35-shine)*5.,2.))*.55*body);',
    '  vec3 col=mix(ground,mix(lit,vec3(1.,.97,.92),tip*.8),a);',
    /* the photograph comes up through the lines, the face first; the coat and the backdrop stay engraved */
    '  float r=length((uv-head-vec2(0.,.02))*vec2(asp,.92));',
    '  float come=S(0.,1.,clamp(dev*2.05-r*1.35,0.,1.));',
    '  float wx=.030*sin(uv.y*8.+1.)+.018*sin(uv.y*21.),wy=.02*sin(uv.x*11.);',
    '  float keep=S(pr.x,pr.y,uv.x+wx)*S(pr.z,pr.w,uv.y+wy)*(1.-S(low.x,low.y,uv.y+wy*1.4))*(1.-S(foot.x-.05,foot.y-.08,f.y/res.y))*man;',
    '  vec3 shown=mix(vec3(g),ph,.90)*vec3(1.027,.985,.942);',
    '  shown=ground+shown*(1.-ground)*(1.+.05*(1.-g));',
    '  shown=mix(shown,shown*vec3(1.,.955,.95),(1.-S(.0,.5,g))*.6);',
    '  float ck=come*keep;col=mix(col,shown,clamp(ck*1.5-line*.5*(1.-ck),0.,1.));',
    '  gl_FragColor=vec4(col,1.);',
    '}'].join('\n');

  /* where the picture sits: on a phone under the headline, on a tablet, a desktop and a phone held sideways to the right of it.
     It is never drawn so large in a short window that only the hair would show, nor the face without its mouth and chin. */
  var phone = w.matchMedia('(max-width: 29.9375em), (max-width: 43.6875em) and (max-aspect-ratio: 1/1)'), tall = w.matchMedia('(max-width: 62.4375em) and (orientation: portrait), (max-aspect-ratio: 1/1)');
  function frame(W, H) {
    var h, k, y, top, bar = 116;                                  /* the call bar and the row of practice areas above it */
    if (phone.matches) {
      top = title.getBoundingClientRect().bottom - canvas.getBoundingClientRect().top;
      h = clamp((H - bar - top) / .72, Math.min(W, (H - top) * 1.25, (H - bar - top) / .64), W * 1.85); k = h * .8; y = Math.max(top - h * .018, H - bar - h * .80);
      return { box: [W * .5 - k * .515, y, k, h], pitch: 4.3, line: [-2, -1, -.10, .20], photo: [.10, .26, -.02, .10], low: [.62, .82], foot: [.84, .99] };
    }
    if (tall.matches) {
      top = title.getBoundingClientRect().bottom - canvas.getBoundingClientRect().top;
      h = clamp((H - top) / .80, W * .86, W * 1.12); k = h * .8;
      return { box: [W - k * .86, Math.max(top - h * .02, H - h * .92), k, h], pitch: 5, line: [.02, .44, -.12, .16], photo: [.17, .33, -.05, .10], low: [.64, .88], foot: [2, 3] };
    }
    if (W < 1000) {                                               /* a phone held sideways: the whole face, before anything is scrolled */
      var V = Math.min(H, w.innerHeight * 1.24); h = Math.max(V * .95, W * .50); k = h * .8; y = V * .09;
      return { box: [W - k * .90, y, k, h], pitch: 4.3, line: [-.12, .40, -.02, .15], photo: [.16, .33, -2, -1], low: [.62, .82], foot: [(y + h * .66) / H, (y + h * .97) / H] };
    }
    h = Math.max(H * .95, W * .545); k = h * .8;
    return { box: [W - k * clamp(1 - (1.6 - W / H) * .3, .82, 1), H * .092, k, h], pitch: Math.max(4.6, H / 180), line: [-.12, .40, -.02, .15], photo: [.16, .33, -2, -1], low: [.66, .90], foot: [2, 3] };
  }

  /* milliseconds to the state of the plate */
  function state(t) {
    return { cut: out(t, 0, 1300), swell: ease(t, 420, 1420), move: out(t, 0, 460) * (1 - ease(t, 780, 1480)), dev: ease(t, 1660, END), shine: -.5 + 2.4 * ease(t, 1300, 2300), clock: t / 1000 };
  }

  function context(card) { try { return canvas.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'low-power', failIfMajorPerformanceCaveat: card }); } catch (e) { return null; } }
  var gl = context(true);
  var soft = !gl, card;
  if (soft) gl = context(false);
  if (!gl) return plain();
  card = gl.getExtension('WEBGL_debug_renderer_info');
  if (card && /swiftshader|llvmpipe|softpipe|basic render|software/i.test(gl.getParameter(card.UNMASKED_RENDERER_WEBGL))) soft = true;
  if (soft && !query.has('play')) calm = true;                                     /* no graphics card: one still picture, drawn once */
  gl.clearColor(26 / 255, 7 / 255, 12 / 255, 1); gl.clear(gl.COLOR_BUFFER_BIT);   /* the page's own ground, never a black frame */
  gl.getExtension('OES_standard_derivatives');
  var prog = gl.createProgram(), ok = [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, FS]].every(function (z) {
    var s = gl.createShader(z[0]); gl.shaderSource(s, z[1]); gl.compileShader(s); gl.attachShader(prog, s);
    return gl.getShaderParameter(s, gl.COMPILE_STATUS);
  });
  if (ok) { gl.linkProgram(prog); ok = gl.getProgramParameter(prog, gl.LINK_STATUS); }
  if (!ok) return plain();
  gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  var loc = gl.getAttribLocation(prog, 'a'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
  var U = {};
  function u(n) { return U[n] || (U[n] = gl.getUniformLocation(prog, n)); }
  /* the two pictures lie in the third and fourth places, because Safari's engine sometimes mixes up the first two */
  ['photo', 'plate'].forEach(function (name, n) {
    gl.activeTexture(gl.TEXTURE2 + n); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]].forEach(function (z) { gl.texParameteri(gl.TEXTURE_2D, z[0], z[1]); });
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, 1, 1, 0, gl.RGB, gl.UNSIGNED_BYTE, new Uint8Array([90, 90, 90]));
    gl.uniform1i(u(name), n + 2);
  });
  canvas.addEventListener('webglcontextlost', function (e) { e.preventDefault(); plain(); });

  function draw(t) {
    var W = canvas.clientWidth, H = canvas.clientHeight; if (!W || !H) return;
    var D = Math.min(w.devicePixelRatio || 1, soft ? 1 : 2, Math.sqrt(5.2e6 / (W * H))), Q = frame(W, H), b = Q.box, v = state(t);
    var cw = Math.round(W * D), ch = Math.round(H * D);
    if (canvas.width !== cw || canvas.height !== ch) { canvas.width = cw; canvas.height = ch; }
    gl.viewport(0, 0, cw, ch);
    gl.uniform2f(u('res'), cw, ch); gl.uniform4f(u('box'), b[0] * D, b[1] * D, b[2] * D, b[3] * D);
    gl.uniform4fv(u('lr'), Q.line); gl.uniform4fv(u('pr'), Q.photo); gl.uniform2fv(u('foot'), Q.foot); gl.uniform2fv(u('low'), Q.low); gl.uniform2fv(u('head'), HEAD);
    gl.uniform1f(u('lines'), b[3] / Q.pitch);
    for (var n in v) gl.uniform1f(u(n), v[n]);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }

  var seen = false;
  try { seen = sessionStorage.getItem('sa-opening') === '1'; sessionStorage.setItem('sa-opening', '1'); } catch (e) { /* no-op */ }
  if (location.hash.length > 1) seen = true;
  var t = at !== null ? at : (calm || seen ? END : 0), loaded = false, waiting = false, late, last = 0, frames = 0, slow = 0, hurry = 1;

  /* the finished picture is looked at once: a spot on the cheek that is not the colour of skin means the two were mixed up
     all the same, and then the photograph stands alone */
  function sound() {
    var b = frame(canvas.clientWidth, canvas.clientHeight).box, D = canvas.width / canvas.clientWidth, p = new Uint8Array(4);
    var x = Math.round((b[0] + b[2] * .5) * D), y = canvas.height - Math.round((b[1] + b[3] * .42) * D);
    if (x < 0 || y < 0 || x >= canvas.width || y >= canvas.height) return true;
    gl.readPixels(x, y, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, p);
    return p[0] > 110 && p[0] < 248 && p[0] - p[2] > 25;
  }
  function settle() { draw(t); d.documentElement.setAttribute('data-ready', ''); if (t >= END && loaded && !sound()) plain(); }
  /* the finished picture comes up out of the dark, for a visitor who has seen the opening and for a computer that cannot draw it */
  function rise() {
    settle();
    if (still || at !== null || !canvas.animate || art.classList.contains('is-plain')) return;
    img.style.opacity = 0;                                                         /* the photograph beneath never shows through */
    var up = canvas.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 520, easing: 'ease-out' });
    up.onfinish = up.oncancel = function () { img.style.opacity = ''; };
  }
  function tick(now) {
    if (last) {
      var gap = now - last; frames++; if (gap > 55) slow++;
      /* a machine this slow gets the finished picture, and so does a visitor who has already left the first screen */
      if ((frames > 10 && slow / frames > .5) || w.scrollY > canvas.clientHeight) t = END;
      t = Math.min(t + Math.min(gap, 50) * hurry, loaded ? END : 700);
    }
    last = now; draw(t);
    if (t < END) { if (loaded || t < 700) requestAnimationFrame(tick); else waiting = true; }   /* nothing is redrawn while a picture is on its way */
    else if (loaded) { stop(); settle(); }
  }
  /* a visitor who starts to scroll, tap or type is never kept watching */
  function skip() { hurry = 4; }
  var cues = ['wheel', 'touchmove', 'scroll', 'pointerdown', 'keydown'];
  cues.forEach(function (c) { w.addEventListener(c, skip, { passive: true }); });
  function stop() { cues.forEach(function (c) { w.removeEventListener(c, skip); }); }

  function load() {
    if (art.classList.contains('is-plain')) return;                                /* the photograph is already on the screen, and stays */
    try {
      gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
      gl.activeTexture(gl.TEXTURE2); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, img);
      gl.activeTexture(gl.TEXTURE3); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, plate);
    } catch (e) { return plain(); }
    loaded = true; clearTimeout(late);
    if (w.performance && performance.now() > 3500) hurry = 4;                      /* a visitor on a slow connection has waited enough */
    if (t >= END || at !== null) (d.fonts ? d.fonts.ready : Promise.resolve()).then(rise);
    else if (waiting) { waiting = false; last = 0; requestAnimationFrame(tick); }
  }
  function decoded(i) { return i.decode ? i.decode() : new Promise(function (yes, no) { if (i.complete) yes(); else { i.onload = yes; i.onerror = no; } }); }
  var plate = new Image(); plate.src = canvas.getAttribute('data-src');
  function give() { t = END; plain(); }
  late = setTimeout(give, 9000);                                                   /* a picture that never comes: the photograph alone */
  Promise.all([decoded(img), decoded(plate)]).then(load, give);
  if (t < END && at === null) {
    /* the words are painted first, then the first line is cut */
    var begun = false, begin = function () { if (!begun) { begun = true; requestAnimationFrame(tick); } };
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(begin);
    setTimeout(begin, 350);
  }
  var pending;
  function again() { if (!loaded || t < END || d.hidden) return; cancelAnimationFrame(pending); pending = requestAnimationFrame(function () { draw(t); }); }
  w.addEventListener('resize', again); w.addEventListener('pageshow', function (e) { if (e.persisted) again(); }); d.addEventListener('visibilitychange', again);
})(window, document);
