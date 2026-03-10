
.PHONY: install run debug clean lint build

run:
	python3 a_maze_ing.py config.txt

install:
	pip install flake8 mypy

debug:
	python3 -m pdb a_maze_ing.py config.txt

clean:
	rm -rf __pycache__ .mypy_cache
	rm -rf dist/ build/ *.egg-info/

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

build:
	pip install build
	python3 -m build
	cp dist/mazegen-1.0.0-py3-none-any.whl .
