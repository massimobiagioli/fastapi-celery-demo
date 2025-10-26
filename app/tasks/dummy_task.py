import time
import logging
from app.worker import celery_app

from app.actions.dummy_action import get_dummy_action


logger = logging.getLogger(__name__)


@celery_app.task(name="dummy_task")
def dummy_task(type: str) -> bool:
    logger.info("Dummy task begin")
    action = get_dummy_action()
    action.execute(initiator=type)
    time.sleep(5) 
    logger.info("Dummy task end")
    return True


def get_dummy_task():
    return dummy_task