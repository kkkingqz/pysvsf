from sitebuilder.components.blocks import Alert, Badge, Card
from sitebuilder.components.buttons import Button
from sitebuilder.components.html import Box, HtmlBlock, OobBox
from sitebuilder.components.layout import Container, Grid, Section
from sitebuilder.components.navigation import Footer, Navbar
from sitebuilder.components.typography import Heading, Stack, Text
from sitebuilder.layouts.base import BaseLayout
from sitebuilder.registry.component_registry import component_registry
from sitebuilder.registry.layout_registry import layout_registry
from sitebuilder.registry.theme_registry import theme_registry
from sitebuilder.themes.default import default_theme
from sitebuilder.components.forms import (
    Checkbox,
    Form,
    Input,
    Select,
    SubmitButton,
    Textarea,
    CsrfToken,
)
from sitebuilder.components.modal import Modal, ModalOpenButton
from sitebuilder.components.tables import Table
from sitebuilder.components.schemas.default import default_component_schemas
from sitebuilder.registry.schema_registry import component_schema_registry


_defaults_registered = False

def register_default_schemas():
    for component_schema in default_component_schemas:
        component_schema_registry.register(component_schema)

def register_default_components():
    component_registry.register("button", Button)
    component_registry.register("heading", Heading)
    component_registry.register("text", Text)
    component_registry.register("stack", Stack)

    component_registry.register("box", Box)
    component_registry.register("html", HtmlBlock)
    component_registry.register("oob_box", OobBox)

    component_registry.register("container", Container)
    component_registry.register("section", Section)
    component_registry.register("grid", Grid)

    component_registry.register("card", Card)
    component_registry.register("alert", Alert)
    component_registry.register("badge", Badge)

    component_registry.register("navbar", Navbar)
    component_registry.register("footer", Footer)
    component_registry.register("form", Form)
    component_registry.register("input", Input)
    component_registry.register("textarea", Textarea)
    component_registry.register("select", Select)
    component_registry.register("checkbox", Checkbox)
    component_registry.register("submit", SubmitButton)

    component_registry.register("table", Table)

    component_registry.register("modal", Modal)
    component_registry.register("modal_open_button", ModalOpenButton)
    component_registry.register("csrf", CsrfToken)


def register_default_layouts():
    layout_registry.register("base", BaseLayout)


def register_default_themes():
    theme_registry.register(default_theme)


def register_defaults(force: bool = False):
    global _defaults_registered

    if _defaults_registered and not force:
        return

    register_default_components()
    register_default_layouts()
    register_default_themes()
    register_default_schemas()

    _defaults_registered = True