from sitebuilder.contracts.theme import Theme


default_theme = Theme(
    name="default",
    daisyui_theme="light",
    tokens={
        "layout": {
            "body": "min-h-screen bg-base-100 text-base-content",
            "main": "container mx-auto px-4 py-8",
            "stack": {
                "default": "space-y-6",
            },
        },
        "typography": {
            "heading": {
                "h1": "text-4xl font-bold",
                "h2": "text-3xl font-bold",
                "h3": "text-2xl font-semibold",
                "h4": "text-xl font-semibold",
                "h5": "text-lg font-semibold",
                "h6": "text-base font-semibold",
            },
            "text": {
                "default": "text-lg",
                "muted": "text-base opacity-70",
                "small": "text-sm",
            },
        },
        "button": {
            "primary": "btn btn-primary",
            "secondary": "btn btn-secondary",
            "success": "btn btn-success",
            "warning": "btn btn-warning",
            "error": "btn btn-error",
            "danger": "btn btn-error",
            "ghost": "btn btn-ghost",
            "outline": "btn btn-outline",
            "link": "btn btn-link",
        },
        "badge": {
            "neutral": "badge",
            "primary": "badge badge-primary",
            "secondary": "badge badge-secondary",
            "accent": "badge badge-accent",
            "success": "badge badge-success",
            "warning": "badge badge-warning",
            "error": "badge badge-error",
            "outline": "badge badge-outline",
        },
        "card": {
            "default": "card bg-base-100 shadow-xl",
            "compact": "card card-compact bg-base-100 shadow",
            "bordered": "card bg-base-100 border border-base-300",
        },
        "alert": {
            "info": "alert alert-info",
            "success": "alert alert-success",
            "warning": "alert alert-warning",
            "error": "alert alert-error",
        },
        "navbar": {
            "default": "navbar bg-base-100 shadow-sm",
        },
        "footer": {
            "default": "footer footer-center p-4 bg-base-200 text-base-content",
        },
        "section": {
            "default": "py-12",
            "compact": "py-6",
            "large": "py-20",
        },
        "container": {
            "default": "container mx-auto px-4",
            "narrow": "max-w-3xl mx-auto px-4",
            "wide": "max-w-7xl mx-auto px-4",
        },
        "form": {
            "default": "space-y-4",
        },
        "input": {
            "default": "input input-bordered w-full",
            "ghost": "input input-ghost w-full",
            "primary": "input input-bordered input-primary w-full",
            "error": "input input-bordered input-error w-full",
        },
        "textarea": {
            "default": "textarea textarea-bordered w-full",
            "primary": "textarea textarea-bordered textarea-primary w-full",
            "error": "textarea textarea-bordered textarea-error w-full",
        },
        "select": {
            "default": "select select-bordered w-full",
            "primary": "select select-bordered select-primary w-full",
            "error": "select select-bordered select-error w-full",
        },
        "checkbox": {
            "default": "checkbox checkbox-primary",
            "secondary": "checkbox checkbox-secondary",
            "success": "checkbox checkbox-success",
            "warning": "checkbox checkbox-warning",
            "error": "checkbox checkbox-error",
        },
        "table": {
            "default": "table table-zebra",
            "compact": "table table-xs",
            "bordered": "table table-zebra border border-base-300",
        },
        "modal": {
            "default": "modal",
            "box": "modal-box",
        },
    },
)