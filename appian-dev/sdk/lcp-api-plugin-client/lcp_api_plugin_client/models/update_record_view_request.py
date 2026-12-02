from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.record_ui_security_mode import RecordUiSecurityMode
from ..models.update_record_view_request_launch_type import UpdateRecordViewRequestLaunchType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_security_rule import RecordSecurityRule


T = TypeVar("T", bound="UpdateRecordViewRequest")


@_attrs_define
class UpdateRecordViewRequest:
    """
    Attributes:
        version_id (str | Unset): Current version ID for optimistic concurrency control
        name_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
            eval). Invalid expressions are rejected with HTTP 400.
        ui_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse +
            eval). Invalid expressions are rejected with HTTP 400.
        visibility_expr (None | str | Unset): SAIL expression controlling view tab visibility. Refused if the view is in
            RULES mode (send `securityMode: EXPRESSION` alongside it to convert), and refused if null or blank, which would
            hide the view from every user. On the summary view (`urlStub` "summary") only an always-visible expression is
            accepted — "=true()", the designer's "fn!true()", or the expression already stored there — because that view has
            no security editor in the designer, so a restricting expression is enforced by the runtime and invisible to
            every designer. Omit the field to leave a stored one unchanged.
        related_action_shortcuts (list[str] | Unset):
        launch_type (UpdateRecordViewRequestLaunchType | Unset):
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
        security_rule (None | RecordSecurityRule | Unset): Optional. The view's Security Rules configuration, replacing
            whatever rule is stored. Accepted for a view already in RULES mode, or alongside `securityMode: RULES` to
            convert one from Security Expression — never on its own for an EXPRESSION-mode view, since the conversion also
            discards the `visibilityExpr` that currently decides access. Cannot be combined with `visibilityExpr`: one of
            the two would be stored where nothing reads it. Omitting it leaves a stored rule unchanged; there is no way to
            delete a rule and stay in RULES mode, because a rule-less Security Rules config admits nobody. Use
            `membershipType` COMBINED or MEMBERSHIP_ALL.
    """

    version_id: str | Unset = UNSET
    name_expr: str | Unset = UNSET
    ui_expr: str | Unset = UNSET
    visibility_expr: None | str | Unset = UNSET
    related_action_shortcuts: list[str] | Unset = UNSET
    launch_type: UpdateRecordViewRequestLaunchType | Unset = UNSET
    security_mode: RecordUiSecurityMode | Unset = UNSET
    security_rule: None | RecordSecurityRule | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.record_security_rule import RecordSecurityRule  # noqa: PLC0415

        version_id = self.version_id

        name_expr = self.name_expr

        ui_expr = self.ui_expr

        visibility_expr: None | str | Unset
        if isinstance(self.visibility_expr, Unset):
            visibility_expr = UNSET
        else:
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

        security_rule: dict[str, Any] | None | Unset
        if isinstance(self.security_rule, Unset):
            security_rule = UNSET
        elif isinstance(self.security_rule, RecordSecurityRule):
            security_rule = self.security_rule.to_dict()
        else:
            security_rule = self.security_rule

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_security_rule import RecordSecurityRule  # noqa: PLC0415

        d = dict(src_dict)
        version_id = d.pop("versionId", UNSET)

        name_expr = d.pop("nameExpr", UNSET)

        ui_expr = d.pop("uiExpr", UNSET)

        def _parse_visibility_expr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        visibility_expr = _parse_visibility_expr(d.pop("visibilityExpr", UNSET))

        related_action_shortcuts = cast(list[str], d.pop("relatedActionShortcuts", UNSET))

        _launch_type = d.pop("launchType", UNSET)
        launch_type: UpdateRecordViewRequestLaunchType | Unset
        if isinstance(_launch_type, Unset):
            launch_type = UNSET
        else:
            launch_type = UpdateRecordViewRequestLaunchType(_launch_type)

        _security_mode = d.pop("securityMode", UNSET)
        security_mode: RecordUiSecurityMode | Unset
        if isinstance(_security_mode, Unset):
            security_mode = UNSET
        else:
            security_mode = RecordUiSecurityMode(_security_mode)

        def _parse_security_rule(data: object) -> None | RecordSecurityRule | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                security_rule_type_1 = RecordSecurityRule.from_dict(data)

                return security_rule_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordSecurityRule | Unset, data)

        security_rule = _parse_security_rule(d.pop("securityRule", UNSET))

        update_record_view_request = cls(
            version_id=version_id,
            name_expr=name_expr,
            ui_expr=ui_expr,
            visibility_expr=visibility_expr,
            related_action_shortcuts=related_action_shortcuts,
            launch_type=launch_type,
            security_mode=security_mode,
            security_rule=security_rule,
        )

        return update_record_view_request
