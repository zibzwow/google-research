# Тематическая карта знаний Google Search

[← Главная](../README.md) · [Стандарт статьи](ARTICLE_STANDARD.md) · [Политика доказательств](../wiki/EVIDENCE_POLICY.md)

**Для кого:** Junior, Middle, Senior и Team Lead. **Зачем:** найти нужное знание по задаче или механизму, перейти к проверке, действию и источникам. Карта не дублирует исследования — она связывает существующие первичные материалы.

## 1. Быстрый поиск по задаче

| Ситуация | Начать с | Углубиться |
|---|---|---|
| Страница не появляется в индексе | [Index eligibility](../INDEX_ELIGIBILITY_DIAGNOSTIC_025.md) | [Googlebot и поисковый pipeline](../wiki/SEARCH_PIPELINE.md) |
| Сайт или страница потеряли позиции | [Почему URL не в ТОПе](../wiki/DIAGNOSE_NO_TOP.md) | [Проблемы метрик GSC/SEO-сервисов](../wiki/METRICS_AND_GSC_LIMITS.md) |
| Google показывает другой URL / canonical | [Canonical и serving](../wiki/CANONICAL_AND_SERVING.md) | [История 301 и идентичности](../wiki/TEMPORAL_SIGNAL_LIFECYCLE.md) |
| Клики падают при стабильных позициях | [Диагностическое дерево](../DIAGNOSTIC_DECISION_TREE_030.md) | [Состав SERP](../wiki/SERP_SOURCE_MIX_039.md) |
| Страницы конкурируют между собой | [Senior Playbook: S03](../wiki/SENIOR_SEO_PLAYBOOK_046.md) | [Site/section identity](../wiki/SITE_SECTION_QUALITY_034.md) |
| Брендовый сайт не попадает в верхние позиции | [Бренд и навигационный интент](../wiki/BRAND_NAVIGATIONAL_INTENT_036.md) | [Типы источников в SERP](../wiki/SERP_SOURCE_MIX_039.md) |
| Нужны языковые или региональные страницы | [Мультиязычный поиск](../wiki/LANGUAGE_GEO_SEARCH_037.md) | [Временные циклы сигналов](../wiki/TEMPORAL_GOOGLE_CLOCKS_040.md) |
| Нужно разобраться во влиянии ссылок / дропов | [Ссылочная нейтрализация](../wiki/LINK_NEUTRALIZATION_PENALTIES_035.md) | [Карта SEO-направлений](../wiki/DIRECTION_SIGNAL_MAP_048.md) |
| Нужно поставить SEO-эксперимент | [Протокол эксперимента](../EXPERIMENT_PROTOCOL_012_SEO.md) | [Backlog гипотез](../EXPERIMENT_BACKLOG_046.csv) |
| Нужно разобрать конкурента | [Реальные SERP-наблюдения](../wiki/REAL_SERP_OBSERVATIONS_032.md) | [Шаблон отчёта](../wiki/CASE_REPORT_TEMPLATE.md) |

**Правило диагностики:** сначала измерения и URL/индексация, затем интент и SERP, далее гипотезы о качестве, ссылках и прочих скрытых сигналах. Не называем причину установленной, пока нет различающих данных.

## 2. Обучение SEO

| Уровень | Основные материалы | Результат |
|---|---|---|
| **Junior** | [Вводный маршрут](../training/README.md), [короткий гайд](../training/GOOGLE_SEARCH_JUNIOR_GUIDE_v1.md), [шпаргалка](../training/GOOGLE_SEARCH_JUNIOR_CHEATSHEET_v1.md), [вопросы](../training/GOOGLE_SEARCH_JUNIOR_QUIZ_v1.md) | Различать crawl/index/rank, делать первичную проверку |
| **Junior → Middle** | [Полный учебник R045](../HANDBOOK_045_GOOGLE_SEARCH_SEO_RU.md), [чек-лист](../SEO_DIAGNOSTIC_CHECKLIST_045.md), [шаблон разбора](../SEO_CASE_TEMPLATE_045.md) | Самостоятельно строить SEO-диагностику |
| **Middle+ / Senior** | [Практические схемы R046](../wiki/SENIOR_SEO_PLAYBOOK_046.md), [18 направлений R048](../wiki/DIRECTION_SIGNAL_MAP_048.md) | Формировать проверяемые стратегии и ограничения |
| **Team Lead / исследователь** | [Atlas v5.3](../RESEARCH_ATLAS_v5.3.md), [Evidence Policy](../wiki/EVIDENCE_POLICY.md), [глобальный аудит R044](../wiki/GLOBAL_THEORY_AUDIT_044.md) | Проверять основания утверждений и управлять исследовательской программой |

## 3. Как работает Google: карта механизмов

**Главный указатель:** [25 исследовательских групп механизмов](../wiki/MECHANISMS_INDEX.md).

| Блок | Материалы | Ключевой вопрос |
|---|---|---|
| Обход, рендеринг, индекс | [Search pipeline](../wiki/SEARCH_PIPELINE.md) · [Mobile/Page Experience](../wiki/PAGE_EXPERIENCE_RENDERING_043.md) | Что Google способен обнаружить и обработать? |
| Дубликаты, canonical, redirect | [Canonical and Serving](../wiki/CANONICAL_AND_SERVING.md) · [Temporal Lifecycle](../wiki/TEMPORAL_SIGNAL_LIFECYCLE.md) | Какой документ и URL Google рассматривает? |
| Запрос, интент, подбор документов | [Query-dependent signals](../wiki/QUERY_DEPENDENT_SIGNALS.md) · [Brand intent](../wiki/BRAND_NAVIGATIONAL_INTENT_036.md) | Какие страницы соответствуют задаче пользователя? |
| Ссылки и граф | [Link neutralization](../wiki/LINK_NEUTRALIZATION_PENALTIES_035.md) · [Temporal lifecycle](../wiki/TEMPORAL_SIGNAL_LIFECYCLE.md) | Какие наблюдаемые связи существуют и что остаётся неизвестным? |
| Контент и качество | [Originality](../wiki/CONTENT_VALUE_ORIGINALITY_038.md) · [Site/section](../wiki/SITE_SECTION_QUALITY_034.md) · [Reviews](../wiki/REVIEWS_SYSTEM_041.md) | Как различаются качество документа, раздела и типа содержимого? |
| Международный поиск | [Language/GEO](../wiki/LANGUAGE_GEO_SEARCH_037.md) | Как сопоставлять запрос, язык, регион и страницу? |
| SERP / отображение | [Source mix](../wiki/SERP_SOURCE_MIX_039.md) · [Metrics](../wiki/METRICS_AND_GSC_LIMITS.md) | Почему видимая выдача не равна скрытому скорингу? |
| Время и обновления | [Temporal Google clocks](../wiki/TEMPORAL_GOOGLE_CLOCKS_040.md) | Когда можно ожидать измеримого обновления состояния? |

## 4. Диагностика SEO-проблем

**Алгоритм:** [Почему URL не в ТОПе](../wiki/DIAGNOSE_NO_TOP.md) → [диагностическое дерево](../DIAGNOSTIC_DECISION_TREE_030.md) → [чек-лист](../SEO_DIAGNOSTIC_CHECKLIST_045.md) → [шаблон кейса](../SEO_CASE_TEMPLATE_045.md).

- [Валидация диагностических правил R031](../wiki/DIAGNOSTIC_VALIDATION_031.md) — проверка на сценариях; не доказанная точность против реального Google.
- [Ошибки измерений](../wiki/METRICS_AND_GSC_LIMITS.md) — как не перепутать изменение позиций, спроса и интерфейса выдачи.
- [Canonical и выбранный документ](../wiki/CANONICAL_AND_SERVING.md) — publisher hint и Google-selected canonical не одно и то же.

## 5. Стратегии и действия

- [Senior SEO Playbook R046](../wiki/SENIOR_SEO_PLAYBOOK_046.md) — 14 практических сценариев с условиями запуска и критериями проверки.
- [Карта направлений R048](../wiki/DIRECTION_SIGNAL_MAP_048.md) — связи SEO-действий с возможными механизмами и пределами выводов.
- [Портфель направлений R048 (CSV)](../DIRECTION_PORTFOLIO_048.csv) и [матрица связей (CSV)](../DIRECTION_MECHANISM_EDGES_048.csv) — структурированные реестры.
- [Факты → действия (CSV)](../EVIDENCE_TO_ACTION_045.csv) — навигация между наблюдениями и возможной практикой.
- [Типичные ложные факторные выводы (CSV)](../FALSE_FACTOR_CLAIMS_048.csv) — контроль необоснованных причинных заявлений.

**Ограничение:** карта показывает возможные каналы влияния, а не вычисленные коэффициенты и не доказанную эффективность каждой тактики. Не подменяем реальную принадлежность бренду внешними «сигналами официальности».

## 6. Конкуренты, наблюдения и кейсы

- [Реальные SERP-наблюдения R032](../wiki/REAL_SERP_OBSERVATIONS_032.md) — ограничения исторических GEO-снимков и вендорских данных.
- [KR/ID competitor audit R019](../RESEARCH_NOTE_019_KR_ID_COMPETITORS.md) — пример сопоставления наблюдаемого конкурента и предположений.
- [KR screenshot/Ahrefs R020](../RESEARCH_NOTE_020_KR_SCREENSHOT_AHREFS.md) — пример необходимости сравнивать GEO, устройство и время.
- [Пилот PH_001](../pilots/PH_001/README.md) — план сбора данных, **не** доказательство результата эксперимента.
- [Шаблон кейса](../wiki/CASE_REPORT_TEMPLATE.md) — формализованный разбор с неизвестными и альтернативными объяснениями.

Перед добавлением кейса убедиться, что публикация данных разрешена, а сведения об аккаунтах, доступах и коммерческой аналитике не раскрываются.

## 7. Исследования, источники и архив

| Нужен ресурс | Ссылка |
|---|---|
| Сводная теория | [Atlas v5.3](../RESEARCH_ATLAS_v5.3.md) |
| Актуальная исследовательская программа архива | [Roadmap v40](../ROADMAP_SEO_v40.md) |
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
