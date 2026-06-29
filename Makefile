install:
	pip install -r requirements.txt

lint:
	pylint app/main_cli.py

test:
	python -m pytest -v tests/test_logic.py