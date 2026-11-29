/* Demo kit: three languages (en / ar / ms), live "open now", WhatsApp cart and forms.
   A page sets window.SITE before loading this file:
   SITE = { dict: {en:{}, ar:{}, ms:{}}, hours: {0:[["08:00","23:00"]], ...}, whatsapp: "60…", menu: [...] } */
(function () {
  var S = window.SITE || {};
  var root = document.documentElement;
  var LKEY = 'demo-lang3';
  var LOCALE = { en: 'en-MY', ar: 'ar', ms: 'ms-MY' };
  var lang = 'en';

  function t(key, vars) {
    var d = S.dict || {};
    var s = (d[lang] && d[lang][key]) || (d.en && d.en[key]) || key;
    if (vars) Object.keys(vars).forEach(function (k) { s = s.split('{' + k + '}').join(vars[k]); });
    return s;
  }
  function L(obj) { return obj ? (obj[lang] || obj.en) : ''; }
  function money(n) {
    try {
      return new Intl.NumberFormat(LOCALE[lang], { style: 'currency', currency: 'MYR', minimumFractionDigits: n % 1 ? 2 : 0 }).format(n);
    } catch (e) { return 'RM ' + n; }
  }
  function fmtTime(hhmm) {
    var p = hhmm.split(':'); var h = +p[0] % 24, m = +p[1];
    var d = new Date(Date.UTC(2026, 0, 1, h, m));
    try {
      return new Intl.DateTimeFormat(LOCALE[lang], { hour: 'numeric', minute: m ? '2-digit' : undefined, timeZone: 'UTC' }).format(d);
    } catch (e) { return hhmm; }
  }
  function dayName(i, style) {
    var d = new Date(Date.UTC(2026, 1, 1 + i)); /* 1 Feb 2026 is a Sunday */
    try { return new Intl.DateTimeFormat(LOCALE[lang], { weekday: style || 'long', timeZone: 'UTC' }).format(d); }
    catch (e) { return ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'][i]; }
  }

  /* ---------- language ---------- */
  function apply() {
    root.lang = lang;
    root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    document.querySelectorAll('[data-t]').forEach(function (el) { el.innerHTML = t(el.getAttribute('data-t')); });
    document.querySelectorAll('[data-tp]').forEach(function (el) { el.placeholder = t(el.getAttribute('data-tp')); });
    document.querySelectorAll('[data-ta]').forEach(function (el) { el.setAttribute('aria-label', t(el.getAttribute('data-ta'))); });
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-set-lang') === lang); });
    if (S.titleKey) document.title = t(S.titleKey);
    document.dispatchEvent(new CustomEvent('kit:lang', { detail: lang }));
  }
  function setLang(l) {
    lang = l;
    try { localStorage.setItem(LKEY, l); } catch (e) {}
    apply();
  }

  /* ---------- open now (Malaysia time) ---------- */
  function nowKL() {
    var parts = {};
    try {
      new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Kuala_Lumpur', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
        .formatToParts(new Date()).forEach(function (p) { parts[p.type] = p.value; });
    } catch (e) { var d = new Date(); return { day: d.getDay(), min: d.getHours() * 60 + d.getMinutes() }; }
    var day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(parts.weekday);
    return { day: day, min: (+parts.hour) * 60 + (+parts.minute) };
  }
  function toMin(s) { var p = s.split(':'); return +p[0] * 60 + +p[1]; }
  function openStatus() {
    var H = S.hours; if (!H) return null;
    var n = nowKL();
    var today = H[n.day] || [];
    for (var i = 0; i < today.length; i++) {
      if (n.min >= toMin(today[i][0]) && n.min < toMin(today[i][1])) return { open: true, until: today[i][1] };
    }
    for (var k = 0; k < 8; k++) {
      var d = (n.day + k) % 7, ranges = H[d] || [];
      for (var j = 0; j < ranges.length; j++) {
        if (k > 0 || toMin(ranges[j][0]) > n.min) return { open: false, day: d, at: ranges[j][0], today: k === 0, tomorrow: k === 1 };
      }
    }
    return { open: false };
  }
  function renderOpen() {
    var st = openStatus(); if (!st) return;
    var txt;
    if (st.open) txt = t('open_until', { time: fmtTime(st.until) });
    else if (st.at) txt = t('closed_opens', { when: st.today ? fmtTime(st.at) : (st.tomorrow ? t('tomorrow') : dayName(st.day)) + ' ' + fmtTime(st.at) });
    else txt = t('closed');
    document.querySelectorAll('[data-open-status]').forEach(function (el) {
      el.classList.toggle('is-open', !!st.open);
      el.classList.toggle('is-closed', !st.open);
      el.querySelector('[data-open-text]').textContent = txt;
    });
    /* hours tables: <tbody data-hours> */
    var n = nowKL();
    document.querySelectorAll('[data-hours]').forEach(function (tb) {
      tb.innerHTML = '';
      var order = [1, 2, 3, 4, 5, 6, 0];
      order.forEach(function (d) {
        var tr = document.createElement('tr');
        if (d === n.day) tr.className = 'today';
        var r = S.hours[d] || [];
        tr.innerHTML = '<th scope="row"></th><td></td>';
        tr.children[0].textContent = dayName(d);
        tr.children[1].textContent = r.length ? r.map(function (x) { return fmtTime(x[0]) + ' – ' + fmtTime(x[1]); }).join(', ') : t('closed');
        tb.appendChild(tr);
      });
    });
  }

  /* ---------- WhatsApp ---------- */
  function waURL(text) { return 'https://wa.me/' + (S.whatsapp || '') + '?text=' + encodeURIComponent(text); }
  function sendWA(text, note) {
    var url = waURL(text);
    if (note) {
      var a = note.querySelector('a[data-wa]');
      if (!a) { a = document.createElement('a'); a.setAttribute('data-wa', ''); a.target = '_blank'; a.rel = 'noopener'; note.appendChild(a); }
      a.href = url; a.textContent = t('open_whatsapp');
      note.hidden = false;
    }
    try { window.open(url, '_blank', 'noopener'); } catch (e) {}
  }

  /* Forms: <form data-wa-form="titleKey"> ; fields carry data-label="key" */
  function bindForms() {
    document.querySelectorAll('form[data-wa-form]').forEach(function (f) {
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        var lines = ['*' + t(f.getAttribute('data-wa-form')) + '*'];
        f.querySelectorAll('[data-label]').forEach(function (el) {
          var v;
          if (el.matches('[data-chips]')) { var on = el.querySelector('[aria-pressed="true"]'); v = on ? [].map.call(on.childNodes, function (n) { return n.textContent.trim(); }).filter(Boolean).join(' ') : ''; }
          else if (el.tagName === 'SELECT') v = el.options[el.selectedIndex].text;
          else v = el.value;
          if (v) lines.push(t(el.getAttribute('data-label')) + ': ' + v);
        });
        if (f.extraLines) lines = lines.concat(f.extraLines());
        sendWA(lines.join('\n'), f.querySelector('[data-sent]'));
      });
    });
  }

  /* Chip groups: <div data-chips> <button aria-pressed> … */
  document.addEventListener('click', function (e) {
    var chip = e.target.closest('[data-chips] > button');
    if (chip && !chip.disabled) {
      chip.parentNode.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b === chip); });
      chip.parentNode.dispatchEvent(new CustomEvent('kit:chip', { bubbles: true, detail: chip }));
    }
    var lb = e.target.closest('[data-set-lang]');
    if (lb) setLang(lb.getAttribute('data-set-lang'));
    var back = e.target.closest('[data-back]');
    if (back && history.length > 1) { e.preventDefault(); history.back(); }
  });

  /* ---------- cart ---------- */
  var cart = {};
  function item(id) { return (S.menu || []).filter(function (m) { return m.id === id; })[0]; }
  function cartCount() { return Object.keys(cart).reduce(function (a, k) { return a + cart[k]; }, 0); }
  function cartTotal() { return Object.keys(cart).reduce(function (a, k) { return a + cart[k] * item(k).price; }, 0); }
  function changeQty(id, d) {
    cart[id] = Math.max(0, (cart[id] || 0) + d);
    if (!cart[id]) delete cart[id];
    renderCart();
  }
  function renderCart() {
    document.querySelectorAll('[data-qty-for]').forEach(function (el) {
      var q = cart[el.getAttribute('data-qty-for')] || 0;
      el.textContent = q; el.closest('[data-stepper]').classList.toggle('has', q > 0);
    });
    var bar = document.querySelector('[data-cart-bar]');
    if (bar) {
      var c = cartCount();
      bar.hidden = c === 0;
      bar.querySelector('[data-cart-summary]').textContent = t('cart_items', { n: c }) + ' · ' + money(cartTotal());
    }
    var list = document.querySelector('[data-cart-lines]');
    if (list) {
      list.innerHTML = '';
      Object.keys(cart).forEach(function (id) {
        var m = item(id), li = document.createElement('li');
        li.innerHTML = '<span class="q"></span><span class="n"></span><span class="p"></span>' +
          '<span class="mini"><button type="button" data-dec="' + id + '" aria-label="-">−</button><button type="button" data-inc="' + id + '" aria-label="+">+</button></span>';
        li.querySelector('.q').textContent = cart[id] + '×';
        li.querySelector('.n').textContent = L(m.name);
        li.querySelector('.p').textContent = money(cart[id] * m.price);
        list.appendChild(li);
      });
      var tot = document.querySelector('[data-cart-total]');
      if (tot) tot.textContent = money(cartTotal());
    }
  }
  document.addEventListener('click', function (e) {
    var inc = e.target.closest('[data-inc]'), dec = e.target.closest('[data-dec]');
    if (inc) changeQty(inc.getAttribute('data-inc'), 1);
    if (dec) changeQty(dec.getAttribute('data-dec'), -1);
    if (e.target.closest('[data-cart-open]')) { var d = document.querySelector('[data-cart]'); if (d) { d.hidden = false; d.querySelector('button,input,select').focus(); } }
    if (e.target.closest('[data-cart-close]')) { var d2 = document.querySelector('[data-cart]'); if (d2) d2.hidden = true; }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { var d = document.querySelector('[data-cart]'); if (d && !d.hidden) d.hidden = true; }
  });
  function cartLines() {
    return Object.keys(cart).map(function (id) { return cart[id] + '× ' + L(item(id).name) + ' — ' + money(cart[id] * item(id).price); })
      .concat([t('total') + ': ' + money(cartTotal())]);
  }

  /* ---------- boot ---------- */
  lang = S.defaultLang || 'en';
  try { lang = localStorage.getItem(LKEY) || lang; } catch (e) {}
  if (!/^(en|ar|ms)$/.test(lang)) lang = 'en';
  window.Kit = { t: t, L: L, money: money, fmtTime: fmtTime, dayName: dayName, setLang: setLang, lang: function () { return lang; },
    cart: cart, cartCount: cartCount, cartLines: cartLines, renderCart: renderCart, sendWA: sendWA, nowKL: nowKL };
  document.addEventListener('kit:lang', function () { renderOpen(); renderCart(); });
  document.addEventListener('DOMContentLoaded', function () {
    bindForms();
    apply();
    setInterval(renderOpen, 60000);
    var y = document.querySelector('[data-year]'); if (y) y.textContent = new Date().getFullYear();
  });
})();
