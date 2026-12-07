.PHONY: install test unit integration coverage html xml clean

install:
	poetry install

# Кожна частина запускається окремим процесом pytest: у частинах є однойменні модулі app.py,
# і в спільному процесі тести імпортували б Figure з іншої частини.
test:
	poetry run pytest -v 01_general_and_unittest
	poetry run pytest -v 02_pytest
	poetry run pytest -v 03_coverage

unit:
	poetry run pytest -m unit -v 02_pytest

integration:
	poetry run pytest -m integration -v

coverage:
	cd 03_coverage && poetry run pytest --cov=app --cov-branch --cov-report=term-missing

html:
	cd 03_coverage && poetry run pytest --cov=app --cov-branch --cov-report=html

xml:
	cd 03_coverage && poetry run pytest --cov=app --cov-branch --cov-report=xml

clean:
	poetry run python -c "import shutil, pathlib; [shutil.rmtree(p, ignore_errors=True) for p in ('.pytest_cache', '03_coverage/htmlcov')]; [pathlib.Path(p).unlink(missing_ok=True) for p in ('.coverage', '03_coverage/.coverage', '03_coverage/coverage.xml')]"
