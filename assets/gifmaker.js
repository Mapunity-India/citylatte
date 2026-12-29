/* gifmaker.js — cut a GIF of the ward page's tabs, in the browser, on demand.
 *
 * Nothing is pre-rendered: the frames are drawn from the live DOM at the moment the download tab
 * is clicked, so the GIF always matches the page. The two libraries it needs are loaded lazily,
 * only when someone asks for a GIF, so a reader who never presses the button pays nothing.
 *
 *   await loadGifLibs();
 *   const blob = await makeWardGif({width: 500, delay: 5000});
 */
(function () {
  var LIBS = ['../assets/vendor/html2canvas.min.js', '../assets/vendor/gifenc-global.js'];

  function inject(src) {
    return new Promise(function (resolve, reject) {
      var s = document.createElement('script');
      s.src = src;
      s.onload = resolve;
      s.onerror = function () { reject(new Error('could not load ' + src)); };
      document.head.appendChild(s);
    });
  }

  window.loadGifLibs = function () {
    var chain = Promise.resolve();
    if (!window.html2canvas) chain = chain.then(function () { return inject(LIBS[0]); });
    if (!window.GIFEncoder) chain = chain.then(function () { return inject(LIBS[1]); });
    return chain;
  };

  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

  /* A map image, if this ward has one: assets/ward-maps/<slug>.jpg|png. Same-origin, so it can be
     drawn into the canvas; if it is missing the GIF simply has three frames. */
  function loadMap(slug, explicit) {
    if (explicit) {
      return new Promise(function (resolve) {
        var img = new Image();
        img.onload = function () { resolve(img); };
        img.onerror = function () { resolve(null); };
        img.src = explicit;
      });
    }
    var exts = ['jpg', 'png'];
    return new Promise(function (resolve) {
      var i = 0;
      function attempt() {
        if (i >= exts.length) return resolve(null);
        var img = new Image();
        img.onload = function () { resolve(img); };
        img.onerror = function () { i++; attempt(); };
        img.src = '../assets/ward-maps/' + slug + '.' + exts[i];
      }
      attempt();
    });
  }

  function slugOf() {
    return (location.pathname.split('/').pop() || '').replace(/\.html$/, '');
  }

  /* Draw one rendered frame onto the output canvas: scaled to the inner width, top-aligned,
     inside a padded border. */
  function place(srcCanvas, crop, out, opts) {
    var ctx = out.getContext('2d');
    var innerW = opts.width - 2 * (opts.pad + opts.border);
    var innerH = out.height - 2 * (opts.pad + opts.border);
    var scale = innerW / crop.width;

    ctx.fillStyle = opts.bg;
    ctx.fillRect(0, 0, out.width, out.height);

    var dh = Math.min(Math.round(crop.height * scale), innerH);
    ctx.drawImage(srcCanvas, crop.x, crop.y, crop.width, crop.height,
                  opts.pad + opts.border, opts.pad + opts.border, innerW, dh);

    ctx.strokeStyle = opts.borderColour;
    ctx.lineWidth = opts.border;
    ctx.strokeRect(0.5, 0.5, out.width - 1, out.height - 1);
  }

  window.makeWardGif = async function (options) {
    var opts = Object.assign({
      width: 500, pad: 12, border: 1, delay: 5000, scale: 2,
      bg: '#faf9f7', borderColour: '#d8d2cb', colours: 128
    }, options || {});

    var container = document.querySelector('.row2__table');
    var bar = document.querySelector('.tabbar');
    var tabs = [].slice.call(document.querySelectorAll('.tab[data-tab]'));
    var panels = [].slice.call(document.querySelectorAll('.tabpanel'));
    var started = tabs.filter(function (t) { return t.classList.contains('on'); })[0] || tabs[0];

    var crops = [];
    var innerW = opts.width - 2 * (opts.pad + opts.border);

    /* the button spins while it works; keep that out of the picture */
    document.body.classList.add('gif-capture');

    for (var i = 0; i < tabs.length; i++) {
      tabs[i].click();
      await wait(300);

      var panel = panels.filter(function (p) { return !p.hidden; })[0];
      var kids = [].slice.call(panel.children);
      var contentBottom = kids.length
        ? Math.max.apply(null, kids.map(function (k) { return k.getBoundingClientRect().bottom; }))
        : panel.getBoundingClientRect().bottom;

      var shot = await window.html2canvas(container, {
        scale: opts.scale, backgroundColor: opts.bg, logging: false
      });

      var cRect = container.getBoundingClientRect();
      var barTop = bar.getBoundingClientRect().top;
      var y = Math.max(0, (barTop - cRect.top) * opts.scale - 6);
      var h = Math.min(shot.height - y, (contentBottom - barTop) * opts.scale + 8 * opts.scale);
      crops.push({ canvas: shot, x: 0, y: y, width: shot.width, height: h });
    }

    /* a map frame, if this ward has an image for it — but only if the browser will let us read it
       back. A file:// image, or one from another origin without CORS, taints the canvas and the
       encoder would throw; in that case the GIF is simply the three tabs. */
    function readable(img) {
      try {
        var probe = document.createElement('canvas');
        probe.width = probe.height = 1;
        var c = probe.getContext('2d');
        c.drawImage(img, 0, 0, 1, 1);
        c.getImageData(0, 0, 1, 1);
        return true;
      } catch (e) { return false; }
    }

    var mapImg = await loadMap(opts.mapSlug || slugOf(), opts.mapSrc);
    if (mapImg && readable(mapImg)) {
      crops.push({ image: mapImg, x: 0, y: 0, width: mapImg.naturalWidth, height: mapImg.naturalHeight });
    }

    document.body.classList.remove('gif-capture');
    if (started) started.click();

    var tallest = Math.max.apply(null, crops.map(function (c) { return c.height * (innerW / c.width); }));
    var outW = opts.width;
    var outH = Math.round(tallest) + 2 * (opts.pad + opts.border);

    var gif = window.GIFEncoder();
    for (var f = 0; f < crops.length; f++) {
      var canvas = document.createElement('canvas');
      canvas.width = outW;
      canvas.height = outH;
      place(crops[f].canvas || crops[f].image, crops[f], canvas, opts);

      var data = canvas.getContext('2d').getImageData(0, 0, outW, outH).data;
      var palette = window.quantize(data, opts.colours);
      var index = window.applyPalette(data, palette);
      gif.writeFrame(index, outW, outH, { palette: palette, delay: opts.delay });
    }
    gif.finish();
    return new Blob([gif.bytes()], { type: 'image/gif' });
  };
})();
