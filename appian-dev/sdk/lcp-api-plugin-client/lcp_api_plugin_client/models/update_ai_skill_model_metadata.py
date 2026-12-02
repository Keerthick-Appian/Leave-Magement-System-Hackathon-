from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="UpdateAISkillModelMetadata")


@_attrs_define
class UpdateAISkillModelMetadata:
    """The opaque map, as a whole rather than a patch — send `{}` to clear every key but the two reserved ones, or omit the
    key to leave it. Two preservations make read-then-write lossless over a map this API does not own: a value repeated
    unchanged keeps its *stored* type (so a number the read rendered as text goes back a number), and a stored key whose
    value is JSON null is kept, because a read omits it and a faithful echo therefore cannot name it. The service's two
    reserved version-routing keys — `anthropic_version` and `multimodal_anthropic_version` — may be echoed and not
    changed, and a map that leaves one out keeps it.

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
        update_ai_skill_model_metadata = cls()

        update_ai_skill_model_metadata.additional_properties = d
        return update_ai_skill_model_metadata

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
