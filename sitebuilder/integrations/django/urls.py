from django.urls import path

from sitebuilder.integrations.django.views import fragment_view, page_view

app_name = "sitebuilder"

urlpatterns = [
    path("_sb/fragments/<path:name>/", fragment_view, name="fragment"),
    path("", page_view, {"slug": ""}, name="home"),
    path("<path:slug>/", page_view, name="page"),
]