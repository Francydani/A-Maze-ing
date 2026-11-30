PYTHON = python3
SCRIPT = a_maze_ing.py
CONFIG = config.txt

all: run

install:
		$(PYTHON) -m pip install pyproject.toml

run:
		$(PYTHON) $(SCRIPT) $(CONFIG)

debug:
		$(PYTHON) -m pdb $(SCRIPT) $(CONFIG)

clean:
clean:
		find . -type d \( -name "__pycache__" -o -name ".mypy_cache" -o -name ".pytest_cache" \) -exec rm -rf {} +
		find . -type f \( -name "*.pyc" -o -name "*.pyo" \) -delete

lint:
		mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs
		flake8 .

lint-strict:
		mypy . --strict
		flake8 .

.PHONY: all install run debug clean lint lint-strict