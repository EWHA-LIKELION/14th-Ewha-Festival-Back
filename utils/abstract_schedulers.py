from abc import ABC, abstractmethod
from django.db import connection, IntegrityError
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.jobstores.base import ConflictingIdError
from django_apscheduler.jobstores import DjangoJobStore
import logging

logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler(
    timezone="Asia/Seoul",
    job_defaults={"misfire_grace_time": 60},
)
scheduler.add_jobstore(DjangoJobStore(), "default")

class AbstractScheduler(ABC):
    def __init__(self):
        self.scheduler = scheduler

    @abstractmethod
    def get_jobs(self):
        pass

    def start(self):
        if "django_apscheduler_djangojob" not in connection.introspection.table_names():
            return

        for job in self.get_jobs():
            try:
                self.scheduler.add_job(replace_existing=True, **job)
            except (IntegrityError, ConflictingIdError) as e:
                logger.warning("Scheduler job already registered by another worker, skipping: %s", e)

        if not self.scheduler.running:
            self.scheduler.start()
