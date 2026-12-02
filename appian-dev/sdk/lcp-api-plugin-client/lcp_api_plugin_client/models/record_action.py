from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_action_action_type import RecordActionActionType
from ..models.record_action_dialog_height import RecordActionDialogHeight
from ..models.record_action_dialog_width import RecordActionDialogWidth
from ..models.record_property_source import RecordPropertySource
from ..models.record_ui_security_mode import RecordUiSecurityMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_security_rule import RecordSecurityRule


T = TypeVar("T", bound="RecordAction")


@_attrs_define
class RecordAction:
    """A record action response

    Attributes:
        uuid (str | Unset):
        key (str | Unset):
        display_name (str | Unset):
        process_model_uuid (str | Unset):
        action_type (RecordActionActionType | Unset):
        description (str | Unset):
        icon (str | Unset):
        visibility_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
            (parse + eval). Invalid expressions are rejected with HTTP 400.
        dialog_width (RecordActionDialogWidth | Unset):
        dialog_height (RecordActionDialogHeight | Unset):
        context_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation (parse
            + eval). Invalid expressions are rejected with HTTP 400.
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
        title_source (None | RecordPropertySource | Unset): Where the action's title comes from, and therefore how to
            read `displayName` — which is one stored column under all of these. Under STATIC, `displayName` is the label.
            Under EXPRESSION it is the expression's TEXT, which the platform evaluates to produce the label. Under DERIVED
            the label is the process model's own name and `displayName` is not shown at all.

            Read-only. Without it a caller cannot tell the three apart, so it renders an expression, or a string nobody
            sees, as the action's name.
        description_source (None | RecordPropertySource | Unset): The same for `description`. Coupled to `titleSource`
            by the platform: a DERIVED title forces a DERIVED description regardless of what the description's own source
            column holds. Read-only.
    """

    uuid: str | Unset = UNSET
    key: str | Unset = UNSET
    display_name: str | Unset = UNSET
    process_model_uuid: str | Unset = UNSET
    action_type: RecordActionActionType | Unset = UNSET
    description: str | Unset = UNSET
    icon: str | Unset = UNSET
    visibility_expr: str | Unset = UNSET
    dialog_width: RecordActionDialogWidth | Unset = UNSET
    dialog_height: RecordActionDialogHeight | Unset = UNSET
    context_expr: str | Unset = UNSET
    security_mode: RecordUiSecurityMode | Unset = UNSET
    security_rule: RecordSecurityRule | Unset = UNSET
    title_source: None | RecordPropertySource | Unset = UNSET
    description_source: None | RecordPropertySource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        key = self.key

        display_name = self.display_name

        process_model_uuid = self.process_model_uuid

        action_type: str | Unset = UNSET
        if not isinstance(self.action_type, Unset):
            action_type = self.action_type.value

        description = self.description

        icon = self.icon

        visibility_expr = self.visibility_expr

        dialog_width: str | Unset = UNSET
        if not isinstance(self.dialog_width, Unset):
            dialog_width = self.dialog_width.value

        dialog_height: str | Unset = UNSET
        if not isinstance(self.dialog_height, Unset):
            dialog_height = self.dialog_height.value

        context_expr = self.context_expr

        security_mode: str | Unset = UNSET
        if not isinstance(self.security_mode, Unset):
            security_mode = self.security_mode.value

        security_rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.security_rule, Unset):
            security_rule = self.security_rule.to_dict()

        title_source: None | str | Unset
        if isinstance(self.title_source, Unset):
            title_source = UNSET
        elif isinstance(self.title_source, RecordPropertySource):
            title_source = self.title_source.value
        else:
            title_source = self.title_source

        description_source: None | str | Unset
        if isinstance(self.description_source, Unset):
            description_source = UNSET
        elif isinstance(self.description_source, RecordPropertySource):
            description_source = self.description_source.value
        else:
            description_source = self.description_source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if key is not UNSET:
            field_dict["key"] = key
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if process_model_uuid is not UNSET:
            field_dict["processModelUuid"] = process_model_uuid
        if action_type is not UNSET:
            field_dict["actionType"] = action_type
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
        if title_source is not UNSET:
            field_dict["titleSource"] = title_source
        if description_source is not UNSET:
            field_dict["descriptionSource"] = description_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_security_rule import RecordSecurityRule  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        key = d.pop("key", UNSET)

        display_name = d.pop("displayName", UNSET)

        process_model_uuid = d.pop("processModelUuid", UNSET)

        _action_type = d.pop("actionType", UNSET)
        action_type: RecordActionActionType | Unset
        if isinstance(_action_type, Unset):
            action_type = UNSET
        else:
            action_type = RecordActionActionType(_action_type)

        description = d.pop("description", UNSET)

        icon = d.pop("icon", UNSET)

        visibility_expr = d.pop("visibilityExpr", UNSET)

        _dialog_width = d.pop("dialogWidth", UNSET)
        dialog_width: RecordActionDialogWidth | Unset
        if isinstance(_dialog_width, Unset):
            dialog_width = UNSET
        else:
            dialog_width = RecordActionDialogWidth(_dialog_width)

        _dialog_height = d.pop("dialogHeight", UNSET)
        dialog_height: RecordActionDialogHeight | Unset
        if isinstance(_dialog_height, Unset):
            dialog_height = UNSET
        else:
            dialog_height = RecordActionDialogHeight(_dialog_height)

        context_expr = d.pop("contextExpr", UNSET)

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

        def _parse_title_source(data: object) -> None | RecordPropertySource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                title_source_type_1 = RecordPropertySource(data)

                return title_source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordPropertySource | Unset, data)

        title_source = _parse_title_source(d.pop("titleSource", UNSET))

        def _parse_description_source(data: object) -> None | RecordPropertySource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                description_source_type_1 = RecordPropertySource(data)

                return description_source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordPropertySource | Unset, data)

        description_source = _parse_description_source(d.pop("descriptionSource", UNSET))

        record_action = cls(
            uuid=uuid,
            key=key,
            display_name=display_name,
            process_model_uuid=process_model_uuid,
            action_type=action_type,
            description=description,
            icon=icon,
            visibility_expr=visibility_expr,
            dialog_width=dialog_width,
            dialog_height=dialog_height,
            context_expr=context_expr,
            security_mode=security_mode,
            security_rule=security_rule,
            title_source=title_source,
            description_source=description_source,
        )

        record_action.additional_properties = d
        return record_action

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
