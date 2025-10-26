# FastAPI Celery Demo - Makefile
# Default target when running 'make' without arguments

.PHONY: help build up down status logs worker beat

# Default target - show help
help:
	@echo "Available commands:"
	@echo "  help    - Show this help message (default)"
	@echo "  build   - Build the Docker images"
	@echo "  up      - Start the containers in detached mode"
	@echo "  down    - Stop and remove the containers"
	@echo "  status  - Show the status of containers"
	@echo "  logs    - Show logs from all containers"
	@echo "  worker  - Start Celery worker locally"
	@echo "  beat    - Start Celery beat scheduler locally"

# Build Docker images
build:
	@echo "Building Docker images..."
	docker-compose build

# Start containers in detached mode
up:
	@echo "Starting containers..."
	docker-compose up -d

# Stop and remove containers
down:
	@echo "Stopping containers..."
	docker-compose down

# Show container status
status:
	@echo "Container status:"
	docker-compose ps

# Show logs from all containers
logs:
	@echo "Showing logs..."
	docker-compose logs -f

# Start Celery worker locally
worker:
	@echo "Starting Celery worker..."
	celery -A app.worker worker --loglevel=info

# Start Celery beat scheduler locally
beat:
	@echo "Starting Celery beat scheduler..."
	celery -A app.worker beat --loglevel=info