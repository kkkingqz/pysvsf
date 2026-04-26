from sitebuilder.themes.default import default_theme


dark_theme = default_theme.merged_with(
    name="dark",
    daisyui_theme="dark",
    tokens={
        "layout": {
            "body": "min-h-screen bg-base-200 text-base-content",
        },
        "typography": {
            "text": {
                "default": "text-lg opacity-90",
                "muted": "text-base opacity-60",
                "small": "text-sm opacity-80",
            },
        },
        "button": {
            "primary": "btn btn-accent",
            "secondary": "btn btn-outline",
        },
        "navbar": {
            "default": "navbar bg-base-100 shadow-sm",
        },
        "footer": {
            "default": "footer footer-center p-4 bg-base-300 text-base-content",
        },
    },
)