from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_data_type_persistence_table import CustomDataTypePersistenceTable
    from ..models.jpa_annotations import JpaAnnotations


T = TypeVar("T", bound="CustomDataTypePersistence")


@_attrs_define
class CustomDataTypePersistence:
    """How the CDT asks to be persisted: its type-level JPA annotations, of which ``@Table`` is the one callers act on.

    **This is what the type states, not the table it ends up in.** A CDT is not mapped to a table until a data store
    maps it, and a data store maps a type that states no ``@Table`` perfectly well — Appian derives the table name. So
    ``table.stated: false`` means "the type names no table", never "this type has no table". Deriving a name here would
    mean reimplementing Appian's naming rules, and you could not then tell a name the designer chose from one this API
    guessed.

    To learn the table a CDT is *actually* mapped to, read the data store that maps it: that reading needs a published
    data store and a live data source, which is why it does not live here.

    Read ``measured`` first. When it is false no reading was taken and no table or annotations are present at all —
    deliberately, so an unread annotation cannot be mistaken for an absent one.

        Attributes:
            measured (bool): Whether the type's persistence annotations could be read. When false, only ``reason`` is
                present and nothing should be inferred about the type's mapping.
            reason (str | Unset): Why no reading was taken. Present only when ``measured`` is false.
            table (CustomDataTypePersistenceTable | Unset): The table the type states, from ``@Table``. Absent when
                ``measured`` is false.
            jpa_annotations (JpaAnnotations | Unset): Every JPA persistence annotation on a field or type, keyed by
                annotation name without the ``@`` — ``Column``, ``Id``, ``JoinColumn``, ``Table`` and so on.

                The typed properties alongside this are the ergonomic surface; this is the faithful one. It exists because the
                field mutation endpoints preserve annotations this API cannot express: they accept only ``primaryKey`` and
                ``length``, and carry everything else forward untouched. Without this you could not see that the others are
                there. A persistence annotation Appian adds in a future release appears here with no change to this spec.

                A marker annotation that takes no properties — ``@Id``, ``@Lob``, ``@MappedSuperclass`` — maps to null rather
                than to an empty object.

                **Values are the stored form, uninterpreted.** They are strings even where they denote a number (``"255"``, not
                ``255``), and a *string-valued* property keeps the double quotes the platform wraps it in, so a column name
                reads as ``"\\"order_id\\""`` here and as ``order_id`` in ``columnName``. That is not a defect on either side:
                the platform writes this map back out as ``key=value`` verbatim, so the quotes are part of the value it round-
                trips. Integers, booleans and enum-valued properties such as ``@Temporal``'s are stored bare. Prefer the typed
                properties unless you specifically need an annotation they do not name.
    """

    measured: bool
    reason: str | Unset = UNSET
    table: CustomDataTypePersistenceTable | Unset = UNSET
    jpa_annotations: JpaAnnotations | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        measured = self.measured

        reason = self.reason

        table: dict[str, Any] | Unset = UNSET
        if not isinstance(self.table, Unset):
            table = self.table.to_dict()

        jpa_annotations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jpa_annotations, Unset):
            jpa_annotations = self.jpa_annotations.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "measured": measured,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if table is not UNSET:
            field_dict["table"] = table
        if jpa_annotations is not UNSET:
            field_dict["jpaAnnotations"] = jpa_annotations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_data_type_persistence_table import CustomDataTypePersistenceTable  # noqa: PLC0415
        from ..models.jpa_annotations import JpaAnnotations  # noqa: PLC0415

        d = dict(src_dict)
        measured = d.pop("measured")

        reason = d.pop("reason", UNSET)

        _table = d.pop("table", UNSET)
        table: CustomDataTypePersistenceTable | Unset
        if isinstance(_table, Unset):
            table = UNSET
        else:
            table = CustomDataTypePersistenceTable.from_dict(_table)

        _jpa_annotations = d.pop("jpaAnnotations", UNSET)
        jpa_annotations: JpaAnnotations | Unset
        if isinstance(_jpa_annotations, Unset):
            jpa_annotations = UNSET
        else:
            jpa_annotations = JpaAnnotations.from_dict(_jpa_annotations)

        custom_data_type_persistence = cls(
            measured=measured,
            reason=reason,
            table=table,
            jpa_annotations=jpa_annotations,
        )

        custom_data_type_persistence.additional_properties = d
        return custom_data_type_persistence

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
