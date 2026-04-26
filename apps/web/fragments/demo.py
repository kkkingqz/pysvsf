from sitebuilder.contracts.cache import CachePolicy
from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.fragment import FragmentSpec


demo_card_fragment = FragmentSpec(
    name="demo-card",
    components=[
        ComponentSpec(
            type="alert",
            props={
                "text": "Этот блок загружен через HTMX-фрагмент.",
                "variant": "info",
            },
        ),
        ComponentSpec(
            type="card",
            props={
                "title": "HTMX FragmentRenderer",
                "text": (
                    "Django вернул только этот HTML-фрагмент, "
                    "а HTMX вставил его в страницу без полной перезагрузки."
                ),
                "variant": "bordered",
            },
        ),
    ],
    cache=CachePolicy(
        enabled=True,
        ttl=60,
        vary=["theme"],
        tags=["demo", "fragments"],
    ),
)