// Small things only: parts rise in as they are scrolled to, the work can be filtered,
// the foot shows the time in Mbombela, and the clip stays still for anyone who asked for less motion.
(function () {
  var root = document.documentElement;

  // entrances
  var parts = document.querySelectorAll('[data-r]');
  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); seen.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px' });
    parts.forEach(function (el) { seen.observe(el); });
  } else {
    root.classList.add('shown');
  }

  // filters over the work
  var buttons = document.querySelectorAll('[data-filter]');
  var projects = document.querySelectorAll('.proj');
  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      var key = b.getAttribute('data-filter');
      buttons.forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
      projects.forEach(function (p) {
        var tags = (p.getAttribute('data-tags') || '').split(' ');
        p.hidden = key !== 'all' && tags.indexOf(key) === -1;
        if (!p.hidden) p.querySelectorAll('[data-r]').forEach(function (el) { el.classList.add('in'); });
      });
    });
  });

  // the time where I am
  var clock = document.querySelector('[data-clock]');
  if (clock && window.Intl) {
    var tick = function () {
      try {
        var t = new Intl.DateTimeFormat('en-ZA', { hour: '2-digit', minute: '2-digit', hour12: false, timeZone: 'Africa/Johannesburg' }).format(new Date());
        clock.textContent = t + ' here now (UTC+2)';
      } catch (err) { /* keep the plain text */ }
    };
    tick();
    setInterval(tick, 30000);
  }

  // less motion: no autoplay
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('video[autoplay]').forEach(function (v) {
      v.removeAttribute('autoplay'); v.pause(); v.setAttribute('controls', '');
    });
  }
})();
