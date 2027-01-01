PYTHON := uv run python
MAIN   := -m src

# CLI command and options: make run ARGS="index --max_chunk_size 2000"
ARGS ?=

# data/ holds the vLLM sources to index, not project code
FLAKE8 := uv run flake8 . --extend-exclude=.venv,data
MYPY   := uv run mypy . --exclude '^(\.venv|data)/'

MYPY_FLAGS := --warn-return-any \
              --warn-unused-ignores \
              --ignore-missing-imports \
              --disallow-untyped-defs \
              --check-untyped-defs

.PHONY: install run debug clean lint lint-strict

install:
	uv sync

run:
	$(PYTHON) $(MAIN) $(ARGS)

debug:
	$(PYTHON) -m pdb $(MAIN) $(ARGS)

clean:
	find . \( -path ./.git -o -path ./.venv -o -path ./data \) -prune \
		-o -type d -name __pycache__ -prune -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache

lint:
	$(FLAKE8)
	$(MYPY) $(MYPY_FLAGS)

lint-strict:
	$(FLAKE8)
	$(MYPY) --strict
