from django.urls import path

from . import views

app_name = "logbook"

urlpatterns = [
    path("", views.my_log, name="my_log"),
]
