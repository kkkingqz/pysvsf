from django.urls import path

from apps.web.views import demo_form_status_view, demo_form_submit_view

app_name = "web"

urlpatterns = [
    path("demo-form/submit/", demo_form_submit_view, name="demo_form_submit"),
    path("demo-form/status/", demo_form_status_view, name="demo_form_status"),
]