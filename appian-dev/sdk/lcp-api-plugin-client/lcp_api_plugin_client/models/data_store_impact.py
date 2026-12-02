from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_impact_invalid_data_stores_item import DataStoreImpactInvalidDataStoresItem


T = TypeVar("T", bound="DataStoreImpact")


@_attrs_define
class DataStoreImpact:
    """Which data stores are affected by a change to this CDT. A CDT is a schema, so editing one can leave a data store
    whose table no longer matches the type it persists — and nothing else in a successful response would say so.

    This describes state *after* the write, not causation: a data store listed here fails validation now, which this
    change may or may not have caused.

    Read ``measured`` first. When it is false no reading was taken (for example, schema validation is switched off on
    the environment) and no counts are present at all — deliberately, because a zero would be indistinguishable from a
    measured "nothing is affected".

        Attributes:
            measured (bool): Whether the impact could be determined. When false, only ``reason`` is present and nothing
                should be inferred about affected data stores.
            reason (str | Unset): Why no reading was taken. Present only when ``measured`` is false.
            impacted_data_store_count (int | Unset): How many data stores reference this CDT — the blast radius, whether or
                not they are currently valid. Absent when ``measured`` is false.
            valid_data_store_count (int | Unset): How many of the impacted data stores still validate cleanly. Absent when
                ``measured`` is false.
            not_visible_data_store_count (int | Unset): How many impacted data stores you lack permission to see. A non-zero
                value means ``invalidDataStores`` is partial. Absent when ``measured`` is false.
            invalid_data_stores (list[DataStoreImpactInvalidDataStoresItem] | Unset): The impacted data stores that do not
                currently validate. Absent when ``measured`` is false; empty when a reading was taken and none are invalid.
    """

    measured: bool
    reason: str | Unset = UNSET
    impacted_data_store_count: int | Unset = UNSET
    valid_data_store_count: int | Unset = UNSET
    not_visible_data_store_count: int | Unset = UNSET
    invalid_data_stores: list[DataStoreImpactInvalidDataStoresItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        measured = self.measured

        reason = self.reason

        impacted_data_store_count = self.impacted_data_store_count

        valid_data_store_count = self.valid_data_store_count

        not_visible_data_store_count = self.not_visible_data_store_count

        invalid_data_stores: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.invalid_data_stores, Unset):
            invalid_data_stores = []
            for invalid_data_stores_item_data in self.invalid_data_stores:
                invalid_data_stores_item = invalid_data_stores_item_data.to_dict()
                invalid_data_stores.append(invalid_data_stores_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "measured": measured,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if impacted_data_store_count is not UNSET:
            field_dict["impactedDataStoreCount"] = impacted_data_store_count
        if valid_data_store_count is not UNSET:
            field_dict["validDataStoreCount"] = valid_data_store_count
        if not_visible_data_store_count is not UNSET:
            field_dict["notVisibleDataStoreCount"] = not_visible_data_store_count
        if invalid_data_stores is not UNSET:
            field_dict["invalidDataStores"] = invalid_data_stores

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_impact_invalid_data_stores_item import DataStoreImpactInvalidDataStoresItem  # noqa: PLC0415

        d = dict(src_dict)
        measured = d.pop("measured")

        reason = d.pop("reason", UNSET)

        impacted_data_store_count = d.pop("impactedDataStoreCount", UNSET)

        valid_data_store_count = d.pop("validDataStoreCount", UNSET)

        not_visible_data_store_count = d.pop("notVisibleDataStoreCount", UNSET)

        _invalid_data_stores = d.pop("invalidDataStores", UNSET)
        invalid_data_stores: list[DataStoreImpactInvalidDataStoresItem] | Unset = UNSET
        if _invalid_data_stores is not UNSET:
            invalid_data_stores = []
            for invalid_data_stores_item_data in _invalid_data_stores:
                invalid_data_stores_item = DataStoreImpactInvalidDataStoresItem.from_dict(invalid_data_stores_item_data)

                invalid_data_stores.append(invalid_data_stores_item)

        data_store_impact = cls(
            measured=measured,
            reason=reason,
            impacted_data_store_count=impacted_data_store_count,
            valid_data_store_count=valid_data_store_count,
            not_visible_data_store_count=not_visible_data_store_count,
            invalid_data_stores=invalid_data_stores,
        )

        data_store_impact.additional_properties = d
        return data_store_impact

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
