from apscheduler.schedulers.background import BackgroundScheduler
from django_apscheduler.jobstores import DjangoJobStore

scheduler = BackgroundScheduler(
    timezone="Asia/Seoul",
    job_defaults={"misfire_grace_time": 60},
)
scheduler.add_jobstore(DjangoJobStore(), "default")
