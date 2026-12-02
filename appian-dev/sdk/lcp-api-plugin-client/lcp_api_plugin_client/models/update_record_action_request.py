from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.record_ui_security_mode import RecordUiSecurityMode
from ..models.update_record_action_request_dialog_height import UpdateRecordActionRequestDialogHeight
from ..models.update_record_action_request_dialog_width import UpdateRecordActionRequestDialogWidth
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_security_rule import RecordSecurityRule


T = TypeVar("T", bound="UpdateRecordActionRequest")


@_attrs_define
class UpdateRecordActionRequest:
    """Partial update for a record action. Only provided fields are changed.

    Attributes:
        version_id (str | Unset): Current version ID for optimistic concurrency control
        key (str | Unset):
        display_name (str | Unset):
        process_model_uuid (str | Unset):
        description (None | str | Unset):
        icon (None | str | Unset):
        visibility_expr (None | str | Unset): SAIL expression controlling when the action is visible. Refused if the
            action is in RULES mode (send `securityMode: EXPRESSION` alongside it to convert), and refused if null or blank,
            which would hide the action from every user.
        dialog_width (UpdateRecordActionRequestDialogWidth | Unset):
        dialog_height (UpdateRecordActionRequestDialogHeight | Unset):
        context_expr (None | str | Unset):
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
        security_rule (None | RecordSecurityRule | Unset): Optional. The action's Security Rules configuration,
            replacing whatever rule is stored. Accepted for an action already in RULES mode, or alongside `securityMode:
            RULES` to convert one from Security Expression — never on its own for an EXPRESSION-mode action, since the
            conversion also discards the `visibilityExpr` that currently decides access. Cannot be combined with
            `visibilityExpr`: one of the two would be stored where nothing reads it. Omitting it leaves a stored rule
            unchanged; there is no way to delete a rule and stay in RULES mode, because a rule-less Security Rules config
            admits nobody. Use `membershipType` COMBINED or MEMBERSHIP_ALL.
    """

    version_id: str | Unset = UNSET
    key: str | Unset = UNSET
    display_name: str | Unset = UNSET
    process_model_uuid: str | Unset = UNSET
    description: None | str | Unset = UNSET
    icon: None | str | Unset = UNSET
    visibility_expr: None | str | Unset = UNSET
    dialog_width: UpdateRecordActionRequestDialogWidth | Unset = UNSET
    dialog_height: UpdateRecordActionRequestDialogHeight | Unset = UNSET
    context_expr: None | str | Unset = UNSET
    security_mode: RecordUiSecurityMode | Unset = UNSET
    security_rule: None | RecordSecurityRule | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.record_security_rule import RecordSecurityRule  # noqa: PLC0415

        version_id = self.version_id

        key = self.key

        display_name = self.display_name

        process_model_uuid = self.process_model_uuid

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        icon: None | str | Unset
        if isinstance(self.icon, Unset):
            icon = UNSET
        else:
            icon = self.icon

        visibility_expr: None | str | Unset
        if isinstance(self.visibility_expr, Unset):
            visibility_expr = UNSET
        else:
            visibility_expr = self.visibility_expr

        dialog_width: str | Unset = UNSET
        if not isinstance(self.dialog_width, Unset):
            dialog_width = self.dialog_width.value

        dialog_height: str | Unset = UNSET
        if not isinstance(self.dialog_height, Unset):
            dialog_height = self.dialog_height.value

        context_expr: None | str | Unset
        if isinstance(self.context_expr, Unset):
            context_expr = UNSET
        else:
            context_expr = self.context_expr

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
        if key is not UNSET:
            field_dict["key"] = key
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if process_model_uuid is not UNSET:
            field_dict["processModelUuid"] = process_model_uuid
        if description is not UNSET:
            field_dict["description"] = description
        if icon is not UNSET:
            field_dict["icon"] = icon
        if visibility_expr is not UNSET:
            field_dict["visibilityExpr"] = visibility_expr
        if dialog_width is not UNSET:
            field_dict["dialogWidth"] = dialog_width
        if dialog_height is not UNSET:
            field_dict["dialogHeight"] = dialog_height
        if context_expr is not UNSET:
            field_dict["contextExpr"] = context_expr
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

        key = d.pop("key", UNSET)

        display_name = d.pop("displayName", UNSET)

        process_model_uuid = d.pop("processModelUuid", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_icon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon = _parse_icon(d.pop("icon", UNSET))

        def _parse_visibility_expr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        visibility_expr = _parse_visibility_expr(d.pop("visibilityExpr", UNSET))

        _dialog_width = d.pop("dialogWidth", UNSET)
        dialog_width: UpdateRecordActionRequestDialogWidth | Unset
        if isinstance(_dialog_width, Unset):
            dialog_width = UNSET
        else:
            dialog_width = UpdateRecordActionRequestDialogWidth(_dialog_width)

        _dialog_height = d.pop("dialogHeight", UNSET)
        dialog_height: UpdateRecordActionRequestDialogHeight | Unset
        if isinstance(_dialog_height, Unset):
            dialog_height = UNSET
        else:
            dialog_height = UpdateRecordActionRequestDialogHeight(_dialog_height)

        def _parse_context_expr(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        context_expr = _parse_context_expr(d.pop("contextExpr", UNSET))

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

        update_record_action_request = cls(
            version_id=version_id,
            key=key,
            display_name=display_name,
            process_model_uuid=process_model_uuid,
            description=description,
            icon=icon,
            visibility_expr=visibility_expr,
            dialog_width=dialog_width,
            dialog_height=dialog_height,
            context_expr=context_expr,
            security_mode=security_mode,
            security_rule=security_rule,
        )

        return update_record_action_request
