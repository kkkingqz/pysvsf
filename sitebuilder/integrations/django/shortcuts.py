from django.http import Http404

from sitebuilder.contracts.context import RenderContext
from sitebuilder.contracts.fragment import FragmentSpec
from sitebuilder.pages import FragmentResolver, PageResolver
from sitebuilder.renderer import RendererFactory
from sitebuilder.themes import ThemeManager


def build_render_context(request) -> RenderContext:
    theme_manager = ThemeManager()
    active_theme = theme_manager.get_active_theme()

    return RenderContext(
        request=request,
        user=request.user,
        theme=active_theme,
    )


def resolve_page_or_404(slug: str, context: RenderContext):
    page_resolver = PageResolver()

    try:
        return page_resolver.resolve(slug, context=context)
    except KeyError as exc:
        raise Http404(str(exc))


def resolve_fragment_or_404(name: str):
    fragment_resolver = FragmentResolver()

    try:
        return fragment_resolver.resolve(name)
    except KeyError as exc:
        raise Http404(str(exc))


def render_sitebuilder_page(request, slug: str = ""):
    context = build_render_context(request)
    page = resolve_page_or_404(slug, context=context)

    renderer_factory = RendererFactory()
    page_renderer = renderer_factory.create_page_renderer(context)

    return page_renderer.render(page)


def render_sitebuilder_fragment(request, name: str):
    context = build_render_context(request)
    fragment = resolve_fragment_or_404(name)

    renderer_factory = RendererFactory()
    fragment_renderer = renderer_factory.create_fragment_renderer(context)

    return fragment_renderer.render(fragment)


def render_fragment_spec(request, fragment: FragmentSpec):
    context = build_render_context(request)

    renderer_factory = RendererFactory()
    fragment_renderer = renderer_factory.create_fragment_renderer(context)

    return fragment_renderer.render(fragment)