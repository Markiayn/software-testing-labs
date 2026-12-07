# Звіт до роботи
## Тема: _Покриття коду (coverage)_
### Мета роботи: _навчитися вимірювати покриття коду тестами за допомогою `coverage` та `pytest-cov`, читати звіти, налаштовувати мінімальний поріг і розуміти, чого покриття не гарантує_

---
### Виконання роботи

**Середовище:** Windows, VS Code, Python 3.14, Poetry. Частина виконується в тому самому Poetry-проєкті [`07_testing`](../), що й попередні.

Файли частини:
- [`app.py`](./app.py) — клас `Figure` з властивістю `get_angles` і функція `main`;
- [`test_app.py`](./test_app.py) — тести на `pytest`;
- [`test_unittest.py`](./test_unittest.py) — тести на `unittest`;
- [`demo_no_assert.py`](./demo_no_assert.py) — приклад тесту без перевірки результату;
- [`.coveragerc`](./.coveragerc) — налаштування `coverage`;
- [`.github/workflows/tests.yml`](../../.github/workflows/tests.yml) — перевірка покриття в CI.

### Розділ 1: Встановлення та налаштування

```bash
poetry add --group dev coverage pytest pytest-cov
```

Налаштування збережено в `.coveragerc`, щоб не передавати їх щоразу в командному рядку:
```ini
[run]
source = .
branch = true

[report]
# мінімальний поріг покриття: якщо менше, команда завершується з помилкою
fail_under = 95
omit =
    test_*.py
    demo_*.py
```
:star: `source = .` охоплює `app.py`, а `omit` прибирає зі звіту самі тести. У всіх звітах нижче є лише один файл — `app.py`.

### Розділ 2: Покриття до і після додавання тестів

1. **До: перевіряється лише трикутник.**
    ```bash
    poetry run coverage erase
    poetry run coverage run -m pytest test_app.py::test_triangle_angles
    poetry run coverage report -m
    ```
    ```text
    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      17      4      6      2    65%   13, 16, 20-21
    ----------------------------------------------------
    TOTAL       17      4      6      2    65%
    Coverage failure: total of 65 is less than fail-under=95
    ```
    ![Рис. 1 – Покриття до додавання тестів](./pictures/fig01.png)

    :star: **Які рядки були пропущені:**

    | Рядок | Код | Чому не виконався |
    |---|---|---|
    | 13 | `return 4` | не було тестів для квадрата і прямокутника |
    | 16 | `return 0` | не було тесту для невідомого типу |
    | 20–21 | тіло функції `main` | `main` не викликалась |

    `BrPart = 2`: обидві умови `if` у `get_angles` перевірено лише в одному напрямку. Перша завжди була хибною, друга — завжди істинною.

2. :star: **Додано тести** для квадрата, прямокутника, невідомого типу, неправильних даних і функції `main`:
    ```python
    @pytest.mark.parametrize("figure_type", ["квадрат", "прямокутник"])
    def test_quadrangle_angles(figure_type):
        assert Figure(figure_type, 1).get_angles == 4


    def test_unknown_type_uses_fallback():
        figure = Figure("квадрат", 1)
        figure.type = "коло"  # конструктор не пропустить "коло", тому змінюємо тип після створення
        assert figure.get_angles == 0
    ```

3. **Після: усі тести `pytest`.**
    ```bash
    poetry run coverage erase
    poetry run coverage run -m pytest test_app.py -v
    poetry run coverage report -m
    ```
    ```text
    test_app.py::test_triangle_angles PASSED                                 [ 12%]
    test_app.py::test_quadrangle_angles[квадрат] PASSED                      [ 25%]
    test_app.py::test_quadrangle_angles[прямокутник] PASSED                  [ 37%]
    test_app.py::test_unknown_type_uses_fallback PASSED                      [ 50%]
    test_app.py::test_invalid_length[0] PASSED                               [ 62%]
    test_app.py::test_invalid_length[-1] PASSED                              [ 75%]
    test_app.py::test_invalid_type PASSED                                    [ 87%]
    test_app.py::test_main_output PASSED                                     [100%]

    ============================== 8 passed in 0.04s ==============================

    Name     Stmts   Miss Branch BrPart  Cover   Missing
    ----------------------------------------------------
    app.py      17      0      6      0   100%
    ----------------------------------------------------
    TOTAL       17      0      6      0   100%
    ```
    ![Рис. 2 – Покриття після додавання тестів (pytest)](./pictures/fig02.png)

    :star: Покриття зросло з **65% до 100%**, непокритих рядків не лишилось.

**Різниця між покриттям рядків і розгалужень.** Покриття рядків (line coverage) показує, чи виконався рядок хоча б раз. Покриття розгалужень (branch coverage) показує, чи пройшли тести кожен напрямок умови. Наприклад, у тесті з трикутником рядок `if self.type in ["квадрат", "прямокутник"]` виконався, тобто за рядками він покритий. Але умова була лише хибною, тому за розгалуженнями він покритий частково.

### Розділ 3: Окремі запуски `unittest` і `pytest`

```bash
poetry run coverage erase
poetry run coverage run -m unittest discover -v
poetry run coverage report -m
```
```text
test_invalid_length (test_unittest.TestFigure.test_invalid_length) ... ok
test_invalid_type (test_unittest.TestFigure.test_invalid_type) ... ok
test_rectangle_angles (test_unittest.TestFigure.test_rectangle_angles) ... ok
test_square_angles (test_unittest.TestFigure.test_square_angles) ... ok
test_triangle_angles (test_unittest.TestFigure.test_triangle_angles) ... ok
test_unknown_type_uses_fallback (test_unittest.TestFigure.test_unknown_type_uses_fallback) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK

Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      17      2      6      0    83%   20-21
----------------------------------------------------
TOTAL       17      2      6      0    83%
Coverage failure: total of 83 is less than fail-under=95
```
![Рис. 3 – Покриття тестами unittest](./pictures/fig03.png)

| Набір | Тестів | Покриття | Непокриті рядки |
|---|---|---|---|
| `unittest` (`test_unittest.py`) | 6 | 83% | 20–21 |
| `pytest` (`test_app.py`) | 8 | 100% | немає |

Клас `Figure` обидва набори покривають повністю. Різниця в тому, що `main` перевіряє лише тест `test_main_output` на `pytest`. Перед кожним запуском виконується `coverage erase`, щоб у звіт не потрапили дані попереднього набору.

### Розділ 4: Мінімальний поріг покриття

:fire: Встановлено власний поріг **95%** (`fail_under` у `.coveragerc`). Поріг із методички 90% теж виконується:
```bash
poetry run pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=90
```
```text
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      17      0      6      0   100%
----------------------------------------------------
TOTAL       17      0      6      0   100%
Required test coverage of 90% reached. Total coverage: 100.00%
============================= 14 passed in 0.07s ==============================
```
![Рис. 4 – Перевірка порогу покриття](./pictures/fig04.png)

Якщо запустити з тим самим порогом лише тест трикутника, тест проходить, але команда завершується з помилкою (код виходу 1):
```text
FAIL Required test coverage of 90% not reached. Total coverage: 65.22%
============================== 1 passed in 0.05s ==============================
```

### Розділ 5: Виключення рядків через `pragma: no cover`

:star: Точку входу скрипта позначено так:
```python
if __name__ == "__main__":  # pragma: no cover
    main()
```

| | Stmts | Miss | Branch | BrPart | Покриття | Непокриті рядки |
|---|---|---|---|---|---|---|
| без `pragma: no cover` | 19 | 1 | 8 | 1 | 93% | 25 |
| з `pragma: no cover` | 17 | 0 | 6 | 0 | 100% | немає |

:fire: **Чому це виключення коректне.** Під час тестування `app.py` імпортується, тому умова `__name__ == "__main__"` завжди хибна, і рядок 25 не виконується. У цьому блоці немає власної логіки: він лише викликає `main`. Сама функція `main` зі звіту не виключена, її перевіряє `test_main_output`. Тому покриття важливої логіки не змінюється.

Натомість рядок `return 0` у `get_angles` виключати не можна: це поведінка програми, яку можна перевірити, тому для нього написано тест.

### Розділ 6: HTML- та XML-звіти

:star:
```bash
poetry run coverage html
poetry run coverage xml
```

- **HTML** (`htmlcov/index.html`) призначений для людини: у браузері видно код, де червоним позначено невиконані рядки, а жовтим — частково пройдені розгалуження.
- **XML** (`coverage.xml`) призначений для програм: його читають CI-системи та сервіси аналізу покриття.

HTML-звіт до додавання тестів:

![Рис. 5 – HTML-звіт до додавання тестів](./pictures/fig05.png)

HTML-звіт після додавання тестів:

![Рис. 6 – HTML-звіт після додавання тестів](./pictures/fig06.png)

Початок XML-звіту:
```xml
<coverage version="7.16.2" lines-valid="17" lines-covered="17" line-rate="1" branches-valid="6" branches-covered="6" branch-rate="1" ...>
```

Файли `.coverage`, `coverage.xml`, `htmlcov/`, `.pytest_cache/` і `__pycache__/` додано до [`.gitignore`](../../.gitignore).

### Розділ 7: Перевірка покриття в CI

:fire: У [`tests.yml`](../../.github/workflows/tests.yml) описано GitHub Actions, який запускається при кожному push і pull request:
```yaml
- run: make test
# падає, якщо покриття менше за поріг fail_under з .coveragerc
- run: make coverage
- run: make xml
- uses: actions/upload-artifact@v4
  with:
    name: coverage-xml
    path: 07_testing/03_coverage/coverage.xml
```
Якщо покриття менше за 95%, `make coverage` завершується з помилкою і перевірка отримує невдалий статус. Файл `coverage.xml` зберігається як артефакт.

Порівняння локального звіту зі звітом CI ([запуск на GitHub](https://github.com/Markiayn/software-testing-labs/actions/runs/47939260898)):

| | Локально | GitHub Actions |
|---|---|---|
| Система | Windows (`win32`) | Linux |
| Python | 3.14.7 | 3.14.10 |
| Тести частини 3 | 14 passed | 14 passed |
| Stmts / Miss | 17 / 0 | 17 / 0 |
| Branch / BrPart | 6 / 0 | 6 / 0 |
| Покриття | 100% | 100% |

Показники покриття однакові, бо код не залежить від операційної системи.

### Розділ 8: Чого coverage не доводить

1. **Тест без перевірки результату** ([`demo_no_assert.py`](./demo_no_assert.py)):
    ```python
    def test_get_angles_without_assert():
        for figure_type in Figure.FIGURES:
            Figure(figure_type, 1).get_angles
    ```
    ```bash
    poetry run pytest demo_no_assert.py --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=0
    ```
    ```text
    app.py      17      3      6      1    74%   16, 20-21
    ============================== 1 passed in 0.05s ==============================
    ```
    Один тест, який нічого не перевіряє, дає 74% покриття.

2. **Порівняння з тестом, який перевіряє значення.** У копії `app.py` навмисно зроблено помилку: для трикутника `return 5` замість `return 3`.

    | Тест | Результат |
    |---|---|
    | `test_get_angles_without_assert` | `1 passed` — помилку не помічено |
    | `test_triangle_angles` (`assert ... == 3`) | `FAILED: assert 5 == 3` — помилку знайдено |

    Тест без `assert` гарантує лише те, що виклик не спричиняє винятку. Тест з `assert` гарантує, що властивість повертає правильне значення.

3. **Чому 100% line coverage не означає відсутності помилок.** Покриття показує, що рядок виконався, а не що результат правильний. Крім того, рядок може працювати для одних даних і давати збій для інших, а частину поведінки в програмі могли взагалі не реалізувати — таких рядків у коді немає, тож і у звіті вони не з'являться.

### Розділ 9: Команди запуску

З папки `07_testing`:
```bash
make test      # тести всіх частин
make coverage  # покриття з перевіркою порогу
make html      # HTML-звіт
make xml       # XML-звіт
```

---
### Висновок:
- :question: **Що зроблено в роботі:** виміряно покриття класу `Figure` і функції `main` тестами `unittest` (83%) та `pytest` (100%). Додано тести, які підняли покриття з 65% до 100%. Налаштовано `.coveragerc` з порогом 95%, створено HTML- і XML-звіти, додано перевірку покриття в GitHub Actions.
- :question: **Чи досягнуто мети роботи:** так, мету досягнуто.
- :question: **Які нові знання отримано:** різниця між покриттям рядків і розгалужень; читання стовпців `Stmts`, `Miss`, `Branch`, `BrPart`, `Missing`; налаштування порогу `fail_under`; коректне використання `pragma: no cover`; призначення HTML- та XML-звітів.
- :question: **Чи вдалось відповісти на всі питання задані в ході роботи:** так, відповіді наведено у відповідних розділах звіту.
- :question: **Чи вдалося виконати всі завдання:** так, виконано завдання, позначені :star: і :fire:.
- :question: **Чи виникли складності у виконанні завдання:** рядок `return 0` у `get_angles` не вдавалося покрити звичайним способом, бо конструктор не пропускає невідомий тип фігури. Для цього в тесті тип змінюється після створення об'єкта.
- :question: **Чи подобається такий формат здачі роботи (Feedback):** так, формат зручний.
- :question: **Побажання для покращення (Suggestions):** немає.

---
