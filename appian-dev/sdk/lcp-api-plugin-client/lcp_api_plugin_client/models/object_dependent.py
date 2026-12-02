from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ObjectDependent")


@_attrs_define
class ObjectDependent:
    """One object that references the queried object, and where the reference occurs.

    `name` and `breadcrumb` really do arrive as explicit nulls, so they stay `nullable: true` here rather than following
    AP-70586's omit-a-null-field rule. `DependentsHandler` builds each item as a `LinkedHashMap` and puts a null in it,
    and JsonUtil's `NullScopingFactory` keeps a map's nulls while dropping a declared field's — the case
    `JsonUtilNullOmissionTest.nullValuesInARawMapResponse_arePreserved` pins. Removing `nullable` here would make the
    spec disagree with the wire.

        Attributes:
            uuid (str | Unset): Identifier of the dependent object, in whatever form the dependency index holds it: a UUID
                for most object types, and a fully-qualified type name for a `DATA_TYPE`. Either can be passed straight back as
                this endpoint's `object` parameter to walk the next hop of the graph.
            type_ (str | Unset): Type of the dependent object (e.g. FREEFORM_RULE, INTERFACE, PROCESS_MODEL)
            name (None | str | Unset): The dependent object's own name, as recorded in the dependency index. Null when the
                index holds no name for it — never a substitute label, so a null here means "unknown" rather than "named after
                its reference kind".
            breadcrumb (None | str | Unset): Where inside the dependent object the reference occurs, as a path of structural
                labels (e.g. "Expression Rule Definition > Line: 1", or "Parameter > 'row' > Data Type"). This is what turns a
                count into a worklist. Note the first segment is a structural label, not the object's name — read `name` for
                that.
    """

    uuid: str | Unset = UNSET
    type_: str | Unset = UNSET
    name: None | str | Unset = UNSET
    breadcrumb: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        type_ = self.type_

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        breadcrumb: None | str | Unset
        if isinstance(self.breadcrumb, Unset):
            breadcrumb = UNSET
        else:
            breadcrumb = self.breadcrumb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if type_ is not UNSET:
            field_dict["type"] = type_
        if name is not UNSET:
            field_dict["name"] = name
        if breadcrumb is not UNSET:
            field_dict["breadcrumb"] = breadcrumb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        type_ = d.pop("type", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_breadcrumb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        breadcrumb = _parse_breadcrumb(d.pop("breadcrumb", UNSET))

        object_dependent = cls(
            uuid=uuid,
            type_=type_,
            name=name,
            breadcrumb=breadcrumb,
        )

        object_dependent.additional_properties = d
        return object_dependent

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
