from hashlib import sha256
from urllib.parse import urlencode

from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.context import RenderContext
from sitebuilder.contracts.fragment import FragmentSpec
from sitebuilder.contracts.page import PageSpec


def make_page_cache_key(
    page: PageSpec,
    context: RenderContext,
) -> str:
    if page.cache and page.cache.key:
        base_key = page.cache.key
    else:
        base_key = f"page:{page.slug}:{page.layout}"

    vary_parts = _build_vary_parts(
        vary=page.cache.vary if page.cache else [],
        context=context,
    )

    raw_key = "|".join(
        [
            "sitebuilder",
            base_key,
            *vary_parts,
        ]
    )

    return _safe_cache_key(raw_key)


def make_fragment_cache_key(
    fragment: FragmentSpec,
    context: RenderContext,
) -> str:
    if fragment.cache and fragment.cache.key:
        base_key = fragment.cache.key
    else:
        base_key = f"fragment:{fragment.name}"

    vary_parts = _build_vary_parts(
        vary=fragment.cache.vary if fragment.cache else [],
        context=context,
    )

    raw_key = "|".join(
        [
            "sitebuilder",
            base_key,
            *vary_parts,
        ]
    )

    return _safe_cache_key(raw_key)


def make_component_cache_key(
    component: ComponentSpec,
    context: RenderContext,
) -> str:
    if component.cache and component.cache.key:
        base_key = component.cache.key
    else:
        props_hash = _hash_value(component.props)
        children_hash = _hash_value(
            [
                {
                    "type": child.type,
                    "props": child.props,
                }
                for child in component.children
            ]
        )
        base_key = f"component:{component.type}:{props_hash}:{children_hash}"

    vary_parts = _build_vary_parts(
        vary=component.cache.vary if component.cache else [],
        context=context,
    )

    raw_key = "|".join(
        [
            "sitebuilder",
            base_key,
            *vary_parts,
        ]
    )

    return _safe_cache_key(raw_key)


def _build_vary_parts(
    vary: list[str],
    context: RenderContext,
) -> list[str]:
    parts = []

    for item in vary:
        if item == "theme":
            theme_name = context.theme.name if context.theme else "none"
            parts.append(f"theme={theme_name}")

        elif item == "user":
            user = context.user

            if user and getattr(user, "is_authenticated", False):
                parts.append(f"user={user.pk}")
            else:
                parts.append("user=anonymous")

        elif item == "path":
            request = context.request
            parts.append(f"path={request.path if request else ''}")

        elif item == "query":
            request = context.request

            if request:
                query = urlencode(sorted(request.GET.items()))
            else:
                query = ""

            parts.append(f"query={query}")

        else:
            parts.append(f"{item}=unsupported")

    return parts


def _hash_value(value) -> str:
    raw = repr(value)

    return sha256(raw.encode("utf-8")).hexdigest()[:16]


def _safe_cache_key(raw_key: str) -> str:
    digest = sha256(raw_key.encode("utf-8")).hexdigest()

    return f"sb:{digest}"