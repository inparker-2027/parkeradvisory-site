/* Parker Global Advisory: Insights hub.
   Adds search and topic/region filters across every tab of the Insights page.
   Works on the articles already in the page, so the daily feed task needs no
   changes. Without JavaScript the page keeps its plain tabs. */
(function () {
  var tabs = document.querySelector('#insights [data-tabs]');
  if (!tabs) return;
  var lang = (document.documentElement.lang || 'en').slice(0, 2);
  var S = {
    en: ['Search all insights', 'All topics', 'All regions', 'Southeast Asia', 'Latin America and the Caribbean', 'Africa', 'Clear filters', 'No items match. Try another word or clear the filters.', 'items', 'Showing results from every tab.'],
    es: ['Buscar en todos los análisis', 'Todos los temas', 'Todas las regiones', 'Sudeste Asiático', 'América Latina y el Caribe', 'África', 'Borrar filtros', 'No hay resultados. Pruebe otra palabra o borre los filtros.', 'entradas', 'Resultados de todas las pestañas.'],
    de: ['Alle Analysen durchsuchen', 'Alle Themen', 'Alle Regionen', 'Südostasien', 'Lateinamerika und Karibik', 'Afrika', 'Filter zurücksetzen', 'Keine Treffer. Versuchen Sie einen anderen Begriff oder setzen Sie die Filter zurück.', 'Einträge', 'Ergebnisse aus allen Registerkarten.'],
    pt: ['Pesquisar todas as análises', 'Todos os tópicos', 'Todas as regiões', 'Sudeste Asiático', 'América Latina e Caribe', 'África', 'Limpar filtros', 'Nenhum item corresponde. Tente outra palavra ou limpe os filtros.', 'itens', 'Resultados de todas as abas.'],
    id: ['Cari semua wawasan', 'Semua topik', 'Semua wilayah', 'Asia Tenggara', 'Amerika Latin dan Karibia', 'Afrika', 'Hapus filter', 'Tidak ada hasil. Coba kata lain atau hapus filter.', 'entri', 'Hasil dari semua tab.']
  }[lang] || null;
  if (!S) return;

  // Regions are assigned only where an item names a country or region outright.
  var REG = [
    ['sea', S[3], /indones|vietn|filipin|philippin|malays|mal[aá]sia|thail|tail[aâ]nd|myanmar|camboja|cambod|kamboja|timor|papua|raja ampat|southeast asia|sudeste asi|südostasien|asia tenggara/i],
    ['lac', S[4], /latin america|am[eé]rica latina|lateinamerika|amerika latin|caribe|caribbean|karibik|karibia|chile|chili|colomb|kolumb|mexic|m[eé]xico|meksiko|brasil|brazil|peru|haiti|jamai|bogot/i],
    ['afr', S[5], /africa|áfrica|afrika|liberia|kenya|kenia|nigeria|namibia|sudan|ethiopia|etiop|ghana|senegal/i]
  ];

  var items = [].slice.call(tabs.querySelectorAll('.tabpanel article')).map(function (a) {
    var panel = a.closest('.tabpanel');
    var head = panel.querySelector('.tabhead');
    var d = a.querySelector('.d');
    var topic = d ? d.textContent.split('·')[0].trim() : '';
    var first = panel === tabs.querySelector('.tabpanel'); // Opportunities: labels are dates
    var text = a.textContent;
    return {
      el: a,
      tab: head ? head.textContent.trim() : '',
      topic: first ? (head ? head.textContent.trim() : '') : topic,
      regions: REG.filter(function (r) { return r[2].test(text); }).map(function (r) { return r[0]; }),
      text: text.toLowerCase()
    };
  });
  if (!items.length) return;

  var topics = [];
  items.forEach(function (i) { if (i.topic && topics.indexOf(i.topic) < 0) topics.push(i.topic); });
  topics.sort(function (a, b) { return a.localeCompare(b, lang); });
  var usedRegions = REG.filter(function (r) {
    return items.some(function (i) { return i.regions.indexOf(r[0]) >= 0; });
  });

  var bar = document.createElement('div');
  bar.className = 'ihub';
  bar.setAttribute('role', 'search');
  bar.style.cssText = 'display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:24px 0 16px';
  var fieldCss = 'font:15px/1.3 var(--sans);padding:9px 12px;border:1px solid currentColor;border-radius:4px;background:transparent;color:inherit';
  function sel(label, first, opts) {
    var s = document.createElement('select');
    s.setAttribute('aria-label', label);
    s.style.cssText = fieldCss;
    s.innerHTML = '<option value="">' + first + '</option>' + opts.map(function (o) {
      return '<option value="' + o[0].replace(/"/g, '&quot;') + '">' + o[1] + '</option>';
    }).join('');
    return s;
  }
  var q = document.createElement('input');
  q.type = 'search'; q.placeholder = S[0]; q.setAttribute('aria-label', S[0]);
  q.style.cssText = fieldCss + ';flex:1 1 260px;min-width:200px';
  var t = sel(S[1], S[1], topics.map(function (x) { return [x, x]; }));
  var r = usedRegions.length ? sel(S[2], S[2], usedRegions.map(function (x) { return [x[0], x[1]]; })) : null;
  var clear = document.createElement('button');
  clear.type = 'button'; clear.textContent = S[6]; clear.className = 'btn ghost sm'; clear.hidden = true;
  [q, t, r, clear].forEach(function (n) { if (n) bar.appendChild(n); });

  var out = document.createElement('div');
  out.style.display = 'none';
  out.setAttribute('aria-live', 'polite');
  var meta = document.createElement('p');
  meta.className = 'note';
  var list = document.createElement('div');
  list.className = 'feedlist';
  out.appendChild(meta); out.appendChild(list);

  tabs.parentNode.insertBefore(bar, tabs);
  tabs.parentNode.insertBefore(out, tabs);

  function run() {
    var term = q.value.trim().toLowerCase(), tv = t.value, rv = r ? r.value : '';
    var active = term || tv || rv;
    clear.hidden = !active;
    tabs.style.display = active ? 'none' : '';
    out.style.display = active ? '' : 'none';
    if (!active) return;
    var words = term.split(/\s+/).filter(Boolean);
    var hits = items.filter(function (i) {
      return (!tv || i.topic === tv) && (!rv || i.regions.indexOf(rv) >= 0) &&
        words.every(function (w) { return i.text.indexOf(w) >= 0; });
    });
    list.innerHTML = '';
    hits.forEach(function (i) {
      var c = i.el.cloneNode(true);
      var tag = document.createElement('p');
      tag.className = 'd';
      tag.style.opacity = '.7';
      tag.textContent = i.tab;
      c.insertBefore(tag, c.firstChild);
      list.appendChild(c);
    });
    meta.textContent = hits.length ? hits.length + ' ' + S[8] + '. ' + S[9] : S[7];
  }
  q.addEventListener('input', run);
  t.addEventListener('change', run);
  if (r) r.addEventListener('change', run);
  clear.addEventListener('click', function () { q.value = ''; t.value = ''; if (r) r.value = ''; run(); q.focus(); });

  // Allow links such as insights.html?q=indonesia
  var p = new URLSearchParams(location.search).get('q');
  if (p) { q.value = p; run(); }
})();
