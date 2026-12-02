from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dashboard_filter_config import DashboardFilterConfig


T = TypeVar("T", bound="DashboardFilter")


@_attrs_define
class DashboardFilter:
    """A cross-report filter displayed above the dashboard.

    Attributes:
        appian_id (str | Unset): Unique identifier for this filter.
        display_name (str | Unset): User-facing filter label.
        default_value (None | str | Unset): JSON-encoded default value for this filter. The structure depends on the
            field type.
        filter_configs (list[DashboardFilterConfig] | Unset):
    """

    appian_id: str | Unset = UNSET
    display_name: str | Unset = UNSET
    default_value: None | str | Unset = UNSET
    filter_configs: list[DashboardFilterConfig] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        appian_id = self.appian_id

        display_name = self.display_name

        default_value: None | str | Unset
        if isinstance(self.default_value, Unset):
            default_value = UNSET
        else:
            default_value = self.default_value

        filter_configs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filter_configs, Unset):
            filter_configs = []
            for filter_configs_item_data in self.filter_configs:
                filter_configs_item = filter_configs_item_data.to_dict()
                filter_configs.append(filter_configs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if appian_id is not UNSET:
            field_dict["appianId"] = appian_id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if default_value is not UNSET:
            field_dict["defaultValue"] = default_value
        if filter_configs is not UNSET:
            field_dict["filterConfigs"] = filter_configs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dashboard_filter_config import DashboardFilterConfig  # noqa: PLC0415

        d = dict(src_dict)
        appian_id = d.pop("appianId", UNSET)

        display_name = d.pop("displayName", UNSET)

        def _parse_default_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_value = _parse_default_value(d.pop("defaultValue", UNSET))

        _filter_configs = d.pop("filterConfigs", UNSET)
        filter_configs: list[DashboardFilterConfig] | Unset = UNSET
        if _filter_configs is not UNSET:
            filter_configs = []
            for filter_configs_item_data in _filter_configs:
                filter_configs_item = DashboardFilterConfig.from_dict(filter_configs_item_data)

                filter_configs.append(filter_configs_item)

        dashboard_filter = cls(
            appian_id=appian_id,
            display_name=display_name,
            default_value=default_value,
            filter_configs=filter_configs,
        )

        dashboard_filter.additional_properties = d
        return dashboard_filter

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
