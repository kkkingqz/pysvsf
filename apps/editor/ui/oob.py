from htpy import div

from apps.editor.ui.inspector_panel import InspectorPanel
from apps.editor.ui.preview_panel import PreviewPanel
from apps.editor.ui.tree_panel import TreePanel
from sitebuilder.builder.selection import get_selected_node


def EditorOobPanels(
    *,
    request,
    version,
    document,
    selected_path: str | None = None,
):
    selected_node = get_selected_node(document, selected_path)

    return div[
        div(id="editor-tree", hx_swap_oob="true")[
            TreePanel(
                request=request,
                version=version,
                document=document,
                selected_path=selected_path,
                wrap=False,
            )
        ],
        div(id="editor-inspector", hx_swap_oob="true")[
            InspectorPanel(
                request=request,
                version=version,
                selected_path=selected_path,
                selected_node=selected_node,
                wrap=False,
            )
        ],
        div(id="editor-preview", hx_swap_oob="true")[
            PreviewPanel(
                version=version,
                wrap=False,
            )
        ],
    ]