from datetime import datetime
from django.db import connection
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from apscheduler.triggers.date import DateTrigger
from django_apscheduler.jobstores import DjangoJobStore

def start():
    from .services import BoothService

    if "django_apscheduler_djangojob" not in connection.introspection.table_names():
        return

    scheduler = BackgroundScheduler(
        timezone="Asia/Seoul",
        job_defaults={"misfire_grace_time": 60},
    )
    scheduler.add_jobstore(DjangoJobStore(), "default")

    common = dict(
        replace_existing=True,
    )
    reset_all = dict(func=BoothService.reset_all) | common
    reset_early_closing_buildings = dict(func=BoothService.reset_early_closing_buildings) | common

    scheduler.add_job(
        **reset_all,
        trigger=CronTrigger(hour=0, minute=0),
        id="reset_booth_ongoing_daily_0000",
        name="매일 0시 초기화",
    )
    scheduler.add_job(
        **reset_all,
        trigger=DateTrigger(
            run_date=datetime(2026,5,20,18,0,0),
            timezone="Asia/Seoul"
        ),
        id="reset_booth_ongoing_20260520_1800",
        name="2026.05.20.(수) 18:00 초기화",
    )
    scheduler.add_job(
        **reset_all,
        trigger=DateTrigger(
            run_date=datetime(2026,5,21,18,0,0),
            timezone="Asia/Seoul"
        ),
        id="reset_booth_ongoing_20260521_1800",
        name="2026.05.21.(목) 18:00 초기화",
    )
    scheduler.add_job(
        **reset_early_closing_buildings,
        trigger=DateTrigger(
            run_date=datetime(2026,5,22,15,0,0),
            timezone="Asia/Seoul"
        ),
        id="reset_booth_ongoing_20260522_1500",
        name="2026.05.22.(금) 15:00 초기화",
    )
    scheduler.add_job(
        **reset_all,
        trigger=DateTrigger(
            run_date=datetime(2026,5,22,16,0,0),
            timezone="Asia/Seoul"
        ),
        id="reset_booth_ongoing_20260522_1600",
        name="2026.05.22.(금) 16:00 초기화",
    )

    scheduler.start()
