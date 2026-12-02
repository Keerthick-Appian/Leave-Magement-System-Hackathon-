from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="EventPropertyMapping")


@_attrs_define
class EventPropertyMapping:
    """One property mapping on a Send Message event — a row of the designer's message data.

    A mapping is a typed name/value pair carried on the message. Some names are Appian's own
    and carry the message's destination (`DestinationPMUUID`, `DestinationPMID`,
    `DestinationProcessID`, `DestinationEventPersistentID`); every other name is a message
    property of your choosing, and must begin with a letter and contain only letters, digits
    and underscores.

        Attributes:
            name (str): The property name. Example: DestinationPMUUID.
            type_ (None | str | Unset): The Appian type of the value, in the same vocabulary node inputs use, with a
                ` (List)` suffix for a multiple-value property — `Text`, `Text (List)`,
                `Process Model (List)`, `Number (Integer)`. Required for a property of your own;
                optional for one of the standard mappings, whose type this API already knows.
                 Example: Text (List).
            value (Any | Unset): A literal value; a list type takes an array. A reference type such as
                `Process Model` takes the object's UUID, as a node input does.
                 Example: ['b3c9e6f2-0000-0000-0000-000000000000'].
            expression (None | str | Unset): An expression evaluated when the event fires, used instead of `value` — sending
                both
                is refused. Read back without the leading `=` Appian stores.
                 Example: pv!processId.
    """

    name: str
    type_: None | str | Unset = UNSET
    value: Any | Unset = UNSET
    expression: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        value = self.value

        expression: None | str | Unset
        if isinstance(self.expression, Unset):
            expression = UNSET
        else:
            expression = self.expression

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_
        if value is not UNSET:
            field_dict["value"] = value
        if expression is not UNSET:
            field_dict["expression"] = expression

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        value = d.pop("value", UNSET)

        def _parse_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expression = _parse_expression(d.pop("expression", UNSET))

        event_property_mapping = cls(
            name=name,
            type_=type_,
            value=value,
            expression=expression,
        )

        return event_property_mapping
