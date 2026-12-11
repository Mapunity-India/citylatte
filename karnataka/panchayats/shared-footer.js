/* Gram Kaapi — shared footer.
   Every Gram Kaapi dashboard invokes this with:
   <script src="shared-footer.js" data-sources="<strong>Data sources:</strong> ..."></script>
   Edit THIS file once to change the about/verify/generated text on every page. */
(function () {
  var el = document.currentScript || (function () {
    var t = document.getElementsByTagName('script');
    return t[t.length - 1];
  })();
  var src = el ? el.getAttribute('data-sources') : '';
  var logo = '../../logos/gramkaapi.png';
  var html = '<footer class="footer"><div style="display:flex;align-items:flex-start;gap:24px;">';
  html += '<div style="flex:1;min-width:0;">';
  if (src) {
    html += src + '<br><br>';
  }
  html += '<p>Gram Kaapi is an AI-powered research project to aid governance and administration at the rural local body level in India. It draws data from Zilla, Taluk and Gram Panchayat action plans, Link Book documents of the state budget, and statutory publications of panchayat raj institutions. The goal of the project is to enable rapid familiarity with a district panchayat\u2019s funds and works (for citizens and officials alike) and to provide persistence across administrations in pursuing development goals.</p>';
  html += '<p style="margin-top:8px;font-size:11px;opacity:0.7;">Verify before official use · Part of the Gram Kaapi rural governance dashboard suite</p>';
  html += '</div>';
  html += '<img src="' + logo + '" alt="Gram Kaapi" style="height:72px;width:auto;flex-shrink:0;margin-top:4px;">';
  html += '</div></footer>';
  document.write(html);
})();
