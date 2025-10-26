# FastAPI Celery Demo

A complete demonstration of FastAPI integration with Celery for asynchronous task processing and scheduled jobs.

## Features

- **FastAPI Web Application** - Modern, fast web API framework
- **Celery Worker** - Asynchronous task processing
- **Celery Beat** - Periodic task scheduling
- **Redis** - Message broker and result backend
- **Docker Support** - Containerized deployment
- **Dependency Injection** - Clean architecture pattern
- **YAML Configuration** - External configuration for scheduled tasks
- **Structured Logging** - Proper logging throughout the application

## Project Structure

```
fastapi-celery-demo/
├── app/
│   ├── main.py                 # FastAPI application
│   ├── worker.py               # Celery configuration
│   ├── actions/                # Business logic actions
│   │   ├── dummy_action.py
│   │   └── update_status_action.py
│   └── tasks/                  # Celery tasks
│       ├── dummy_task.py
│       └── update_status_task.py
├── conf/
│   └── celery_beat_schedule.yml # Scheduled tasks configuration
├── celery_beat/                # Celery Beat state files (git ignored)
├── docker-compose.yml          # Docker services configuration
├── Dockerfile                  # Container definition
├── Makefile                    # Development commands
└── pyproject.toml              # Python dependencies
```

## Quick Start

### Prerequisites

- Python 3.13+
- Docker and Docker Compose
- Make

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/massimobiagioli/fastapi-celery-demo.git
   cd fastapi-celery-demo
   ```

2. **Start all services with Docker**
   ```bash
   make up
   ```

3. **Check service status**
   ```bash
   make status
   ```

4. **View logs**
   ```bash
   make logs
   ```

### Available Make Commands

- `make help` - Show available commands (default)
- `make build` - Build Docker images
- `make up` - Start all containers in detached mode
- `make down` - Stop and remove containers
- `make status` - Show container status
- `make logs` - Show logs from all containers
- `make worker` - Start Celery worker locally
- `make beat` - Start Celery beat scheduler locally

## API Endpoints

### FastAPI Web Application (Port 8080)

- **GET /** - Health check endpoint
  ```bash
  curl http://localhost:8080/
  ```

- **GET /dummy** - Execute dummy action synchronously
  ```bash
  curl http://localhost:8080/dummy
  ```

- **POST /trigger_worker** - Trigger async dummy task
  ```bash
  curl -X POST http://localhost:8080/trigger_worker
  ```

## Services

### Web Service
- **Port**: 8080
- **Framework**: FastAPI
- **Features**: Dependency injection, async endpoints

### Worker Service
- **Purpose**: Process asynchronous tasks
- **Tasks**: 
  - `dummy_task` - Example task with configurable delay
  - `update_status_task` - Periodic status update task

### Beat Service
- **Purpose**: Schedule periodic tasks
- **Configuration**: Loaded from `conf/celery_beat_schedule.yml`
- **Default Schedule**: `update_status_task` runs every 10 seconds

### Redis Service
- **Purpose**: Message broker and result backend
- **Port**: 6379 (internal)

## Configuration

### Scheduled Tasks

Edit `conf/celery_beat_schedule.yml` to configure periodic tasks:

```yaml
update-status-every-10-seconds:
  task: update_status_task
  schedule: 10.0

# Example: Daily task at 9 AM
daily-cleanup:
  task: cleanup_task
  schedule:
    crontab:
      hour: 9
      minute: 0
```

### Environment Variables

- `CELERY_BROKER_URL` - Redis broker URL (default: `redis://localhost:6379`)
- `CELERY_RESULT_BACKEND` - Redis result backend URL (default: `redis://localhost:6379`)

## Development

### Running Services Separately

1. **Start Redis**
   ```bash
   docker run -d -p 6379:6379 redis:7
   ```

2. **Start FastAPI application**
   ```bash
   uv run fastapi dev app/main.py --host 0.0.0.0 --port 8080
   ```

3. **Start Celery worker**
   ```bash
   make worker
   ```

4. **Start Celery beat scheduler**
   ```bash
   make beat
   ```

### Adding New Tasks

1. **Create task file** in `app/tasks/`
   ```python
   import logging
   from app.worker import celery_app
   
   logger = logging.getLogger(__name__)
   
   @celery_app.task(name="my_new_task")
   def my_new_task(param: str) -> bool:
       logger.info(f"Processing: {param}")
       # Task logic here
       return True
   ```

2. **Register task** in `app/worker.py`
   ```python
   celery_app.conf.include = [
       'app.tasks.dummy_task',
       'app.tasks.update_status_task',
       'app.tasks.my_new_task'  # Add your task
   ]
   ```

3. **Add to schedule** (if periodic) in `conf/celery_beat_schedule.yml`
   ```yaml
   my-periodic-task:
     task: my_new_task
     schedule: 60.0  # Every minute
   ```

### Adding New Actions

1. **Create action file** in `app/actions/`
   ```python
   class MyAction:
       def execute(self, **kwargs) -> str:
           return "Action executed successfully"
   
   def get_my_action() -> MyAction:
       return MyAction()
   ```

2. **Use in tasks or endpoints** with dependency injection
   ```python
   from app.actions.my_action import get_my_action
   
   @celery_app.task(name="task_using_action")
   def task_using_action():
       action = get_my_action()
       return action.execute()
   ```

## Architecture

### Dependency Injection Pattern

The application uses a simple dependency injection pattern:

- **Actions** contain business logic
- **Factory functions** create action instances
- **FastAPI Depends** for web endpoints
- **Direct factory calls** in Celery tasks

### Logging

Structured logging is implemented throughout:
- **FastAPI** uses standard Python logging
- **Celery tasks** use task-specific loggers
- **Workers** output to console for Docker log collection

## Monitoring

### Task Monitoring

- View real-time logs: `make logs`
- Check specific service: `docker-compose logs -f worker`
- Monitor beat schedule: `docker-compose logs -f beat`

### Health Checks

- **API Health**: `curl http://localhost:8080/`
- **Redis Health**: `docker-compose exec redis redis-cli ping`

## Troubleshooting

### Common Issues

1. **"Received unregistered task" error**
   - Ensure task is imported in `worker.py`
   - Check task name matches decorator

2. **Beat schedule not working**
   - Verify YAML syntax in configuration file
   - Check beat service logs for errors

3. **Connection refused to Redis**
   - Ensure Redis service is running
   - Check environment variables

### Debugging

1. **Enable debug logging**
   ```bash
   # In docker-compose.yml, change loglevel to debug
   command: uv run celery -A app.worker.celery_app worker --loglevel=debug
   ```

2. **Access container shells**
   ```bash
   docker-compose exec web bash
   docker-compose exec worker bash
   ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Technologies Used

- **[FastAPI](https://fastapi.tiangolo.com/)** - Modern web framework
- **[Celery](https://docs.celeryproject.org/)** - Distributed task queue
- **[Redis](https://redis.io/)** - In-memory data structure store
- **[Docker](https://www.docker.com/)** - Containerization platform
- **[uv](https://docs.astral.sh/uv/)** - Python package manager
