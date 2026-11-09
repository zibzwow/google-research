# Тематическая карта знаний Google Search

[← Главная](../README.md) · [Начать здесь](START_HERE.md) · [Обучение Junior → Senior](../training/README.md) · [Диагностика по симптомам](diagnostics/README.md) · [SEO-стратегии](strategies/README.md) · [Кейсы и конкуренты](cases/README.md) · [Стандарт статьи](ARTICLE_STANDARD.md) · [Политика доказательств](../wiki/EVIDENCE_POLICY.md)

**Для кого:** Junior, Middle, Senior и Team Lead. **Зачем:** найти нужное знание по задаче или механизму, перейти к проверке, действию и источникам. Карта не дублирует исследования — она связывает существующие первичные материалы.

## 1. Быстрый поиск по задаче

**Если вы здесь впервые:** [короткий маршрут из 5 разделов](START_HERE.md). В таблице ниже первый переход всегда ведёт в поддерживаемый практический документ, а второй — в более глубокий источник.

| Ситуация | Начать с | Углубиться |
|---|---|---|
| Страница не появляется в индексе | [Диагностика: нет в индексе](diagnostics/01-not-indexed.md) | [Механизмы M001–M004](mechanisms/01-crawl-index.md) |
| Упали позиции сайта или URL | [Диагностика падения](diagnostics/03-rank-drop.md) | [GSC, CTR, позиции](mechanisms/09-measurement.md) |
| Google показывает другой URL / canonical | [Неправильный canonical](diagnostics/02-wrong-canonical.md) | [Идентичность URL](mechanisms/02-canonical-redirects.md) |
| Клики падают при стабильных позициях | [CTR и клики](diagnostics/05-clicks-ctr.md) | [SERP, сниппет и измерения](mechanisms/09-measurement.md) |
| Страницы конкурируют между собой | [Каннибализация](diagnostics/10-cannibalization.md) | [S03 — стратегия](strategies/S03-cannibalization.md) |
| Брендовый сайт не ранжируется по нужному запросу | [Indexed, но нет в топе](diagnostics/04-indexed-no-top.md) | [Интент и кандидаты](mechanisms/03-query-retrieval.md) |
| Нужны языковые или региональные страницы | [GEO/язык](diagnostics/08-geo-language.md) | [S06 — локализация](strategies/S06-geo-localization.md) |
| Нужно разобраться в ссылках, дропах или истории | [Ссылки и история](mechanisms/05-links-history.md) | [18 направлений и границы доказательности](strategies/DIRECTION_INDEX.md) |
| Нужно поставить SEO-эксперимент | [Протокол теста](strategies/EXPERIMENT_PROTOCOL.md) | [S14 — контроль причинности](strategies/S14-controlled-experiment.md) |
| Нужно разобрать конкурента | [Протокол аудита конкурента](cases/COMPETITOR_AUDIT.md) | [OBS-002 — KR/ID](cases/OBS-002-kr-id-competitor-serp.md) |

**Правило:** сначала измерения, URL и индексация, затем интент и SERP, далее гипотезы о качестве, ссылках и других сигналах. Не объявляем причину установленной, пока нет различающих данных.

## 2. Обучение SEO

**Главный вход:** [SEO Academy — пять грейдов, задания и аттестация учебных навыков](../training/README.md). Программа связана с механизмами M001–M025, десятью диагностиками, 14 S-стратегиями и кейсами наблюдений.

| Трек | Что освоить | Обязательные задания |
|---|---|---|
| [Junior](../training/paths/JUNIOR.md) | Crawl/index/canonical, GSC и корректные наблюдения | T01–T03 |
| [Junior+](../training/paths/JUNIOR_PLUS.md) | Самостоятельная ограниченная диагностика, canonical/redirect, GEO | T03–T05 |
| [Middle](../training/paths/MIDDLE.md) | Конкуренты, поисковый интент, гипотезы и базовый дизайн эксперимента | T06–T08 |
| [Middle+](../training/paths/MIDDLE_PLUS.md) | Контроль пилотов, приоритеты нескольких GEO и качество чужой работы | T08–T10 |
| [Senior](../training/paths/SENIOR.md) | Стратегия исследований, доказательность, риски и менторинг | T09–T11 |

**Как учиться и проверять:** [11 заданий](../training/EXERCISES.md) · [рубрика компетенций A–G](../training/ASSESSMENT.md) · [обзор наставнику и 1:1](../training/MENTOR_GUIDE.md) · [матрица CSV](../training/LEARNING_MATRIX.csv).

**Первичные материалы не потеряны:** [вводный гайд Junior](../training/GOOGLE_SEARCH_JUNIOR_GUIDE_v1.md), [шпаргалка](../training/GOOGLE_SEARCH_JUNIOR_CHEATSHEET_v1.md), [вопросы](../training/GOOGLE_SEARCH_JUNIOR_QUIZ_v1.md), [полный учебник R045](../HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md), [предложенный график 16 занятий](../LEARNING_PATH_045.csv).

> Шкала обучения — способ проверять практику, **не** автоматическая аттестация персонала и не обещание повышения грейда. Заполненные персональные оценки не публиковать в репозитории.

## 3. Как работает Google: карта механизмов

**Главный вход:** [Каталог карточек механизмов M001–M025](mechanisms/README.md) — объяснения, доказательства, наблюдаемые признаки, практические шаги и исследовательские источники.

| Тема | Карточка | Что даёт SEO-специалисту |
|---|---|---|
| Обход, рендеринг, индекс | [M001–M004](mechanisms/01-crawl-index.md) | Диагностика обнаружения, контента и индекса |
| Canonical, редиректы, альтернативные URL | [M005–M007](mechanisms/02-canonical-redirects.md) | Разделение технического и отображаемого URL |
| Запрос, семантика, кандидаты | [M008–M011](mechanisms/03-query-retrieval.md) | Анализ интента и вариантов релевантных документов |
| Релевантность, качество и ML | [M012, M013, M016, M017](mechanisms/04-relevance-quality.md) | Доказательные границы T*, Q* и контентных изменений |
| Ссылки и исторические данные | [M014, M018](mechanisms/05-links-history.md) | Разбор ссылочных профилей, истории и рисков |
| Исторические click-сигналы | [M015](mechanisms/06-user-interactions.md) | Отделение Navboost от наблюдаемого CTR |
| Дедупликация и состав SERP | [M020–M022](mechanisms/07-serp-serving.md) | Понимание URL, типов результатов и site diversity |
| Core/spam updates | [M019, M023](mechanisms/08-spam-updates.md) | Дифференциальная диагностика падений |
| GSC, трекеры и CTR | [M024–M025](mechanisms/09-measurement.md) | Корректное сравнение измерений |
| Международные версии | [Языки/GEO](mechanisms/10-language-geo.md) | hreflang, региональная релевантность, локальный контент |

**Уточнение:** ID M001–M025 — внутренний исследовательский словарь, не подтверждённые публичные названия сигналов Google. Для полноты и доказательности см. [старый обзор](../wiki/MECHANISMS_INDEX.md) и [реестр](../MECHANISM_REGISTRY_030.csv).

## 4. Диагностика SEO-проблем

**Главный вход:** [10 диагностических сценариев и дерево выбора](diagnostics/README.md). Для каждого сценария есть цепочка «симптом → возможные причины → проверка → действие → критерий результата», а также ссылки на механизмы Google.

| Симптом | Диагностика |
|---|---|
| Нет в индексе / Google видит не тот canonical | [Не индексируется](diagnostics/01-not-indexed.md) · [Неверный canonical](diagnostics/02-wrong-canonical.md) |
| Падение ранга / индекс есть, но нет в топе | [Падение позиций](diagnostics/03-rank-drop.md) · [Не в топе](diagnostics/04-indexed-no-top.md) |
| Снижение кликов или показов | [Клики/CTR](diagnostics/05-clicks-ctr.md) · [Показы/спрос](diagnostics/06-impressions.md) |
| Переезд / GEO / sitewide | [301 и миграция](diagnostics/07-migration.md) · [GEO/язык](diagnostics/08-geo-language.md) · [Sitewide/update](diagnostics/09-sitewide-update.md) |
| Несколько страниц по одному запросу | [Каннибализация](diagnostics/10-cannibalization.md) |

**Рабочие артефакты:** [шаблон кейса](diagnostics/CASE_TEMPLATE.md) · [исходный одностраничный чек-лист R045](../SEO_DIAGNOSTIC_CHECKLIST_045.md) · [историческое дерево R030](../DIAGNOSTIC_DECISION_TREE_030.md) · [R031 синтетическая проверка методики](../wiki/DIAGNOSTIC_VALIDATION_031.md).

## 5. SEO-стратегии и проверка результата

**Главная точка входа:** [Каталог 14 практических схем R046](strategies/README.md). Каждая стратегия содержит триггер, шаги, механизмы Google, метрики, стоп-критерии, связь с диагностикой и первоисточники.

| Цель | Что открыть |
|---|---|
| Исправить блокер индекса / identity | [S13 — Googlebot](strategies/S13-mobile-rendering.md) · [S02 — canonical](strategies/S02-canonical-repair.md) · [S10 — миграция](strategies/S10-site-migration.md) |
| Улучшить соответствие запросам | [S01 — интент](strategies/S01-intent-map.md) · [S03 — каннибализация](strategies/S03-cannibalization.md) · [S05 — оригинальная информация](strategies/S05-original-value.md) |
| Выстроить структуру и GEO | [S04 — внутренние ссылки](strategies/S04-internal-links.md) · [S06 — локализация](strategies/S06-geo-localization.md) · [S12 — URL-портфель](strategies/S12-portfolio-cleanup.md) |
| Работать с представлением источника | [S07 — snippet](strategies/S07-snippet-ctr.md) · [S08 — издатель](strategies/S08-publisher-identity.md) · [S11 — разделы](strategies/S11-section-reputation.md) |
| Получать независимые цитирования | [S09 — earned editorial links](strategies/S09-editorial-citations.md) |
| Проверять влияние изменения | [S14 — эксперимент](strategies/S14-controlled-experiment.md) · [протокол](strategies/EXPERIMENT_PROTOCOL.md) |

**Полная связь R048:** [18 направлений D01–D18](strategies/DIRECTION_INDEX.md), включая исследовательские и дополнительные темы, с разграничением применимости и доказательности. [Границы исследовательских направлений](strategies/RESEARCH_DIRECTIONS.md) не позволяют выдавать изучение PBN/дропов/кликов/имитации бренда за доказанное внедрение.

**Первичные документы:** [R046 Senior Playbook](../wiki/SENIOR_SEO_PLAYBOOK_046.md) · [R048 map](../wiki/DIRECTION_SIGNAL_MAP_048.md) · [14 предложенных экспериментов](../EXPERIMENT_BACKLOG_046.csv) — **планы**, а не полученные экспериментальные результаты.

## 6. Конкуренты, наблюдения и кейсы

**Главный вход:** [Каталог наблюдений и кейсов](cases/README.md). В нём исторические наблюдения отделены от планов пилотов и результатов вмешательств; повторно использованные выгрузки не считаются независимыми подтверждениями.

| Хочу разобраться | Материал |
|---|---|
| Как читать Ahrefs SERP export, даты и PAA | [OBS-001 — 4 GEO](cases/OBS-001-four-geo-serp.md) |
| Почему KR и ID дают разные наборы сайтов | [OBS-002 — сравнение конкурентов](cases/OBS-002-kr-id-competitor-serp.md) |
| Можно ли сравнивать RU Ads Preview с KO обычной выдачей | [OBS-003 — разные режимы](cases/OBS-003-kr-screenshot-comparability.md) |
| Как поставить полевой пилот по PH | [PILOT-001 — план](cases/PILOT-001-ph-ranking.md) |
| Как проводить аудит любого SEO-конкурента | [Протокол конкурентного анализа](cases/COMPETITOR_AUDIT.md) |
| Как задокументировать результаты своей команды | [Шаблон кейса](cases/CASE_TEMPLATE.md) · [статусы](cases/METHODOLOGY.md) · [реестр CSV](cases/CASE_REGISTRY.csv) |

**Оригиналы и источники:** [R018](../RESEARCH_NOTE_018_DESKTOP_BRAND_SERP.md), [R019](../RESEARCH_NOTE_019_KR_ID_COMPETITORS.md), [R020](../RESEARCH_NOTE_020_KR_SCREENSHOT_AHREFS.md), [R032](../RESEARCH_NOTE_032_VENDOR_OBSERVATIONAL_AUDIT.md), [PH_001](../pilots/PH_001/README.md).

**Ограничение:** пока в каталоге нет публично задокументированных завершённых SEO-вмешательств с причинно оценённым эффектом. Рабочие owner GSC, трекеры, бизнес-метрики и сырые данные не копировать в репозиторий.

## 7. Исследования, источники и архив

[Карта статусов актуальных и исторических материалов](DOCUMENT_STATUS.md) · [Аудит структуры и связности](AUDIT_2026-11-09.md).

| Нужен ресурс | Ссылка |
|---|---|
| Сводная теория | [Atlas v5.3](../RESEARCH_ATLAS_v5.3.md) |
| Последняя нумерованная исследовательская программа (2026-11-04) | [Roadmap v40](../ROADMAP_SEO_v40.md) |
| Состояние доказательности | [R044 Global Audit](../RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md) · [Knowledge Verdicts CSV](../KNOWLEDGE_VERDICTS_044.csv) |
| Открытые вопросы | [Open Questions](../wiki/OPEN_QUESTIONS.md) · [Theory Gaps](../wiki/THEORY_GAPS_033.md) |
| Реестр механизмов | [Mechanism Registry CSV](../MECHANISM_REGISTRY_030.csv) |
| Политика источников | [Evidence Policy](../wiki/EVIDENCE_POLICY.md) |
| Термины | [Русский глоссарий](../wiki/GLOSSARY_RU.md) |
| Хронология исследований | [Исторический README](../RESEARCH_HISTORY.md) |

Исследования **R001–R048** — идентификаторы этапов проекта, а не рекомендуемый порядок чтения. R042 (AI Search) отложен. Старые утверждения «CURRENT» в архивных документах относятся к соответствующей дате выпуска.

## 8. Как устроена связность знаний

При добавлении новой темы желательно соединить **четыре слоя**:

1. **Механизм:** что документировано и насколько достоверно.
2. **Симптом/задача:** при каких наблюдениях вопрос возникает.
3. **Действие или эксперимент:** какая проверка отличит гипотезы.
4. **Доказательства:** точная ссылка на источник/данные и датированный результат.

Новый документ создавать только если существующий материал нельзя расширить без потери ясности. [Шаблон и правила оформления](ARTICLE_STANDARD.md).
