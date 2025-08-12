import os

from celery import Celery
from celery.schedules import crontab


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "notifications_proj.settings")

app = Celery("notifications_proj")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()

app.conf.update(
    imports=['notifications_app.tasks']
)


app.conf.beat_schedule = {
    'check-prices-every-10-mins': {
        'task': 'notifications_app.tasks.run_price_checks',
        'schedule': crontab(minute='*/5'),
    },
}
