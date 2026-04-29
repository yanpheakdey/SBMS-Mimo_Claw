import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sbms.settings")
app = Celery("sbms")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
