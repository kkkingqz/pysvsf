from sitebuilder.integrations.django.responses import (
    SiteBuilderFragmentResponse,
    SiteBuilderHtmlResponse,
)
from sitebuilder.integrations.django.shortcuts import (
    render_sitebuilder_fragment,
    render_sitebuilder_page,
)


def page_view(request, slug: str = ""):
    document = render_sitebuilder_page(request, slug=slug)

    return SiteBuilderHtmlResponse(document)


def fragment_view(request, name: str):
    fragment = render_sitebuilder_fragment(request, name=name)

    return SiteBuilderFragmentResponse(fragment)