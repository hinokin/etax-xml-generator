.PHONY: install check lint format type test demo

install:  ## Install package + dev tools in editable mode
	pip install -e ".[dev]"

check: lint format-check type test  ## Run the full quality gate (what CI runs)

lint:  ## Lint with ruff
	ruff check .

format:  ## Auto-format with ruff
	ruff format .

format-check:  ## Verify formatting without changing files
	ruff format --check .

type:  ## Static type check
	mypy

test:  ## Run the test suite
	pytest

demo:  ## Generate a sample .xtx from the example input
	python -m etax_xml_generator examples/rsh0050_input.json -o out/return.xtx
