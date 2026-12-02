from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AISkillModelMetadataType0")


@_attrs_define
class AISkillModelMetadataType0:
    """An opaque string map the remote service owns. **Carried through verbatim and never interpreted:** the service
    reserves two keys that route the skill to a model version and forbids reusing them, so a client that rewrote this
    map could break the skill's model routing. Null on both measured skills. A value whose type this API did not expect
    is carried as its JSON text rather than dropped.

        Example:
            {'anthropic_version': '2024-10-22'}

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ai_skill_model_metadata_type_0 = cls()

        ai_skill_model_metadata_type_0.additional_properties = d
        return ai_skill_model_metadata_type_0

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
