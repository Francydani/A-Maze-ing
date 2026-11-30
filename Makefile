PYTHON = python3
SCRIPT = a_maze_ing.py
CONFIG = config.txt
PACKAGE_DIR = mazegen
VENV = venv

VENV_PYTHON = $(VENV)/bin/python

all: run

install:
		$(PYTHON) -m venv $(VENV)
		$(VENV_PYTHON) -m pip install build flake8 mypy
		$(VENV_PYTHON) -m build
		mv dist/mazegen-*.whl .
		rm -rf dist *.egg-info
		@echo "Virtual environment ready."
		@echo "You could activate it manually with: source $(VENV)/bin/activate"
		@echo "Package built in root directory."
		@echo "Package usage: pip install mazegen-*.whl"

run:
		$(PYTHON) $(SCRIPT) $(CONFIG)

debug:
		$(PYTHON) -m pdb $(SCRIPT) $(CONFIG)

clean:
		find . -path ./$(VENV) -prune -o -type d \( -name "__pycache__" -o -name ".mypy_cache" -o -name ".pytest_cache" \) -exec rm -rf {} +
		find . -path ./$(VENV) -prune -o -type f \( -name "*.pyc" -o -name "*.pyo" \) -delete
		rm -rf dist *.egg-info

lint:
		mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
		flake8 .

lint-strict:
		mypy . --strict
		flake8 .

.PHONY: all install run debug clean lint lint-strict