/* Re Gen — shared footer for region (bioregion) pages.
   Every region page invokes this with:
   <script src="shared-footer-region.js" data-sources="<strong>Sources:</strong> ..."> (closing tag omitted here)
   Edit THIS file once to change the about/verify text on every region page. */
(function () {
  var el = document.currentScript || (function () {
    var t = document.getElementsByTagName('script');
    return t[t.length - 1];
  })();
  var src = el ? el.getAttribute('data-sources') : '';
  var logo = (function(){var s=el?(el.getAttribute('src')||''):'';var b=s.replace(/shared-footer-region\.js.*$/,'');return b+'logos/regen-mark.svg';})();
  var html = '<footer class="footer"><div style="display:flex;align-items:flex-start;gap:24px;">';
  html += '<div style="flex:1;min-width:0;">';
  if (src) {
    html += src + '<br><br>';
  }
  html += '<p>Re Gen is an AI-powered research project to aid governance and administration at the level of a bioregion in India &mdash; a set of districts that share a landscape, a river system or an economy. It draws data from a number of public sources &mdash; the Census, state Economic Surveys and district income estimates, Human Development Reports, NITI Aayog reports, forest and wildlife department records, and other official publications. The goal of the project is to enable rapid familiarity with a region&rsquo;s development agenda (for citizens and officials alike), to read nature and economy together at the scale at which they actually operate, and to provide persistence across administrations in pursuing development goals.</p>';
  html += '<p style="margin-top:8px;font-size:11px;opacity:0.7;">Verify before official use &middot; Part of the Re Gen suite</p>';
  html += '</div>';
  html += '<img src="' + logo + '" alt="Re Gen" style="height:72px;width:auto;flex-shrink:0;margin-top:4px;">';
  html += '</div></footer>';
  document.write(html);
})();
