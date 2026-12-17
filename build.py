# -*- coding: utf-8 -*-
"""
Генератор сторінок сайту "Куточок з охорони праці".
Скрипт потрібен лише для збірки — після того, як сайт згенеровано,
сам скрипт на GitHub Pages заливати не обов'язково (можна лишити для майбутніх правок).
"""
import os

ROOT = "/home/claude/site"

ICONS = {
    "quiz": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M9 11.5l2 2 4-4.2"/><rect x="3.5" y="3.5" width="17" height="17" rx="2"/></svg>',
    "pdf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M9.5 13.2h1.1c.7 0 1.2.5 1.2 1.1s-.5 1.1-1.2 1.1H9.5v-2.2zM9.5 15.4v1.8M13.3 13.2v4h.8c1 0 1.7-.9 1.7-2s-.7-2-1.7-2h-.8zM17 13.2h1.6M17 15.1h1.3M17 13.2v4"/></svg>',
    "present": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="4.5" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16.5V20"/><path d="M7.5 13l2.7-3 2 2L16.5 8"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M9.5 12h5M9.5 15h5M9.5 18h3"/></svg>',
    "cap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2.5 9.5L12 5l9.5 4.5L12 14z"/><path d="M6 11.5v4.3c0 1.3 2.7 2.7 6 2.7s6-1.4 6-2.7v-4.3"/><path d="M21.5 9.5v6"/></svg>',
    "book": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 5.2c-1.6-1.1-4.3-1.7-7.5-1.7v14.8c3.2 0 5.9.6 7.5 1.7 1.6-1.1 4.3-1.7 7.5-1.7V3.5c-3.2 0-5.9.6-7.5 1.7z"/><path d="M12 5.2v14.8"/></svg>',
    "law": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 3v3M12 6L6 9M12 6l6 3M4 9h4M16 9h4M4 9l-1.6 4a2.2 2.2 0 004.2 1zM20 9l-1.6 4a2.2 2.2 0 004.2 1zM8 20h8"/></svg>',
    "film": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M8 5v14M16 5v14M3 9.5h5M3 14.5h5M16 9.5h5M16 14.5h5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 5l7 7-7 7"/></svg>',
    "download": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 4v11M7.5 11.5L12 16l4.5-4.5"/><path d="M5 19.5h14"/></svg>',
    "external": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-3"/><path d="M14 4h6v6M20 4l-9.5 9.5"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 3l7 3v5.5c0 4.5-3 8-7 9.5-4-1.5-7-5-7-9.5V6z"/></svg>',
    "flame": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 21c-4 0-6.5-2.6-6.5-6 0-2.6 1.7-4 2.3-6 .6 1 1.7 1.6 2.4 1 .5-2.6-.6-5-1-6.5 3.5 1 6.8 5 6.3 8.8 1.2-.6 1.8-2 1.9-3 1.4 1.7 1.6 4 1.6 5.2 0 3.6-2.6 6.5-6.5 6.5z"/></svg>',
}

CATEGORIES = [
    dict(id="tests", title="Тести для перевірки знань",
         desc="Інтерактивні тести у форматі HTML — працівник проходить перевірку знань прямо в браузері, без встановлення програм.",
         icon="quiz", kind="test", action="Пройти тест", action_icon="arrow", ext=".html"),
    dict(id="briefings", title="Інструктажі (PDF)",
         desc="Матеріали вступного, первинного, повторного та позапланового інструктажів у форматі PDF.",
         icon="pdf", kind="pdf", action="Відкрити PDF", action_icon="download", ext=".pdf"),
    dict(id="presentations", title="Навчальні презентації",
         desc="HTML-презентації до інструктажів — наочний виклад матеріалу зі слайдами, зручно гортати з телефону.",
         icon="present", kind="presentation", action="Переглянути", action_icon="arrow", ext=".html"),
    dict(id="instructions", title="Інструкції з охорони праці",
         desc="Інструкції за професіями та видами робіт, затверджені на підприємстві.",
         icon="doc", kind="pdf", action="Відкрити", action_icon="download", ext=".pdf"),
    dict(id="internship", title="Програми стажування",
         desc="Програми стажування для новоприйнятих працівників та працівників, переведених на іншу роботу.",
         icon="cap", kind="pdf", action="Відкрити", action_icon="download", ext=".pdf"),
    dict(id="training", title="Програми підготовки",
         desc="Програми підготовки (навчання) працівників за професіями та видами робіт підвищеної небезпеки.",
         icon="book", kind="pdf", action="Відкрити", action_icon="download", ext=".pdf"),
    dict(id="regulations", title="Нормативні документи",
         desc="Посилання на чинні закони, постанови, накази, ДБН, НПАОП та інші нормативно-правові акти.",
         icon="law", kind="link", action="Перейти", action_icon="external", ext=""),
    dict(id="cartoons", title="Відео та навчальні мультфільми",
         desc="Короткі відеоролики та анімація на тему безпеки праці. Розділ наповнюється поступово.",
         icon="film", kind="video", action="Дивитись", action_icon="arrow", ext=""),
]

SECTIONS = [
    dict(id="ohorona-pratsi", short="ОП", accent="teal",
         title="Охорона праці",
         tag="Розділ 1",
         desc="Матеріали з охорони праці: інструктажі, інструкції, тести, навчальні програми та нормативні документи — усе, що потрібно працівнику МКП «Покровводоканал» під час роботи."),
    dict(id="tsyvilnyi-zahist", short="ЦЗ", accent="gold",
         title="Цивільний захист та пожежна безпека",
         tag="Розділ 2",
         desc="Матеріали з цивільного захисту та пожежної безпеки: дії у надзвичайних ситуаціях, інструктажі, тести, навчальні програми та нормативні документи."),
]

ORG_NAME = "МКП «Покровводоканал»"
SITE_NAME = "Куточок з охорони праці"


def icon(key, cls="icon"):
    return f'<span class="{cls}" aria-hidden="true">{ICONS[key]}</span>'


def nav(depth, active_section=None):
    base = "../" * depth
    items = [(f"{base}index.html", "Головна", None)]
    for s in SECTIONS:
        items.append((f"{base}{s['id']}/index.html", s["title"], s["id"]))
    lis = []
    for href, label, sid in items:
        cls = ' class="is-active"' if sid and sid == active_section else ""
        lis.append(f'<li><a href="{href}"{cls}>{label}</a></li>')
    return "\n          ".join(lis)


def head(title, depth=0, is_home=False):
    base = "../" * depth
    page_title = SITE_NAME if is_home else f"{title} — {SITE_NAME}"
    return f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{page_title}</title>
<meta name="description" content="{SITE_NAME}, {ORG_NAME}: інструктажі, інструкції, тести та нормативні документи з охорони праці, цивільного захисту та пожежної безпеки.">
<link rel="icon" href="{base}assets/img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/css/style.css">
</head>
"""


def header_html(depth, active_section=None):
    base = "../" * depth
    return f"""<body>
<a class="skip-link" href="#main">Перейти до вмісту</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="{base}index.html">
      <img src="{base}assets/img/logo.png" alt="Логотип кабінету охорони праці {ORG_NAME}">
      <span class="brand-text"><strong>{SITE_NAME}</strong><span>{ORG_NAME}</span></span>
    </a>
    <button class="nav-toggle" aria-label="Відкрити меню" aria-expanded="false"><span></span></button>
    <nav class="main-nav" aria-label="Основна навігація">
      <div class="container">
        <ul>
          {nav(depth, active_section)}
        </ul>
      </div>
    </nav>
  </div>
</header>
"""


def footer_html(depth):
    base = "../" * depth
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="foot-col">
      <strong>{SITE_NAME}</strong><br>
      {ORG_NAME} — кабінет охорони праці.<br>
      Відскануйте QR-код у цеху будь-коли, щоб знайти потрібний інструктаж, інструкцію чи тест.
    </div>
    <div class="foot-col">
      Помітили помилку або застарілий документ?<br>
      Повідомте інженеру з охорони праці підприємства.<br>
      <a href="{base}index.html">На головну сторінку</a>
    </div>
  </div>
</footer>
<script src="{base}assets/js/main.js"></script>
</body>
</html>
"""


def breadcrumbs(depth, crumbs):
    # crumbs: list of (label, href|None)
    parts = []
    for i, (label, href) in enumerate(crumbs):
        if href:
            parts.append(f'<a href="{href}">{label}</a>')
        else:
            parts.append(f'<span>{label}</span>')
        if i < len(crumbs) - 1:
            parts.append('<span class="sep">/</span>')
    return f'<div class="breadcrumbs"><div class="container">{" ".join(parts)}</div></div>'


# -------------------------------------------------------------------------
# ГОЛОВНА СТОРІНКА
# -------------------------------------------------------------------------
def build_home():
    tiles = []
    for s in SECTIONS:
        gold_cls = " is-gold" if s["accent"] == "gold" else ""
        ic = "shield" if s["accent"] == "teal" else "flame"
        tiles.append(f"""      <a class="direction-tile{gold_cls}" href="{s['id']}/index.html">
        {icon(ic)}
        <div>
          <h3>{s['title']}</h3>
          <p>{s['desc']}</p>
        </div>
        {icon('arrow','arrow')}
      </a>""")

    html = head(SITE_NAME, depth=0, is_home=True) + header_html(0) + f"""
<main id="main">
  <section class="hero hero--home">
    <div class="container">
      <img class="hero-logo" src="assets/img/logo.png" alt="">
      <div class="hero-copy">
        <h1>{SITE_NAME}</h1>
        <p class="hero-sub">Інструктажі, інструкції, навчальні матеріали, тести та нормативні документи з охорони праці, цивільного захисту та пожежної безпеки — в одному місці, доступно з будь-якого телефону за QR-кодом у цеху.</p>
        <p class="hero-org">{ORG_NAME} · кабінет охорони праці</p>
      </div>
    </div>
  </section>

  <section class="directions">
    <div class="container">
      <h2>Виберіть напрямок</h2>
      <div class="direction-grid">
{chr(10).join(tiles)}
      </div>
    </div>
  </section>
</main>
""" + footer_html(0)
    write(os.path.join(ROOT, "index.html"), html)


# -------------------------------------------------------------------------
# ГОЛОВНА СТОРІНКА РОЗДІЛУ (ohorona-pratsi/index.html, tsyvilnyi-zahist/index.html)
# -------------------------------------------------------------------------
def build_section_hub(section):
    gold_cls = " is-gold-section" if section["accent"] == "gold" else ""
    hero_cls = "is-gold" if section["accent"] == "gold" else "is-teal"

    # Ця сторінка лежить у /<section>/index.html, тобто на глибині 1 від кореня сайту.
    html = head(section["title"], depth=1) + header_html(1, active_section=section["id"]) + f"""
<main id="main" class="{gold_cls.strip()}">
  {breadcrumbs(1, [("Головна", "../index.html"), (section['title'], None)])}
  <section class="hero hero--section {hero_cls}">
    <div class="container">
      <span class="hero-tag">{section['tag']}</span>
      <h1>{section['title']}</h1>
      <p class="hero-desc">{section['desc']}</p>
    </div>
  </section>

  <section class="catalog">
    <div class="container">
      <h2>Матеріали розділу</h2>
      <div class="catalog-list">
{chr(10).join(f"""      <a class="catalog-row" href="{c['id']}.html">
        {icon(c['icon'])}
        <div class="row-text">
          <h3>{c['title']}</h3>
          <p>{c['desc']}</p>
        </div>
        {icon('arrow','arrow')}
      </a>""" for c in CATEGORIES)}
      </div>
    </div>
  </section>
</main>
""" + footer_html(1)

    write(os.path.join(ROOT, section["id"], "index.html"), html)


# -------------------------------------------------------------------------
# СТОРІНКА КАТЕГОРІЇ (напр. ohorona-pratsi/tests.html)
# -------------------------------------------------------------------------
def sample_items(section, cat):
    """Повертає 2 приклади-заглушки, щоб було видно формат заповнення."""
    sid = section["id"]
    items = []
    if cat["kind"] == "link":
        items.append(dict(
            title="Закон України «Про охорону праці»",
            desc="Основний закон, що регулює питання охорони праці в Україні.",
            href="https://zakon.rada.gov.ua/laws/show/2694-12",
            meta="Актуальна редакція — перевіряйте дату оновлення на сайті zakon.rada.gov.ua"))
        items.append(dict(
            title="НПАОП (за профілем підприємства)",
            desc="Нормативно-правовий акт з охорони праці, що стосується виробничих процесів водоканалу.",
            href="#",
            meta="Приклад — замініть посилання на потрібний документ"))
    else:
        ext = cat["ext"]
        folder = cat["id"] if cat["kind"] != "pdf" else "pdf"
        prefix = "" if cat["kind"] != "pdf" else f"{cat['id']}-"
        items.append(dict(
            title=f"Приклад: Вступний інструктаж з охорони праці",
            desc="Короткий опис — для кого призначений матеріал і що він охоплює.",
            href=f"files/{folder}/{prefix}example-1{ext}",
            meta="Приклад файлу — замініть на реальний матеріал"))
        items.append(dict(
            title=f"Приклад: Інструктаж на робочому місці",
            desc="Короткий опис матеріалу.",
            href=f"files/{folder}/{prefix}example-2{ext}",
            meta="Приклад файлу — замініть на реальний матеріал"))
    return items


def item_block(item, cat, gold):
    btn_bg = ""
    target = ' target="_blank" rel="noopener"' if cat["kind"] in ("link", "video") else ""
    return f"""      <!-- ====== ОДИН МАТЕРІАЛ: цей блок можна копіювати ====== -->
      <article class="item">
        <div class="item-text">
          <h3>{item['title']} <span class="example-flag">приклад</span></h3>
          <p>{item['desc']}</p>
          <span class="meta">{item['meta']}</span>
        </div>
        <a class="btn" href="{item['href']}"{target}>
          {icon(cat['action_icon'])}
          {cat['action']}
        </a>
      </article>
      <!-- ====== КІНЕЦЬ БЛОКУ МАТЕРІАЛУ ====== -->
"""


def build_category_page(section, cat):
    gold_cls = " is-gold-section" if section["accent"] == "gold" else ""
    items = sample_items(section, cat)
    items_html = "\n".join(item_block(it, cat, section["accent"] == "gold") for it in items)

    how_to = {
        "pdf": "Покладіть PDF-файл у відповідну теку <code>files/pdf/</code> цього розділу та вкажіть шлях до нього в атрибуті <code>href</code>.",
        "test": "Створіть HTML-файл тесту (наприклад, на основі простого тесту з варіантами відповідей) і покладіть його в теку <code>files/tests/</code>, вкажіть шлях у <code>href</code>.",
        "presentation": "Створіть HTML-презентацію (слайди простими блоками <code>&lt;section&gt;</code> або готовим шаблоном) і покладіть у теку <code>files/presentations/</code>.",
        "link": "Вкажіть пряме посилання на офіційний текст документа (наприклад, zakon.rada.gov.ua) в атрибуті <code>href</code>.",
        "video": "Коли з'являться відео — вставте посилання на файл або, наприклад, вбудований плеєр YouTube/Vimeo в атрибут <code>href</code> або замініть посилання на тег <code>&lt;video&gt;</code> чи <code>&lt;iframe&gt;</code>.",
    }[cat["kind"]]

    comment_instructions = f"""
      <!--
        ЯК ДОДАТИ НОВИЙ МАТЕРІАЛ НА ЦЮ СТОРІНКУ:
        1) Скопіюйте один блок "article class=item" нижче цілком (від коментаря ОДИН МАТЕРІАЛ
           до коментаря КІНЕЦЬ БЛОКУ МАТЕРІАЛУ) і вставте копію одразу після останнього
           наявного блоку article class=item.
        2) У скопійованому блоці змініть:
           - заголовок усередині <h3> (і приберіть позначку "приклад" — <span class="example-flag">...</span>)
           - опис усередині <p>
           - дату/примітку в <span class="meta">...</span>
           - посилання href="..." на свій файл або сторінку
        3) {how_to}
        4) Два блоки вище позначені словом "приклад" — їх можна видалити, коли з'являться реальні матеріали,
           або лишити як орієнтир формату.
      -->
"""

    html = head(cat["title"], depth=1) + header_html(1, active_section=section["id"]) + f"""
<main id="main" class="{gold_cls.strip()}">
  {breadcrumbs(1, [("Головна", "../index.html"), (section['title'], "index.html"), (cat['title'], None)])}

  <section class="materials-intro">
    <div class="container">
      <h2>{cat['title']}</h2>
      <p>{cat['desc']}</p>
    </div>
  </section>

  <section class="materials">
    <div class="container">
{comment_instructions}
{items_html}
    </div>
  </section>
</main>
""" + footer_html(1)

    write(os.path.join(ROOT, section["id"], f"{cat['id']}.html"), html)


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)


if __name__ == "__main__":
    build_home()
    for s in SECTIONS:
        build_section_hub(s)
        for c in CATEGORIES:
            build_category_page(s, c)
    print("DONE")
