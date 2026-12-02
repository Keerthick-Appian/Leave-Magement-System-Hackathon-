from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.jpa_annotations_additional_property_type_0 import JpaAnnotationsAdditionalPropertyType0


T = TypeVar("T", bound="JpaAnnotations")


@_attrs_define
class JpaAnnotations:
    """Every JPA persistence annotation on a field or type, keyed by annotation name without the ``@`` — ``Column``,
    ``Id``, ``JoinColumn``, ``Table`` and so on.

    The typed properties alongside this are the ergonomic surface; this is the faithful one. It exists because the field
    mutation endpoints preserve annotations this API cannot express: they accept only ``primaryKey`` and ``length``, and
    carry everything else forward untouched. Without this you could not see that the others are there. A persistence
    annotation Appian adds in a future release appears here with no change to this spec.

    A marker annotation that takes no properties — ``@Id``, ``@Lob``, ``@MappedSuperclass`` — maps to null rather than
    to an empty object.

    **Values are the stored form, uninterpreted.** They are strings even where they denote a number (``"255"``, not
    ``255``), and a *string-valued* property keeps the double quotes the platform wraps it in, so a column name reads as
    ``"\\"order_id\\""`` here and as ``order_id`` in ``columnName``. That is not a defect on either side: the platform
    writes this map back out as ``key=value`` verbatim, so the quotes are part of the value it round-trips. Integers,
    booleans and enum-valued properties such as ``@Temporal``'s are stored bare. Prefer the typed properties unless you
    specifically need an annotation they do not name.

    """

    additional_properties: dict[str, JpaAnnotationsAdditionalPropertyType0 | None] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.jpa_annotations_additional_property_type_0 import JpaAnnotationsAdditionalPropertyType0  # noqa: PLC0415

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, JpaAnnotationsAdditionalPropertyType0):
                field_dict[prop_name] = prop.to_dict()
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.jpa_annotations_additional_property_type_0 import JpaAnnotationsAdditionalPropertyType0  # noqa: PLC0415

        d = dict(src_dict)
        jpa_annotations = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(data: object) -> JpaAnnotationsAdditionalPropertyType0 | None:
                if data is None:
                    return data
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    additional_property_type_0 = JpaAnnotationsAdditionalPropertyType0.from_dict(data)

                    return additional_property_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                return cast(JpaAnnotationsAdditionalPropertyType0 | None, data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        jpa_annotations.additional_properties = additional_properties
        return jpa_annotations

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> JpaAnnotationsAdditionalPropertyType0 | None:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: JpaAnnotationsAdditionalPropertyType0 | None) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
