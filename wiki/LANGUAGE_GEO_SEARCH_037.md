# R037 — Как Google выбирает языковую и региональную версию страницы

**03.11.2026 · Только теория.** Полное исследование: [R037](../RESEARCH_NOTE_037_MULTILINGUAL_GEO_SERVING.md).

## Семь раздельных переменных

Язык запроса; страна пользователя; язык интерфейса; язык основного контента; региональная направленность URL; выбранный Google canonical/alternate; фактический язык отображаемого сниппета. Ни одна из этих переменных не обязана совпадать с остальными.

## Ключевые факты

- **Google определяет язык алгоритмически по содержимому**, а не по hreflang/HTML lang. [Источник](https://developers.google.com/search/docs/specialty/international/localized-versions).
- **Полные переводы main body не считаются дубликатами только из-за одинакового шаблона**; перевод лишь меню/футера при прежнем основном содержании может создавать дубли. [Canonical](https://developers.google.com/search/docs/crawling-indexing/canonicalization).
- **Hreflang** обозначает связанные локализованные версии, нужен обратный набор ссылок, собственная ссылка, валидные язык/странa, абсолютные URL. x-default — fallback, не универсальный SEO-бонус.
- **Canonical** относится к документной идентичности; hreflang — к выбору подходящего варианта. Google советует canonical того же языка по возможности. [Руководство](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
- **.kr является региональным признаком**, а **.io Google считает общей зоной**, как .com. Настоящий региональный ccTLD — сильный, но не абсолютный сигнал. [International SEO](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites).
- **Googlebot обычно не отправляет Accept-Language** и может получить только версию для US при подмене содержимого по IP. Используй разные локализованные URL для понятной структуры, а не автоматическую смену основного содержания по адресу посетителя. [Locale-Adaptive Pages](https://developers.google.com/search/docs/specialty/international/locale-adaptive-pages).
- **Переведённый Google сниппет не создаёт новую индексируемую корейскую страницу**. Это отдельная функция Search, у неё собственный фильтр GSC Search Appearance. [Translated Results](https://developers.google.com/search/docs/appearance/translated-results).

## Корейская выдача и английский контент

- en-KR = английский язык для пользователей Кореи.
- ko-KR = корейский язык для пользователей Кореи.
- Почему en-KR может быть выше ko-KR? Различный интент, полезность, линки, индекс, canonical, источник результата, языковые настройки либо автоматический перевод. **Нет доказательства общего штрафа Google против корейского текста.**

## Коды для Азии: частые ошибки

| GEO | Если основной текст локальный | Если основной текст английский |
|---|---|---|
| Корея | ko-KR | en-KR |
| Япония | ja-JP | en-JP |
| Индонезия | id-ID | en-ID |
| Вьетнам | vi-VN | en-VN |
| Таиланд | th-TH | en-TH |
| Индия (хинди) | hi-IN | en-IN |
| Шри-Ланка (сингальский) | si-LK | en-LK |

**Ловушка:** SL — код **Сьерра-Леоне**, LK — Шри-Ланка; sl — словенский язык, si — сингальский. ms — малайский, my — бирманский. en-UK невалидно для Google hreflang, нужен en-GB.

[14 GEO и коды](../ASIA_LOCALE_CODE_MATRIX_037.csv) · [32 доказательства](../EVIDENCE_REGISTER_037.csv) · [12 сценариев](../LANGUAGE_GEO_SCENARIO_MATRIX_037.csv) · [12 гипотез](../HYPOTHESIS_MATRIX_037.csv).

Никаких новых рабочих данных для R037 не требовалось. Следующий теоретический этап: R038 — оригинальность и полезность контента.
