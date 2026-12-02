from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_ui_security_mode import RecordUiSecurityMode
from ..models.record_view_launch_type import RecordViewLaunchType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_security_rule import RecordSecurityRule
    from ..models.record_view_header import RecordViewHeader


T = TypeVar("T", bound="RecordView")


@_attrs_define
class RecordView:
    """A view (tab) on a record type's detail screen

    Attributes:
        url_stub (str | Unset): Auto-generated URL identifier for this view (read-only) Example: _iVzdg.
        name_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
            eval). Invalid expressions are rejected with HTTP 400.
        ui_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
            eval). Invalid expressions are rejected with HTTP 400.
        visibility_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
            (parse + eval). Invalid expressions are rejected with HTTP 400.
        related_action_shortcuts (list[str] | Unset): UUIDs of related actions shown as shortcut buttons on this view
        launch_type (RecordViewLaunchType | Unset): How related action shortcuts open from this view Default:
            RecordViewLaunchType.SAME_TAB.
        security_mode (RecordUiSecurityMode | Unset): Which of two mutually exclusive security configurations governs a
            view or action. EXPRESSION ("Security Expression" in the designer) means visibility is the result of
            `visibilityExpr`. RULES ("Security Rules") means visibility is the result of the guided rule configuration in
            `securityRule`, and `visibilityExpr` is not evaluated at all.

            On a response this is the stored mode — check it before relying on `visibilityExpr`. On a request it is the mode
            the object must end up in, and each conversion destroys the configuration it replaces, so neither is ever
            inferred from the fields sent. EXPRESSION for an object currently in RULES mode deletes its security rules and
            requires `visibilityExpr` in the same request; RULES for one currently in EXPRESSION mode clears its
            `visibilityExpr` and requires `securityRule` in the same request. Create names the mode the same way: RULES
            creates the object in Security Rules mode and requires `securityRule` in the same request, and EXPRESSION — or
            omitting the field — creates it in Security Expression mode. Example: EXPRESSION.
        security_rule (RecordSecurityRule | Unset): A security rule with membership type, type-specific config, and
            optional filter conditions. Used for record-level security (`securityRules`) and for the `securityRule` of a
            record view or record action in RULES mode. Readable and writable on both, but the two surfaces accept different
            membership types — see `membershipType`.

            `membershipType` is not listed as required, though a write without one is refused: a read can return a rule that
            has none, because a membership this API could not read is reported by omitting the type, with
            `unsupportedMembership` set. Marking it required would make a generated client refuse to deserialise exactly the
            rule the flag exists to describe.
        header (None | RecordViewHeader | Unset): The view's header banner. Read-only.

            Null for a view that stores no header config, which is what a view created through this API gets. Appian reads
            that absence as STANDARD when rendering, so a null header and a stored STANDARD one look alike on screen — but
            they are not the same stored thing, and a synthesized STANDARD block here would claim configuration that does
            not exist.
    """

    url_stub: str | Unset = UNSET
    name_expr: str | Unset = UNSET
    ui_expr: str | Unset = UNSET
    visibility_expr: str | Unset = UNSET
    related_action_shortcuts: list[str] | Unset = UNSET
    launch_type: RecordViewLaunchType | Unset = RecordViewLaunchType.SAME_TAB
    security_mode: RecordUiSecurityMode | Unset = UNSET
    security_rule: RecordSecurityRule | Unset = UNSET
    header: None | RecordViewHeader | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.record_view_header import RecordViewHeader  # noqa: PLC0415

        url_stub = self.url_stub

        name_expr = self.name_expr

        ui_expr = self.ui_expr

        visibility_expr = self.visibility_expr

        related_action_shortcuts: list[str] | Unset = UNSET
        if not isinstance(self.related_action_shortcuts, Unset):
            related_action_shortcuts = self.related_action_shortcuts

        launch_type: str | Unset = UNSET
        if not isinstance(self.launch_type, Unset):
            launch_type = self.launch_type.value

        security_mode: str | Unset = UNSET
        if not isinstance(self.security_mode, Unset):
            security_mode = self.security_mode.value

        security_rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.security_rule, Unset):
            security_rule = self.security_rule.to_dict()

        header: dict[str, Any] | None | Unset
        if isinstance(self.header, Unset):
            header = UNSET
        elif isinstance(self.header, RecordViewHeader):
            header = self.header.to_dict()
        else:
            header = self.header

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url_stub is not UNSET:
            field_dict["urlStub"] = url_stub
        if name_expr is not UNSET:
            field_dict["nameExpr"] = name_expr
        if ui_expr is not UNSET:
            field_dict["uiExpr"] = ui_expr
        if visibility_expr is not UNSET:
            field_dict["visibilityExpr"] = visibility_expr
        if related_action_shortcuts is not UNSET:
            field_dict["relatedActionShortcuts"] = related_action_shortcuts
        if launch_type is not UNSET:
            field_dict["launchType"] = launch_type
        if security_mode is not UNSET:
            field_dict["securityMode"] = security_mode
        if security_rule is not UNSET:
            field_dict["securityRule"] = security_rule
        if header is not UNSET:
            field_dict["header"] = header

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_security_rule import RecordSecurityRule  # noqa: PLC0415
        from ..models.record_view_header import RecordViewHeader  # noqa: PLC0415

        d = dict(src_dict)
        url_stub = d.pop("urlStub", UNSET)

        name_expr = d.pop("nameExpr", UNSET)

        ui_expr = d.pop("uiExpr", UNSET)

        visibility_expr = d.pop("visibilityExpr", UNSET)

        related_action_shortcuts = cast(list[str], d.pop("relatedActionShortcuts", UNSET))

        _launch_type = d.pop("launchType", UNSET)
        launch_type: RecordViewLaunchType | Unset
        if isinstance(_launch_type, Unset):
            launch_type = UNSET
        else:
            launch_type = RecordViewLaunchType(_launch_type)

        _security_mode = d.pop("securityMode", UNSET)
        security_mode: RecordUiSecurityMode | Unset
        if isinstance(_security_mode, Unset):
            security_mode = UNSET
        else:
            security_mode = RecordUiSecurityMode(_security_mode)

        _security_rule = d.pop("securityRule", UNSET)
        security_rule: RecordSecurityRule | Unset
        if isinstance(_security_rule, Unset):
            security_rule = UNSET
        else:
            security_rule = RecordSecurityRule.from_dict(_security_rule)

        def _parse_header(data: object) -> None | RecordViewHeader | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                header_type_1 = RecordViewHeader.from_dict(data)

                return header_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordViewHeader | Unset, data)

        header = _parse_header(d.pop("header", UNSET))

        record_view = cls(
            url_stub=url_stub,
            name_expr=name_expr,
            ui_expr=ui_expr,
            visibility_expr=visibility_expr,
            related_action_shortcuts=related_action_shortcuts,
            launch_type=launch_type,
            security_mode=security_mode,
            security_rule=security_rule,
            header=header,
        )

        record_view.additional_properties = d
        return record_view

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
