from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessModelVariable")


@_attrs_define
class ProcessModelVariable:
    """Process variable with string-based types. Built-in types by name (e.g., "Text", "Number (Integer)", "Boolean"). For
    developer-defined types (e.g., record types), use the typeReference from the record type response.

        Attributes:
            name (str): Variable name (required, cannot be empty) Example: orderId.
            type_ (str): Appian type reference. Built-in types by name (e.g., "Text", "Number (Integer)", "Boolean"). For
                developer-defined types, use the typeReference from the record type response.
                 Example: Text.
            is_parameter (bool | Unset): Whether this is a process parameter (input to the process) Default: False. Example:
                True.
            is_required (bool | Unset): Whether this parameter is required (only relevant if isParameter is true) Default:
                False.
            multiple (bool | Unset): Whether this variable holds a list of values. Defaults to false (single value).
                 Default: False. Example: False.
            value (str | Unset): Optional default-value EXPRESSION for the variable, evaluated when the process is
                initiated. Provide without a leading "=" (e.g. "now()" or "rule!blankCase()"); the leading "=" is added
                automatically on save and stripped on read.

                This is one of two independent default fields — see initialValue for the stored literal. A variable can carry
                both.
                 Example: now().
            initial_value (Any | Unset): Optional stored LITERAL value for the variable — a different platform field from
                `value` above, and the one a designer fills by typing into the Value column instead of writing an expression.
                JSON-native: a number, string, boolean, list, or a map for a record- or CDT-typed variable, hydrated against the
                variable's declared type on save. Null or absent means the variable's value slot holds nothing.

                Not cosmetic: a variable whose slot holds a value writes a row into the process's start block at initiation, and
                one whose slot is empty writes none. Measured over three exported customer applications (420 process variables),
                every one of the 88 Integer variables stores a value — 81 of them 0 — while every Boolean bar one authored
                `false`, and every date, User, Map, CDT and record type, stores nothing. A model created through this API stores
                nothing unless the request supplies this field, so supply it to reproduce a real model's start block.

                Reported as null for a Text variable holding "", which is what every Text slot in that corpus holds. That is
                Appian's own semantics rather than a gap: "" IS the null of a string-backed type.
                 Example: 0.
            is_hidden (bool | Unset): Whether the variable's changes are kept OUT of the process's audit history and out of
                analytics reporting. Defaults to false.

                Not a display setting, despite the name: hiding a variable withholds the engine's "log changes" instruction for
                it, so the process records NO history row for that variable — neither the start-block declaration nor any write
                a node performs. The process still holds the value, and GET /processes/{id}/test reports it; only the history is
                silent.
                 Default: False. Example: False.
    """

    name: str
    type_: str
    is_parameter: bool | Unset = False
    is_required: bool | Unset = False
    multiple: bool | Unset = False
    value: str | Unset = UNSET
    initial_value: Any | Unset = UNSET
    is_hidden: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        is_parameter = self.is_parameter

        is_required = self.is_required

        multiple = self.multiple

        value = self.value

        initial_value = self.initial_value

        is_hidden = self.is_hidden

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )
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

        is_parameter = d.pop("isParameter", UNSET)

        is_required = d.pop("isRequired", UNSET)

        multiple = d.pop("multiple", UNSET)

        value = d.pop("value", UNSET)

        initial_value = d.pop("initialValue", UNSET)

        is_hidden = d.pop("isHidden", UNSET)

        process_model_variable = cls(
            name=name,
            type_=type_,
            is_parameter=is_parameter,
            is_required=is_required,
            multiple=multiple,
            value=value,
            initial_value=initial_value,
            is_hidden=is_hidden,
        )

        return process_model_variable
