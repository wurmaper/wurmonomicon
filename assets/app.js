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

  // Weapon table
  function weaponTable(table) {
    var key = 'dps', dir = -1, mat = $('w-mat');
    var IDS = ['w-mat', 'w-style', 'w-woa', 'w-ench', 'w-pow', 'w-ql', 'w-skill', 'w-str', 'w-hunter', 'w-tools', 'w-hands'];
    Object.keys(METALS).concat('Best').forEach(function (m) { el('option', m === 'Best' ? 'Best for each weapon' : m === 'Empyrean' ? 'Empyrean (unverified)' : m, mat).value = m; });
    function val(id, lo, hi) {
      var v = parseFloat($(id).value.replace(',', '.'));
      return Math.min(hi, Math.max(lo, isNaN(v) ? lo : v));
    }
    function best(w, s) {
      var found;
      if (!w.metal) return calc(w, s, 'Iron');
      Object.keys(METALS).forEach(function (m) {
        var r = calc(w, s, m);
        if (!found || r.dps > found.dps + 1e-6) found = r;
      });
      return found;
    }
    function calc(w, s, metal) {
      var m = w.metal ? METALS[metal] : METALS.Iron;
      // Wurm Online raises the effective quality of weapons below 70 QL
      var q = (s.ql < 70 ? 20 + 50 * (Math.sqrt(s.ql) - 1) / (Math.sqrt(70) - 1) : s.ql) / 100;
      var time = w.speed * m[1] * (1 - s.skill / 1000) + 0.5 - 0.5 * s.woa / 100;
      var style = s.aggressive && w.hands === 2 ? 0.9 : 1;
      // Wind of Ages power that brings the swing down to the shortest time, 3 seconds
      var need = Math.max(0, Math.ceil(((w.speed * m[1] * (1 - s.skill / 1000) + 0.5) * style - 3) / (0.5 * style) * 100 - 1e-6));
      time *= style;
      var hit = 1000 * w.base * (q * (1 + s.str / 300) * 0.75 + 2.4 * Math.max(0.05, 1 - (1 - q) * (1 - q)));
      if (s.ench === 'bt') hit *= 1 + q * s.pow / 30000;
      hit *= m[0] * (s.hunter ? m[2] : 1) * (1 + (s.str - 20) / 200);
      if (s.skill < 50) hit *= 0.8 + 0.2 * s.skill / 50;
      if (s.ench === 've') hit *= 0.8 + 0.2 * s.pow / 100;
      if (s.ench === 'rt') hit *= 1 + s.pow / 500;
      var extra = (s.ench === 'fa' ? s.pow / 300 : s.ench === 'ed' ? s.pow / 1000 : 0) * hit, poison = m[3] * hit;
      // extra wounds of 500 points or less are dropped, except for Flaming Aura and Frostbrand
      hit += (extra > 500 || s.ench === 'fa' ? extra : 0) + (poison > 500 ? poison : 0);
      time = Math.max(3, time);
      return { hit: hit, time: time, dps: hit / time, need: need, mat: w.metal ? metal : '\u2013' };
    }
    function show() {
      var ench = $('w-ench').value;
      var s = { mat: mat.value, aggressive: $('w-style').value === '1', woa: val('w-woa', 0, 200), ench: ench, pow: val('w-pow', 0, ench === 'bt' ? 10000 : 200),
        ql: val('w-ql', 1, 100), skill: val('w-skill', 1, 100), str: val('w-str', 1, 100), hunter: $('w-hunter').checked };
      var plain = { ql: s.ql, skill: s.skill, str: s.str, hunter: s.hunter, woa: 0, pow: 0 };
      var hands = $('w-hands').value, tools = $('w-tools').checked;
      var rows = WEAPONS.filter(function (w) { return (tools || w.weapon) && (!hands || w.hands === +hands); }).map(function (w) {
        var r = s.mat === 'Best' ? best(w, s) : calc(w, s, s.mat);
        for (var k in w) r[k] = w[k];
        r.gain = (r.dps / calc(w, plain, 'Iron').dps - 1) * 100;
        return r;
      }).sort(function (a, b) {
        var c = a[key] < b[key] ? -1 : a[key] > b[key] ? 1 : 0;
        return c * dir || b.dps - a.dps || a.name.localeCompare(b.name);
      });
      var body = table.tBodies[0];
      body.textContent = '';
      rows.forEach(function (r) {
        var tr = el('tr', '', body), first = el('td', r.url ? '' : r.name, tr);
        if (r.url) el('a', r.name, first).href = r.url;
        el('td', r.mat, tr);
        var gain = Math.abs(r.gain) < 0.05 ? '0%' : (r.gain > 0 ? '+' : '\u2212') + Math.abs(r.gain).toFixed(1) + '%';
        [Math.round(r.dps).toLocaleString('en'), gain, Math.round(r.hit).toLocaleString('en'), r.time.toFixed(2), r.need ? r.need > 100 ? 'all' : 'up to ' + r.need : 'none', r.hands].forEach(function (v) { el('td', String(v), tr).className = 'n'; });
        el('td', s.ench === 've' ? 'poison' : r.type, tr);
        [r.reach, r.parry, r.crit, r.penalty, r.kg, r.base, r.speed].forEach(function (v) { el('td', String(v), tr).className = 'n'; });
        el('td', r.skill, tr);
      });
      $('w-count').textContent = rows.length + ' weapons';
      [].forEach.call(table.querySelectorAll('th button'), function (b) {
        if (b.dataset.k === key) b.parentNode.setAttribute('aria-sort', dir > 0 ? 'ascending' : 'descending');
        else b.parentNode.removeAttribute('aria-sort');
      });
    }
    IDS.forEach(function (id) { $(id).addEventListener('input', show); });
    // A first power, so that choosing an enchant shows a difference at once.
    $('w-ench').addEventListener('change', function () {
      var p = $('w-pow'), bt = this.value === 'bt', v = parseFloat(p.value) || 0;
      if (this.value && (!v || (bt && v <= 200))) p.value = bt ? 10000 : 90;
      if (!bt && v > 200) p.value = 90;
      show();
    });
    table.tHead.addEventListener('click', function (e) {
      var k = e.target.dataset.k;
      if (!k) return;
      dir = k === key ? -dir : { name: 1, mat: 1, type: 1, skill: 1, time: 1, speed: 1, penalty: 1, need: 1 }[k] || -1;
      key = k;
      show();
    });
    show();
  }
  if ($('weapons')) weaponTable($('weapons'));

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
