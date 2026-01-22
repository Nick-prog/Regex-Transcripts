VENV := .venv
PY := $(VENV)/bin/python
PIP := $(VENV)/bin/pip

.PHONY: venv install test lint run clean

venv:
	python3 -m venv $(VENV)
	$(PIP) install --upgrade pip setuptools wheel

install: venv
	$(PIP) install -r requirements.txt

test: install
	$(VENV)/bin/pytest -q

lint:
	$(VENV)/bin/flake8 --max-line-length=120

run: install
	$(PY) main.py

clean:
	rm -rf $(VENV)
