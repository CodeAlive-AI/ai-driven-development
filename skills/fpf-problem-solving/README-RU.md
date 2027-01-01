# fpf-problem-solving-skill

[English version (README.md)](README.md)

Skill для AI coding agent по FPF Library [Анатолия Левенчука](https://github.com/ailev):
ядро [First Principles Framework (FPF)](https://github.com/ailev/FPF) и 38 доменных фреймворков (DPF),
всё хранится локально.

FPF — трансдисциплинарная архитектура рассуждения для системной инженерии, координации знаний и
смешанных human/AI-команд. FPF работает как **усилитель мышления**: помогает глубже планировать и
принимать более качественные решения через систематическое исследование релевантных альтернатив, а не
фиксацию на первом варианте. Доменные фреймворки применяют его к конкретным областям: стратегии, целям и
OKR, операционному управлению, исследованиям, проектированию решений, системной инженерии, объяснению,
математике, развитию человеческих способностей и другим.

## Как это работает

Сначала агент определяет, что нужно получить. Для редактирования нужен исходный текст.
Объяснить метод можно по самой библиотеке.

1. **Выбрать маршрут.** Карта A в [навигаторе по ядру](references/core-router.md) связывает задачи
   мышления с паттернами. Карта B ведёт к предметным областям. Карта C дополняет шпаргалку Анатолия
   Левенчука частыми проблемами в работе с агентами. Если по метрике выбран победитель, E.13 помогает
   проверить, какое обязательное условие могли нарушить оба варианта. Другие маршруты охватывают
   задержку событий, сбой после переключения режима и выбор способа ускорить работу.
2. **Открыть источник.** Команды запускаются из папки скилла. Название фреймворка даёт список входов,
   несколько ID — краткие карточки для сравнения. Поиск учитывает ситуации карты C и отмечает
   частичные совпадения.

   ```bash
   python3 scripts/find_pattern.py GOALS
   python3 scripts/find_pattern.py C.38 C.40
   python3 scripts/find_pattern.py --search agent handoff
   python3 scripts/find_pattern.py --read E.13
   python3 scripts/find_pattern.py --read SYSE.Reference:5.2
   ```

   `--read` показывает отрывки из постановки задачи, решения и проверочного списка либо текст
   указанного раздела. Если отрывок оборван, указаны строки продолжения. Если заголовок отсутствует,
   команда возвращает ненулевой код.
3. **Использовать результат.** Например, оба способа экспорта могут работать быстро и терять строки.
   До сравнения скорости нужно проверить полноту выгрузки. При очевидном срочном действии агент
   сначала выполняет его в пределах полномочий. Если оно не сработало, проблема повторилась или
   результат неясен, агент возвращается к карте C. Когда материала достаточно, он завершает работу.

Публикации upstream разрезаны на файлы по разделам, а все ссылки между ними — якоря внутри документа,
относительные пути, ссылки на GitHub и fpf.tools — переписаны на локальные файлы, поэтому по ним можно
ходить без сети.

## Установка

```bash
npx skills add CodeAlive-AI/fpf-problem-solving-skill -g
```

## Пример запроса

> Используй скилл FPF. Помоги структурировать мой проект / проблему / программу.
> Объясняй простым языком для инженера-менеджера.
> Предложи: (1) ограниченные контексты и специализации, (2) критерии решения, (3) ключевые
> альтернативы, (4) передачи работы между участниками и (5) недостающие свидетельства или проверки
> до принятия обязательств.
> Внутренние термины FPF вводи только там, где они добавляют нужную точность.

## Структура

```text
SKILL.md            вход, Step 0, карты B и C, обзор карты A, правила чтения
references/         core-router.md — Map A: мыслительная задача → паттерны ядра
PATTERN-INDEX.md    каждый DocID и PatternID → локальный файл (генерируется)
sections/           ядро FPF: папка на часть, файл на паттерн; _index.md перечисляет файлы
dpfs/               доменные фреймворки: dpfs/<suite>/<docid>/ или dpfs/<docid>/
  management-dpf-suite/goals/_index.md   practical entries, оглавление с ключевыми словами, список файлов
library/            Readme библиотеки, CHANGELOG.md, USING-FPF.md, LICENSING.md, Library Architectural Reference
scripts/            split_spec.py (регенерация), find_pattern.py (поиск), check_skill.py (проверка)
```

## Секции ядра

| # | Section | Sub-sections |
|---|---------|:---:|
| 01 | Title page | 0 |
| 02 | Table of Contents | 0 |
| 03 | FPF Readme | 12 |
| 04 | Architectural Reference | 22 |
| 05 | Part A — Kernel Architecture | 39 |
| 06 | A.IV.A — Signature Stack & Boundary | 37 |
| 07 | A.V — Constitutional Principles | 52 |
| 08 | Part B — Trans-disciplinary Reasoning | 45 |
| 09 | Part C — Kernel Extensions | 155 |
| 10 | Part D — Ethics & Conflict | 7 |
| 11 | Part E — Constitution & Authoring | 71 |
| 12 | Part F — Unification Suite | 24 |
| 13 | Part G — SoTA Patterns Kit | 15 |
| 14 | Part H — Reserved | 0 |

Числа соответствуют H2-заголовкам upstream. Architectural Reference содержит 21 содержательный раздел и
маркер границы `FPF.Reference:End` без содержимого.

## Доменные фреймворки

| Suite или группа | Фреймворки (DocID) |
|---|---|
| Management | STR, GOALS, OPS, ADM, CGOV, MA, FIN, MKT, CUST, EAM, LDR, CB, OCE, HRM |
| Engineering | SYSE, KCAE, SIE, CAD, MNT |
| Foundational Thinking | MATH, MMP, PHY, CMP, NOT |
| Human Capability Engineering | HCD, SOM |
| Отдельные | PSDA, RMP, EXD, NSTD, IS, ECO, FDM, DTM, RHY, MDPE, CONF, HLP |

`dpfs/_index.md` — каталог upstream с описанием, над чем работает каждый фреймворк.

## Обновление после изменений upstream

```bash
git clone --depth 1 https://github.com/ailev/FPF.git /tmp/fpf-upstream
python3 scripts/split_spec.py --source /tmp/fpf-upstream
python3 scripts/check_skill.py
python3 scripts/test_navigation.py
```

Splitter заменяет `sections/`, `dpfs/`, `library/` и `PATTERN-INDEX.md` только после того, как все
публикации разрезаны и проверены. Checker перечисляет, что нужно поправить в `SKILL.md` и README:
неразрешённые ID, фреймворки без места на карте, счётчики, коммит upstream. Полный метод описан в
**[FPF-SKILL-UPDATE-GUIDE.md](FPF-SKILL-UPDATE-GUIDE.md)**.

## Credits

- **FPF Library**: [Анатолий Левенчук](https://github.com/ailev) — [github.com/ailev/FPF](https://github.com/ailev/FPF)
- **Skill packaging**: [CodeAlive-AI](https://github.com/CodeAlive-AI)

## License

Упаковка скилла и скрипты: MIT. Адаптировано из *FPF Library* Анатолия Левенчука — ядра *First
Principles Framework (FPF)*, доменных фреймворков и документов библиотеки —
[ailev/FPF](https://github.com/ailev/FPF), коммит источника `6a375bdab676e8d89d906c3377cf0b31203b27ba`.
Текст библиотеки распространяется под [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); см.
[область действия лицензии источника](https://github.com/ailev/FPF/blob/main/LICENSING.md). Изменения:
публикации разделены на файлы секций с генерируемыми навигационными индексами, их ссылки переписаны на
локальные файлы, а `SKILL.md` добавляет маршрутизацию и инструкции для агента. Автор FPF не подтверждал
и не одобрял эту адаптацию.
