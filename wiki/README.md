# Google Search Reconstruction — Wiki

**Исследовательская основа: 4 ноября 2026 · Навигация обновлена 9 ноября 2026. R001–R041 и R043–R048; R042 (AI Search) отложен по решению пользователя.** Цель — не пересказывать только Google Search Central, а объединять судебные свидетельства, утечки, патенты, исследования и реальные SEO-наблюдения в проверяемую систему.

## С чего начать

**[Для первого визита — начать здесь](../docs/START_HERE.md)** · [Актуальные и архивные документы](../docs/DOCUMENT_STATUS.md). Хронология R### ниже сохраняет датированный исследовательский контекст.


**[SEO Academy — Junior → Junior+ → Middle → Middle+ → Senior](../training/README.md)** — практикум, критерии оценки компетенций A–G, защита заданий и гайд наставнику.

**[Новый раздел «Кейсы и конкуренты»](../docs/cases/README.md)** — исторические наблюдения по KR/ID/PH/BD, методика, пилоты и шаблоны подтверждённых результатов.

**[Новый каталог 14 SEO-стратегий](../docs/strategies/README.md)** — выбор по задаче, план внедрения, метрики и стоп-условия. [Все 18 направлений](../docs/strategies/DIRECTION_INDEX.md).

**[Новая диагностика SEO по симптомам: 10 сценариев](../docs/diagnostics/README.md)** — факты, гипотезы, проверки, действия и шаблон кейса.

**[Новая карта механизмов Google: 10 карточек, M001–M025](../docs/mechanisms/README.md)** — объяснения, подтверждения, SEO-проверки и связанные исследования.

**Middle+/Senior: [R048 — Карта 18 SEO-направлений и 96 связей с механизмами Google](DIRECTION_SIGNAL_MAP_048.md)** — точные ID и границы доказательности.

**Middle+/Senior: [R046 — Внедряемые SEO-схемы и эксперименты](SENIOR_SEO_PLAYBOOK_046.md)** — 14 сценариев с точными условиями, действиями, метриками и stop-критериями.

0. **[Новый учебник R045: Google SEO от джуна до мидла](SEO_JUNIOR_MIDDLE_HANDBOOK_045.md)** — 16 глав, 7 кейсов, 24 проверочных вопроса и рабочий чек-лист.
1. [Почему URL не в ТОПе — диагностическое дерево](DIAGNOSE_NO_TOP.md)
2. [Ошибки GSC, Ahrefs и SERP-измерений](METRICS_AND_GSC_LIMITS.md)
3. [25 механизмов Google и степень наблюдаемости](MECHANISMS_INDEX.md)
4. [Глоссарий](GLOSSARY_RU.md)
5. [Шаблон кейса](CASE_REPORT_TEMPLATE.md)

## Теоретические разделы

- [Обход, индекс, отбор кандидатов](SEARCH_PIPELINE.md)
- [Canonical, alternate names, дубликаты и Site Diversity](CANONICAL_AND_SERVING.md)
- [История дропов, ссылок и 301](TEMPORAL_SIGNAL_LIFECYCLE.md)
- [Взаимодействие факторов, T*, Q*, Navboost](QUERY_DEPENDENT_SIGNALS.md)
- [Открытые вопросы и экспериментальные планы](OPEN_QUESTIONS.md)
- [Политика источников и достоверности](EVIDENCE_POLICY.md)

## Research archive и таблицы

- [Research Atlas v5.3](../RESEARCH_ATLAS_v5.3.md) — текущая сводная версия
- [Roadmap v40](../ROADMAP_SEO_v40.md) — следующая программа
- [R030 — полная интеграция](../RESEARCH_NOTE_030_UNIFIED_DIAGNOSTIC_FRAMEWORK.md)
- [Mechanism Registry](../MECHANISM_REGISTRY_030.csv) · [Contradiction Audit](../CONTRADICTION_AUDIT_030.csv)
- [Decision Tree](../DIAGNOSTIC_DECISION_TREE_030.md) · [Rules CSV](../DECISION_RULES_030.csv)
- [Observation Dictionary](../OBSERVATION_DICTIONARY_030.csv) · [Blank observation template](../OBSERVATION_TEMPLATE_030.csv)
- [Junior guide and checklist](../training/README.md)

**Важно:** у старых Atlas/Roadmap могут быть надписи «current», отражавшие дату выпуска именно той версии. Актуальные указатели — выше. Каждый тезис wiki должен иметь дату и класс источника, границы применимости, конкурирующее объяснение и способ проверки. Скрытые Google score, веса и достоверную причину конкретного SERP-результата не выдумываем. Приватные SEO-данные не публикуем.

## R031 — Проверка диагностических правил

- [Валидация на 32 вымышленных сценариях](DIAGNOSTIC_VALIDATION_031.md)
- [Воспроизводимые тесты](../tests/test_serp_triage_031.mjs) · [Исходные сценарии](../fixtures/triage_scenarios_031.json)
- Результат тестов **не** является проверкой точности скрытых систем Google.

## R032 — Первые реальные данные SERP

- [Анализ четырёх исторических GEO-снимков](REAL_SERP_OBSERVATIONS_032.md)
- [Обезличенные агрегаты](../R032_VENDOR_SNAPSHOT_SUMMARY.json) и [парсер](../implementations/ahrefs_serp_observation_032.py)
- **Причины позиций Google пока не подтверждены:** на этапе Phase A проверены только измерения.

## Теоретические пробелы — R033

- [10 тем, которые мы изучили недостаточно](THEORY_GAPS_033.md)
- [Research R033: источники и границы выводов](../RESEARCH_NOTE_033_THEORY_GAP_AUDIT.md)
- Следующий R034: **как Google определяет самостоятельность разделов и наследование site-level качества**.
- R032 Phase B с новыми фактическими данными приостановлен по желанию пользователя.


## Новое исследование R034 — границы сайта и наследование качества

- [Когда Google считает раздел самостоятельным сайтом](SITE_SECTION_QUALITY_034.md)
- [24 источниковедческих утверждения](../EVIDENCE_REGISTER_034.csv) · [10 гипотез](../HYPOTHESIS_MATRIX_034.csv)
- [Полный R034](../RESEARCH_NOTE_034_SITE_SECTION_IDENTITY_INHERITANCE.md).
- R035 будет посвящён нейтрализации ссылок и отличию от санкций. Новые приватные данные по-прежнему не запрашиваем.


## R035 — Нейтрализация ссылок и санкции

- [Почему сайт может терять позиции без дополнительного штрафа](LINK_NEUTRALIZATION_PENALTIES_035.md)
- [Полная forensic-заметка](../RESEARCH_NOTE_035_LINK_NEUTRALIZATION_ENFORCEMENT.md) · [реестр 32 доказательств](../EVIDENCE_REGISTER_035.csv) · [12 гипотез](../HYPOTHESIS_MATRIX_035.csv)
- Следующий R036: **брендовый и навигационный интент**, связь сущностей/сайтов и типы результатов. Новые данные не запрашиваем.


## R036 — Брендовый и навигационный интент

- [Как Google различает бренд, сайт, задачу и тип источника](BRAND_NAVIGATIONAL_INTENT_036.md)
- [R036 полный разбор](../RESEARCH_NOTE_036_BRAND_NAVIGATIONAL_SITE_IDENTITY.md) · [35 доказательств](../EVIDENCE_REGISTER_036.csv) · [матрица 10 классов запросов](../QUERY_INTENT_SOURCE_MATRIX_036.csv)
- Следующий R037: язык, регион и URL-идентичность. Новые фактические данные не запрашиваем.


## R037 — международное ранжирование Google

- [Как Google соотносит язык, GEO, canonical и перевод результатов](LANGUAGE_GEO_SEARCH_037.md)
- [R037 полная теория](../RESEARCH_NOTE_037_MULTILINGUAL_GEO_SERVING.md) · [коды 14 GEO](../ASIA_LOCALE_CODE_MATRIX_037.csv) · [32 утверждения](../EVIDENCE_REGISTER_037.csv)
- Следующее исследование R038: **оригинальность и полезность контента**. Новые рабочие данные не запрашиваем.


## R038 — полезность и оригинальность контента

- [Почему длина текста не равна качеству страницы в Google](CONTENT_VALUE_ORIGINALITY_038.md)
- [Полный R038](../RESEARCH_NOTE_038_CONTENT_ORIGINALITY_VALUE.md) · [36 доказательств](../EVIDENCE_REGISTER_038.csv) · [12 измерений полезности](../CONTENT_VALUE_DIMENSIONS_038.csv)
- [14 мысленных кейсов](../CONTENT_CASE_MATRIX_038.csv) и [14 гипотез](../HYPOTHESIS_MATRIX_038.csv).
- R039 далее: **типы результатов и формирование SERP**, без новых рабочих данных.


## R039 — Формирование смешанной выдачи

- [Как Google формирует SERP: source types, блоки, позиции](SERP_SOURCE_MIX_039.md)
- [Полное исследование](../RESEARCH_NOTE_039_SERP_COMPOSITION_SOURCE_TYPES.md) · [38 подтверждённых/размеченных утверждений](../EVIDENCE_REGISTER_039.csv) · [18 типов отображения](../SERP_SURFACE_TAXONOMY_039.csv)
- [22 диагностические ловушки](../SERP_MEASUREMENT_TRAPS_039.csv) · [16 гипотез](../HYPOTHESIS_MATRIX_039.csv).
- Следующий R040 — время пересчёта и восстановления сигналов. Без новых приватных данных.


## R040 — Время пересчёта и восстановление позиций

- [Почему изменения сайта не сразу отражаются в Google](TEMPORAL_GOOGLE_CLOCKS_040.md)
- [Полный R040](../RESEARCH_NOTE_040_ASYNCHRONOUS_SIGNAL_CLOCKS.md) · [43 доказательства](../EVIDENCE_REGISTER_040.csv) · [14 различных «часов»](../TEMPORAL_CLOCKS_040.csv)
- [25 ошибок интерпретации задержек](../TEMPORAL_MYTHS_040.csv) · [16 сценариев](../TEMPORAL_CASES_040.csv) · [16 гипотез](../HYPOTHESIS_MATRIX_040.csv).
- Следующий R041 — применимость Google Reviews System. Новых приватных данных не запрашиваем.


## R041 — Авторские обзоры, языки и звёзды в Google

- [Как работает Reviews System и чем она отличается от пользовательских отзывов](REVIEWS_SYSTEM_041.md).
- [Полное исследование](../RESEARCH_NOTE_041_REVIEWS_SYSTEM_SCOPE_AND_RICH_RESULTS.md) · [34 доказательства](../EVIDENCE_REGISTER_041.csv) · [14 GEO-языков](../ASIA_REVIEWS_LANGUAGE_SCOPE_041.csv).
- [12 классов контента](../REVIEW_SYSTEM_BOUNDARY_041.csv) · [18 ситуаций](../REVIEW_CASE_MATRIX_041.csv) · [16 гипотез](../HYPOTHESIS_MATRIX_041.csv).
- Следующий R042: AI Overviews/AI Mode. Новые приватные данные не требуются.


## R043 — Page Experience, Core Web Vitals, мобильный Googlebot и JS

- [Что действительно влияет на доступность контента и удобство](PAGE_EXPERIENCE_RENDERING_043.md).
- [R043 полное исследование](../RESEARCH_NOTE_043_PAGE_EXPERIENCE_CWV_RENDERING.md) · [43 источниковых утверждения](../EVIDENCE_REGISTER_043.csv) · [CWV и измерения](../CWV_MEASUREMENT_MATRIX_043.csv).
- [20 технических сценариев](../MOBILE_RENDERING_CASES_043.csv) · [13 приоритетов](../SEO_TECHNICAL_PRIORITY_043.csv) · [20 гипотез](../HYPOTHESIS_MATRIX_043.csv).
- R042 (AI Overviews/Mode) **перенесён в отложенные, не выполнен**. Следующий R044 — полный аудит теории классического Web Search.


## R044 — Глобальная ревизия всей теории

- [Что мы реально знаем о механизмах Google, а что остаётся гипотезой](GLOBAL_THEORY_AUDIT_044.md).
- [Полное исследование](../RESEARCH_NOTE_044_GLOBAL_EVIDENCE_AUDIT.md) · [35 выводов](../KNOWLEDGE_VERDICTS_044.csv) · [25 механизмов](../MECHANISM_COVERAGE_044.csv).
- [28 разрешённых кажущихся противоречий](../RECONCILIATION_LEDGER_044.csv) · [17 текущих неразрешённых вопросов](../UNRESOLVED_GAPS_044.csv) · [статус 10 пробелов R033](../R033_GAP_RESOLUTION_044.csv).
- Следующий при желании R045 — единый методический SEO-гайд для джунов/мидлов. **R042 остаётся отложенным**, R032 Phase B — на паузе.


## R045 — Практическое обучение специалистов

- [Руководство для джуна и мидла](SEO_JUNIOR_MIDDLE_HANDBOOK_045.md) · [Полный учебник](../HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md) · [чек-лист](../SEO_DIAGNOSTIC_CHECKLIST_045.md).
- [Готовый шаблон расследования](../SEO_CASE_TEMPLATE_045.md) · [24 вопроса и ответы](../SEO_TRAINING_QUIZ_045.md) · [16-занятий программа](../LEARNING_PATH_045.csv).
- [26 доказательство/действие](../EVIDENCE_TO_ACTION_045.csv) · [10-минутная памятка](../SEO_HANDOUT_045.md) · [Методика R045](../RESEARCH_NOTE_045_TRAINING_SYNTHESIS.md).
- R042 AI Search **отложен**; R032 Phase B **по-прежнему на паузе**.


## R046 — Практические Senior SEO-схемы

- [Senior SEO Playbook](SENIOR_SEO_PLAYBOOK_046.md): 14 внедряемых механик, приёмка и rollback; не инструкция по манипулятивным PBN/клоакингу.
- [14 карточек схем](../SCHEME_REGISTER_046.csv) · [14 карточек экспериментов](../EXPERIMENT_BACKLOG_046.csv) · [12 границ риска](../SCHEME_RISK_REGISTER_046.csv).
- [R046 методика и источники](../RESEARCH_NOTE_046_IMPLEMENTABLE_SEO_SCHEMES.md) · [Atlas v5.2](../RESEARCH_ATLAS_v5.2.md) · [Roadmap v38](../ROADMAP_SEO_v38.md).
- Не запускалось на реальных сайтах в рамках этого исследования; R042 AI Search отложен.


## R047 — Конкурентная разведка серых SEO-механик

- [PBN, дропы, искусственные клики и официальность: как изучать конкурентные схемы без ложной причинности](COMPETITOR_ADVERSARIAL_SEO_047.md).
- [Шаблон реестра наблюдений](../COMPETITOR_TACTIC_EVIDENCE_047.csv) · [Roadmap v39](../ROADMAP_SEO_v39.md).
- Фактические кейсы конкурентов в R047 **не собраны**; все четыре строки CSV — шаблоны, не наблюдения. Никто не запускал манипулятивный трафик или поддельную принадлежность к бренду.


## R048 — Как разные SEO-схемы связаны с факторами и механизмами

- [18 направлений: PBN, дропы, клики, официальность и ещё 14](DIRECTION_SIGNAL_MAP_048.md), с конкретными механизмами, уровнями доказательности и ограничениями причинного вывода.
- [Все 96 связей с источниками](../DIRECTION_MECHANISM_EDGES_048.csv) · [18 направлений](../DIRECTION_PORTFOLIO_048.csv).
- [25 неверных формул и заявлений](../FALSE_FACTOR_CLAIMS_048.csv) · [15 ситуаций сочетания механизмов](../CROSS_MECHANISM_CASES_048.csv).
- [R048 исследовательская записка](../RESEARCH_NOTE_048_DIRECTION_SIGNAL_MAPPING.md) · [Atlas v5.3](../RESEARCH_ATLAS_v5.3.md) · [Roadmap v40](../ROADMAP_SEO_v40.md).
- Утверждения о скрытых Q*/T*/Navboost/PageRank не переводятся в выдуманные численные коэффициенты. Новые данные и живые сайты не затронуты.
