// Куточок з охорони праці — мінімальний JS: лише відкриття/закриття мобільного меню.
// Нічого більше на сайті не потрібно — всі сторінки статичні.
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.querySelector('.main-nav');
  if (!toggle || !nav) return;

  toggle.addEventListener('click', function () {
    var isOpen = nav.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
  });

  // Закривати меню після переходу за посиланням (на мобільному)
  nav.querySelectorAll('a').forEach(function (link) {
    link.addEventListener('click', function () {
      nav.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
    });
  });
});

// ---------------------------------------------------------------------
// Пошук/фільтр матеріалів на сторінках категорій (tests.html, briefings.html
// та ін.). Працює з будь-якою кількістю блоків <article class="item">,
// нічого додатково налаштовувати на новій сторінці не треба —
// досить вставити розмітку пошуку (інпут #material-search) над списком.
// Шукає по заголовку, опису й примітці кожного блока.
// ---------------------------------------------------------------------
document.addEventListener('DOMContentLoaded', function () {
  var input = document.getElementById('material-search');
  var list = document.querySelector('.materials .container');
  if (!input || !list) return;

  var items = Array.prototype.slice.call(list.querySelectorAll('.item'));
  var noResults = document.querySelector('.no-results');
  var countEl = document.querySelector('.search-count');

  function normalize(text) {
    return (text || '').toLowerCase().trim();
  }

  function applyFilter() {
    var query = normalize(input.value);
    var shown = 0;

    items.forEach(function (item) {
      var haystack = normalize(item.textContent);
      var match = query === '' || haystack.indexOf(query) !== -1;
      item.hidden = !match;
      if (match) shown++;
    });

    if (noResults) noResults.hidden = shown !== 0;
    if (countEl) {
      countEl.textContent = query === ''
        ? ''
        : 'Знайдено: ' + shown + ' із ' + items.length;
    }
  }

  input.addEventListener('input', applyFilter);
});
