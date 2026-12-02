from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.update_process_model_request_cleanup_action import UpdateProcessModelRequestCleanupAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.form_config import FormConfig
    from ..models.process_model_lane import ProcessModelLane
    from ..models.process_model_node_input import ProcessModelNodeInput
    from ..models.process_variable_definition import ProcessVariableDefinition
    from ..models.update_process_model_request_description_type_1 import UpdateProcessModelRequestDescriptionType1
    from ..models.update_process_model_request_name_type_1 import UpdateProcessModelRequestNameType1
    from ..models.update_process_model_request_process_display_name_type_1 import (
        UpdateProcessModelRequestProcessDisplayNameType1,
    )
    from ..models.update_process_model_request_start_form_type_1 import UpdateProcessModelRequestStartFormType1


T = TypeVar("T", bound="UpdateProcessModelRequest")


@_attrs_define
class UpdateProcessModelRequest:
    """Request body for updating an existing process model. At least one field must be provided.
    Only the fields provided will be updated; other fields remain unchanged.

        Attributes:
            version_id (str | Unset): Version ID for optimistic concurrency control. If provided, validates against current
                version.
            name (str | Unset | UpdateProcessModelRequestNameType1): Process model name. Can be either a simple string (uses
                site primary locale) or a locale map for multi-language support. Cannot be empty if provided.
            description (str | Unset | UpdateProcessModelRequestDescriptionType1): Process model description. Can be either
                a simple string (uses site primary locale) or a locale map for multi-language support.
            process_variables (list[ProcessVariableDefinition] | Unset): Process variables (PVs) - replaces all existing
                variables
            nodes (list[ProcessModelNodeInput] | Unset): Process model nodes — a declarative sync of the node set, matched
                to
                existing nodes by `id`:

                - An `id` that matches an existing node updates that node in place.
                  Within such a node, a key that is present is applied and a key that is
                  omitted is left as it was, so configuration this API does not expose
                  (multiple-instance setup, escalations, node deadlines and priorities,
                  timers, exception flows) is preserved.
                - An `id` that matches nothing creates a node, and the id you supplied
                  becomes that node's id. Pick one that no node in the array already
                  uses; it is also how other entries' `connections` name the new node,
                  which is why it cannot be left empty.
                - A node in the model that the array does not mention is deleted.

                Every entry must carry an `id`: it is what selects between the three
                behaviours above, so an entry without one is rejected rather than
                guessed at. Ids must be unique within the array; duplicates are
                rejected.
            start_form (FormConfig | None | Unset | UpdateProcessModelRequestStartFormType1): Start form configuration. Set
                to null to clear. Omit to preserve current value.
                **INPUT**: Can be a simple FormConfig (stored in the site's primary locale) OR a map of locale codes to
                FormConfig objects for multi-locale support — the same two shapes POST /process-models accepts, discriminated on
                the presence of `interfaceUuid`. **OUTPUT**: The updated process model's startForm is always a map of locale
                codes to FormConfig objects.
            lanes (list[ProcessModelLane] | None | Unset): Replaces all existing lanes. Node lane indices should reference
                the updated array.
            process_display_name (str | Unset | UpdateProcessModelRequestProcessDisplayNameType1): Display name for running
                process instances — typically an expression.
            cleanup_action (UpdateProcessModelRequestCleanupAction | Unset): Cleanup action for completed process instances:
                NO_CLEANUP, AUTO_ARCHIVE, AUTO_DELETE, or SYSTEM_DEFAULT.
            auto_archive_delay (int | Unset): Days until completed process instances are auto-archived.
            auto_delete_delay (int | Unset): Days until archived process instances are auto-deleted.
            alert_configured (bool | Unset): Whether custom alert/notification settings are configured (true) or system
                defaults are used (false). When true, requires either errorAlertGroupUuid (group mode) or
                alertRecipientExpression (expression mode) to specify who receives alerts.
            alert_uses_groups (bool | Unset): Whether alert recipients are groups (true) or expressions (false).
            error_alert_group_uuid (str | Unset): Group UUID for alert recipients when alertConfigured is true and
                alertUsesGroups is true.
            alert_recipient_expression (str | Unset): SAIL expression for alert recipients when alertConfigured is true and
                alertUsesGroups is false.
    """

    version_id: str | Unset = UNSET
    name: str | Unset | UpdateProcessModelRequestNameType1 = UNSET
    description: str | Unset | UpdateProcessModelRequestDescriptionType1 = UNSET
    process_variables: list[ProcessVariableDefinition] | Unset = UNSET
    nodes: list[ProcessModelNodeInput] | Unset = UNSET
    start_form: FormConfig | None | Unset | UpdateProcessModelRequestStartFormType1 = UNSET
    lanes: list[ProcessModelLane] | None | Unset = UNSET
    process_display_name: str | Unset | UpdateProcessModelRequestProcessDisplayNameType1 = UNSET
    cleanup_action: UpdateProcessModelRequestCleanupAction | Unset = UNSET
    auto_archive_delay: int | Unset = UNSET
    auto_delete_delay: int | Unset = UNSET
    alert_configured: bool | Unset = UNSET
    alert_uses_groups: bool | Unset = UNSET
    error_alert_group_uuid: str | Unset = UNSET
    alert_recipient_expression: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.form_config import FormConfig  # noqa: PLC0415
        from ..models.update_process_model_request_description_type_1 import UpdateProcessModelRequestDescriptionType1  # noqa: PLC0415
        from ..models.update_process_model_request_name_type_1 import UpdateProcessModelRequestNameType1  # noqa: PLC0415
        from ..models.update_process_model_request_process_display_name_type_1 import (
            UpdateProcessModelRequestProcessDisplayNameType1,  # noqa: PLC0415
        )
        from ..models.update_process_model_request_start_form_type_1 import UpdateProcessModelRequestStartFormType1  # noqa: PLC0415

        version_id = self.version_id

        name: dict[str, Any] | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        elif isinstance(self.name, UpdateProcessModelRequestNameType1):
            name = self.name.to_dict()
        else:
            name = self.name

        description: dict[str, Any] | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        elif isinstance(self.description, UpdateProcessModelRequestDescriptionType1):
            description = self.description.to_dict()
        else:
            description = self.description

        process_variables: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.process_variables, Unset):
            process_variables = []
            for process_variables_item_data in self.process_variables:
                process_variables_item = process_variables_item_data.to_dict()
                process_variables.append(process_variables_item)

        nodes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.nodes, Unset):
            nodes = []
            for nodes_item_data in self.nodes:
                nodes_item = nodes_item_data.to_dict()
                nodes.append(nodes_item)

        start_form: dict[str, Any] | None | Unset
        if isinstance(self.start_form, Unset):
            start_form = UNSET
        elif isinstance(self.start_form, FormConfig):
            start_form = self.start_form.to_dict()
        elif isinstance(self.start_form, UpdateProcessModelRequestStartFormType1):
            start_form = self.start_form.to_dict()
        else:
            start_form = self.start_form

        lanes: list[dict[str, Any]] | None | Unset
        if isinstance(self.lanes, Unset):
            lanes = UNSET
        elif isinstance(self.lanes, list):
            lanes = []
            for lanes_type_0_item_data in self.lanes:
                lanes_type_0_item = lanes_type_0_item_data.to_dict()
                lanes.append(lanes_type_0_item)

        else:
            lanes = self.lanes

        process_display_name: dict[str, Any] | str | Unset
        if isinstance(self.process_display_name, Unset):
            process_display_name = UNSET
        elif isinstance(self.process_display_name, UpdateProcessModelRequestProcessDisplayNameType1):
            process_display_name = self.process_display_name.to_dict()
        else:
            process_display_name = self.process_display_name

        cleanup_action: str | Unset = UNSET
        if not isinstance(self.cleanup_action, Unset):
            cleanup_action = self.cleanup_action.value

        auto_archive_delay = self.auto_archive_delay

        auto_delete_delay = self.auto_delete_delay

        alert_configured = self.alert_configured

        alert_uses_groups = self.alert_uses_groups

        error_alert_group_uuid = self.error_alert_group_uuid

        alert_recipient_expression = self.alert_recipient_expression

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if process_variables is not UNSET:
            field_dict["processVariables"] = process_variables
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if start_form is not UNSET:
            field_dict["startForm"] = start_form
        if lanes is not UNSET:
            field_dict["lanes"] = lanes
        if process_display_name is not UNSET:
            field_dict["processDisplayName"] = process_display_name
        if cleanup_action is not UNSET:
            field_dict["cleanupAction"] = cleanup_action
        if auto_archive_delay is not UNSET:
            field_dict["autoArchiveDelay"] = auto_archive_delay
        if auto_delete_delay is not UNSET:
            field_dict["autoDeleteDelay"] = auto_delete_delay
        if alert_configured is not UNSET:
            field_dict["alertConfigured"] = alert_configured
        if alert_uses_groups is not UNSET:
            field_dict["alertUsesGroups"] = alert_uses_groups
        if error_alert_group_uuid is not UNSET:
            field_dict["errorAlertGroupUuid"] = error_alert_group_uuid
        if alert_recipient_expression is not UNSET:
            field_dict["alertRecipientExpression"] = alert_recipient_expression

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_config import FormConfig  # noqa: PLC0415
        from ..models.process_model_lane import ProcessModelLane  # noqa: PLC0415
        from ..models.process_model_node_input import ProcessModelNodeInput  # noqa: PLC0415
        from ..models.process_variable_definition import ProcessVariableDefinition  # noqa: PLC0415
        from ..models.update_process_model_request_description_type_1 import UpdateProcessModelRequestDescriptionType1  # noqa: PLC0415
        from ..models.update_process_model_request_name_type_1 import UpdateProcessModelRequestNameType1  # noqa: PLC0415
        from ..models.update_process_model_request_process_display_name_type_1 import (
            UpdateProcessModelRequestProcessDisplayNameType1,  # noqa: PLC0415
        )
        from ..models.update_process_model_request_start_form_type_1 import UpdateProcessModelRequestStartFormType1  # noqa: PLC0415

        d = dict(src_dict)
        version_id = d.pop("versionId", UNSET)

        def _parse_name(data: object) -> str | Unset | UpdateProcessModelRequestNameType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                name_type_1 = UpdateProcessModelRequestNameType1.from_dict(data)

                return name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | Unset | UpdateProcessModelRequestNameType1, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> str | Unset | UpdateProcessModelRequestDescriptionType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                description_type_1 = UpdateProcessModelRequestDescriptionType1.from_dict(data)

                return description_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | Unset | UpdateProcessModelRequestDescriptionType1, data)

        description = _parse_description(d.pop("description", UNSET))

        _process_variables = d.pop("processVariables", UNSET)
        process_variables: list[ProcessVariableDefinition] | Unset = UNSET
        if _process_variables is not UNSET:
            process_variables = []
            for process_variables_item_data in _process_variables:
                process_variables_item = ProcessVariableDefinition.from_dict(process_variables_item_data)

                process_variables.append(process_variables_item)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[ProcessModelNodeInput] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = ProcessModelNodeInput.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        def _parse_start_form(data: object) -> FormConfig | None | Unset | UpdateProcessModelRequestStartFormType1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                start_form_type_0 = FormConfig.from_dict(data)

                return start_form_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                start_form_type_1 = UpdateProcessModelRequestStartFormType1.from_dict(data)

                return start_form_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FormConfig | None | Unset | UpdateProcessModelRequestStartFormType1, data)

        start_form = _parse_start_form(d.pop("startForm", UNSET))

        def _parse_lanes(data: object) -> list[ProcessModelLane] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lanes_type_0 = []
                _lanes_type_0 = data
                for lanes_type_0_item_data in _lanes_type_0:
                    lanes_type_0_item = ProcessModelLane.from_dict(lanes_type_0_item_data)

                    lanes_type_0.append(lanes_type_0_item)

                return lanes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProcessModelLane] | None | Unset, data)

        lanes = _parse_lanes(d.pop("lanes", UNSET))

        def _parse_process_display_name(data: object) -> str | Unset | UpdateProcessModelRequestProcessDisplayNameType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                process_display_name_type_1 = UpdateProcessModelRequestProcessDisplayNameType1.from_dict(data)

                return process_display_name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | Unset | UpdateProcessModelRequestProcessDisplayNameType1, data)

        process_display_name = _parse_process_display_name(d.pop("processDisplayName", UNSET))

        _cleanup_action = d.pop("cleanupAction", UNSET)
        cleanup_action: UpdateProcessModelRequestCleanupAction | Unset
        if isinstance(_cleanup_action, Unset):
            cleanup_action = UNSET
        else:
            cleanup_action = UpdateProcessModelRequestCleanupAction(_cleanup_action)

        auto_archive_delay = d.pop("autoArchiveDelay", UNSET)

        auto_delete_delay = d.pop("autoDeleteDelay", UNSET)

        alert_configured = d.pop("alertConfigured", UNSET)

        alert_uses_groups = d.pop("alertUsesGroups", UNSET)

        error_alert_group_uuid = d.pop("errorAlertGroupUuid", UNSET)

        alert_recipient_expression = d.pop("alertRecipientExpression", UNSET)

        update_process_model_request = cls(
            version_id=version_id,
            name=name,
            description=description,
            process_variables=process_variables,
            nodes=nodes,
            start_form=start_form,
            lanes=lanes,
            process_display_name=process_display_name,
            cleanup_action=cleanup_action,
            auto_archive_delay=auto_archive_delay,
            auto_delete_delay=auto_delete_delay,
            alert_configured=alert_configured,
            alert_uses_groups=alert_uses_groups,
            error_alert_group_uuid=error_alert_group_uuid,
            alert_recipient_expression=alert_recipient_expression,
        )

        return update_process_model_request
