/* City Latte — shared footer.
   Every city hub invokes this with:
   <script src="shared-footer-city.js" data-sources="<strong>Data sources:</strong> ..."> (closing tag omitted here)
   Edit THIS file once to change the about/verify text on every city page.
   City-specific source lines stay in each page's data-sources attribute. */
(function () {
  var el = document.currentScript || (function () {
    var t = document.getElementsByTagName('script');
    return t[t.length - 1];
  })();
  var src = el ? el.getAttribute('data-sources') : '';
  var base = (function(){var s=el?(el.getAttribute('src')||''):'';return s.replace(/shared-footer-city\.js.*$/,'');})();
  var logo = base + 'logos/city-latte-mark-2026.png';
  var home = base + 'index.html';   /* the City Latte landing page, one level up from the city folder */
  var html = '<footer class="footer"><div style="display:flex;align-items:flex-start;gap:12px;">';
  html += '<div style="flex:1;min-width:0;">';
  if (src) {
    html += src + '<br><br>';
  }
  html += '<style>.footer a{font-family:inherit;font-size:inherit;color:inherit;border:0;border-radius:0;padding:0;background:none;text-decoration:none;border-bottom:1px solid rgba(176,85,41,.45)}.footer a:hover{border-bottom-color:#b05529}</style>';
  html += '<p><a href="' + home + '">City Latte</a> is an AI-powered research project to aid governance and administration at the city level in India. It draws data from a number of public sources &mdash; the Census, the corporation&rsquo;s own budgets and asset records, ward and zone notifications, reports of various state and Central commissions, statutory publications including Budgets, and other official records. The goal of the project is to enable rapid familiarity with a city&rsquo;s development agenda (for citizens and officials alike) and to provide persistence across administrations in pursuing development goals.</p>';
  html += '</div>';
  html += '<img src="' + logo + '" alt="City Latte" style="height:72px;width:auto;flex-shrink:0;margin-top:-12px;mix-blend-mode:multiply;">';
  html += '</div></footer>';
  document.write(html);
})();
