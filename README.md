# Бланк аналізів (Lab Report)

Модуль медичної системи для ведення бланка лабораторних аналізів пацієнта.  
Виконано в межах **Комп'ютерного практикуму №4-5** з дисципліни «Принципи побудови програмних систем» (**Варіант №5**).

## Функціональність (юз-кейси)

Модуль реалізовано на Python 3 без сторонніх бібліотек і забезпечує виконання трьох сценаріїв:
1. **Додати результат у бланк** (`LabForm.add_result`) — реєструє вимірювання показника з перевіркою на дублікати в межах одного бланка (`DuplicateResultError`).
2. **Показати бланк з позначками** (`LabForm.show`) — формує список результатів із референтними межами та позначками відхилень (`↓` нижче норми, `↑` вище норми).
3. **Показати лише відхилення** (`LabForm.deviations`) — фільтрує результати, значення яких виходить за межі референтного діапазону (`low`–`high`).

## Правила модуля

- Результат поза референтним діапазоном позначається (`LOW` / `HIGH`).
- Значення рівно на межі діапазону вважається нормою.
- Нижня межа діапазону має бути меншою за верхню (`InvalidRangeError`).
- У межах одного бланка для показника може бути лише один результат (`DuplicateResultError`).
- Класи нічого не друкують і не читають з клавіатури, дату й час отримують параметрами. Виведення виконує лише `main.py`.

## Діаграма класів UML

![Діаграма класів](docs/lab_report_class_diagram.png)

```mermaid
classDiagram
    class Indicator {
        +name: str
        +unit: str
        +low: float
        +high: float
        +__post_init__()
    }
    class Result {
        +indicator: Indicator
        +value: float
        +taken_at: datetime
        +status() str
        +is_abnormal() bool
        +mark() str
        +format() str
    }
    class LabForm {
        +patient: str
        +created_at: datetime
        -_results: list~Result~
        +add_result(indicator, value, taken_at) Result
        +show() list~str~
        +deviations() list~Result~
    }
    class LabFormError
    class InvalidRangeError
    class DuplicateResultError

    LabForm "1" *-- "*" Result
    Result "*" --> "1" Indicator
    LabForm ..> Indicator : «use»
    LabForm ..> DuplicateResultError : «throw»
    Indicator ..> InvalidRangeError : «throw»
    InvalidRangeError --|> LabFormError
    DuplicateResultError --|> LabFormError
```

### Зв'язки

| Зв'язок | Вид | Кратність | Пояснення |
|---|---|---|---|
| LabForm — Result | композиція | 1 до * | результати існують лише в межах бланка |
| Result — Indicator | асоціація | * до 1 | показник спільний для багатьох результатів |
| LabForm — Indicator | залежність | — | показник передається параметром `add_result` |
| LabForm — DuplicateResultError, Indicator — InvalidRangeError | залежність | — | класи генерують ці винятки |
| InvalidRangeError, DuplicateResultError — LabFormError | наслідування | — | власна ієрархія винятків |

## Структура проєкту

```
ppps_rep/
├── .github/
│   └── workflows/
│       └── ci.yml     # конвеєр GitHub Actions (test + build)
├── lab/
│   ├── __init__.py
│   ├── models.py      # Indicator, Result, винятки
│   └── form.py        # LabForm
├── tests/
│   └── test_lab.py    # unit-тести (pytest)
├── docs/
│   └── lab_report_class_diagram.png
├── Dockerfile         # опис Docker-образу
├── .dockerignore
├── main.py            # демонстрація трьох юз-кейсів
├── pytest.ini
└── README.md
```

## Запуск

Потрібен Python 3.10 або новіший (перевірено на 3.15).

```bash
git clone https://github.com/ma-ginta/ppps_rep.git
cd ppps_rep
python main.py
```

`main.py` по черзі виконує три юз-кейси та показує випадок порушення правила (повторний результат для того самого показника).

## Тестування

```bash
python -m venv .venv
.venv\Scripts\activate
pip install pytest
pytest -v
```

Тести покривають: кожен юз-кейс, порушення правил (`pytest.raises`) і граничні значення (рівно `low` та рівно `high` — це норма).

## CI

Конвеєр GitHub Actions (`.github/workflows/ci.yml`) запускається на кожен `push` і `pull request` у `main` і складається з двох стадій:

1. **test**: встановлює pytest і запускає `pytest -v`.
2. **build**: виконується лише після успішної `test`; збирає Docker-образ з `Dockerfile` і один раз його запускає.

![CI](https://github.com/ma-ginta/ppps_rep/actions/workflows/ci.yml/badge.svg)

### Запуск образу локально

```bash
docker build -t lab-report .
docker run --rm lab-report
```

Образ містить лише код модуля (`lab/`) і `main.py`; тести та файли розробки виключені через `.dockerignore`.

## Автор

- Климович М.Ю., група ЗК-41