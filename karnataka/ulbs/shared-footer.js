/* City Latte — shared footer.
   Every City Latte dashboard invokes this with:
   <script src="shared-footer.js" data-sources="<strong>Data sources:</strong> ..."> (closing tag omitted here)
   Edit THIS file once to change the about/verify/generated text on every page.
   Corporation-specific source lines stay in each page's data-sources attribute. */
(function () {
  var el = document.currentScript || (function () {
    var t = document.getElementsByTagName('script');
    return t[t.length - 1];
  })();
  var src = el ? el.getAttribute('data-sources') : '';
  var logo = (el && el.src ? el.src.replace(/[^/]*$/,'') : '../../') + '../../logos/citylatte.png';
  var html = '<footer class="footer"><div style="display:flex;align-items:flex-start;gap:24px;">';
  html += '<div style="flex:1;min-width:0;">';
  if (src) {
    html += src + '<br><br>';
  }
  html += '<p>City Latte is an AI-powered research project to aid governance and administration at the urban local body level in India. It draws data from budget speeches, official budget books, and statutory publications of city corporations and municipalities. The goal of the project is to enable rapid familiarity with a city&rsquo;s budget priorities (for citizens and officials alike) and to provide persistence across administrations in pursuing development goals.</p>';
  html += '<p style="margin-top:8px;font-size:11px;opacity:0.7;">Verify before official use &middot; Part of the City Latte urban governance dashboard suite</p>';
  html += '</div>';
  html += '<img src="' + logo + '" alt="City Latte" style="height:72px;width:auto;flex-shrink:0;margin-top:4px;">';
  html += '</div></footer>';
  document.write(html);
})();
