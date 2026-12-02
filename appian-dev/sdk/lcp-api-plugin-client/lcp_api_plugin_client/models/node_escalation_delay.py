from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="NodeEscalationDelay")


@_attrs_define
class NodeEscalationDelay:
    """The "when" — the same vocabulary a Timer Event node's `data.inputs` use, but as a
    flat object:

    - `delayUntil` — an absolute timestamp expression.
    - `delayFor` + `delayUnit` (`MINUTES`, `HOURS`, `DAYS`, `WEEKS`, `MONTHS`, `YEARS`)
      — a relative delay in one unit.
    - `delayMinutes`/`delayHours`/`delayDays`/`delayWeeks`/`delayMonths`/`delayYears` —
      a relative delay summed across several units.

    The forms cannot be mixed. An amount is either a number (a literal) or an
    `=`-prefixed string (an expression) — `delayFor: 2` or `delayFor: "=2+1"`. The `=` is
    required, because this flat object has one value per key and nothing else distinguishes
    an expression from a count; a read emits it for the same reason, so the object a `GET`
    returns can be sent straight back. `delayUnit` is a plain enum string, and `delayUntil`
    is always an expression. Required on write: an escalation with no "when" is not a valid
    config.

        Example:
            {'delayFor': 2, 'delayUnit': 'HOURS'}

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_escalation_delay = cls()

        node_escalation_delay.additional_properties = d
        return node_escalation_delay

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
