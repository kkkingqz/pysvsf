from importlib import import_module
from typing import Any


class UIKitComponentNotFound(Exception):
    pass


def import_uikit_component(module_path: str, component_name: str) -> Any:
    """
    Пытается импортировать компонент из htpy-uikit.

    Если компонент не найден, выбрасывает UIKitComponentNotFound.
    Это нужно, чтобы наши public components могли иметь fallback.
    """
    try:
        module = import_module(module_path)
    except ImportError as exc:
        raise UIKitComponentNotFound(
            f"Could not import htpy-uikit module '{module_path}'"
        ) from exc

    try:
        return getattr(module, component_name)
    except AttributeError as exc:
        raise UIKitComponentNotFound(
            f"Could not find component '{component_name}' "
            f"in module '{module_path}'"
        ) from exc


def call_uikit_or_fallback(
    *,
    module_path: str,
    component_name: str,
    fallback,
    **props,
):
    """
    Универсальный вызов htpy-uikit компонента с fallback.

    Наши компоненты вызывают этот helper и не зависят напрямую
    от htpy-uikit API.
    """
    try:
        component = import_uikit_component(module_path, component_name)
    except UIKitComponentNotFound:
        return fallback(**props)

    return component(**props)