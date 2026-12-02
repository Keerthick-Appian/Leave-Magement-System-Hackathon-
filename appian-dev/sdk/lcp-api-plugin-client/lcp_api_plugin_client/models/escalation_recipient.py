from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.escalation_recipient_type import EscalationRecipientType

T = TypeVar("T", bound="EscalationRecipient")


@_attrs_define
class EscalationRecipient:
    """One recipient of a Reassign or Notify escalation.

    Appian stores recipients two ways on the escalation's activity class: direct users and
    groups in its `Users`/`Groups` parameters, and an expression, function or predefined
    actor as a custom expression parameter. This flattens both into a `type`/`value` pair.

        Attributes:
            type_ (EscalationRecipientType): - `USER` — `value` is a username (or user UUID).
                - `GROUP` — `value` is a group UUID.
                - `EXPRESSION` — `value` is a SAIL expression returning users/groups, read back
                  without the leading `=` Appian stores.
                - `FUNCTION`, `ACTOR` — echo-only. Reported so a caller sees the full recipient
                  list, and accepted on write only when the whole escalation is sent back exactly as
                  it was read (so an unrelated edit to the node still round-trips). This API cannot
                  reconstruct them, so creating or changing one is refused.
                 Example: GROUP.
            value (str): The recipient, read under the meaning `type` gives it. Example:
                b3c9e6f2-0000-0000-0000-000000000000.
    """

    type_: EscalationRecipientType
    value: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = EscalationRecipientType(d.pop("type"))

        value = d.pop("value")

        escalation_recipient = cls(
            type_=type_,
            value=value,
        )

        return escalation_recipient
