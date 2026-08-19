from django.urls import path

from apps.landing_page import views

app_name = "landing_page"

urlpatterns = [
    path("", views.landing_page, name="home"),
]
