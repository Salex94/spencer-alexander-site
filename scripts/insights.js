/* Spencer Alexander Lawyers: the articles page alone. */
"use strict";
// The articles page: a search, the practice areas and Show more. The area a visitor chose is kept in the address, so the page
// comes back as it was left. The words typed are kept with the page and never in the address, because an address stays in the
// browsing history and a person may be typing about someone at home. The grid is complete without any of it.
(function () {
  var filters = document.querySelector("[data-filters]"), grid = document.querySelector("[data-insights-grid]");
  var more = document.querySelector("[data-load-more]"), find = document.getElementById("find"), told = document.querySelector(".find__count");
  if (!filters || !grid || !find || !told) return;
  grid.classList.add("is-short");      // only now is the list cut short, because Show more works from here on
  var cards = Array.prototype.slice.call(grid.querySelectorAll(".post-card")), was = new URLSearchParams(location.search);
  // The newest article stands above the grid, so it joins the grid whenever a visitor searches or chooses an area
  var top = document.querySelector(".featured"), lead = null, head = document.querySelector(".section-head--filters");
  if (top && cards.length) {
    lead = cards[0].cloneNode(true);
    lead.classList.remove("reveal", "is-inview"); lead.style.transitionDelay = "";      // the copy is made after the blocks that settle into place are marked, so it would wait for ever
    [["picture", "picture"], [".post-cat", ".post-cat"], [".post-card__title", ".featured__title"], [".post-card__excerpt", ".featured__excerpt"], [".post-card__meta", ".post-meta"]].forEach(function (p) {
      var to = lead.querySelector(p[0]), from = top.querySelector(p[1]);
      if (to && from) to.innerHTML = from.innerHTML;
    });
    ["data-first", "data-words"].forEach(function (a) { lead.querySelector(".post-card__body").setAttribute(a, top.querySelector(".featured__body").getAttribute(a) || ""); });
    lead.querySelector(".post-card__meta").insertAdjacentHTML("afterbegin", '<span class="post-card__area">' + top.querySelector(".post-cat").innerHTML + '<span class="dot"> \u00b7 </span></span>');
  }

  // What a visitor types is read the way people speak. The words clients use for a subject stand on the card of the article
  // about it, in data-words, and the few it should come first for in data-first, so a new article brings its own.
  var little = " a an and are as at be been by can could do does for from had has have how i if in is it me my of on or our should that the their them they to was what when where which who whom whose why with would you your lawyer lawyers solicitor solicitors about all did co get gets got getting he her him he his just new out over she so step still up us we non not no never wont cant dont didnt doesnt hasnt havent isnt wasnt im ive id theyre theres hes shes strange stranger fiance bf gf uncle aunt cousin flatmate housemate stepdad stepfather stepmum stepmother away need needs want wants wanted treat treats treated help please advice someone something somebody anyone any see seen today legal law legally keeps coming goes going go went now after before then than there here this these those but because back also only really very many more some too under into off down through between while without vs am were done doing make made says said say tell told asking ask question happens happen happened best good right rights way thing things give gives gave given let lets take takes long lose losing every second other talking one against alone melbourne victoria box hill australia australian ";
  var plain = function (t) { return " " + t.toLowerCase().replace(/['\u2019]/g, "").replace(/[^a-z0-9]+/g, " ") + " "; };
  // The part a word shares with its other forms, so hits and hitting are read as hit, and refused and refusing as refuse
  var root = function (w) {
    if (w.length < 4 || w === "parenting" || w === "police") return w;
    w = /ie[sd]$/.test(w) ? (w.length > 4 ? w.slice(0, -3) + "y" : w.slice(0, -1)) : /[^sui]s$/.test(w) ? w.slice(0, -1) : w;
    var cut = w.replace(/(?:ing|ed)$/, "");
    if (cut !== w && cut.length > 2 && !/eed$/.test(w) && /[aeiouy]/.test(cut)) w = /([bdgmnprt])\1$/.test(cut) ? cut.slice(0, -1) : cut;
    return w.length > 4 ? w.replace(/e$/, "") : w;
  };
  var word = function (w) { return { w: w, r: root(w) }; };
  var words = function (t) { return plain(t || "").split(" ").filter(Boolean).map(word); };
  var like = function (q, k) { return q.w === k.w || q.r === k.r || ((q.open || q.w.length > 4) && k.w.indexOf(q.w) === 0) || (k.r.length > 4 && q.w.indexOf(k.r) === 0); };
  var within = function (q, all) { return all.some(function (k) { return like(q, k); }); };
  // A word of danger, or one that shows it is about something else, must be whole, so that contract never reads as control
  var same = function (q, all) { return all.some(function (k) { return q.w === k.w || (!q.open && q.r === k.r); }); };
  // Someone close to the person typing
  var close = / (?:he|she|hes|shes|exs?|husband|hubby|wife|missus|partner|boyfriend|girlfriend|bf|gf|fiance|stepdad|stepfather|flatmate|housemate|roommate) | (?:father|dad|mother|mum|brother|sister|son|daughter|uncle|aunt|cousin|nephew|niece|in law|neighbou?r) (?:\w+ ){1,6}?(?:me|us|my|our|the kids|the children) /;
  // Phrases that mean one thing. In will he the first word is a verb and never a document, and hit me is violence whoever did it.
  var said = [
    [/ will (?=(?:it|i|he|she|they|we|you|be|not|this|that|a|an|my|the|our|his|her|their|there|police|court|child|children|kids|people|someone|anyone|have|take|kill|hurt|get|go|cost|happen|lose) )/, " "],
    [/ (he|she|it|they|we|you|i|who|what|when|where|how|why|which|long|much|that|ex|husband|wife|partner|boyfriend|girlfriend|brother|sister|nobody|someone|everyone|court|police|judge|children|kids|child|son|daughter) will /, function (all, who) { return " " + who + " "; }],
    // A bill, a claim and a letter also hit and threaten, and a police check is only a check
    [/ hit (?:me |us )?with (?:an? |the )?(?:\w+ ){0,2}?(?=lawsuit|bill|claim|demand|invoice|fine|costs?|fees?|tax|notice)/, " "],
    [/ (?:hit and run|(?:hit|knocked over|run over) by a (?=car|truck|bus|van)) ?/, " accident "],
    [/ (?:threatening|threatened|threatens|threaten|threats?)(?: me| us)?(?: with| of| to take (?:me|us) to)? (?=legal|court|letter|to sue|solicitor)| letter threatening | police (?=check)/, " letter "],
    // What one person does to another at home is read before the rest, because whoever types it may type only once
    [/ (?:he|she|husband|wife|ex|spouse|boyfriend|girlfriend) (?:has |just )?(?:locked|kicked|threw|thrown) me out /, " violence separated "],
    [/ (?:hits?|hitting|beats?|beaten|beating|punch(?:ed|es|ing)?|kick(?:ed|s|ing)?|chok(?:e[ds]?|ing)|strangl(?:e[ds]?|ing)|slap(?:ped|s|ping)?|bash(?:ed|es|ing)?|smack(?:ed|s)?|scratch(?:ed|es)?|grab(?:bed|s|bing)?|shov(?:e[ds]?|ing)|push(?:ed|es|ing)?|hurt(?:s|ing)?|rap(?:e[ds]?|ing)|grop(?:e[ds]?|ing)|touch(?:ed|es|ing)?|molest(?:ed|s|ing)?|kill(?:ed|s|ing)?|stab(?:bed|s|bing)?|burn(?:t|ed|s)?|bit|bites?|threw|lock(?:s|ed)?|follow(?:ed|s|ing)?|chas(?:e[ds]?|ing)|sh(?:ook|akes?|aking)|bel(?:t|ts|ted)|smother(?:ed|s)?|drug(?:ged|s)) (?:(?:me|us) (?!out |into |to it )|(?:my|our|the|his|her) (?=kids?|children|child|son|daughter|baby|mum|mother|sister|dog|cat|pets?|animals?))/, " assaulted "],
    [/ (?:broke|broken|fractured|twist(?:ed|s)|pull(?:ed|s)|grab(?:bed|s)|squeez(?:ed|es)|bit|bruised|scratched|slapped|punched|hit) my (?=arm|nose|jaw|rib|finger|hand|leg|wrist|hair|face|neck|throat|head|eye|mouth|teeth|shoulder)/, " assaulted "],
    [/ (?:hit|beaten|punched|kicked|slapped|bashed|choked|strangled|grabbed|pushed|bitten|burnt|locked in) by (?:my|his|her|our|the) /, " assaulted "],
    [/ (?:hands?|arms?|knife|gun|pillow) (?:around|round|on|over|to|against|at) my (?=neck|throat|mouth|face|head)| by (?:the|my) (?:throat|neck|hair|arm|wrists?) | hands off me | stop when i (?:say|said) (?:no|stop) /, " assaulted "],
    [/ (?:swings?|swung|lash(?:es|ed)(?: out)?|lung(?:es|ed)|came|comes|went|goes|flew|chuck(?:s|ed)|hurl(?:s|ed)|dr(?:ove|ives)|point(?:s|ed)|aim(?:s|ed)) (?:\w+ ){0,3}?(?:at|for) (?:me|us|my (?:kids|son|daughter|mum)) /, " assaulted "],
    [/ (?:pin(?:s|ned)|held|holds|knock(?:s|ed)|tie[sd]|drag(?:s|ged)|threw|throws|pushe[sd]|put|st(?:ood|ands|anding)) (?:me |us )?(?:down|over me|out of|across|along|over|up against|against|up against the wall|by the|to the|in (?:the )?hospital) /, " assaulted "],
    [/ (?:forc(?:e[sd]?|ing)|makes?|made|making|taking) me (?:\w+ ){0,3}?(?:to |into )?(?:marry|marriage) | forced marriage | marks on (?:them|him|her|me|my) | (?:scard|skared|scaird) /, " assaulted "],
    [/ (?:forc(?:e[sd]?|ing)|makes?|made) me (?:to |into )?(?:have |having )?sex | forc(?:e[sd]?|ing) (?:himself|herself|themselves) on /, " assaulted "],
    [/ (?:shouts?|shouting|yells?|yelling|screams?|screaming|swears?|swearing|spits?|spitting|spat|(?:throws?|threw|throwing)(?: \w+){1,3}) (?:at|on|in) (?:me|us|my face|(?:the|my|our) (?:kids|children|baby)) /, " assaulted "],
    [/ (?:breaks?|broke|breaking|smash(?:ed|es|ing)?|punch(?:ed|es|ing)?|kick(?:ed|s|ing)?|throws?|threw|throwing|trash(?:ed|es)?|wreck(?:ed|s)?|damaged|destroy(?:ed|s)?|burnt?|cut up|ripped|slash(?:ed|es)|busted|set fire to|setting fire to) (?:up |down |in )?(?:my |our |the |a |his )?(?:holes? in (?:the |my |our )?)?(?=things|stuff|wall|door|window|phone|tv|clothes|furniture|plates|belongings|house|car |laptop|computer|glasses|tyres|front door|photos)/, " violence "],
    [/ (?:broke|breaks|broken|breaking|barged|hacked|hacks) (?:into |in to )?(?:my|our) (?=house|home|flat|unit|apartment|place|room|car|phone|email|facebook|accounts?)/, " violence "],
    [/ (?:keeps|keep|always|constantly|wont stop|stop) (?:texting|calling|ringing|messaging|emailing|contacting|coming|turning up|showing up|driving past|following|sending|watching|asking where) /, " stalking "],
    [/ (?:shows?|showed|showing|turns?|turned|turning|comes?|came|coming)(?: up)?(?: drunk| angry| unannounced| uninvited)? (?:(?:at|to|outside) (?:my|our) (?:work|house|home|door|place|school)|near (?:me|us|(?:the|my|our) (?:kids|children|house))) /, " stalking "],
    [/ (?:wait(?:s|ing|ed)?|park(?:s|ed|ing)?|sit(?:s|ting)?|hang(?:s|ing)|stand(?:s|ing)|lurk(?:s|ing)) (?:\w+ ){0,3}?outside (?=my|our|the (?:house|school))/, " stalking "],
    [/ (?:watch(?:es|ing|ed)?|spy(?:ing)?|spies|track(?:s|ed|ing)?|film(?:s|ed|ing)?|follow(?:s|ed|ing)?) (?:on )?(?:me |us |my (?=house|home|phone|kids|children|car|every)|our (?=house|home)|the (?=house|kids))/, " stalking "],
    [/ (?:cameras?|tracker|gps|airtag|spyware) (?:on|in|inside|around|outside) (?:my|our|the (?=house|home|car|bedroom|bathroom)) ?| (?:drives?|drove|driving|walks|walked) past (?:me|my|our) /, " stalking "],
    [/ (?:found|find|finds|finding|knows?|checks?|checking|asks?|asking) (?:out |me )?where (?:i|we|ive) (?=live|work|am|go|was|have been|been|moved)| checks? (?:the |my )?(?:kms?|odometer|mileage|receipts) /, " stalking "],
    [/ (?:naked|nude|intimate|sexual|private) (?:photos?|pics?|pictures?|images?|videos?) | (?:shar(?:e[ds]?|ing)|sen(?:d|ds|t|ding)|post(?:s|ed|ing)?|leak(?:s|ed|ing)?) my (?=photos|pictures|pics|nudes|videos)| (?:photos?|pics?|pictures?|videos?) of me | black eye | (?:his|her) fists? /, " assaulted "],
    [/ leave (?:me|us|her|him) alone | i know its (?:him|her) | (?:horrible|nasty|abusive|vile|disgusting|creepy|threatening) (?:messages?|texts?|emails?|calls?|voicemails?) | sen(?:t|ds|ding) (?:someone|people|(?:his|her) (?:mates?|friends?|brothers?|family)) (?:to|round|around|over) /, " stalking "],
    [/ (?:wont|will not|doesnt|does not|didnt|never|not) let (?:me|us) (?:leave|out|go|work|sleep|eat|drive|call|study|see (?:my |any |the |a )?(?:family|friends?|anyone|mum|mother|parents|sister|brother|doctor)|(?:have|use|spend|get) (?:any |a |my |the |own |bank )*(?:money|phone|car|friends|job|card|account|keys|medication)|(?:talk|speak) to (?:my |our )?(?:family|friends?|anyone|anybody|people|mum|mother|parents|sister|brother|doctor)) /, " coercive "],
    [/ (?:prove|proove) (?:to him |to her )?where i | i have to ask (?:before|him|her|permission|to|if) | my (?:pay|wages|salary|pension|money) (?:goes|gets paid|is paid|went|has to go) (?:in)?to (?:his|her) | (?:ran up|racked up|took out) (?:\w+ ){1,4}?in my name | (?:in|into) a home if i | so (?:that )?i (?:cant|cannot|couldnt) (?:leave|get out|get away|go|call|contact|drive|see|work|sleep) | on eggshells | (?:im|i am) not allowed (?!to see (?:my |the |our )?(?:kids|children|child|son|daughter))| (?:makes?|made|making) me (?:ask|beg|account for|show him|show her|hand over|quit) | forc(?:e[sd]?|ing) me to | (?:gives?|giving|leaves?) (?:me|us) (?:with )?no money /, " coercive "],
    [/ (?:takes?|took|taking|hides?|hid|hiding|stole|keeps|kept|has|holds|controls?|cut up|wont give me|wont give) (?:all )?(?:of )?my (?:\w+ and )?(?:phone|keys|passport|medication|medicine|insulin|inhaler|pills|tablets|hearing aids?|glasses|wheelchair|licence|pay|wages|bank cards?|cards?) | takes? all (?:of )?my money /, " coercive "],
    [/ (?:checks?|checking|goes through|going through|went through|reads?|reading|monitors?|monitoring|can see) (?:all )?(?:of )?my (?=phone|messages|emails?|texts|bag|purse|wallet|things|computer|mail|location|bank|facebook|every )| from (?:a |his |her )?(?:fake|blocked|private|unknown) (?:accounts?|numbers?|profiles?) /, " coercive "],
    [/ (?:he|she|husband|wife|partner|ex|boyfriend|girlfriend) (?:has )?(?:controls?|controlled) | controls (?:me|us|everything|my (?:money|life)|what i|who i|where i) | controlling (?=husband|wife|partner|ex|boyfriend|girlfriend|man|woman|behaviou?r|relationship|father|dad|mother|mum|me|my|parent)| (?:he|she|hes|shes|is|very|so|too|being) controlling /, " coercive "],
    [/ ask(?:ing)? (?:him|her|my (?:husband|wife|partner)) for (?:money|permission|everything) | (?:puts?|putting) me down | (?:calls?|calling|called) me (?:names|stupid|crazy|fat|useless|worthless|ugly) | (?:im|i am) (?:worthless|useless|crazy|stupid|ugly|fat|mental|a prisoner)| prisoner in | isolat(?:e[ds]?|ing) (?:me|us) /, " coercive "],
    [/ (?:id|ill|i would|i will|make me) regret | (?:he|she|hell|shell|ex) (?:says? |said )?(?:he |she |hell |shell )?(?:will |can |might |going to |gonna )?(?:find|hunt|come for|come after|coming for|coming after) (?:me|us) | make sure i never see | (?:ill|i will|id|i would) never see (?:my|the|our) (?=kids|children|child|son|daughter)/, " threatening "],
    [/ (?:not|dont feel|do not feel|never|isnt|no longer) safe | might come back | safe (?:to|for me to) (?=call|email|text|contact|leave|go )/, " unsafe "],
    [/ (?:somewhere|anywhere) safe | safe (?:house|place|home|accommodation|room|way) | (?:womens?|crisis|emergency) (?:shelter|housing|accommodation) | (?:leave|leaving|get out|escape) (?:him |her |home |the house )?safely | nowhere (?:else )?to (?:go|stay|sleep) | (?:im|i am|we are|were|ive been|been) hiding (?!money|assets|cash|income) | where can (?:i|we) (?:go|stay|sleep) (?:tonight|now|safely|with (?:my|the) (?:kids|children)) /, " refuge "],
    [/ (?:get|getting|got) (?:out|away) (?:tonight|now|safely|of here) | (?:ran|run|running|escaped?|escaping|get|getting|got|flee|fled|hiding|hide|away) (?:away )?from (?:him|her|them|(?:my |the )?(?:husband|wife|partner|ex|boyfriend|girlfriend)) | (?:i|we|ive|weve) (?:just |have )?(?:ran away|fled|escaped) /, " refuge "],
    [/ (?:keep|get|stop) (?:my |the )?(?:ex|husband|wife|partner|boyfriend|girlfriend|him|her) (?:away|(?:from )?(?:contacting|calling|messaging|texting|coming|following|harassing|bothering|abusing|hurting|hitting|threatening)) /, " intervention "],
    [/ (?:dont|do not) want (?:him|her|my (?:ex|husband|wife|partner)) (?:near|around|anywhere near) /, " unsafe "],
    [/ (?:make|get|getting|want|force|forcing) (?:him|her|my (?:husband|wife|partner|ex|boyfriend|girlfriend)) (?:to leave|leave|out) /, " unsafe separated "],
    [/ restraining (?:orders? )?| protection (?:orders? |(?=from (?:my|him|her)))| need protection | protect (?:me|us|(?:my|the) (?:kids|children)) from (?=my|him|her|the|their)| (?:drop|withdraw|cancel|remove|lift) (?:the |my |this )?(?:order|ivo|avo) | order (?:dropped|withdrawn|cancelled|removed|lifted) | (?:if|when) (?:theres|there is|he has|she has|i have) an order | face (?:him|her) in court | exclusion (?:order|from|condition) /, " intervention "],
    [/ orders? (?:out )?against (?:me|my|him|her|us) /, " violence "],
    [/ (?:scared|afraid|frightened|terrified|worried|fear) (?:of|about) (?=losing|probate|court|going to court|paying|the cost|being sued|(?:the |my )?(?:divorce|will) )/, " "],
    [/ (?:wont|refuses to|refusing to|refused to|didnt|not|hasnt|never) (?:give|given|gave|bring|brought|hand|return|returned|send|sent)(?: me| us)?(?: back)?(?: the| my| our| his| her)? (?=kids|children|child|son|daughter|baby)/, " withheld "],
    [/ (?:left|leaves|leaving|moved|gone|ran away|disappeared) with (?:the |my |our |his |her )?(?=kids|children|child|son|daughter|baby)/, " withheld "],
    [/ (?:left|leaving|walked out on) (?:me|us) (?=for |after |with |$)|^ (?:my |the )?(?:husband|wife|partner|boyfriend|girlfriend|spouse) (?:has |just |is )*(?:left|leaving)(?: me| us)? $/, " separated "],
    [/ (?:leave|leaving|left|want out of) (?:my |our |the )?(?=husband|wife|spouse|marriage|relationship)/, " separated "],
    [/ (?:break|broke|broken|breaking|split|splitting) up /, " separated "],
    [/ before (?:we|i) (?:met|got together|moved in together) /, " property separated "],
    [/ (?:cheat(?:s|ed|ing)?|cheater|affair|unfaithful|infidelity) /, " separated divorce "],
    [/ chang(?:e|ed|ing) (?:the |my |our )?locks? /, function (all, at, text) { return / (?:landlord|tenant|lease|shop|business|company|premises|office|director|shareholder) /.test(text) ? " locks " : " locks separated "; }],
    [/ (?:changed|altered|rewrote) (?:his|her|their|the) will /, " changed contesting will "],
    [/ (?:not|never) (?:named |mentioned |included )?in (?:the |my |his |her |our |mums |dads |fathers |mothers )*will /, " left will "],
    [/ (?:no|without|without a|never (?:made|had|left|did|wrote) a|(?:didnt|did not) (?:leave|have|make) a|hasnt got a|has no) will /, " intestate "],
    [/ passed(?: away| on)? (?!out )/, " died "],
    [/ (?:father|dad|mother|mum|parent|parental)s? rights /, " custody "],
    [/ (?:(?:shared|equal|joint|full|sole) (?:care|custody|parenting)|(?:co )?parenting) /, " custody "],
    [/ second (?:marriage|husband|wife|spouse|family) /, " remarried "],
    [/ (?:sell|selling|sold|buy|buying) (?:my|our) (?:whole |entire )?(?:business|company) /, " vendor goodwill "],
    [/ succession plan(?:s|ning)? /, " succession "],
    [/ (?:pass|hand|giv|leav|transferr?)(?:e|ing)? (?:\w+ ){0,3}?(?:business|company|farm|practice) (?:\w+ ){0,2}?to (?:my |our )?(?:son|daughter|sons|daughters|kids|children|child|family|manager) /, " succession "],
    [/ pre nup(?:s|tial)? /, " prenup "],
    [/ (?:moving|move|moved|moves) in(?: with me| with us| together)? /, " defacto prenup "],
    [/ de ?facto /, " defacto "],
    [/ (?:no|without|without a|never made a) (?:enduring )?powers? of attorney /, " guardianship "],
    [/ powers? of attorney /, " attorney "],
    [/ (?:family|domestic) violence /, " violence "],
    [/ family trusts? /, " trust "],
    [/ estate plan(?:s|ning)? /, " will "],
    [/ make good /, " makegood "],
    [/ w(?:ou|i)nd(?:ing)? up /, " winding "],
    [/ (?:going|go|get|getting|start|starting|set up|setting up) (?:into |in |a |up )*(?:business|company) with /, " shareholders company start "],
    [/ (?:owner|owned|owners) /, " owner "],
    [/ how much /, " cost "],
    [/ (?:cant|cannot) afford to live /, " maintenance "],
    [/ (?:cant|cannot|unable to|struggling to) (?:pay|afford) /, " insolvent pay "],
    [/ (?:wont|refuses to|refusing to|refused to|hasnt|havent|has not|have not|didnt|not|never|not been|get|getting) (?:pay|paid|paying)(?: me| us)?(?: back)? /, " unpaid "]
  ];
  var pool = (lead ? [lead] : []).concat(cards).map(function (c) {
    var body = c.querySelector(".post-card__body"), area = c.querySelector(".post-cat").textContent.replace(/\s+/g, " ").trim();
    return { card: c, area: area, page: c.querySelector("a").getAttribute("href").replace("/insight-", ""), first: words(body.getAttribute("data-first")),
      title: words(c.querySelector(".post-card__title").textContent), words: words(body.getAttribute("data-words")), rest: words(c.querySelector(".post-card__excerpt").textContent + " " + area) };
  });
  // The lines beneath the search: one for a person who may be in danger, which also brings its article to the top, one for each
  // checklist, shown after the articles it belongs with, one for a question the FAQ page answers and one for a search that finds nothing
  var lines = Array.prototype.map.call(document.querySelectorAll(".find__also"), function (p) {
    var line = { p: p, words: words(p.getAttribute("data-words")), unless: words(p.getAttribute("data-unless")), quiet: words(p.getAttribute("data-quiet")), first: p.getAttribute("data-article"), after: (p.getAttribute("data-after") || "").split(" ").filter(Boolean) };
    if (line.first) pool.forEach(function (c) { if (c.page === line.first) { c.danger = line; c.words = c.words.concat(line.words); } });
    return line;
  });
  // A long word that is on no card is read as the nearest one that is, so seperation and divorse are understood
  var apart = function (a, b) {
    var before = [], row = [], i, j, next;
    for (j = 0; j <= b.length; j++) row[j] = j;
    for (i = 1; i <= a.length; i++) {
      next = [i];
      for (j = 1; j <= b.length; j++) {
        next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) next[j] = Math.min(next[j], before[j - 2] + 1);
      }
      before = row; row = next;
    }
    return row[b.length];
  };
  var known = function (q) { return pool.some(function (c) { return within(q, c.first) || within(q, c.title) || within(q, c.words) || within(q, c.rest); }); };
  var mend = function (q) {
    if (q.w.length < 6 || known(q)) return q;
    var near = null, least = q.w.length > 9 ? 2.5 : 1.5;
    pool.forEach(function (c) {
      c.first.concat(q.w.length > 6 ? c.title.concat(c.words) : []).forEach(function (k) {
        var gap = k.w.length > 4 && k.w[0] === q.w[0] ? apart(q.w, k.w) : 9;
        if (gap < least) { least = gap; near = k; }
      });
    });
    return near || q;
  };

  var hash = location.hash, asked = { "#commercial-law": "Commercial Law", "#wills-and-estates": "Wills and Estates", "#family-law": "Family Law" }[hash];
  var area = was.get("area") || asked || "all", every = was.has("every");
  if (!Array.prototype.some.call(filters.querySelectorAll("button"), function (b) { return b.getAttribute("data-cat") === area; })) area = "all";
  find.value = (history.state && history.state.find) || was.get("find") || "";
  var rest = null, show = function (rested) {
    var text = plain(find.value);
    said.forEach(function (s) { text = text.replace(s[0], s[1]).replace(s[0], s[1]); });
    var typed = text.split(" ").filter(function (w, i, a) { return w && little.indexOf(" " + w + " ") < 0 && a.indexOf(w) === i; }).map(word);
    // The last word may still be on its way, so it is read by its beginning, and until it has three letters it waits
    var last = typed[typed.length - 1];
    if (last && last.w === plain(find.value).trim().split(" ").pop() && !/\s$/.test(find.value) && !known(last)) {
      if (last.w.length < 3 || little.indexOf(" " + last.w) > -1) typed.pop(); else last.open = true;
    }
    typed = typed.map(mend);
    // Words of danger used about a business, a lease or an estate are not about a person's safety
    var all = words(text), risk = false, about = function (kind) { return lines.some(function (l) { return l.first && all.some(function (q) { return same(q, l[kind]); }); }); };
    var calm = !/ (?:assaulted|husband|wife|exs?|boyfriend|girlfriend) /.test(text) && about("unless");
    // What someone close does, told in words that no article knows, brings the line about danger too, unless it is about a death, an
    // illness or money, and where nothing else is found it brings the article as well
    var odd = close.test(text) && !about("unless") && !about("quiet") ? typed.filter(function (q) { return !known(q); }) : [];
    var care = odd.some(function (q) { return rested || !q.open || q.w.length > 4; });
    // A short last word may still be on its way, so it is read once more when the typing rests
    clearTimeout(rest);
    if (odd.length && !care) rest = setTimeout(function () { show(true); }, 900);
    // An article scores four for a word it comes first for, three for one in its title, two for one of its own words and one for
    // one in its description, and a word that few articles carry counts for more than a word that many do
    pool.forEach(function (c) { c.hits = c.score = 0; });
    typed.forEach(function (q) {
      var will = /^wills?$/.test(q.w), marks = pool.map(function (c) {
        return will && !/Wills/.test(c.area) ? 0 : within(q, c.first) ? 4 : within(q, c.title) ? 3 : within(q, c.words) ? (calm && c.danger && same(q, c.danger.words) ? 1 : 2) : within(q, c.rest) ? 1 : 0;
      });
      var some = marks.filter(Boolean).length;
      pool.forEach(function (c, i) { if (marks[i]) { c.hits++; c.score += marks[i] * Math.log(1 + pool.length / some); } });
      if (!calm) risk = risk || lines.some(function (l) { return l.first && same(q, l.words); });
    });
    var best = 0, most = 0, any = typed.length > 0, chosen = area !== "all" || any, n = 0, n2 = 0, none = !pool.some(function (c) { return c.score; });
    var here = function (c) { return area === "all" || c.area === area; };
    pool.forEach(function (c) { if (here(c)) { best = Math.max(best, c.score); most = Math.max(most, c.hits); } });
    pool.forEach(function (c, i) {
      c.shown = !any || (none ? care && !!c.danger : c.score > 0 && (c.score >= best / 2 || c.hits === most || (risk && !!c.danger)));
      c.order = (risk && c.danger ? -1000 : 0) - c.score + i / 1000;
      if (c.shown && !here(c)) n2++;
      c.shown = c.shown && here(c) && (c.card !== lead || chosen);
      if (c.shown) n++;
    });
    grid.classList.toggle("is-expanded", chosen || every);
    if (more) more.parentNode.hidden = chosen || every;
    if (top) top.hidden = chosen;
    if (head) head.hidden = chosen;
    if (lead && !chosen && lead.parentNode) grid.removeChild(lead);
    var row = pool.filter(function (c) { return c.card !== lead || chosen; }).sort(function (a, b) { return a.order - b.order; });
    row.forEach(function (c) { grid.appendChild(c.card); c.card.classList.toggle("is-hidden", !c.shown); });
    row = row.filter(function (c) { return c.shown; });
    Array.prototype.forEach.call(filters.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-cat") === area ? "true" : "false"); });
    told.textContent = !chosen ? "" : any && most < typed.length && n ? (n === 1 ? "The closest article" : "The " + n + " closest articles") : n ? n + (n === 1 ? " article" : " articles") :
      n2 ? "No article under " + area.replace("&", "and") + " matches those words. Choose All articles to search every area." : "No article matches those words. Try other words, or call (03) 9125 8355.";
    // Every family law page carries the numbers for a person in danger and the Quick exit, and this page is one while family law is chosen or found
    var family = chosen && (area === "Family Law" || (any && row[0] && row[0].area === "Family Law"));
    lines.forEach(function (l) {
      var need = l.first ? risk || care || family : l.after.length ? row.slice(0, 2).some(function (c) { return l.after.indexOf(c.page) > -1; }) : l.words.length ? typed.some(function (q) { return within(q, l.words); }) && !all.some(function (q) { return same(q, l.unless); }) : !n && !n2;
      l.p.hidden = !need || !(any || l.first);
    });
    var u = new URLSearchParams();
    if (area !== "all") u.set("area", area);
    if (every && !chosen) u.set("every", "1");
    try { history.replaceState(find.value ? { find: find.value } : null, "", location.pathname + (u.toString() ? "?" + u : "") + (asked && area !== asked ? "" : hash)); } catch (err) { /* no-op */ }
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
  show(true);
}());
