(function () {
  var $ = function (id) { return document.getElementById(id); };
  function el(tag, text, parent) {
    var e = document.createElement(tag);
    if (text) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  function has(text, words) {
    text = text.toLowerCase();
    return words.every(function (w) { return text.indexOf(w) >= 0; });
  }
  var words = function (v) { return v.toLowerCase().split(/\s+/).filter(Boolean); };

  // Site search: article sections first, then items.
  var search = $('search'), results = $('results');
  function hit(href, title, note) {
    var a = el('a', title, results);
    a.href = href;
    el('small', note, a);
  }
  function find() {
    var w = words(search.value);
    results.textContent = '';
    results.hidden = !w.length;
    if (!w.length) return;
    PAGES.filter(function (p) { return has(p[0] + ' ' + p[1] + ' ' + p[3], w); })
      .sort(function (a, b) { return has(b[0] + ' ' + b[1], w) - has(a[0] + ' ' + a[1], w); }).slice(0, 6)
      .forEach(function (p) {
        var at = Math.max(0, p[3].toLowerCase().indexOf(w[0]) - 40);
        hit(p[2], p[1] ? p[0] + ': ' + p[1] : p[0], (at ? '…' : '') + p[3].substr(at, 110) + (p[3].length > at + 110 ? '…' : ''));
      });
    ITEMS.filter(function (i) { return has(i.name, w); }).sort(function (a, b) { return a.name.length - b.name.length; }).slice(0, 8).forEach(function (i) {
      hit(i.url, i.name, 'Item, difficulty ' + i.difficulty + ', ' + i.skill);
    });
    if (!results.firstChild) el('p', 'Nothing found.', results);
  }
  search.addEventListener('input', find);
  search.addEventListener('focus', find);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') results.hidden = true; });
  document.addEventListener('click', function (e) { if (!e.target.closest('.search')) results.hidden = true; });

  $('random').addEventListener('click', function (e) {
    e.preventDefault();
    location.href = ITEMS[Math.floor(Math.random() * ITEMS.length)].url;
  });

  // Item table
  var table = $('items');
  if (!table) return;
  var body = table.tBodies[0], key = 'name', dir = 1;
  var skills = {};
  ITEMS.forEach(function (i) { i.skills.forEach(function (s) { skills[s] = 1; }); });
  Object.keys(skills).sort().forEach(function (s) { el('option', s, $('skill')).value = s; });
  function num(id, empty) {
    var v = parseFloat($(id).value.replace(',', '.'));
    return isNaN(v) ? empty : v;
  }
  function show() {
    var w = words($('q').value), skill = $('skill').value, lo = num('dmin', -1), hi = num('dmax', 1e9);
    var rows = ITEMS.filter(function (i) {
      return i.difficulty >= lo && i.difficulty <= hi && (!skill || i.skills.indexOf(skill) >= 0) && has(i.name + ' ' + i.ways.join(' '), w);
    }).sort(function (a, b) {
      var c = a[key] < b[key] ? -1 : a[key] > b[key] ? 1 : 0;
      return c * dir || a.name.localeCompare(b.name);
    });
    body.textContent = '';
    rows.forEach(function (i) {
      var tr = el('tr', '', body);
      var a = el('a', i.name, el('td', '', tr));
      a.href = i.url;
      el('td', String(i.difficulty), tr); el('td', String(i.kg), tr);
      el('td', i.skills.join(', '), tr);
      var td = el('td', i.ways[0].join(' + '), tr);
      if (i.ways.length > 1) {
        td.appendChild(document.createTextNode(' '));
        el('small', 'or ' + (i.ways.length - 1) + ' more', td).title = i.ways.slice(1).map(function (x) { return x.join(' + '); }).join('\n');
      }
    });
    $('count').textContent = rows.length + ' of ' + ITEMS.length + ' items';
    [].forEach.call(table.querySelectorAll('th button'), function (b) {
      if (b.dataset.k === key) b.parentNode.setAttribute('aria-sort', dir > 0 ? 'ascending' : 'descending');
      else b.parentNode.removeAttribute('aria-sort');
    });
  }
  ['q', 'dmin', 'dmax', 'skill'].forEach(function (id) { $(id).addEventListener('input', show); });
  table.tHead.addEventListener('click', function (e) {
    var k = e.target.dataset.k;
    if (!k) return;
    dir = k === key ? -dir : 1;
    key = k;
    show();
  });
  var q = /[?&]q=([^&]*)/.exec(location.search);
  if (q) $('q').value = decodeURIComponent(q[1]);
  show();
})();
