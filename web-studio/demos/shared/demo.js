/* Shared helpers for the demo sites: English/Arabic switch and WhatsApp forms. */
(function () {
  var KEY = 'demo-lang';
  var root = document.documentElement;

  function setLang(l) {
    root.lang = l;
    root.dir = l === 'ar' ? 'rtl' : 'ltr';
    document.querySelectorAll('[data-ph-' + l + ']').forEach(function (el) {
      el.placeholder = el.getAttribute('data-ph-' + l);
    });
    /* <option> can't hold two spans, so options carry data-en / data-ar text. */
    document.querySelectorAll('option[data-' + l + ']').forEach(function (o) {
      o.textContent = o.getAttribute('data-' + l);
    });
    try { localStorage.setItem(KEY, l); } catch (e) {}
  }

  var saved = 'en';
  try { saved = localStorage.getItem(KEY) || 'en'; } catch (e) {}
  setLang(saved);

  document.addEventListener('click', function (e) {
    if (e.target.closest('[data-lang-toggle]')) setLang(root.lang === 'ar' ? 'en' : 'ar');
    var tab = e.target.closest('[data-tab]');
    if (tab) {
      var group = tab.closest('[data-tabs]');
      group.querySelectorAll('[data-tab]').forEach(function (t) {
        t.setAttribute('aria-selected', t === tab);
      });
      group.querySelectorAll('[data-panel]').forEach(function (p) {
        p.hidden = p.getAttribute('data-panel') !== tab.getAttribute('data-tab');
      });
    }
  });

  /* Forms with data-whatsapp build a message from their fields and open WhatsApp.
     In a real client site, put the business number after wa.me/. */
  document.querySelectorAll('form[data-whatsapp]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ar = root.lang === 'ar';
      var lines = [form.getAttribute(ar ? 'data-title-ar' : 'data-title-en')];
      form.querySelectorAll('[name]').forEach(function (f) {
        if (!f.value) return;
        var label = f.getAttribute(ar ? 'data-label-ar' : 'data-label-en') || f.name;
        var val = f.tagName === 'SELECT' ? f.options[f.selectedIndex].text : f.value;
        lines.push(label + ': ' + val);
      });
      var url = 'https://wa.me/' + (form.getAttribute('data-whatsapp') || '') +
        '?text=' + encodeURIComponent(lines.join('\n'));
      var note = form.querySelector('[data-sent]');
      if (note) {
        /* A real link as well, in case the browser blocks the new window. */
        var a = note.querySelector('a[data-wa]');
        if (!a) {
          a = document.createElement('a');
          a.setAttribute('data-wa', '');
          a.target = '_blank';
          a.rel = 'noopener';
          a.style.cssText = 'display:inline-block;margin-top:8px;font-weight:700;text-decoration:underline';
          note.appendChild(document.createElement('br'));
          note.appendChild(a);
        }
        a.href = url;
        a.textContent = ar ? 'افتح واتساب ←' : 'Open WhatsApp →';
        note.hidden = false;
      }
      try { window.open(url, '_blank', 'noopener'); } catch (err) {}
    });
  });

  /* "See all demos" goes back to the gallery page when there is history. */
  document.querySelectorAll('[data-back]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (history.length > 1) { e.preventDefault(); history.back(); }
    });
  });

  var y = document.querySelector('[data-year]');
  if (y) y.textContent = new Date().getFullYear();
})();
