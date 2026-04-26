from django.urls import path

from apps.editor import views

app_name = "editor"

urlpatterns = [
    path("page/<int:page_id>/open/", views.open_page_editor, name="open-page"),
    path("version/<int:version_id>/", views.version_editor, name="version-editor"),
    path("version/<int:version_id>/select/", views.select_component, name="select-component"),

    path("version/<int:version_id>/add/", views.add_component, name="add-component"),
    path("version/<int:version_id>/remove/", views.remove_component, name="remove-component"),
    path("version/<int:version_id>/duplicate/", views.duplicate_component, name="duplicate-component"),
    path("version/<int:version_id>/move-up/", views.move_component_up, name="move-up"),
    path("version/<int:version_id>/move-down/", views.move_component_down, name="move-down"),
    path("version/<int:version_id>/props/", views.update_component_props, name="update-props"),
]