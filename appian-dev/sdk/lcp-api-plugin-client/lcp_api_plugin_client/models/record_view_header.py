from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_view_header_type import RecordViewHeaderType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.header_billboard_config import HeaderBillboardConfig
    from ..models.header_card_config import HeaderCardConfig


T = TypeVar("T", bound="RecordViewHeader")


@_attrs_define
class RecordViewHeader:
    """A record view's header banner. Read-only: no route here creates or changes one.

    `headerType` decides which config is populated, and only that one is — the other is null. The type is always
    reported, so an absent config can be read as "not applicable to this type" rather than "not configured".

        Example:
            {'headerType': 'CARD', 'isFixed': False, 'cardConfig': {'styleExpr': '=cons!AT_HEADER_STYLE', 'colorSource':
                'PRIMARY'}, 'billboardConfig': None}

        Attributes:
            header_type (None | RecordViewHeaderType | Unset): Which header the view uses. STANDARD populates neither config
                below. Nullable, and wrapped in allOf so that stays true of the generated clients: an inline nullable enum has
                its nullability dropped by the generator, which would make an unreported type a deserialization failure rather
                than a null. Example: CARD.
            is_fixed (bool | Unset): Whether the header stays in place as the view scrolls Example: False.
            card_config (HeaderCardConfig | None | Unset): Populated only when `headerType` is CARD
            billboard_config (HeaderBillboardConfig | None | Unset): Populated only when `headerType` is BILLBOARD
    """

    header_type: None | RecordViewHeaderType | Unset = UNSET
    is_fixed: bool | Unset = UNSET
    card_config: HeaderCardConfig | None | Unset = UNSET
    billboard_config: HeaderBillboardConfig | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.header_billboard_config import HeaderBillboardConfig  # noqa: PLC0415
        from ..models.header_card_config import HeaderCardConfig  # noqa: PLC0415

        header_type: None | str | Unset
        if isinstance(self.header_type, Unset):
            header_type = UNSET
        elif isinstance(self.header_type, RecordViewHeaderType):
            header_type = self.header_type.value
        else:
            header_type = self.header_type

        is_fixed = self.is_fixed

        card_config: dict[str, Any] | None | Unset
        if isinstance(self.card_config, Unset):
            card_config = UNSET
        elif isinstance(self.card_config, HeaderCardConfig):
            card_config = self.card_config.to_dict()
        else:
            card_config = self.card_config

        billboard_config: dict[str, Any] | None | Unset
        if isinstance(self.billboard_config, Unset):
            billboard_config = UNSET
        elif isinstance(self.billboard_config, HeaderBillboardConfig):
            billboard_config = self.billboard_config.to_dict()
        else:
            billboard_config = self.billboard_config

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if header_type is not UNSET:
            field_dict["headerType"] = header_type
        if is_fixed is not UNSET:
            field_dict["isFixed"] = is_fixed
        if card_config is not UNSET:
            field_dict["cardConfig"] = card_config
        if billboard_config is not UNSET:
            field_dict["billboardConfig"] = billboard_config

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.header_billboard_config import HeaderBillboardConfig  # noqa: PLC0415
        from ..models.header_card_config import HeaderCardConfig  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_header_type(data: object) -> None | RecordViewHeaderType | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                header_type_type_1 = RecordViewHeaderType(data)

                return header_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordViewHeaderType | Unset, data)

        header_type = _parse_header_type(d.pop("headerType", UNSET))

        is_fixed = d.pop("isFixed", UNSET)

        def _parse_card_config(data: object) -> HeaderCardConfig | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                card_config_type_1 = HeaderCardConfig.from_dict(data)

                return card_config_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HeaderCardConfig | None | Unset, data)

        card_config = _parse_card_config(d.pop("cardConfig", UNSET))

        def _parse_billboard_config(data: object) -> HeaderBillboardConfig | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                billboard_config_type_1 = HeaderBillboardConfig.from_dict(data)

                return billboard_config_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HeaderBillboardConfig | None | Unset, data)

        billboard_config = _parse_billboard_config(d.pop("billboardConfig", UNSET))

        record_view_header = cls(
            header_type=header_type,
            is_fixed=is_fixed,
            card_config=card_config,
            billboard_config=billboard_config,
        )

        record_view_header.additional_properties = d
        return record_view_header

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
