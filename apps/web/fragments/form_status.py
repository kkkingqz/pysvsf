from datetime import datetime

from sitebuilder.contracts.component import ComponentSpec
from sitebuilder.contracts.fragment import FragmentSpec


def make_form_status_fragment() -> FragmentSpec:
    now = datetime.now().strftime("%H:%M:%S")

    return FragmentSpec(
        name="form-status",
        components=[
            ComponentSpec(
                type="badge",
                props={
                    "text": f"Последняя отправка формы: {now}",
                    "variant": "success",
                },
            ),
        ],
    )