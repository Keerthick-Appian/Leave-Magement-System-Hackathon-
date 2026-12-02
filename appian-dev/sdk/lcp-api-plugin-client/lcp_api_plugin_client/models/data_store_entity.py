from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_entity_mapping import DataStoreEntityMapping


T = TypeVar("T", bound="DataStoreEntity")


@_attrs_define
class DataStoreEntity:
    """One entity of a data store: the pairing of a custom data type with the table it is persisted to.

    **An entity is not a design object.** It has no security, no version history and no route of its own — it exists
    only inside its store's body — which is why a Data Store Entity constant's value cannot be resolved to an object
    anywhere in this API.

    This is the shape `POST /objects/batch` returns. The `/data-stores` surface reports the same mapping as
    `DataStoreDetailEntity`, with `typeId` and `typeReference` in place of `fullUuid` and `type`; and
    `DataStoreEntityRequest` is the shape a create or update *sends*, which carries neither UUID because the platform
    mints the entity's own.

        Attributes:
            uuid (str): The entity's own UUID, which identifies it only within its store. It is not addressable on its own;
                `fullUuid` is what an expression uses.
                 Example: 1b7f4c30-0000-4000-9000-000000000010.
            full_uuid (str): The composite address, `entityUuid@dataStoreUuid` — the spelling `a!queryEntity`, a write-to-
                data-store node and a Data Store Entity constant all take. Served so a client need not know the separator or
                which side goes first.
                 Example: 1b7f4c30-0000-4000-9000-000000000010@_a-0000f020-2222-4000-9000-000000000002_11001.
            name (str): The entity's name, which is the designer's label for the pairing and is usually — but not
                necessarily — the data type's local name.
                 Example: customer.
            type_ (None | str | Unset): The data type this entity persists, spelled as a qualified name
                `{namespace}LocalName`. **This is exactly the `uuid` of the corresponding `DataType` in this API, so the two
                objects join on it.** A type this environment cannot resolve at all is reported as `TYPE_<id>`, and null means
                the entity carries no type reference at all — a broken store, not an untyped one.
                 Example: {urn:com:appian:types:MyApp}MyType.
            mapping (DataStoreEntityMapping | Unset): Where the platform keeps one entity's rows: its table, and each stored
                field's column. This is the platform's own resolved mapping (`DataStore.getEntityMapping`), the one a query of
                the entity uses — not the data type's `@Table`/`@Column` annotations, which a type need not state and which the
                store's `adaptingExplicitSqlNames` changes the reading of.

                Exactly one of `table` and `unavailable` is set. A draft store has no mapping, and reading one needs the store's
                data source; either is reported in `unavailable` rather than failing the store.
    """

    uuid: str
    full_uuid: str
    name: str
    type_: None | str | Unset = UNSET
    mapping: DataStoreEntityMapping | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        full_uuid = self.full_uuid

        name = self.name

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        mapping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mapping, Unset):
            mapping = self.mapping.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "fullUuid": full_uuid,
                "name": name,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_
        if mapping is not UNSET:
            field_dict["mapping"] = mapping

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_entity_mapping import DataStoreEntityMapping  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        full_uuid = d.pop("fullUuid")

        name = d.pop("name")

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        _mapping = d.pop("mapping", UNSET)
        mapping: DataStoreEntityMapping | Unset
        if isinstance(_mapping, Unset):
            mapping = UNSET
        else:
            mapping = DataStoreEntityMapping.from_dict(_mapping)

        data_store_entity = cls(
            uuid=uuid,
            full_uuid=full_uuid,
            name=name,
            type_=type_,
            mapping=mapping,
        )

        data_store_entity.additional_properties = d
        return data_store_entity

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
