// Ansichten über #name. Keine Cookies, kein Speicher, keine fremden Aufrufe.
(function () {
  var views = [].slice.call(document.querySelectorAll('.view'));
  var names = views.map(function (v) { return v.id.slice(2); });
  var navLinks = [].slice.call(document.querySelectorAll('.top nav a[href^="#"]'));

  function route() {
    var h = decodeURIComponent(location.hash.slice(1)) || 'serien';
    var view = h, work = null;
    if (names.indexOf(h) < 0) {
      var m = h.match(/^([a-z]+)-(\d\d)$/);
      if (m && names.indexOf(m[1]) >= 0) { view = m[1]; work = h; } else { view = 'serien'; }
    }
    var el = document.getElementById('v-' + view);
    views.forEach(function (v) { v.hidden = v !== el; });
    document.body.dataset.view = view;
    var isSerie = el.classList.contains('serie');
    navLinks.forEach(function (a) {
      var t = a.getAttribute('href').slice(1);
      if (t === view || (t === 'serien' && isSerie)) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
    document.title = (view === 'serien' ? '' : el.dataset.title + ' · ') + 'Alex Tiffert · Malerei (Vorschau)';
    var target = work && document.getElementById(work);
    if (target) target.scrollIntoView({ block: 'start' }); else window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', route);
  route();

  // Start: die Liste der Serien wechselt das Bild
  var img = document.getElementById('stageimg');
  var cap = document.getElementById('stagecap');
  var link = document.getElementById('stagelink');
  var items = [].slice.call(document.querySelectorAll('.idx a'));
  var pending = null;
  function show(a) {
    if (a.classList.contains('on')) return;
    items.forEach(function (x) { x.classList.toggle('on', x === a); });
    cap.textContent = a.dataset.cap;
    link.setAttribute('href', a.getAttribute('href'));
    var next = new Image();
    pending = next;
    img.style.opacity = 0;
    next.onload = function () {
      if (pending !== next) return;
      img.src = next.src; img.width = a.dataset.w; img.height = a.dataset.h;
      img.alt = 'Alex Tiffert, ' + a.dataset.cap; img.style.opacity = 1;
    };
    next.src = a.dataset.src;
  }
  items.forEach(function (a) {
    a.addEventListener('mouseenter', function () { show(a); });
    a.addEventListener('focus', function () { show(a); });
  });
  window.addEventListener('load', function () {
    items.forEach(function (a) { var p = new Image(); p.src = a.dataset.src; });
  });

  // Serie: Pfeiltasten blättern von Bild zu Bild
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    var el = document.querySelector('.view.serie:not([hidden])');
    if (!el) return;
    var figs = [].slice.call(el.querySelectorAll('.works figure'));
    var top = 100, cur = 0;
    figs.forEach(function (f, i) { if (f.getBoundingClientRect().top <= top) cur = i; });
    var next = figs[cur + (e.key === 'ArrowRight' ? 1 : -1)];
    if (next) { e.preventDefault(); next.scrollIntoView({ block: 'start', behavior: 'smooth' }); }
  });
})();
