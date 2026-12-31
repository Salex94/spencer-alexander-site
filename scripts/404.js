/* Spencer Alexander Lawyers: only on the page for an address that is not there. */
"use strict";
// An address typed with a trailing slash, such as /family-law/, lands here, because the site is served from plain files. Send it to
// the same address without the slash
(function () {
  var p = location.pathname;
  if (p.length > 1 && p.charAt(p.length - 1) === "/") location.replace(p.replace(/\/+$/, "").replace(/^\/*/, "/") + location.search + location.hash);
}());
