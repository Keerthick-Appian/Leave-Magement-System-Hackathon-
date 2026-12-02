from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataTypeField")


@_attrs_define
class DataTypeField:
    """One field of a custom data type.

    Attributes:
        name (str): The field's name, as it is spelled in an expression and on the wire (`local!cdt.description`).
             Example: description.
        type_ (str): The field's type, always the **scalar** spelling even when `multiple` is true — multiplicity is
            carried by `multiple` alone and is never folded into this string.

            Two spellings appear, and which one a field gets depends on the type. A built-in type is spelled by its product
            name ("Text", "Number (Integer)", "Date and Time"), the same names `GET /constants/{uuid}` and a rule input
            report. Anything else is spelled as a qualified name, `{namespace}LocalName`: that covers a field typed as
            another custom data type (`{urn:com:appian:types:MyApp}MyAttachment`), as a record row
            (`{urn:com:appian:recordtype:datatype}<uuid>`), and as a type imported from an XSD. The split is not cosmetic —
            `typename()` answers a custom data type with its bare local part, and a bare local part resolves against the
            Appian namespace, where no such type exists.

            A type this environment cannot resolve at all is reported as `TYPE_<id>` rather than failing the read.
             Example: Text.
        multiple (bool): Whether the field holds a list of `type` rather than one of it. Never null, so a client need
            not treat absent as false.
             Example: False.
        type_id (int | None | Unset): The Appian type id `type` resolves to **on the environment that served this
            response**, for the scalar type. Present for diagnostics only: type ids are assigned per environment as types
            are created, so this number identifies nothing on another server and must never be written to a file that
            travels or compared across environments. `type` is the portable identity.
             Example: 3.
    """

    name: str
    type_: str
    multiple: bool
    type_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        multiple = self.multiple

        type_id: int | None | Unset
        if isinstance(self.type_id, Unset):
            type_id = UNSET
        else:
            type_id = self.type_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type": type_,
                "multiple": multiple,
            }
        )
        if type_id is not UNSET:
            field_dict["typeId"] = type_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        multiple = d.pop("multiple")

        def _parse_type_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_id = _parse_type_id(d.pop("typeId", UNSET))

        data_type_field = cls(
            name=name,
            type_=type_,
            multiple=multiple,
            type_id=type_id,
        )

        data_type_field.additional_properties = d
        return data_type_field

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
