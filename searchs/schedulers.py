from apscheduler.triggers.cron import CronTrigger
from utils.abstract_schedulers import AbstractScheduler

class SearchScheduler(AbstractScheduler):
    def get_jobs(self):
        from .services import update_snapshot

        return [
            dict(
                func=update_snapshot,
                trigger=CronTrigger(minute=0),
                id="update_search_snapshot",
            )
        ]
