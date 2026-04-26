import json

from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse

from apps.application.services.page_editor_service import PageEditorService
from apps.content.models import SitePage, SitePageVersion
from apps.editor.ui.editor_page import EditorPage
from apps.editor.ui.oob import EditorOobPanels
from sitebuilder.builder.selection import get_selected_node


@staff_member_required
def open_page_editor(request, page_id: int):
    page = get_object_or_404(SitePage, pk=page_id)

    service = PageEditorService()
    version = service.get_or_create_working_draft(page)

    return redirect("editor:version-editor", version_id=version.id)


@staff_member_required
def version_editor(request, version_id: int):
    version = get_version(version_id)

    selected_path = request.GET.get("selected")

    service = PageEditorService()
    document = service.load_document(version)
    selected_node = get_selected_node(document, selected_path)

    page = EditorPage(
        request=request,
        version=version,
        document=document,
        selected_path=selected_path,
        selected_node=selected_node,
    )

    return HttpResponse(str(page))


@staff_member_required
def select_component(request, version_id: int):
    version = get_version(version_id)
    selected_path = request.GET.get("selected")

    return editor_oob_response(
        request=request,
        version=version,
        selected_path=selected_path,
    )


@staff_member_required
def add_component(request, version_id: int):
    version = get_version(version_id)

    component_type = request.POST.get("component_type")
    slot = request.POST.get("slot", "main")
    parent_path = request.POST.get("parent_path") or None

    service = PageEditorService()
    service.add_component(
        version,
        component_type=component_type,
        slot=slot,
        parent_path=parent_path,
    )

    version.refresh_from_db()

    return editor_oob_or_redirect(
        request=request,
        version=version,
        selected_path=parent_path,
    )


@staff_member_required
def remove_component(request, version_id: int):
    version = get_version(version_id)
    path = request.POST.get("path")

    service = PageEditorService()
    service.remove_component(version, path)

    version.refresh_from_db()

    return editor_oob_or_redirect(
        request=request,
        version=version,
        selected_path=None,
    )


@staff_member_required
def duplicate_component(request, version_id: int):
    version = get_version(version_id)
    path = request.POST.get("path")

    service = PageEditorService()
    service.duplicate_component(version, path)

    version.refresh_from_db()

    return editor_oob_or_redirect(
        request=request,
        version=version,
        selected_path=path,
    )


@staff_member_required
def move_component_up(request, version_id: int):
    version = get_version(version_id)
    path = request.POST.get("path")

    service = PageEditorService()
    service.move_component_up(version, path)

    version.refresh_from_db()

    return editor_oob_or_redirect(
        request=request,
        version=version,
        selected_path=path,
    )


@staff_member_required
def move_component_down(request, version_id: int):
    version = get_version(version_id)
    path = request.POST.get("path")

    service = PageEditorService()
    service.move_component_down(version, path)

    version.refresh_from_db()

    return editor_oob_or_redirect(
        request=request,
        version=version,
        selected_path=path,
    )


@staff_member_required
def update_component_props(request, version_id: int):
    version = get_version(version_id)
    path = request.POST.get("path")

    try:
        props = json.loads(request.POST.get("props") or "{}")
        cache = json.loads(request.POST.get("cache") or "{}")
    except json.JSONDecodeError as exc:
        return HttpResponse(
            f"<div class='alert alert-error'>JSON error: {exc}</div>",
            status=400,
        )

    if cache == {}:
        cache = None

    service = PageEditorService()
    service.update_component_props(version, path, props)
    service.update_component_cache(version, path, cache)

    version.refresh_from_db()

    return editor_oob_or_redirect(
        request=request,
        version=version,
        selected_path=path,
    )


def get_version(version_id: int) -> SitePageVersion:
    return get_object_or_404(
        SitePageVersion.objects.select_related("page"),
        pk=version_id,
    )


def editor_oob_or_redirect(
    *,
    request,
    version: SitePageVersion,
    selected_path: str | None = None,
):
    if is_htmx(request):
        return editor_oob_response(
            request=request,
            version=version,
            selected_path=selected_path,
        )

    return redirect_editor(version, selected=selected_path)


def editor_oob_response(
    *,
    request,
    version: SitePageVersion,
    selected_path: str | None = None,
):
    service = PageEditorService()
    document = service.load_document(version)

    response = EditorOobPanels(
        request=request,
        version=version,
        document=document,
        selected_path=selected_path,
    )

    return HttpResponse(str(response))


def is_htmx(request) -> bool:
    return request.headers.get("HX-Request") == "true"


def redirect_editor(version: SitePageVersion, selected: str | None = None):
    url = reverse("editor:version-editor", kwargs={"version_id": version.id})

    if selected:
        url = f"{url}?selected={selected}"

    return redirect(url)