.PHONY: help install test lint docker-build

help:
	@echo "make install      Install end-to-end project dependencies"
	@echo "make test         Run end-to-end and dataset script tests"
	@echo "make lint         Run Ruff on the repository"
	@echo "make docker-build Build the API image"

install:
	pip install -r projects/end-to-end-mlops/requirements.txt
	pip install -r datasets/scripts/requirements.txt

test:
	pytest projects/end-to-end-mlops/tests/ datasets/scripts/tests/ -v

lint:
	ruff check .

docker-build:
	docker build -f devops/docker/Dockerfile.api -t mlops-api .
