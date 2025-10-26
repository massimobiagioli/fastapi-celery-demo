import logging
from app.worker import celery_app
from app.actions.update_status_action import get_update_status_action

logger = logging.getLogger(__name__)


@celery_app.task(name="update_status_task")
def update_status_task() -> bool:
    logger.info("Update status task begin")
    action = get_update_status_action()
    result = action.execute()
    logger.info(f"Update status task completed: {result}")
    return True


def get_update_status_task():
    return update_status_task