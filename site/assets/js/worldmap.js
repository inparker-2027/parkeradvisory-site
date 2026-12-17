/* Parker Global Advisory: interactive "Where we work" map.
   Progressive enhancement: the static SVG map stays in place until the
   interactive map has loaded, and remains if anything fails.
   Free software and data: MapLibre GL JS (BSD-3), OpenFreeMap tiles
   (OpenStreetMap data, ODbL), Natural Earth outlines (public domain).
   Zoom is capped so the map never shows site-level detail. */
(function () {
  var fig = document.querySelector('#reach .mapfig');
  if (!fig || !window.fetch || !('IntersectionObserver' in window)) return;
  var script = document.currentScript;
  var base = script ? script.src.replace(/js\/worldmap\.js.*$/, '') : '/assets/';
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var LIB = 'https://cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/';

  function loadLib() {
    return new Promise(function (ok, fail) {
      if (window.maplibregl) return ok();
      var css = document.createElement('link');
      css.rel = 'stylesheet'; css.href = LIB + 'maplibre-gl.css';
      document.head.appendChild(css);
      var s = document.createElement('script');
      s.src = LIB + 'maplibre-gl.js'; s.onload = ok; s.onerror = fail;
      document.head.appendChild(s);
    });
  }
  function v(name, fb) {
    var x = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
    return x || fb;
  }
  function esc(t) {
    return String(t).replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function build() {
    Promise.all([
      loadLib(),
      fetch(base + 'data/where-we-work.json').then(function (r) { return r.json(); }),
      fetch(base + 'data/where-countries.geojson').then(function (r) { return r.json(); })
    ]).then(function (res) {
      var D = res[1], geo = res[2];
      var pick = function (o) { return o[lang] || o.en; };
      var accent = v('--accent', '#1D6664'), brass = v('--brass', '#9A6B25'),
          ink = v('--ink', '#13212A'), ground = v('--ground', '#F5F5F2');
      var dark = window.matchMedia && matchMedia('(prefers-color-scheme: dark)').matches &&
                 /^#[01]/.test(ground);

      var box = document.createElement('div');
      box.className = 'wmap';
      box.setAttribute('role', 'region');
      box.setAttribute('aria-label', pick(D.ui.label));
      box.style.cssText = 'width:100%;aspect-ratio:960/470;min-height:300px;border-radius:6px;overflow:hidden';
      var hint = document.createElement('p');
      hint.className = 'wmap-hint';
      hint.style.cssText = 'font:500 13px/1.4 var(--mono);margin:8px 0 0;opacity:.8';
      hint.textContent = pick(D.ui.hint);
      var svg = fig.querySelector('svg');

      fig.appendChild(box);
      var map = new maplibregl.Map({
        container: box,
        style: 'https://tiles.openfreemap.org/styles/' + (dark ? 'dark' : 'positron'),
        center: [20, 18], zoom: 0.9, minZoom: 0.6, maxZoom: 6,
        attributionControl: { compact: true },
        cooperativeGestures: true
      });
      map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'top-right');

      map.on('error', function () { /* keep the static map */ });
      map.on('load', function () {
        if (svg) svg.style.display = 'none';
        fig.appendChild(hint);
        map.addSource('pga', { type: 'geojson', data: geo, promoteId: 'k' });
        map.addLayer({ id: 'pga-fill', type: 'fill', source: 'pga',
          paint: { 'fill-color': accent, 'fill-opacity': ['case', ['boolean', ['feature-state', 'hover'], false], 0.55, 0.32] } });
        map.addLayer({ id: 'pga-line', type: 'line', source: 'pga',
          paint: { 'line-color': accent, 'line-width': 0.8 } });
        var pts = { type: 'FeatureCollection', features: D.points.map(function (p) {
          return { type: 'Feature', properties: { n: p.n, k: p.k }, geometry: { type: 'Point', coordinates: p.c } };
        }) };
        map.addSource('pts', { type: 'geojson', data: pts });
        map.addLayer({ id: 'pts', type: 'circle', source: 'pts',
          paint: { 'circle-radius': 5, 'circle-color': brass, 'circle-stroke-color': ground, 'circle-stroke-width': 1.5 } });

        var hovered = null;
        map.on('mousemove', 'pga-fill', function (e) {
          map.getCanvas().style.cursor = 'pointer';
          if (hovered !== null) map.setFeatureState({ source: 'pga', id: hovered }, { hover: false });
          hovered = e.features[0].id;
          if (hovered !== undefined) map.setFeatureState({ source: 'pga', id: hovered }, { hover: true });
        });
        map.on('mouseleave', 'pga-fill', function () {
          map.getCanvas().style.cursor = '';
          if (hovered !== null && hovered !== undefined) map.setFeatureState({ source: 'pga', id: hovered }, { hover: false });
          hovered = null;
        });
        function pop(k, lngLat, place) {
          var title = esc(pick(D.names[k])) + (place ? ' · ' + esc(place) : '');
          new maplibregl.Popup({ maxWidth: '300px', closeButton: true })
            .setLngLat(lngLat)
            .setHTML('<b style="font-family:var(--serif);font-size:16px;color:#13212A">' + title +
                     '</b><p style="margin:6px 0 0;font:14px/1.45 var(--sans);color:#13212A">' +
                     esc(pick(D.text[k])) + '</p>')
            .addTo(map);
        }
        map.on('click', 'pts', function (e) {
          e.preventDefault();
          var f = e.features[0];
          pop(f.properties.k, f.geometry.coordinates, f.properties.n);
        });
        map.on('click', 'pga-fill', function (e) {
          if (e.defaultPrevented) return;
          pop(e.features[0].properties.k, e.lngLat);
        });
        map.on('mouseenter', 'pts', function () { map.getCanvas().style.cursor = 'pointer'; });
      });
    }).catch(function () { /* keep the static map */ });
  }

  var io = new IntersectionObserver(function (es) {
    if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); build(); }
  }, { rootMargin: '300px' });
  io.observe(fig);
})();
