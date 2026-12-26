**[English](STUDY.md) | Русский**

[← Исследование влияния гиперболических полей на сельское хозяйство](../README.ru.md) · [Указатель](README.ru.md)

<div align="center">

# Исследование: что это и о чём оно спрашивает

</div>

## Что это за исследование

В репозитории лежит **дизайн запланированного рандомизированного контролируемого испытания (РКИ)** воздействия гиперболических полей на прорастание семян, динамику роста растений и урожайность, **плюс небольшой пилотный слой** фотографий и анализов изображений.<!-- /claim:s-agricultural-repo-holds-rct-design --> <!-- claim:s-agricultural-trial-would-compare-arms -->Испытание сравнивало бы прямое воздействие, эффекты через воду и обработку кристаллами на <!--n:crops-->6<!--/n--> культурах и <!--n:substrates-->8<!--/n--> субстратах, включая симулянты марсианского и лунного реголита для космического земледелия.<!-- /claim:s-agricultural-trial-would-compare-arms -->

**Прочитайте статус данных, прежде чем делать выводы о результатах.** Протокол <!--n:protocol_version-->v8.3<!--/n--> завершён (так сказано в прежнем README; его текста в этом репозитории нет), но <!-- claim:s-agricultural-protocol-v83-complete-no-results -->**количественных результатов РКИ пока нет**: все <!--n:rct_bins-->13<!--/n--> корзин групп в `data/` пустые плейсхолдеры<!-- /claim:s-agricultural-protocol-v83-complete-no-results --> (<!--n:rct_bins_empty-->13<!--/n--> из <!--n:rct_bins-->13<!--/n-->). <!-- claim:f-readme-plan-evidence-no-confirmatory-claim -->**Ни одно утверждение в репозитории не является подтверждённым, статистически значимым, дозозависимым или основанным на завершённых испытаниях.**<!-- /claim:f-readme-plan-evidence-no-confirmatory-claim --> <!-- claim:f-readme-plan-evidence-goals-are-targets -->Целевые значения в таблице целей ниже — гипотезы, заданные протоколом, а не измеренные результаты.<!-- /claim:f-readme-plan-evidence-goals-are-targets -->

Пилотный слой реален, но мал: <!-- claim:s-agricultural-pilot-layer-composition --><!--n:photos-->23<!--/n--> фотографий лотков, один заложенный эксперимент прорастания (exp29) без результата, слепое сравнение моделей на одном кадре, два микроскопических анализа и субъективный перципиентный слой.<!-- /claim:s-agricultural-pilot-layer-composition --> См. [Пилотные данные](PILOT.ru.md) и [Доказательства](EVIDENCE.ru.md).

## Зачем оно существует

Исследование — агрономический «брат» других исследований гиперболических полей ASRP (плазма крови, дрожжи, кристалл DAAT). <!-- claim:s-agricultural-effect-on-seeds-question -->Оно спрашивает, даёт ли технология эмиттера и каналов, лежащая в основе патентной заявки KZ 2025/1095.1, наблюдаемый эффект на семена и растения<!-- /claim:s-agricultural-effect-on-seeds-question -->: ускорение прорастания, лучший рост, устойчивость в бедных субстратах и реголите, обработанная вода, пассивные эффекты кристалла. Оно **поисковое** и **не заявляет отдельных прав на ИС**; связь с патентом описана на [странице экосистемы](ECOSYSTEM.ru.md). Результатов, питающих публикацию или продукт, репозиторий не называет.

## Ключевые метрики

Это числа дизайна плана, а не итоги. <!-- claim:s-agricultural-seed-total-build-check -->Общее число семян равно произведению групп, семян на группу и культур (проверяется при сборке).<!-- /claim:s-agricultural-seed-total-build-check -->

| Параметр | Значение |
|---|---|
| **Тип исследования** | <!-- claim:s-agricultural-study-type-rct-planned -->Рандомизированное контролируемое испытание (РКИ), запланировано<!-- /claim:s-agricultural-study-type-rct-planned --> |
| **Версия протокола** | <!-- claim:s-agricultural-protocol-version-date --><!--n:protocol_version-->v8.3<!--/n--> (Март 2026)<!-- /claim:s-agricultural-protocol-version-date --> |
| **Длительность** | <!-- claim:f-readme-plan-evidence-duration-196-226-days -->196–226 дней (~7 месяцев), по плану<!-- /claim:f-readme-plan-evidence-duration-196-226-days --> |
| **Группы обработки** | <!-- claim:f-readme-plan-evidence-groups-13 --><!--n:rct_bins-->13<!--/n--> (1 контроль + 12 обработка)<!-- /claim:f-readme-plan-evidence-groups-13 --> |
| <!-- claim:s-agricultural-crops-6 -->**Культуры**<!-- /claim:s-agricultural-crops-6 --> | <!--n:crops-->6<!--/n--> |
| **Семян на группу** | <!-- claim:f-readme-plan-evidence-seeds-200-per-group-crop --><!--n:seeds_per_group-->200<!--/n--><!-- /claim:f-readme-plan-evidence-seeds-200-per-group-crop --> |
| **Всего семян** | <!-- claim:f-readme-plan-evidence-seeds-total-15600 --><!--n:seeds_total_ru-->15 600<!--/n--><!-- /claim:f-readme-plan-evidence-seeds-total-15600 --> |
| **Субстраты** | <!-- claim:f-readme-plan-evidence-substrates-8 --><!--n:substrates-->8<!--/n--> (включая симулянты марсианского/лунного реголита)<!-- /claim:f-readme-plan-evidence-substrates-8 --> |
| **Каналы** | <!-- claim:s-agricultural-channels-17-19-21-14 -->17, 19, 21 (+ канал 14 мутагенный)<!-- /claim:s-agricultural-channels-17-19-21-14 --> |
| **Патент** | KZ 2025/1095.1 (заявка, а не выданный патент) |

## Цели исследования

Семь измеримых целей. Ожидаемые эффекты — **целевые значения плана**, а не находки.

| Цель | Показатель | Ожидаемый эффект (по плану) |
|---|---|---|
| **G1** Ускорение прорастания | T50 (время до 50% всхожести) | <!-- claim:f-readme-plan-evidence-g1-t50 -->Сокращение на 20–40%<!-- /claim:f-readme-plan-evidence-g1-t50 --> |
| **G2** Показатель всхожести | Процент всхожести | <!-- claim:f-readme-plan-evidence-g2-germination-rate -->Увеличение на 10–20%<!-- /claim:f-readme-plan-evidence-g2-germination-rate --> |
| **G3** Скорость роста | Высота растения, биомасса | <!-- claim:f-readme-plan-evidence-g3-growth-rate -->Увеличение на 15–30%<!-- /claim:f-readme-plan-evidence-g3-growth-rate --> |
| **G4** Стресс-устойчивость | Выживание в бедных субстратах | <!-- claim:f-readme-plan-evidence-g4-regolith-survival -->>80% в реголите<!-- /claim:f-readme-plan-evidence-g4-regolith-survival --> |
| **G5** Оптимизация урожая | Урожай семян на растение | <!-- claim:f-readme-plan-evidence-g5-yield -->Увеличение на 10–25%<!-- /claim:f-readme-plan-evidence-g5-yield --> |
| **G6** Обработка воды | Эффекты обработанной воды | <!-- claim:f-readme-plan-evidence-g6-water -->Измеримая разница в росте<!-- /claim:f-readme-plan-evidence-g6-water --> |
| **G7** Обработка кристаллами | Пассивные эффекты поля | <!-- claim:f-readme-plan-evidence-g7-crystal -->Валидация кристаллов<!-- /claim:f-readme-plan-evidence-g7-crystal --> |

## Измерения

| Категория | Параметры |
|---|---|
| **Основные** | <!-- claim:f-readme-plan-evidence-measures-primary -->Время прорастания (T50), процент всхожести, однородность<!-- /claim:f-readme-plan-evidence-measures-primary --> |
| **Вторичные** | Высота, число листьев, диаметр стебля, хлорофилл (SPAD), свежая/сухая биомасса, урожай |

Ничего из этого в репозитории не измерено.<!-- /claim:f-readme-plan-evidence-measures-none-done --> Пилотные отчёты используют вместо этого производные от изображений показатели (доля зелёного, площадь ядер, эмбеддинги), см. [Пилотные данные](PILOT.ru.md).
