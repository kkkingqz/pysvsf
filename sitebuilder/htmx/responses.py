import json
from typing import Any

from django.http import HttpResponse


def hx_redirect(response: HttpResponse, url: str) -> HttpResponse:
    response["HX-Redirect"] = url
    return response


def hx_refresh(response: HttpResponse) -> HttpResponse:
    response["HX-Refresh"] = "true"
    return response


def hx_push_url(response: HttpResponse, url: str | bool) -> HttpResponse:
    response["HX-Push-Url"] = _bool_or_string(url)
    return response


def hx_replace_url(response: HttpResponse, url: str | bool) -> HttpResponse:
    response["HX-Replace-Url"] = _bool_or_string(url)
    return response


def hx_reswap(response: HttpResponse, swap: str) -> HttpResponse:
    response["HX-Reswap"] = swap
    return response


def hx_retarget(response: HttpResponse, target: str) -> HttpResponse:
    response["HX-Retarget"] = target
    return response


def hx_reselect(response: HttpResponse, selector: str) -> HttpResponse:
    response["HX-Reselect"] = selector
    return response


def hx_trigger_event(
    response: HttpResponse,
    event: str,
    payload: Any | None = None,
) -> HttpResponse:
    if payload is None:
        response["HX-Trigger"] = event
    else:
        response["HX-Trigger"] = json.dumps(
            {
                event: payload,
            }
        )

    return response


def hx_trigger_events(
    response: HttpResponse,
    events: dict[str, Any],
) -> HttpResponse:
    response["HX-Trigger"] = json.dumps(events)

    return response


def hx_location(
    response: HttpResponse,
    path: str,
    target: str | None = None,
    swap: str | None = None,
    push: bool | str | None = None,
) -> HttpResponse:
    payload: dict[str, Any] = {
        "path": path,
    }

    if target:
        payload["target"] = target

    if swap:
        payload["swap"] = swap

    if push is not None:
        payload["push"] = push

    response["HX-Location"] = json.dumps(payload)

    return response


def _bool_or_string(value: str | bool) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"

    return value