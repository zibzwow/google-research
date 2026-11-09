# Карта 25 механизмов Google — не список секретных весов

> **Новая подробная версия:** [Карточки M001–M025 и 10 тематических разделов](../docs/mechanisms/README.md). Здесь сохранён краткий обзор и ссылки на исходные материалы.

Полный [Machine-readable Mechanism Registry](../MECHANISM_REGISTRY_030.csv) связывает механизм, источник, область применения и проверяемые признаки.

| Слой | Что изучать | Что наблюдается |
|---|---|---|
| Обход и индекс | [Search Pipeline](SEARCH_PIPELINE.md) и [R025](../RESEARCH_NOTE_025_CANDIDATE_FILTERING_SEMANTIC_RETRIEVAL.md) | HTTP, robots, рендеринг, индекс GSC |
| Идентичность документа | [Canonical and Serving](CANONICAL_AND_SERVING.md) | Redirect, выбранный canonical, другой URL в SERP |
| Запрос и намерение | [Query-dependent signals](QUERY_DEPENDENT_SIGNALS.md) | Типы результатов и соответствие задаче |
| Ссылки и история | [Temporal lifecycle](TEMPORAL_SIGNAL_LIFECYCLE.md) | История ссылок и изменения содержания |
| Кандидаты и ранжирование | [R026](../RESEARCH_NOTE_026_STAGE_ECONOMICS_USER_DATA.md) и [R029](../RESEARCH_NOTE_029_QUERY_CONDITIONED_SIGNAL_INTERACTIONS.md) | Только внешние результаты, скрытые значения не видны |
| SERP и измерение | [Проблемы метрик](METRICS_AND_GSC_LIMITS.md) | Rank/GEO/device, CTR, показы, source type |

Доказательность источника и актуальность его использования — **две разные оси**. Более подробно: [Evidence Policy](EVIDENCE_POLICY.md), [28 исправленных противоречий](../CONTRADICTION_AUDIT_030.csv).
