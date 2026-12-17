# Makefile for household-grocery-expiry-ocr project

.PHONY: all test build clean

all: test build

test: 
	@echo "Running tests..."
	@python3 -m unittest discover -s tests/

build: 
	@echo "Building project..."
	@python3 -m pip install -r requirements.txt

run: build
	@echo "Running main.py..."
	@python3 main.py

clean: 
	@echo "Cleaning up..."
	@rm -rf ./__pycache__
	@rm -rf ./*.pyc
	@rm -rf ./*.pyo
	@rm -rf ./*.pyc
