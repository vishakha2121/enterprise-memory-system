.PHONY: help setup start stop restart logs clean

help:
	@echo "Available commands:"
	@echo "  make setup    - Setup the project"
	@echo "  make start    - Start all services"
	@echo "  make stop     - Stop all services"
	@echo "  make restart  - Restart all services"
	@echo "  make logs     - View logs"
	@echo "  make clean    - Clean up generated files"

setup:
	@echo "Setting up project..."
	chmod +x scripts/*.sh
	./scripts/setup.sh

start:
	@echo "Starting services..."
	docker-compose up -d
	@echo "Services started!"

stop:
	@echo "Stopping services..."
	docker-compose down
	@echo "Services stopped!"

restart:
	@echo "Restarting services..."
	docker-compose restart
	@echo "Services restarted!"

logs:
	docker-compose logs -f

clean:
	@echo "Cleaning up..."
	docker-compose down -v
	find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
	find . -name "node_modules" -type d -exec rm -rf {} + 2>/dev/null || true
	find . -name ".pytest_cache" -type d -exec rm -rf {} + 2>/dev/null || true
	rm -rf backend/data/chromadb/*
	rm -rf backend/logs/*
	@echo "Cleanup complete!"

dev:
	@echo "Starting development mode..."
	./scripts/start_dev.sh