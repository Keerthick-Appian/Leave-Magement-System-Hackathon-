from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.jpa_annotations import JpaAnnotations


T = TypeVar("T", bound="CustomDataTypeField")


@_attrs_define
class CustomDataTypeField:
    """A field within a Custom Data Type (CDT).

    Attributes:
        name (str | Unset): Field name (camelCase identifier used in expressions).
        type_ (str | Unset): Appian type name (e.g. "Text", "Number (Integer)") or CDT QName.
        multiple (bool | Unset): True if this field holds a list of values. Default: False.
        primary_key (bool | Unset): True if this field is the CDT's primary key. Default: False.
        length (int | None | Unset): Column length for Text fields (e.g. 255 or 4000). Null for non-Text types.
        column_name (None | str | Unset): The database column this field is stated to map to, from ``@Column(name)``.
            Null when the field does not name one, in which case Appian derives the column name — null is "not stated", not
            "no column".
        nullable (bool | None | Unset): Whether the column is stated to accept nulls, from ``@Column(nullable)``. Null
            when not stated: JPA's own default is true, but reporting that here would be indistinguishable from the designer
            having asked for it. Also null if the stored value is not ``true`` or ``false``.
        precision (int | None | Unset): Stated total number of digits for a decimal column, from ``@Column(precision)``.
            Null when not stated or unparseable.
        scale (int | None | Unset): Stated number of digits after the decimal point, from ``@Column(scale)``. Null when
            not stated or unparseable.
        generated_value (bool | Unset): Whether the field carries ``@GeneratedValue`` — the database assigns the value,
            so a write must not supply one. A flag, not a reading: the annotation is either present or it is not.
             Default: False.
        lob (bool | Unset): Whether the field carries ``@Lob``, mapping it to a large-object column (CLOB/BLOB) rather
            than a sized one.
             Default: False.
        temporal (None | str | Unset): Stated precision of a date/time column, from ``@Temporal`` — ``DATE``, ``TIME``
            or ``TIMESTAMP``. Null when the annotation is absent or states no value; the two are told apart by whether
            ``Temporal`` appears as a key in ``jpaAnnotations``.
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

    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    multiple: bool | Unset = False
    primary_key: bool | Unset = False
    length: int | None | Unset = UNSET
    column_name: None | str | Unset = UNSET
    nullable: bool | None | Unset = UNSET
    precision: int | None | Unset = UNSET
    scale: int | None | Unset = UNSET
    generated_value: bool | Unset = False
    lob: bool | Unset = False
    temporal: None | str | Unset = UNSET
    jpa_annotations: JpaAnnotations | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        multiple = self.multiple

        primary_key = self.primary_key

        length: int | None | Unset
        if isinstance(self.length, Unset):
            length = UNSET
        else:
            length = self.length

        column_name: None | str | Unset
        if isinstance(self.column_name, Unset):
            column_name = UNSET
        else:
            column_name = self.column_name

        nullable: bool | None | Unset
        if isinstance(self.nullable, Unset):
            nullable = UNSET
        else:
            nullable = self.nullable

        precision: int | None | Unset
        if isinstance(self.precision, Unset):
            precision = UNSET
        else:
            precision = self.precision

        scale: int | None | Unset
        if isinstance(self.scale, Unset):
            scale = UNSET
        else:
            scale = self.scale

        generated_value = self.generated_value

        lob = self.lob

        temporal: None | str | Unset
        if isinstance(self.temporal, Unset):
            temporal = UNSET
        else:
            temporal = self.temporal

        jpa_annotations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.jpa_annotations, Unset):
            jpa_annotations = self.jpa_annotations.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if multiple is not UNSET:
            field_dict["multiple"] = multiple
        if primary_key is not UNSET:
            field_dict["primaryKey"] = primary_key
        if length is not UNSET:
            field_dict["length"] = length
        if column_name is not UNSET:
            field_dict["columnName"] = column_name
        if nullable is not UNSET:
            field_dict["nullable"] = nullable
        if precision is not UNSET:
            field_dict["precision"] = precision
        if scale is not UNSET:
            field_dict["scale"] = scale
        if generated_value is not UNSET:
            field_dict["generatedValue"] = generated_value
        if lob is not UNSET:
            field_dict["lob"] = lob
        if temporal is not UNSET:
            field_dict["temporal"] = temporal
        if jpa_annotations is not UNSET:
            field_dict["jpaAnnotations"] = jpa_annotations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.jpa_annotations import JpaAnnotations  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        multiple = d.pop("multiple", UNSET)

        primary_key = d.pop("primaryKey", UNSET)

        def _parse_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        length = _parse_length(d.pop("length", UNSET))

        def _parse_column_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        column_name = _parse_column_name(d.pop("columnName", UNSET))

        def _parse_nullable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        nullable = _parse_nullable(d.pop("nullable", UNSET))

        def _parse_precision(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        precision = _parse_precision(d.pop("precision", UNSET))

        def _parse_scale(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scale = _parse_scale(d.pop("scale", UNSET))

        generated_value = d.pop("generatedValue", UNSET)

        lob = d.pop("lob", UNSET)

        def _parse_temporal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        temporal = _parse_temporal(d.pop("temporal", UNSET))

        _jpa_annotations = d.pop("jpaAnnotations", UNSET)
        jpa_annotations: JpaAnnotations | Unset
        if isinstance(_jpa_annotations, Unset):
            jpa_annotations = UNSET
        else:
            jpa_annotations = JpaAnnotations.from_dict(_jpa_annotations)

        custom_data_type_field = cls(
            name=name,
            type_=type_,
            multiple=multiple,
            primary_key=primary_key,
            length=length,
            column_name=column_name,
            nullable=nullable,
            precision=precision,
            scale=scale,
            generated_value=generated_value,
            lob=lob,
            temporal=temporal,
            jpa_annotations=jpa_annotations,
        )

        custom_data_type_field.additional_properties = d
        return custom_data_type_field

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
