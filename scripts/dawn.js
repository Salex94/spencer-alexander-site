/* First light on Collins Street: the opening of the front page.
   Behind the words lies the city before dawn. Its windows come on outwards from Collins Street, the sky warms, and
   the sun lifts at the end of the street, as it does each May and August. The buildings are drawn from the City of
   Melbourne's own survey of their heights, worked into grey pictures of each light and coloured here as they are shown, and each window has its own moment.
   The words, the number and the menu never wait for it. Any press, key or scroll finishes it, and a visitor who asks
   for less motion, comes back in the same visit or has no graphics to draw it with sees the finished picture.
   To look at one moment, add ?at=2400 to the address, in thousandths of a second, or ?play to see it again. */
(function () {
  'use strict';
  var d = document, w = window, root = d.documentElement, view = d.querySelector('.dawn__view');
  if (!view) return;
  var at = /[?&]at=(\d+)/.exec(w.location.search), first = root.classList.contains('dawn-first'), asked = at || /[?&]play/.test(w.location.search);
  var calm = w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var phone = w.matchMedia('(max-width: 47.99em) and (orientation: portrait)');
  var END = 5.4, cv, gl, pr, U = {}, raf = 0, clock = 0, last = 0, quick = false, seen = true, idle = 0, ready = false, dead = false;
  var px = 0, py = 0, gx = 0, gy = 0, M = {ext: '.webp', K: 1.50711, top: 0.28729, bot: -0.17991, full: 0.52655, cz: 152.0, tp: [0.29963, 1.4, 4.0, 4.2], wide: {w: 2400, h: 744, pad: 8, rows: 7, hp: 0, u0: 0.0, u1: 1.0, fw: 2400, fh: 1350, ff: 1592.45379, fb: 286.5}, fine: {w: 3200, h: 992, pad: 8, rows: 7, hp: 0, u0: 0.0, u1: 1.0, fw: 2400, fh: 1350, ff: 1592.45379, fb: 286.5}, tall: {w: 776, h: 802, pad: 8, rows: 4, hp: 8, u0: 0.35, u1: 0.65, fw: 900, fh: 1900, ff: 2146.0, fb: 386.08907}, soft: {y: [8, 504, 1000, 1536], h: [480, 480, 520, 1024], m: [0.52214, 0.74197]}, sky: 1.50023};
  var cap = at ? 6.2e6 : 2.9e6, full = 0, count = 0, spent = 0, fine = false, began = 0;
  var from = d.currentScript ? new URL('../assets/dawn/', d.currentScript.src).href : '/assets/dawn/';

  function remember() { try { w.sessionStorage.setItem('dawn', '1'); } catch (e) { /* it simply plays again */ } }
  // The still picture is the finished view, and takes over wherever the drawing cannot go on.
  function settle() {
    dead = true; if (raf) { w.cancelAnimationFrame(raf); raf = 0; }
    if (root.classList.contains('dawn-first')) { root.classList.add('dawn-ends'); root.classList.remove('dawn-first'); }
    if (cv) cv.classList.remove('is-on'); remember();
  }
  if ((calm && !at) || !w.WebGL2RenderingContext) { settle(); return; }

  var VS = '#version 300 es\nvoid main(){vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.);gl_Position=vec4(p,0.,1.);}';
  var FS = [
    '#version 300 es',
    'precision highp float;precision highp sampler2D;',
    'uniform vec2 R,P;uniform float Fo,Hb,L,G,W,S,T;uniform sampler2D A,B;uniform vec4 Pa,Pz,Ro,Rh,Tp;uniform vec3 Pu,Bs,Pc;uniform vec2 Pf;out vec4 o;',
    'float ss(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}',
    'float hs(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}',
    /* the firm's own colours, from the hour before dawn to the sun: wine, rose, gold and ivory */
    'const vec3 c0=vec3(.018,.0040,.0094),c1=vec3(.078,.0138,.0255),c2=vec3(.26,.066,.066),c3=vec3(.88,.385,.215),c4=vec3(1.95,1.20,.62);',
    'vec3 ramp(float g){g=clamp(g,0.,1.);if(g<.28)return mix(c0,c1,ss(0.,.28,g));if(g<.52)return mix(c1,c2,ss(.28,.52,g));if(g<.76)return mix(c2,c3,ss(.52,.76,g));return mix(c3,c4,ss(.76,1.,g));}',
    'float gv(vec3 n){float e=max(n.z,0.),a=abs(atan(n.x,max(n.y,1e-5))),g=exp(-(a/.60)*(a/.60)*.9-pow(e/.19,1.35)*.9),b=.36*exp(-e/.045-(a/1.5)*(a/1.5));return clamp(g*.96+b*(1.-g),0.,1.);}',
    'float ridge(float a,float s,float q){return(sin(a*7.3+s*1.7+q)+sin(a*14.6+s*3.4+q)*.5+sin(a*21.9+s*5.1+q)*.3333+sin(a*36.5+s*8.5+q)*.2+sin(a*58.4+s*13.6+q)*.125+sin(a*94.9+s*22.1+q)*.0769)/2.2;}',
    'vec2 pat(float i,vec2 u){float c=floor(i/Pc.x+.001);return vec2((c*(Pa.x+2.*Pc.y)+Pc.y+clamp(u.x,0.,1.)*Pa.x)/Pc.z,(Pa.z+(i-c*Pc.x)*(Pa.y+2.*Pa.z)+clamp(u.y,0.,1.)*Pa.y)/Pa.w);}',
    'float pan(float i,vec2 u){return texture(A,pat(i,u)).r;}',
    /* the moment a room lights. Its edges would come on early, as a thin slit, so an edge takes the latest moment beside it */
    'float rt(vec2 u){return textureLod(A,pat(6.,u),0.).r;}float rm(vec2 u){vec2 q=1.6/Pa.xy,k=vec2(q.x,-q.y);return max(rt(u),max(max(rt(u+q),rt(u-q)),max(rt(u+k),rt(u-k))));}',
    'float sof(float y,float h,vec2 u){return texture(B,vec2(clamp(u.x,0.,1.),(y+clamp(u.y,0.,1.)*h)/Bs.z)).r;}',
    'vec2 mir(vec2 u){return 1.-abs(1.-mod(u,2.));}',
    'vec2 pic(vec2 p){return vec2((.5+p.x/Pz.x-Pu.x)/(Pu.y-Pu.x),(Pz.y-p.y)/Pz.z);}',
    'void main(){',
    /* the view, as slopes from the eye; the nearest buildings shift a hair with the pointer */
    'vec2 p=vec2(gl_FragCoord.x-R.x*.5,gl_FragCoord.y-Hb)/Fo;vec2 u=pic(p);p+=P*(1.-.94*mix(1.,pan(4.,u),pan(5.,u)*step(0.,u.y)));u=pic(p);float iN=step(0.,u.y);',
    'vec3 n=normalize(vec3(p.x,1.,p.y));float e=max(n.z,0.);',
    /* the sky: a real dawn's streaks of cloud, and broken cloud overhead, both drifting */
    'float g=gv(n),Lg=.30+.70*L;float sv=1.-p.y*.6074*Pz.w/.762;float st=(sof(Ro.z,Rh.z,vec2(mir(vec2(.46+p.x*.6074+T*.0008,0.)).x,sv))-.5)*3.2;g=clamp(g+st*.2*(.25+g)*ss(0.,.035,n.z)*ss(0.,.12,sv),0.,1.05);',
    'vec2 ov=n.xy/(e+.075);float up=(sof(Ro.w,Rh.w,mir(vec2(ov.x*.03025+.31+T*.0005,ov.y*.055+.31+T*.0014)))-.5)*5.2;g=clamp(g+up*ss(.04,.22,n.z)*.08*(.35+g),0.,1.05);',
    'vec3 sk=ramp(g*Lg);float cs=max(n.y*cos(S)+n.z*sin(S),0.);sk+=vec3(1.7,.95,.42)*(.13*pow(cs,60.)+.22*pow(cs,700.))*L*L;',
    /* the sun is a disc, red as it leaves the hills and pale gold once it is up */
    'float an=length(vec2(n.x,n.z*cos(S)-n.y*sin(S)));vec3 dc=mix(vec3(3.3,2.35,1.40),vec3(3.2,1.62,.74),ss(.0046,.0106,an))*mix(vec3(1.,.62,.34),vec3(1.),ss(-.012,.024,S));sk=mix(sk,max(dc,sk*vec3(1.,.86,.62)),(1.-ss(.0098,.0111,an))*ss(-.032,-.012,S));',
    'float az=atan(n.x,n.y);vec3 hc=ramp(gv(vec3(n.xy,.004))*Lg)*.775;float t1=.0105+.0050*ridge(az,1.3,2.6),t2=.0055+.0032*ridge(az,4.1,8.2);',
    'sk=mix(sk,hc*mix(1.,.93,ss(-.002,t1,n.z)),1.-ss(t1-.0007,t1+.0007,n.z));sk=mix(sk,hc*mix(1.,.84,ss(-.004,t2,n.z)),1.-ss(t2-.0007,t2+.0007,n.z));',
    /* the city: the sky behind us in the glass, the glow of the east, the sun itself and the lit rooms */
    'float D=pan(4.,u),al=iN*pan(5.,u),r=150.*exp(D*4.0943);float we=pan(0.,u),ea=pan(1.,u),su=pan(2.,u),la=pan(3.,u);we*=we*Tp.x;we/=1.+we*5.;ea=pow(ea,2.2222)*Tp.y;su=pow(su,2.2222)*Tp.z;la=pow(la,2.2222)*Tp.w;',
    /* each room has its own moment, by its place in the city */
    'vec3 X=vec3(p.x*r,r,Pu.z+p.y*r);float hh=hs(floor(vec3(X.x/5.5,X.y/40.,X.z/3.8)+400.)),fr=ss(820.,980.,r),id=mix(clamp((rt(u)-.1)/.9,0.,1.),hh,fr),dl=.12*min(abs(X.x)/260.,1.7)+.24*min(r/2600.,1.)+.50*mix(clamp((rm(u)-.1)/.9,0.,1.),hh,fr),wt=W*1.12-dl,on=ss(0.,.07,wt)*(1.+.5*ss(.22,.05,wt)),stay=mix(1.,mix(.34,1.,ss(.62,.44,id)),G);',
    /* the street takes the sun as gold, and never outshines it */
    'float rd=ss(13.,10.,abs(X.x))*ss(62.,48.,X.z);su=mix(su,min(su,mix(.60,.36,ss(450.,1500.,r))),rd);',
    'vec3 c=we*vec3(1.819,.521,.643)*mix(.45,1.,L)+ea*vec3(1.602,.823,.344)*mix(.06,1.6,L*L)+su*mix(vec3(1.30,.99,.64),vec3(1.50,.97,.44),rd)*.62*ss(0.,.34,G*1.36-(1.-D))+min(la,9.)*vec3(1.35,.941,.52)*mix(.50,.26,L)*on*stay;',
    'float tt=r*n.z*.020,gg=abs(tt)<.001?1.-tt*.5:(1.-exp(-clamp(tt,-30.,30.)))/tt,fg=1.-exp(-pow(r*.00022,1.35)-max(.0018*exp(-Pu.z*.020)*r*gg,0.));vec3 hz=ramp(gv(normalize(vec3(n.xy,e*.35+.012)))*Lg)*vec3(.655,.60,.585);',
    /* the farthest ground takes the tone of the hills as it nears them, so no line is drawn where the two meet */
    'float ml=ss(6400.,8800.,r)*ss(-.024,-.0008,n.z);hz=mix(hz,hc,ml);fg=mix(fg,1.,ml);vec3 I=mix(sk,mix(c,hz,fg),al);',
    /* the glow of the sun and of the rooms */
    'vec2 kb=vec2(.5+p.x/Pz.x,(Pf.x-p.y)/Pf.y);float ib=ss(0.,.10,kb.y),b1=sof(Ro.x,Rh.x,kb),b2=sof(Ro.y,Rh.y,kb);I+=(vec3(1.7,1.02,.52)*b1*b1*Bs.x*.72*G*G+vec3(1.35,.80,.36)*b2*b2*Bs.y*mix(.075,.035,L)*ss(.1,1.,W))*ib;',
    'I=max(I,0.)*.95;I=(I*(2.51*I+.03))/(I*(2.43*I+.59)+.14);vec3 y=pow(clamp(I,0.,1.),vec3(.4545));',
    'o=vec4(y+(hs(vec3(gl_FragCoord.xy,3.))-hs(vec3(gl_FragCoord.yx,7.)))*.005,1.);}'
  ].join('\n');

  // Both stills are framed the same way as the drawing, so the one passes into the other unseen.
  function frame() {
    var f = phone.matches ? M.tall : (fine ? M.fine : M.wide), W = view.clientWidth, H = view.clientHeight, s = Math.max(W / f.fw, H / f.fh);
    return { W: W, H: H, f: f.ff * s, b: f.fb * s, m: f };
  }
  function size() {
    var v = frame(), k = Math.min(w.devicePixelRatio || 1, 2); k = Math.min(k, Math.sqrt(cap / Math.max(v.W * v.H, 1)));
    var a = Math.max(2, Math.round(v.W * k)), b = Math.max(2, Math.round(v.H * k)); if (cv.width !== a || cv.height !== b) { cv.width = a; cv.height = b; }
    gl.viewport(0, 0, a, b); gl.uniform2f(U.R, a, b); gl.uniform1f(U.Fo, v.f * k); gl.uniform1f(U.Hb, v.b * k);
  }
  function ease(a, b, x) { x = Math.min(Math.max((x - a) / (b - a), 0), 1); return x * x * (3 - 2 * x); }
  function paint(t) {
    var L = ease(1.5, 5.2, t), G = ease(3.2, 5.4, t);
    gl.uniform1f(U.L, L); gl.uniform1f(U.G, G); gl.uniform1f(U.W, Math.min(t / 2.5, 1)); gl.uniform1f(U.S, (-1.7 + 3.3 * ease(1.9, 5.3, t)) * Math.PI / 180); gl.uniform1f(U.T, Math.max(clock - 1, 0));
    gl.uniform2f(U.P, px * .0046, py * .0030); gl.drawArrays(gl.TRIANGLES, 0, 3);
  }
  // The first moments are timed. A quick computer is then given every dot of its screen, and a slow one fewer, so it stays smooth.
  function pace(dt) {
    if (!dt || ++count <= 6) return; spent += dt; if (count === 10 && spent > .38 && !asked) { settle(); return; }     // it would go in jerks, so the finished picture comes up instead
    if (count < 26) return; var each = spent / 20; count = 6; spent = 0;
    if (full === 1 && each > .024) { full = 2; cap = 2.9e6; size(); }
    else if (each > .045 && cap > 9e5) { full = 2; cap *= .55; size(); }
    else if (each < .0185 && !full) { full = 1; cap = 6.2e6; size(); }
  }
  function tick(now) {
    raf = 0; if (dead || !ready) return; var dt = Math.min((now - (last || now)) / 1000, .1); last = now; pace(dt); if (dead) return; began = began || now; if (now - began > 6800) quick = true;
    if (clock < END) { clock += dt * (quick ? 5 : 1); if (clock >= END) { remember(); root.classList.remove('dawn-first'); root.classList.add('dawn-done'); } }
    else { clock += dt; idle += dt; }
    px += (gx - px) * Math.min(dt * 2.4, 1); py += (gy - py) * Math.min(dt * 2.4, 1);
    paint(clock);
    if (seen && !d.hidden && idle < 90) raf = w.requestAnimationFrame(tick);      // it rests after a minute and a half
  }
  function wake() { if (ready && !dead && !raf && seen && !d.hidden) { last = 0; raf = w.requestAnimationFrame(tick); } }
  function hurry() { quick = true; }

  function load(src) { return new Promise(function (ok, no) { var i = new Image(); i.decoding = 'async'; i.onload = function () { (i.decode ? i.decode() : Promise.resolve()).then(function () { ok(i); }, function () { ok(i); }); }; i.onerror = no; i.src = src; }); }
  function shader(k, s) { var h = gl.createShader(k); gl.shaderSource(h, s); gl.compileShader(h); return h; }
  function texture(n, img, mips) {
    var t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + n); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.R8, gl.RED, gl.UNSIGNED_BYTE, img); if (mips) gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mips ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  }
  // The canvas is made, and its program readied to one side, while the pictures are on their way. A computer with no graphics card
  // would draw the city in jerks, so it is shown the finished picture.
  function open() {
    cv = d.createElement('canvas'); cv.className = 'dawn__draw'; cv.setAttribute('aria-hidden', 'true');
    gl = cv.getContext('webgl2', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance', failIfMajorPerformanceCaveat: !asked }); if (!gl) return false;
    var by = String(gl.getParameter(gl.RENDERER)), x = /^WebKit/.test(by) && gl.getExtension('WEBGL_debug_renderer_info'); if (x) by = String(gl.getParameter(x.UNMASKED_RENDERER_WEBGL));
    if (!asked && /swiftshader|llvmpipe|softpipe|software|basic render/i.test(by)) return false;
    pr = gl.createProgram(); gl.attachShader(pr, shader(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, shader(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr); return true;
  }
  function linked() {
    var x = gl.getExtension('KHR_parallel_shader_compile');
    return new Promise(function (ok) { (function look() { if (!x || dead || gl.getProgramParameter(pr, x.COMPLETION_STATUS_KHR)) ok(); else w.setTimeout(look, 16); }()); });
  }
  function start(imgs) {
    if (dead) return;
    if (fine && gl.getParameter(gl.MAX_TEXTURE_SIZE) < imgs[0].naturalHeight) { fine = false; begin(); return; }
    if (gl.getParameter(gl.MAX_TEXTURE_SIZE) < Math.max(imgs[0].naturalHeight, imgs[1].naturalHeight)) { settle(); return; }
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { if (w.console) w.console.warn(gl.getProgramInfoLog(pr)); settle(); return; }
    gl.useProgram(pr); ['R', 'P', 'Fo', 'Hb', 'L', 'G', 'W', 'S', 'T', 'A', 'B', 'Pa', 'Pz', 'Pf', 'Pu', 'Pc', 'Ro', 'Rh', 'Bs', 'Tp'].forEach(function (k) { U[k] = gl.getUniformLocation(pr, k); });
    gl.bindVertexArray(gl.createVertexArray()); texture(0, imgs[0], true); texture(1, imgs[1], false); gl.uniform1i(U.A, 0); gl.uniform1i(U.B, 1);
    var m = frame().m, s = M.soft; gl.uniform4f(U.Pa, m.w, m.h, m.pad, imgs[0].naturalHeight); gl.uniform3f(U.Pc, m.rows, m.hp, imgs[0].naturalWidth); gl.uniform4f(U.Pz, M.K, M.top, M.top - M.bot, M.sky); gl.uniform2f(U.Pf, M.full, M.full - M.bot); gl.uniform3f(U.Pu, m.u0, m.u1, M.cz);
    gl.uniform4f(U.Ro, s.y[0], s.y[1], s.y[2], s.y[3]); gl.uniform4f(U.Rh, s.h[0], s.h[1], s.h[2], s.h[3]); gl.uniform3f(U.Bs, s.m[0], s.m[1], imgs[1].naturalHeight); gl.uniform4f(U.Tp, M.tp[0], M.tp[1], M.tp[2], M.tp[3]);
    view.appendChild(cv); cv.addEventListener('webglcontextlost', function (e) { e.preventDefault(); settle(); });
    size(); clock = at ? +at[1] / 1000 : (first ? 0 : END); paint(clock); ready = true; cv.classList.add('is-on'); root.classList.add('dawn-drawn');
    if (at) return;
    if ('ResizeObserver' in w) new w.ResizeObserver(function () { if (!dead) { size(); if (!raf) paint(clock); } }).observe(view);
    if ('IntersectionObserver' in w) new w.IntersectionObserver(function (es) { seen = es[es.length - 1].isIntersecting; if (seen) wake(); }).observe(view);
    d.addEventListener('visibilitychange', wake);
    w.addEventListener('pageshow', function (e) { if (e.persisted && !dead) { paint(clock); wake(); } });     // on the way back to a page the browser kept, the drawing is laid down again
    if (first) ['pointerdown', 'keydown', 'wheel', 'touchmove'].forEach(function (k) { w.addEventListener(k, hurry, { passive: true, once: true }); });
    if (w.matchMedia('(hover: hover) and (pointer: fine)').matches) w.addEventListener('pointermove', function (e) { gx = e.clientX / w.innerWidth * 2 - 1; gy = 1 - e.clientY / w.innerHeight * 2; idle = 0; wake(); }, { passive: true });
    wake();
  }
  function begin() {
    if (!cv && !open()) { settle(); return; }
    var late = first ? w.setTimeout(settle, 4500) : 0, k = phone.matches ? 'tall' : (fine ? 'fine' : 'wide');
    Promise.all([load(from + 'dawn-' + k + M.ext), load(from + 'dawn-soft' + M.ext), linked()]).then(function (i) { w.clearTimeout(late); start(i); }, settle);
  }
  // A wide screen with fine dots is sent the finer set of pictures, unless its owner has asked to save data.
  fine = !phone.matches && Math.max(w.innerWidth, 1) * (w.devicePixelRatio || 1) > 2500 && !(w.navigator.connection && w.navigator.connection.saveData);
  // On a return in the same visit the finished picture is already there, and the drawing joins it once the page is quiet.
  if (first || at) begin(); else w.addEventListener('load', function () { (w.requestIdleCallback || w.setTimeout)(begin); });
}());
