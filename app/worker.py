import os
import yaml
from pathlib import Path
from celery import Celery


def load_beat_schedule():
    config_path = Path(__file__).parent.parent / "conf" / "celery_beat_schedule.yml"
    try:
        with open(config_path, 'r') as f:
            return yaml.safe_load(f) or {}
    except FileNotFoundError:
        print(f"Beat schedule config file not found at {config_path}")
        return {}
    except yaml.YAMLError as e:
        print(f"Error parsing beat schedule config: {e}")
        return {}


celery_app = Celery(__name__)
celery_app.conf.broker_url = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379")
celery_app.conf.result_backend = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379")
celery_app.conf.include = ['app.tasks.dummy_task', 'app.tasks.update_status_task']
celery_app.conf.beat_schedule = load_beat_schedule()

beat_schedule_dir = Path(__file__).parent.parent / "celery_beat"
celery_app.conf.beat_schedule_filename = str(beat_schedule_dir / "celerybeat-schedule")

celery_app.conf.timezone = 'UTC'
