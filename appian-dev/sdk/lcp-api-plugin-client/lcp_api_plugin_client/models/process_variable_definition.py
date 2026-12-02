from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessVariableDefinition")


@_attrs_define
class ProcessVariableDefinition:
    """Process variable definition for process models. Built-in types by name (e.g., "Text", "Number (Integer)",
    "Boolean"). For developer-defined types, use the typeReference from the record type response.

        Attributes:
            name (str): Variable name Example: orderId.
            type_ (str): Appian type reference. Built-in types by name (e.g., "Text", "Number (Integer)", "Boolean"). For
                developer-defined types, use the typeReference from the record type response.
                 Example: Text.
            description (None | str | Unset): Optional variable description Example: The order identifier.
            is_parameter (bool | None | Unset): Whether this is a process parameter (input to the process) Default: False.
                Example: True.
            is_required (bool | None | Unset): Whether this parameter is required Default: False. Example: False.
            multiple (bool | None | Unset): Whether this variable holds a list of values. Defaults to false (single value).
                 Default: False. Example: False.
            value (None | str | Unset): Optional default-value EXPRESSION for the variable, evaluated when the process is
                initiated. Provide without a leading "=" (e.g. "now()" or "rule!blankCase()"); the leading "=" is added
                automatically on save and stripped on read.

                One of two independent default fields — see initialValue for the stored literal.
                 Example: now().
            initial_value (Any | Unset): Optional stored LITERAL value — a different platform field from `value` above, and
                the one a designer fills by typing into the Value column instead of writing an expression. JSON-native (number,
                string, boolean, list, or a map for a record- or CDT-typed variable), hydrated against the declared type on
                save.

                This request replaces the whole variable set, so a variable sent without this field has its stored literal
                cleared. Send back what GET /process-models/{uuid} reported to keep it. A variable whose slot holds a value
                writes a row into the process's start block at initiation and one whose slot is empty writes none, so clearing
                it is a behaviour change and not a cosmetic one.
                 Example: 0.
            is_hidden (bool | None | Unset): Whether the variable's changes are kept OUT of the process's audit history and
                out of analytics reporting. Defaults to false.

                Not a display setting, despite the name: hiding a variable withholds the engine's "log changes" instruction for
                it, so the process records NO history row for that variable — neither the start-block declaration nor any write
                a node performs. The process still holds the value, and GET /processes/{id}/test reports it; only the history is
                silent.

                Read it before concluding that a variable a process clearly set was never set: measured on GuildFlow's `GFL
                Automated Task Routing`, three of seven variables never appear in the audit history, one of them written by the
                same node in the same request as a variable of the same type that does appear.

                This request replaces the whole variable set, so a variable sent without this field becomes visible. Send back
                what GET /process-models/{uuid} reported to keep it.
                 Default: False. Example: False.
    """

    name: str
    type_: str
    description: None | str | Unset = UNSET
    is_parameter: bool | None | Unset = False
    is_required: bool | None | Unset = False
    multiple: bool | None | Unset = False
    value: None | str | Unset = UNSET
    initial_value: Any | Unset = UNSET
    is_hidden: bool | None | Unset = False

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_parameter: bool | None | Unset
        if isinstance(self.is_parameter, Unset):
            is_parameter = UNSET
        else:
            is_parameter = self.is_parameter

        is_required: bool | None | Unset
        if isinstance(self.is_required, Unset):
            is_required = UNSET
        else:
            is_required = self.is_required

        multiple: bool | None | Unset
        if isinstance(self.multiple, Unset):
            multiple = UNSET
        else:
            multiple = self.multiple

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        initial_value = self.initial_value

        is_hidden: bool | None | Unset
        if isinstance(self.is_hidden, Unset):
            is_hidden = UNSET
        else:
            is_hidden = self.is_hidden

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_parameter is not UNSET:
            field_dict["isParameter"] = is_parameter
        if is_required is not UNSET:
            field_dict["isRequired"] = is_required
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if value is not UNSET:
            field_dict["value"] = value
        if initial_value is not UNSET:
            field_dict["initialValue"] = initial_value
        if is_hidden is not UNSET:
            field_dict["isHidden"] = is_hidden

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_is_parameter(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_parameter = _parse_is_parameter(d.pop("isParameter", UNSET))

        def _parse_is_required(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_required = _parse_is_required(d.pop("isRequired", UNSET))

        def _parse_multiple(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        multiple = _parse_multiple(d.pop("multiple", UNSET))

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        initial_value = d.pop("initialValue", UNSET)

        def _parse_is_hidden(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_hidden = _parse_is_hidden(d.pop("isHidden", UNSET))

        process_variable_definition = cls(
            name=name,
            type_=type_,
            description=description,
            is_parameter=is_parameter,
            is_required=is_required,
            multiple=multiple,
            value=value,
            initial_value=initial_value,
            is_hidden=is_hidden,
        )

        return process_variable_definition
