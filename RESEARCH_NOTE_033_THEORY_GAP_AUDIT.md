# R033 — Теоретический аудит пробелов Google Ranking Research (без новых пользовательских данных)

**Дата:** 2026-11-03. **Статус:** ревизия источников и покрытия R001–R032; **не** новая формула, **не** реальная SEO-интервенция и **не** проверка Google 2026 runtime.

## Постановка

Пользователь хочет временно продолжать **чистую теорию**: не предоставлять новые фактические данные GSC, Ahrefs или сайтов. R032 Phase B (независимая проверка на реальных данных) отложена. Мы проверили состав GitHub (исторические R001–R032, в частности R013–R017, R024, R027–R032), затем сопоставили изученные темы с современными первоисточниками, политиками и независимыми исследованиями.

**Вывод:** мы относительно подробно реконструировали списки и классы сигналов, но недостаточно исследовали **ситуации, когда изменяется единица оценки или область действия сигнала** (page/host/section/site, query class, locale, policy/serving feature). Это сейчас важнее поиска ещё одного универсального фактора.

## Приоритеты: 10 исследовательских пробелов

Полная машиночитаемая таблица: [THEORY_GAP_REGISTER_033.csv](THEORY_GAP_REGISTER_033.csv).

### P0-1. Наследование site-level качества и границы раздела (R034)

**Новая особенно сильная находка:**
- В [блоге Google от 19.11.2024](https://developers.google.com/search/blog/2024/11/site-reputation-abuse) Google подтверждает, что может отделять самостоятельные или резко отличающиеся разделы сайта и оценивать их как отдельный сайт — независимо от того, установлено ли нарушение site reputation abuse. Это **не обязательно штраф**; раздел перестаёт получать часть преимуществ от сигналов основной площадки.
- Обновлённая [Site Reputation Policy](https://developers.google.com/search/docs/essentials/spam-policies) (2026) прямо гласит, что Google **обычно предполагает**, что качество новой страницы соответствует общей оценке страниц домена. Когда часть сайта классифицируется как независимая из-за нарушения, эта презумпция может перестать действовать. В разъяснениях сказано, что отделение **не приводит к немедленному обнулению** всех site-level сигналов и что сам факт классификации **не используется как ranking signal**.
- [28.08.2026 Google Blog](https://developers.google.com/search/blog/2026/08/update-site-reputation-policy) разграничивает последствия ручных санкций за site reputation abuse для поисков **в EEA** и **за её пределами** с 30.08.2026. **Это специфическая политика для стороннего содержимого на established host, не доказательство универсального разбиения любых папок или обязательного бана казино/дропов.**
- Ранее R014–R015 документировали `siteChunk`, `secondarySiteChunk`, NSR и page-vs-site качество из архивной Content Warehouse схемы, но **нет доказательства**, что `siteChunk` = современная политика категорий/самостоятельных разделов.

**Изучать:** как определить единицу site identity и quality inheritance при конфликте owner/topic/template/link graph/URL path; чем отличается independent site classification от manual action/algorithmic demotion; можно ли иметь site-level оценки с разными scopes одновременно.

**Не утверждать:** «Google автоматически обнуляет вес всех ссылок при чужой теме», «папка /casino/ всегда считается отдельным сайтом», «в EEA нет антиспама».

### P0-2. Brand/entity + navigational-intent arbitration (R036)

R017 различил branded и website intent, R024 — rewrites, R029 — query-dependent quality. **Недостаток:** не описана полноценная теория того, как mixed-intent head-term допускает official brand, alternative commercial pages, app stores, forums, reviews, Wikipedia и многократные URL одного хоста. Разделить **query interpretation**, **entity disambiguation**, **site-seeking behavior**, **candidate/source type selection** и **user-specific display**. Не выдавать брендовый search volume за единственный siteAuthority.

Источники: [Google how ranking works](https://www.google.com/search/howsearchworks/how-search-works/ranking-results/), [R017](RESEARCH_NOTE_017_BRAND_INTENT_SOURCE_TYPE.md), [US9760641B1 site quality patent](https://patents.google.com/patent/US9760641B1/en). Последний — **патент, не live formula**.

### P0-3. Link-credit neutralization ≠ penalty ≠ core quality downgrade (R035)

[Google Spam Updates](https://developers.google.com/search/docs/appearance/spam-updates) прямо поясняет: нейтрализация прежнего положительного эффекта спамных ссылок может привести к потере ранжирования; исправление ссылок не возвращает тот старый эффект само по себе. Это не равно персональной manual action и не даёт точного веса/порога. [Google Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies) отдельно описывает link spam, scaled content abuse и expired domain abuse.

Нужно разложить **(A)** игнорирование конкретного источника/ребра, **(B)** отрицательный site-level/section-level сигнал, **(C)** manual action, **(D)** изменившийся запрос/конкуренты и **(E)** потерю старой привилегии без наказания; внешне они могут быть неразличимы.

### P0-4. Cross-language / cross-geo retrieval and presentation (R037)

[Google hreflang guidance](https://developers.google.com/search/docs/specialty/international/localized-versions) говорит, что `hreflang` помогает выбрать подходящую версию, но сам язык страницы определяется **алгоритмом**, а не `hreflang`/HTML `lang`; переведённые main-body версии не всегда дубликаты. [International SEO guide](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites) называет ccTLD и locale-specific URLs сигналами региона, при этом геотаргетинг не точен. [Translated Results](https://developers.google.com/search/docs/appearance/translated-results) позволяет Google переводить заголовки/сниппеты и показывать автоматический перевод полного документа в том числе на Korean/Thai/Indonesian/Vietnamese.

Теоретически разделить **контентный язык**, **язык поискового запроса**, **язык интерфейса**, **локаль сайта**, **отображаемый переведённый фрагмент**, **самостоятельность индекса** и **альтернативный URL**. Мы пока не можем утверждать, что успешный английский URL в Корее означает, что Google «не любит корейский язык».

### P1-5. Originality / incremental value / copied templates / reviews (R038)

[Original content and passage ranking](https://developers.google.com/search/docs/appearance/ranking-systems-guide), [Spam Policies — scaled, thin affiliate](https://developers.google.com/search/docs/essentials/spam-policies), [people-first](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) и [reviews system](https://developers.google.com/search/docs/appearance/reviews-system) не эквивалентны «нужно писать много уникальных слов». Нужно разделить source originality, original experience, marginal informational contribution, main-content duplication and boilerplate, effort and value to user, commercial intent satisfaction. Не приписывать Google гарантированный «information gain factor» без production evidence.

### P1-6. SERP composition, host crowding, source type and feature interactions (R039)

R017, R020, R027, R032 дают **наблюдения**, но мы недостаточно знаем о **конкуренции разных типов результата** при mixed-intent запросах. Google [ranking systems guide](https://developers.google.com/search/docs/appearance/ranking-systems-guide) подтверждает site diversity exceptions и дедупликацию. Изменение доли форумов после Google update может отражать пересборку source-type mix без единого доменного «бонуса». [SE Ranking fixed sample discussed in Search Engine Journal](https://www.searchenginejournal.com/reddit-gained-top-positions-in-every-niche-after-may-core-update/578502/) охватывает 100k keywords, только NY и organic top3: **нельзя** переносить его проценты на branded KR/ID/PH.

### P1-7. Quality/penalty recovery clocks (R040)

[Google Core Updates](https://developers.google.com/search/docs/appearance/core-updates) различает быстрые изменения и оценку широкого site quality спустя месяцы; [Spam Updates](https://developers.google.com/search/docs/appearance/spam-updates) описывает нейтрализацию link spam, от которой утраченное преимущество может не восстановиться. R028 покрывает crawl/content/link clocks, но недостаточно объясняет независимые **model recalibration clocks**, кроме возможностей их наблюдения. Никаких универсальных сроков recovery.

### P1-8. Reviews system language and page type scope (R041)

[Google Reviews System](https://developers.google.com/search/docs/appearance/reviews-system) **на дату источника** перечисляет Indonesian/Vietnamese среди языков, но не Korean/Thai/Japanese. Это **не** означает, что корейские или японские review-страницы не имеют сигналов качества — лишь что область применения *этой именованной системы* указана иначе. Отдельное page-level vs site-level review applicability требуется.

### P2-9. AI Overviews and AI Mode (R042)

[Google AI Features](https://developers.google.com/search/docs/appearance/ai-features) описывает отдельный `query fan-out` и supporting links при генерации ответов. Это **не доказательство** query fan-out в обычном SERP. Уметь различать classic organic links, AI Mode supporting citations, PAA, displayed translated results and их измерение в GSC. Для brand head terms менее срочно, чем P0-1..P0-4.

### P2-10. Page Experience vs relevance (R043)

[Page experience guidance](https://developers.google.com/search/docs/appearance/page-experience) уточняет отсутствие одного «page experience score», CWV как часть сигналов без гарантии топа. Нужен слой пригодности render/mobile/UX отдельно от content and source relevance. Это вторичная тема по сравнению с site identity и intent.

## Что покрыто хорошо и НЕ требует очередной общей заметки

- Архитектура high-level scoring (R021–R023), candidate funnels (R024–R026), URL canonical/alternate names (R027), исторические атрибуты ссылок и дропов (R028), математические пределы и эффекты взаимодействия (R029), измерения и их ошибки (R030–R032).
- Нет смысла снова пытаться восстановить веса PageRank/Q*/T*/Navboost без новых достоверных источников: одних наблюдений рангов для такой задачи недостаточно.
- Эксперименты и приватные data requests R032 Phase B и original R033 external validity **поставлены на паузу по просьбе пользователя**.

## Рекомендации по порядку дальнейшей чистой теории

`R034 site grouping` → `R035 link neutralization + enforcement` → `R036 brand/entity navigation` → `R037 language and geo` → `R038 originality` → `R039 source-type SERP` → `R040 recovery clocks` → `R041 reviews scope` → `R042 AI surfaces` → `R043 page experience`.

Каждый будущий R должен содержать: **факты с датами / патенты и утечки отдельно / конкурирующие архитектурные объяснения / отсутствие live weights / какие вопросы можно решить теоретически / какие остаются эмпирическими.**

## Основной итог для будущей Wiki

Не сводить Google Search к **одному score**, а явно отделять:
```text
(1) Какая единица рейтинга? URL / document / section / site / host
(2) Каков запрос? intent / entity / locale / device / freshness / source needs
(3) Какие данные могут применяться? ranking vs indexing vs policy
(4) Что стало кандидатом? lexical/semantic retrievers, uncertain late evaluation
(5) Что показано? serving limits, alternate names, site diversity, translations, features
(6) Что реально измерено и какая причинность возможна?
```

Доказательства из Google Search Central не считаем автоматически полными; судебные документы, арх. API, патенты и независимые эксперименты остаются самостоятельными доказательными классами, с границами применимости.
