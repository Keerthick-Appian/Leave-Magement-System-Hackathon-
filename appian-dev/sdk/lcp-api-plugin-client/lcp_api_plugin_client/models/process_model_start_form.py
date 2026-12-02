from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.form_config import FormConfig


T = TypeVar("T", bound="ProcessModelStartForm")


@_attrs_define
class ProcessModelStartForm:
    """Start form configuration, ALWAYS a map of locale code (e.g. en_US) to FormConfig — never a bare FormConfig, even
    when only one locale is configured. Absent if no start form is configured. Creation and update requests may send
    either shape (see CreateProcessModelRequest.startForm); a bare FormConfig is stored in the site's primary locale and
    read back under that locale's key.

        Example:
            {'en_US': {'interfaceUuid': '_a-0000ef29-ff98-8000-9bc1-011c48011c48_37561', 'inputMap': {'orderId':
                'orderId'}}}

    """

    additional_properties: dict[str, FormConfig] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_config import FormConfig  # noqa: PLC0415

        d = dict(src_dict)
        process_model_start_form = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = FormConfig.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        process_model_start_form.additional_properties = additional_properties
        return process_model_start_form

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> FormConfig:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: FormConfig) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
