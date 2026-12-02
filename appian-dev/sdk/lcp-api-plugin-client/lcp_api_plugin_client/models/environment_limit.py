from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_limit_source import EnvironmentLimitSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="EnvironmentLimit")


@_attrs_define
class EnvironmentLimit:
    """One configured limit, as this environment will actually apply it.

    `value` is the **effective** number: Appian resolves a configuration key through appian-home.properties, then system
    properties, then `custom.properties`, then the shipped resource bundle, and only then its own compiled-in default —
    and this is the answer at the end of that chain, not a reading of any one layer. Where the platform clamps a key,
    the clamped number is what appears here; `maxSubDepth` is read back at 100 however high the property is set.

    `source` is the only thing `value` cannot tell you: whether somebody on this site chose the number. `configured`
    means the configuration stack supplied it, `default` means nothing did. Both are this site's limit and both are safe
    to quote; the difference matters when the question is whether a setting was moved, which is what Appian Health
    Check's own limit findings are about.

    `default` is reported beside `value` so a caller can answer that question without carrying its own copy of Appian's
    defaults — a copy that would go stale silently.

        Attributes:
            name (str): Stable camelCase identifier for this limit, which is what a client should key on. The `property`
                spelling is Appian's and may differ. Example: chainedExecutionNodeLimit.
            property_ (str): The fully qualified configuration property, namespace included, so the setting can be looked up
                in Appian's documentation. Example: server.conf.exec.CHAINED_EXECUTION_NODE_LIMIT.
            value (int): The effective limit this environment applies. Example: 50.
            default (int): Appian's own default for the property. Equal to `value` whenever `source` is `default`. Example:
                50.
            source (EnvironmentLimitSource): `configured` if the configuration stack supplied the value, `default` if
                nothing did and `value` is Appian's own number.
                 Example: default.
            description (str | Unset): What this limit bounds, in one sentence. Example: How many nodes one chain may
                execute in a single front-end request before chaining stops and the rest of the flow continues in the
                background..
    """

    name: str
    property_: str
    value: int
    default: int
    source: EnvironmentLimitSource
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        property_ = self.property_

        value = self.value

        default = self.default

        source = self.source.value

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "property": property_,
                "value": value,
                "default": default,
                "source": source,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        property_ = d.pop("property")

        value = d.pop("value")

        default = d.pop("default")

        source = EnvironmentLimitSource(d.pop("source"))

        description = d.pop("description", UNSET)

        environment_limit = cls(
            name=name,
            property_=property_,
            value=value,
            default=default,
            source=source,
            description=description,
        )

        environment_limit.additional_properties = d
        return environment_limit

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
