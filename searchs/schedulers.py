from django.db import connection
from apscheduler.triggers.cron import CronTrigger
import logging
from utils.abstract_schedulers import scheduler

logger = logging.getLogger(__name__)

def start():
    from .services import update_snapshot

    if "django_apscheduler_djangojob" not in connection.introspection.table_names():
        return

    try:
        scheduler.add_job(
            update_snapshot,
            trigger=CronTrigger(minute=0),
            id="update_search_snapshot",
            replace_existing=True,
        )
    except Exception as e:
        if "duplicate key" in str(e).lower() or "unique constraint" in str(e).lower():
            # 멀티 워커 환경에서 다른 워커가 먼저 등록한 경우 중복 키 오류가 발생할 수 있음
            logger.warning("Scheduler job already registered by another worker, skipping: %s", e)
            return
        raise

    if not scheduler.running:
        scheduler.start()
        logger.info("scheduler started")
