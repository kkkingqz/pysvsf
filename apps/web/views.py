from django.views.decorators.http import require_POST

from apps.web.fragments.form_result import make_form_result_fragment
from apps.web.fragments.form_status import make_form_status_fragment
from sitebuilder.htmx import hx_trigger_event
from sitebuilder.integrations.django.responses import SiteBuilderFragmentResponse
from sitebuilder.integrations.django.shortcuts import render_fragment_spec


@require_POST
def demo_form_submit_view(request):
    name = request.POST.get("name", "")
    email = request.POST.get("email", "")
    topic = request.POST.get("topic", "")
    message = request.POST.get("message", "")

    fragment = make_form_result_fragment(
        name=name,
        email=email,
        topic=topic,
        message=message,
    )

    rendered_fragment = render_fragment_spec(request, fragment)
    response = SiteBuilderFragmentResponse(rendered_fragment)

    hx_trigger_event(
        response,
        "demo-form-submitted",
        {
            "name": name,
            "email": email,
            "topic": topic,
        },
    )

    return response


def demo_form_status_view(request):
    fragment = make_form_status_fragment()
    rendered_fragment = render_fragment_spec(request, fragment)

    return SiteBuilderFragmentResponse(rendered_fragment)