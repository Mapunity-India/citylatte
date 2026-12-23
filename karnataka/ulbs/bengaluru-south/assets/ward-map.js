/* Ward map — the same map as map.html, opened on one ward.
 *
 * Needs Leaflet, and window.WARD_DATA (assets/wards-data.js).
 *
 *   buildWardMap({ el: '#wardmap', ward: 'RBI Layout', wardNo: 42, city: 'Your City' })
 *   buildWardsOverview({ el: '#wardsmap' })
 *
 * buildWardsOverview draws every ward at once, for the list page: the boundaries,
 * the corporation outline, a click through to each ward's page. It reads the
 * ward-to-page links from the table already on the page, so a ward whose page is
 * named differently from its name still opens the right page.
 *
 * The ward named in `ward` is filled in the accent colour and labelled; its
 * neighbours stay grey; every other layer from the map page is here, so the
 * page can be panned and zoomed anywhere in the corporation.
 */
(function () {
  function ring(r) { return r.map(function (p) { return [p[1], p[0]]; }); }

  function wardBounds(ward) {
    var b = null;
    ward.rings.forEach(function (poly) {
      poly.forEach(function (r) {
        r.forEach(function (p) {
          var lat = p[1], lon = p[0];
          if (!b) b = L.latLngBounds([lat, lon], [lat, lon]);
          else b.extend([lat, lon]);
        });
      });
    });
    return b;
  }

  function dot(colour) {
    return L.divIcon({
      className: 'm-wrap', iconSize: [12, 12], iconAnchor: [6, 6], popupAnchor: [0, -8],
      html: '<span style="display:block;width:12px;height:12px;border-radius:50%;background:' + colour +
            ';border:2px solid #fff;box-shadow:0 0 0 1px rgba(0,0,0,.3);box-sizing:border-box"></span>'
    });
  }

  function points(list, colour) {
    var g = L.layerGroup();
    (list || []).forEach(function (p) {
      L.marker([p[1], p[2]], { icon: dot(colour) }).addTo(g)
        .bindPopup('<b>' + p[0] + '</b><br>' + p[1].toFixed(6) + ', ' + p[2].toFixed(6))
        .bindTooltip(p[0], { direction: 'top', offset: [0, -10] });
    });
    return g;
  }

  window.buildWardMap = function (opts) {
    var el = document.querySelector(opts.el || '#wardmap');
    var data = window.WARD_DATA;
    if (!el || !data || typeof L === 'undefined') return null;

    var map = L.map(el, { scrollWheelZoom: true, zoomControl: true });

    var esriSat = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
      { maxZoom: 19, attribution: 'Tiles &copy; Esri, Maxar, Earthstar Geographics' });
    var esriStreet = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',
      { maxZoom: 19, attribution: 'Tiles &copy; Esri' });
    var osmStreet = L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
      { maxZoom: 19, attribution: '&copy; OpenStreetMap contributors' });

    esriStreet.addTo(map);
    var tileErrors = 0;
    esriStreet.on('tileerror', function () {
      if (++tileErrors === 4 && map.hasLayer(esriStreet)) { map.removeLayer(esriStreet); osmStreet.addTo(map); }
    });

    /* corporation boundary */
    var bnd = L.layerGroup();
    data.boundary.forEach(function (poly) {
      poly.forEach(function (r) {
        L.polygon(ring(r), { color: '#b3212d', weight: 2.5, fill: false, opacity: .9 }).addTo(bnd);
      });
    });

    /* every ward, with the chosen one called out */
    var wards = L.layerGroup();
    var mine = null;
    data.wards.forEach(function (w) {
      var isMine = opts.ward && w.name === opts.ward;
      if (isMine) mine = w;
      w.rings.forEach(function (poly) {
        poly.forEach(function (r) {
          var shape = isMine
            ? L.polygon(ring(r), { color: '#b05529', weight: 3, opacity: 1, fill: true, fillColor: '#b05529', fillOpacity: .10 })
            : L.polygon(ring(r), { color: '#6b6b6b', weight: 1, opacity: .55, fill: true, fillColor: '#6b6b6b', fillOpacity: .05 });
          if (isMine) {
            shape.bindTooltip(w.name + ' &middot; ward ' + (opts.wardNo || ''), { permanent: true, direction: 'center', className: 'wardlabel' });
            shape.bindPopup('<b>' + w.name + '</b><br>Ward ' + (opts.wardNo || '') +
              (opts.city ? ', ' + opts.city : ''));
          } else {
            shape.bindTooltip(w.name, { sticky: true });
          }
          shape.addTo(wards);
        });
      });
    });

    var layers = {
      'Corporation boundary': bnd,
      'Ward boundaries': wards,
      'Lakes': points(data.lakes, '#2d6fb8'),
      'Junctions': points(data.junctions, '#b05529'),
      'Parks': points(data.parks, '#3f7d3a'),
      'Playgrounds': points(data.playgrounds, '#6d28d9'),
      'Public toilets': points(data.toilets, '#0f766e'),
      'Metro': points(data.metro, '#2f6b4f'),
      'Clinics (UPHC)': points(data.clinics_uphc, '#3f7d3a'),
      'Clinics (Namma)': points(data.clinics_namma, '#c2410c'),
      'Air quality': points(data.air, '#d97706')
    };

    bnd.addTo(map);
    wards.addTo(map);

    L.control.layers(
      { 'Satellite (Esri)': esriSat, 'Street map (Esri)': esriStreet, 'Street map (OpenStreetMap)': osmStreet },
      layers,
      { position: 'topright', collapsed: true }
    ).addTo(map);

    function fit() {
      if (mine) map.fitBounds(wardBounds(mine).pad(0.18));
      else if (data.boundary.length) map.fitBounds(L.latLngBounds(ring(data.boundary[0][0])).pad(0.05));
    }

    /* Leaflet measures its container once, when it is constructed. If the row has not been laid
     * out yet — fonts loading, a flex column still resolving — it measures zero and falls back to
     * a world view. So fit, then fit again once the size is known to have settled. */
    fit();
    function refit() { map.invalidateSize(); if (map.getZoom() < 10) fit(); }
    setTimeout(refit, 120);
    setTimeout(refit, 600);
    window.addEventListener('load', refit);
    if (window.ResizeObserver) { new ResizeObserver(function () { map.invalidateSize(); }).observe(el); }

    return { map: map, layers: layers, ward: mine, fit: fit };
  };

  /* Every ward at once, for the wards page: the boundaries as the map page draws
   * them, each one a link to its own page. */
  window.buildWardsOverview = function (opts) {
    var el = document.querySelector(opts.el || '#wardsmap');
    var data = window.WARD_DATA;
    if (!el || !data || typeof L === 'undefined') return null;

    /* the page's own table is the authority on which file a ward lives in */
    var links = {};
    document.querySelectorAll('a[href^="wards/"]').forEach(function (a) {
      var row = a.closest('tr');
      var no = row ? row.querySelector('.wnum') : null;
      links[a.textContent.trim()] = {
        href: a.getAttribute('href'),
        no: no ? no.textContent.trim() : ''
      };
    });

    var map = L.map(el, { scrollWheelZoom: true, zoomControl: true });

    var esriSat = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
      { maxZoom: 19, attribution: 'Tiles &copy; Esri, Maxar, Earthstar Geographics' });
    var esriStreet = L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',
      { maxZoom: 19, attribution: 'Tiles &copy; Esri' });
    var osmStreet = L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',
      { maxZoom: 19, attribution: '&copy; OpenStreetMap contributors' });

    esriStreet.addTo(map);
    var tileErrors = 0;
    esriStreet.on('tileerror', function () {
      if (++tileErrors === 4 && map.hasLayer(esriStreet)) { map.removeLayer(esriStreet); osmStreet.addTo(map); }
    });

    var bnd = L.layerGroup();
    data.boundary.forEach(function (poly) {
      poly.forEach(function (r) {
        L.polygon(ring(r), { color: '#b3212d', weight: 2.5, fill: false, opacity: .9 }).addTo(bnd);
      });
    });

    var wards = L.layerGroup();
    var drawn = 0;
    data.wards.forEach(function (w) {
      var link = links[w.name] || { href: 'wards/' + w.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') + '.html', no: '' };
      w.rings.forEach(function (poly) {
        poly.forEach(function (r) {
          var shape = L.polygon(ring(r), {
            color: '#b05529', weight: 1.4, opacity: .85,
            fill: true, fillColor: '#b05529', fillOpacity: .06
          });
          shape.bindTooltip(w.name, { sticky: true });
          shape.bindPopup('<b>' + w.name + '</b>' + (link.no ? '<br>Ward ' + link.no : '') +
            '<br><a href="' + link.href + '">Open the ward page</a>');
          shape.on('mouseover', function () { shape.setStyle({ fillOpacity: .18, weight: 2.4 }); });
          shape.on('mouseout', function () { shape.setStyle({ fillOpacity: .06, weight: 1.4 }); });
          shape.on('click', function () { window.location.href = link.href; });
          shape.addTo(wards);
          drawn++;
        });
      });
    });

    bnd.addTo(map);
    wards.addTo(map);

    L.control.layers(
      { 'Satellite (Esri)': esriSat, 'Street map (Esri)': esriStreet, 'Street map (OpenStreetMap)': osmStreet },
      { 'Corporation boundary': bnd, 'Ward boundaries': wards },
      { position: 'topright', collapsed: true }
    ).addTo(map);

    function fit() {
      if (data.boundary.length) map.fitBounds(L.latLngBounds(ring(data.boundary[0][0])).pad(0.04));
      else if (drawn) map.fitBounds(L.latLngBounds([]).extend(wards.getBounds ? wards.getBounds() : [[0, 0]]));
    }
    fit();
    function refit() { map.invalidateSize(); if (map.getZoom() < 9) fit(); }
    setTimeout(refit, 120);
    setTimeout(refit, 600);
    window.addEventListener('load', refit);

    return { map: map, layers: { boundary: bnd, wards: wards }, fit: fit, count: drawn };
  };
})();
