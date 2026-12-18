/* qelform.github.io — catalog filter, entrance reveals. No dependencies. */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- catalog filter ---------- */
  var filterBar = document.querySelector('.filters');
  var grid = document.getElementById('catalog-grid');
  var status = document.getElementById('filter-status');

  if (filterBar && grid) {
    var buttons = Array.prototype.slice.call(filterBar.querySelectorAll('.filter'));
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));

    var applyFilter = function (value) {
      var shown = 0;

      cards.forEach(function (card) {
        var match = value === 'all' || card.getAttribute('data-cat') === value;
        if (match) {
          shown += 1;
          card.hidden = false;
          if (!reduceMotion && typeof card.animate === 'function') {
            card.animate(
              [
                { opacity: 0, transform: 'translateY(10px)' },
                { opacity: 1, transform: 'translateY(0)' }
              ],
              { duration: 320, easing: 'cubic-bezier(0.22, 0.61, 0.36, 1)', delay: Math.min(shown, 6) * 40 }
            );
          }
        } else {
          card.hidden = true;
        }
      });

      buttons.forEach(function (btn) {
        btn.setAttribute('aria-pressed', String(btn.getAttribute('data-filter') === value));
      });

      if (status) {
        status.textContent = 'Showing ' + shown + ' of ' + cards.length;
      }
    };

    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        applyFilter(btn.getAttribute('data-filter'));
      });
    });

    /* keyboard: arrow keys move between filters */
    filterBar.addEventListener('keydown', function (event) {
      var i = buttons.indexOf(document.activeElement);
      if (i === -1) return;
      var next = null;
      if (event.key === 'ArrowRight') next = buttons[(i + 1) % buttons.length];
      if (event.key === 'ArrowLeft') next = buttons[(i - 1 + buttons.length) % buttons.length];
      if (next) {
        event.preventDefault();
        next.focus();
      }
    });
  }

  /* ---------- entrance reveals ---------- */
  var reveals = Array.prototype.slice.call(document.querySelectorAll('.reveal'));

  if (!reveals.length) return;

  if (reduceMotion || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
    return;
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-in');
        observer.unobserve(entry.target);
      }
    });
  }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });

  reveals.forEach(function (el) { observer.observe(el); });
})();
