from typing import Literal


ButtonVariant = Literal[
    "primary",
    "secondary",
    "destructive",
    "outline",
    "ghost",
    "link",
    "danger",
]

ButtonSize = Literal[
    "sm",
    "md",
    "lg",
]

ButtonType = Literal[
    "button",
    "submit",
    "reset",
]


BadgeVariant = Literal[
    "primary",
    "secondary",
    "destructive",
    "outline",
]

BadgeStatus = Literal[
    "active",
    "inactive",
    "pending",
    "error",
    "success",
    "failed",
    "processing",
    "completed",
]


AlertVariant = Literal[
    "default",
    "destructive",
    "success",
    "info",
]