.PHONY: install run debug clean lint lint-strict

install: requirements.txt
	pip install -r requirements.txt

run:
	python3 maze_generator.py

debug:
	python3 -m pdb maze_generator.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .mypy_cache

lint:
	python3 -m flake8 .
	python3 -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports \
					  --disallow-untyped-defs --check-untyped-defs

lint-strict:
	python3 -m flake8 .
	python3 -m mypy . --strict