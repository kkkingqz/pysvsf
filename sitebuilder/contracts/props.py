from dataclasses import dataclass, field
from typing import Any


_MISSING = object()


@dataclass
class PropSpec:
    type_: type | tuple[type, ...] | None = None
    required: bool = False
    default: Any = _MISSING
    choices: list[Any] | tuple[Any, ...] | None = None
    description: str = ""

    def has_default(self) -> bool:
        return self.default is not _MISSING


@dataclass
class ComponentSchema:
    name: str
    props: dict[str, PropSpec] = field(default_factory=dict)
    allow_extra: bool = False

    def validate(self, input_props: dict[str, Any]) -> dict[str, Any]:
        errors: list[str] = []
        normalized = dict(input_props)

        for prop_name, prop_spec in self.props.items():
            if prop_name not in normalized:
                if prop_spec.required:
                    errors.append(f"Missing required prop: {prop_name}")
                elif prop_spec.has_default():
                    normalized[prop_name] = prop_spec.default

        if not self.allow_extra:
            allowed = set(self.props.keys())
            received = set(normalized.keys())
            unknown = sorted(received - allowed)

            for prop_name in unknown:
                errors.append(f"Unknown prop: {prop_name}")

        for prop_name, value in normalized.items():
            if prop_name not in self.props:
                continue

            prop_spec = self.props[prop_name]

            if value is None:
                continue

            if prop_spec.type_ is not None and not isinstance(value, prop_spec.type_):
                expected = _format_type(prop_spec.type_)
                actual = type(value).__name__
                errors.append(
                    f"Invalid type for prop '{prop_name}': "
                    f"expected {expected}, got {actual}"
                )

            if prop_spec.choices is not None and value not in prop_spec.choices:
                errors.append(
                    f"Invalid value for prop '{prop_name}': "
                    f"expected one of {list(prop_spec.choices)}, got {value!r}"
                )

        if errors:
            raise PropsValidationError(
                component_name=self.name,
                errors=errors,
            )

        return normalized


class PropsValidationError(Exception):
    def __init__(self, component_name: str, errors: list[str]):
        self.component_name = component_name
        self.errors = errors

        message = (
            f"Component '{component_name}' props validation failed:\n"
            + "\n".join(f"- {error}" for error in errors)
        )

        super().__init__(message)


def _format_type(type_: type | tuple[type, ...]) -> str:
    if isinstance(type_, tuple):
        return " | ".join(item.__name__ for item in type_)

    return type_.__name__