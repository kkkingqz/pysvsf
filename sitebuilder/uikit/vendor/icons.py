from htpy import circle, line, path, polyline, svg


def icon_spinner(class_: str = "h-4 w-4", **attrs):
    return svg(
        xmlns="http://www.w3.org/2000/svg",
        width="24",
        height="24",
        viewBox="0 0 24 24",
        fill="none",
        stroke="currentColor",
        stroke_width="2",
        stroke_linecap="round",
        stroke_linejoin="round",
        class_=f"animate-spin {class_}",
        **attrs,
    )[
        path(d="M21 12a9 9 0 1 1-6.219-8.56")
    ]


def icon_info(class_: str = "h-4 w-4", **attrs):
    return svg(
        xmlns="http://www.w3.org/2000/svg",
        width="24",
        height="24",
        viewBox="0 0 24 24",
        fill="none",
        stroke="currentColor",
        stroke_width="2",
        stroke_linecap="round",
        stroke_linejoin="round",
        class_=class_,
        **attrs,
    )[
        circle(cx="12", cy="12", r="10"),
        line(x1="12", x2="12", y1="16", y2="12"),
        line(x1="12", x2="12.01", y1="8", y2="8"),
    ]


def icon_circle_alert(class_: str = "h-4 w-4", **attrs):
    return svg(
        xmlns="http://www.w3.org/2000/svg",
        width="24",
        height="24",
        viewBox="0 0 24 24",
        fill="none",
        stroke="currentColor",
        stroke_width="2",
        stroke_linecap="round",
        stroke_linejoin="round",
        class_=class_,
        **attrs,
    )[
        circle(cx="12", cy="12", r="10"),
        line(x1="12", x2="12", y1="8", y2="12"),
        line(x1="12", x2="12.01", y1="16", y2="16"),
    ]


def icon_circle_check(class_: str = "h-4 w-4", **attrs):
    return svg(
        xmlns="http://www.w3.org/2000/svg",
        width="24",
        height="24",
        viewBox="0 0 24 24",
        fill="none",
        stroke="currentColor",
        stroke_width="2",
        stroke_linecap="round",
        stroke_linejoin="round",
        class_=class_,
        **attrs,
    )[
        circle(cx="12", cy="12", r="10"),
        polyline(points="9 12 11 14 15 10"),
    ]


def icon_arrow_right(class_: str = "h-3 w-3", **attrs):
    return svg(
        xmlns="http://www.w3.org/2000/svg",
        width="24",
        height="24",
        viewBox="0 0 24 24",
        fill="none",
        stroke="currentColor",
        stroke_width="2",
        stroke_linecap="round",
        stroke_linejoin="round",
        class_=class_,
        **attrs,
    )[
        path(d="M5 12h14"),
        path(d="m12 5 7 7-7 7"),
    ]