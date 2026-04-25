PYTHON := .venv/bin/python
PIP := .venv/bin/pip
STREAMLIT := .venv/bin/streamlit

.PHONY: venv install run test demo

venv:
	python3 -m venv .venv

install:
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(STREAMLIT) run app.py

test:
	$(PYTHON) -m pytest

demo:
	$(PYTHON) scripts/demo_cases.py
