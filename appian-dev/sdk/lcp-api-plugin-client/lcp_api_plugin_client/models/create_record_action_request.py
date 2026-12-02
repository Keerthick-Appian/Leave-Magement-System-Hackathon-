from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_record_action_request_action_type import CreateRecordActionRequestActionType
from ..models.create_record_action_request_dialog_height import CreateRecordActionRequestDialogHeight
from ..models.create_record_action_request_dialog_width import CreateRecordActionRequestDialogWidth
from ..models.record_ui_security_mode import RecordUiSecurityMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_security_rule import RecordSecurityRule


T = TypeVar("T", bound="CreateRecordActionRequest")


@_attrs_define
class CreateRecordActionRequest:
    """A record action that triggers a process model from a record list or record view

    Attributes:
        key (str): Unique key for referencing this action in SAIL (e.g., recordType!Case.actions.editCase) Example:
            submitRequest.
        display_name (str): Display name of the action shown to users Example: Submit Request.
        process_model_uuid (str): UUID of the process model this action triggers Example: pm-uuid-1.
        action_type (CreateRecordActionRequestActionType): Type of record action Example: LIST_ACTION.
        version_id (str | Unset): Current version ID for optimistic concurrency control
        uuid (str | Unset): Unique identifier for the action (server-generated, not sent on create) Example:
            a1b2c3d4-e5f6-7890-abcd-ef1234567890.
        description (None | str | Unset): Action description (tooltip for list actions, description text for related
            actions) Example: Submit a new request for this record.
        icon (None | str | Unset): Icon ID for the action button (default "f0e7") Example: f0e7.
        visibility_expr (None | str | Unset): SAIL expression controlling when the action is visible. Omit it or send
            null for the "=true()" default; a blank string is refused, because an empty expression hides the action from
            every user. Example: =true().
        dialog_width (CreateRecordActionRequestDialogWidth | Unset): Dialog width when action opens in a dialog box
            (default "MEDIUM_PLUS")
        dialog_height (CreateRecordActionRequestDialogHeight | Unset): Dialog height when action opens in a dialog box
            (default "AUTO")
        context_expr (None | str | Unset): SAIL expression for related actions that passes record context to the process
            model. Only valid for RELATED_ACTION type. Ignored for LIST_ACTION.
             Example: ={id: rv!identifier}.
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
        security_rule (None | RecordSecurityRule | Unset): Optional. The action's Security Rules configuration. Only
            accepted alongside `securityMode: RULES` — a new action is in Security Expression mode otherwise, so a rule on
            its own would be stored where nothing reads it, and inferring the mode from the rule would silently discard the
            `visibilityExpr` the create asked for. Cannot be combined with `visibilityExpr`. Use `membershipType` COMBINED
            or MEMBERSHIP_ALL. A LIST_ACTION's rule cannot carry `conditions`: a list action is evaluated with no record
            instance, so a row condition has no row to test.
    """

    key: str
    display_name: str
    process_model_uuid: str
    action_type: CreateRecordActionRequestActionType
    version_id: str | Unset = UNSET
    uuid: str | Unset = UNSET
    description: None | str | Unset = UNSET
    icon: None | str | Unset = UNSET
    visibility_expr: None | str | Unset = UNSET
    dialog_width: CreateRecordActionRequestDialogWidth | Unset = UNSET
    dialog_height: CreateRecordActionRequestDialogHeight | Unset = UNSET
    context_expr: None | str | Unset = UNSET
    security_mode: RecordUiSecurityMode | Unset = UNSET
    security_rule: None | RecordSecurityRule | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.record_security_rule import RecordSecurityRule  # noqa: PLC0415

        key = self.key

        display_name = self.display_name

        process_model_uuid = self.process_model_uuid

        action_type = self.action_type.value

        version_id = self.version_id

        uuid = self.uuid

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

        field_dict.update(
            {
                "key": key,
                "displayName": display_name,
                "processModelUuid": process_model_uuid,
                "actionType": action_type,
            }
        )
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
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
        key = d.pop("key")

        display_name = d.pop("displayName")

        process_model_uuid = d.pop("processModelUuid")

        action_type = CreateRecordActionRequestActionType(d.pop("actionType"))

        version_id = d.pop("versionId", UNSET)

        uuid = d.pop("uuid", UNSET)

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
        dialog_width: CreateRecordActionRequestDialogWidth | Unset
        if isinstance(_dialog_width, Unset):
            dialog_width = UNSET
        else:
            dialog_width = CreateRecordActionRequestDialogWidth(_dialog_width)

        _dialog_height = d.pop("dialogHeight", UNSET)
        dialog_height: CreateRecordActionRequestDialogHeight | Unset
        if isinstance(_dialog_height, Unset):
            dialog_height = UNSET
        else:
            dialog_height = CreateRecordActionRequestDialogHeight(_dialog_height)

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

        create_record_action_request = cls(
            key=key,
            display_name=display_name,
            process_model_uuid=process_model_uuid,
            action_type=action_type,
            version_id=version_id,
            uuid=uuid,
            description=description,
            icon=icon,
            visibility_expr=visibility_expr,
            dialog_width=dialog_width,
            dialog_height=dialog_height,
            context_expr=context_expr,
            security_mode=security_mode,
            security_rule=security_rule,
        )

        return create_record_action_request
