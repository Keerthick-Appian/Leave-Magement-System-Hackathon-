from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_process_model_request_cleanup_action import CreateProcessModelRequestCleanupAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_process_model_request_description_type_1 import CreateProcessModelRequestDescriptionType1
    from ..models.create_process_model_request_name_type_1 import CreateProcessModelRequestNameType1
    from ..models.create_process_model_request_process_display_name_type_1 import (
        CreateProcessModelRequestProcessDisplayNameType1,
    )
    from ..models.create_process_model_request_start_form_type_1 import CreateProcessModelRequestStartFormType1
    from ..models.form_config import FormConfig
    from ..models.process_model_lane import ProcessModelLane
    from ..models.process_model_node_input import ProcessModelNodeInput
    from ..models.process_model_variable import ProcessModelVariable


T = TypeVar("T", bound="CreateProcessModelRequest")


@_attrs_define
class CreateProcessModelRequest:
    """Request body for creating a new process model.

    Nodes use activity class schema IDs (schemaId) as the `type` field.
    See `ProcessModelNodeInput` for the full node schema and supported types.

        Attributes:
            name (CreateProcessModelRequestNameType1 | str): Process model name. Can be either a simple string (uses site
                primary locale) or a locale map for multi-language support.
            description (CreateProcessModelRequestDescriptionType1 | str): Process model description (required, can be empty
                string). Can be either a simple string (uses site primary locale) or a locale map for multi-language support.
            parent_folder_uuid (str): UUID of the process model folder (required for creation) Example:
                _g-0000ef47-88c0-8000-ffb7-7f0000014e7a_703.
            error_alert_group_uuid (str): UUID of the group that receives error alerts for this process model (required for
                creation). Use the app's administrators group UUID from getApplication defaultObjects.administratorsGroupUuid.
                Example: _e-0000f003-88c0-8000-ffb7-7f0000014e7a_703.
            app_uuid (str): Application UUID (required for creation). Unlike every other design object, a process model
                cannot be created outside an application: the request is refused with "Process models can only be created inside
                an application. Provide an 'appUuid' field." before name, parentFolderUuid or errorAlertGroupUuid is read. So
                this is not the other half of a parentFolderUuid-or-appUuid choice — a folder places the model and this is what
                puts it in the application, and the create needs both.
                 Example: _a-0000ef29-ff98-8000-9bc1-011c48011c48_37560.
            nodes (list[ProcessModelNodeInput]): Process model nodes (required, minimum 2 nodes)
            start_form (CreateProcessModelRequestStartFormType1 | FormConfig | None | Unset): Start form configuration. Same
                shape as task form (FormConfig).

                **INPUT**: Can be a simple FormConfig (stored in site's primary locale) OR a map of locale codes to FormConfig
                objects for multi-locale support.
                **OUTPUT**: Always returns as a map of locale codes to FormConfig objects, showing all configured locales.
            process_variables (list[ProcessModelVariable] | Unset): Process variables with simplified string-based types
                (optional)
            lanes (list[ProcessModelLane] | None | Unset): List of swimlanes for visual role-based organization. Array order
                is visual
                order (top-to-bottom for horizontal, left-to-right for vertical). Nodes
                reference their lane by the lane's index in this array. Optional — omit or
                pass empty array for process models without lanes.
            process_display_name (CreateProcessModelRequestProcessDisplayNameType1 | str | Unset): Display name for running
                process instances — typically an expression.
            cleanup_action (CreateProcessModelRequestCleanupAction | Unset): Cleanup action for completed process instances:
                NO_CLEANUP, AUTO_ARCHIVE, AUTO_DELETE, or SYSTEM_DEFAULT.
            auto_archive_delay (int | Unset): Days until completed process instances are auto-archived.
            auto_delete_delay (int | Unset): Days until archived process instances are auto-deleted.
            alert_configured (bool | Unset): Whether custom alert/notification settings are configured (true) or system
                defaults are used (false). When true, requires either errorAlertGroupUuid (group mode) or
                alertRecipientExpression (expression mode) to specify who receives alerts.
            alert_uses_groups (bool | Unset): Whether alert recipients are groups (true) or expressions (false).
            alert_recipient_expression (str | Unset): SAIL expression for alert recipients when alertConfigured is true and
                alertUsesGroups is false.
    """

    name: CreateProcessModelRequestNameType1 | str
    description: CreateProcessModelRequestDescriptionType1 | str
    parent_folder_uuid: str
    error_alert_group_uuid: str
    app_uuid: str
    nodes: list[ProcessModelNodeInput]
    start_form: CreateProcessModelRequestStartFormType1 | FormConfig | None | Unset = UNSET
    process_variables: list[ProcessModelVariable] | Unset = UNSET
    lanes: list[ProcessModelLane] | None | Unset = UNSET
    process_display_name: CreateProcessModelRequestProcessDisplayNameType1 | str | Unset = UNSET
    cleanup_action: CreateProcessModelRequestCleanupAction | Unset = UNSET
    auto_archive_delay: int | Unset = UNSET
    auto_delete_delay: int | Unset = UNSET
    alert_configured: bool | Unset = UNSET
    alert_uses_groups: bool | Unset = UNSET
    alert_recipient_expression: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_process_model_request_description_type_1 import CreateProcessModelRequestDescriptionType1  # noqa: PLC0415
        from ..models.create_process_model_request_name_type_1 import CreateProcessModelRequestNameType1  # noqa: PLC0415
        from ..models.create_process_model_request_process_display_name_type_1 import (
            CreateProcessModelRequestProcessDisplayNameType1,  # noqa: PLC0415
        )
        from ..models.create_process_model_request_start_form_type_1 import CreateProcessModelRequestStartFormType1  # noqa: PLC0415
        from ..models.form_config import FormConfig  # noqa: PLC0415

        name: dict[str, Any] | str
        if isinstance(self.name, CreateProcessModelRequestNameType1):
            name = self.name.to_dict()
        else:
            name = self.name

        description: dict[str, Any] | str
        if isinstance(self.description, CreateProcessModelRequestDescriptionType1):
            description = self.description.to_dict()
        else:
            description = self.description

        parent_folder_uuid = self.parent_folder_uuid

        error_alert_group_uuid = self.error_alert_group_uuid

        app_uuid = self.app_uuid

        nodes = []
        for nodes_item_data in self.nodes:
            nodes_item = nodes_item_data.to_dict()
            nodes.append(nodes_item)

        start_form: dict[str, Any] | None | Unset
        if isinstance(self.start_form, Unset):
            start_form = UNSET
        elif isinstance(self.start_form, FormConfig):
            start_form = self.start_form.to_dict()
        elif isinstance(self.start_form, CreateProcessModelRequestStartFormType1):
            start_form = self.start_form.to_dict()
        else:
            start_form = self.start_form

        process_variables: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.process_variables, Unset):
            process_variables = []
            for process_variables_item_data in self.process_variables:
                process_variables_item = process_variables_item_data.to_dict()
                process_variables.append(process_variables_item)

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
        elif isinstance(self.process_display_name, CreateProcessModelRequestProcessDisplayNameType1):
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

        alert_recipient_expression = self.alert_recipient_expression

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "description": description,
                "parentFolderUuid": parent_folder_uuid,
                "errorAlertGroupUuid": error_alert_group_uuid,
                "appUuid": app_uuid,
                "nodes": nodes,
            }
        )
        if start_form is not UNSET:
            field_dict["startForm"] = start_form
        if process_variables is not UNSET:
            field_dict["processVariables"] = process_variables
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
        if alert_recipient_expression is not UNSET:
            field_dict["alertRecipientExpression"] = alert_recipient_expression

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_process_model_request_description_type_1 import CreateProcessModelRequestDescriptionType1  # noqa: PLC0415
        from ..models.create_process_model_request_name_type_1 import CreateProcessModelRequestNameType1  # noqa: PLC0415
        from ..models.create_process_model_request_process_display_name_type_1 import (
            CreateProcessModelRequestProcessDisplayNameType1,  # noqa: PLC0415
        )
        from ..models.create_process_model_request_start_form_type_1 import CreateProcessModelRequestStartFormType1  # noqa: PLC0415
        from ..models.form_config import FormConfig  # noqa: PLC0415
        from ..models.process_model_lane import ProcessModelLane  # noqa: PLC0415
        from ..models.process_model_node_input import ProcessModelNodeInput  # noqa: PLC0415
        from ..models.process_model_variable import ProcessModelVariable  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_name(data: object) -> CreateProcessModelRequestNameType1 | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                name_type_1 = CreateProcessModelRequestNameType1.from_dict(data)

                return name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateProcessModelRequestNameType1 | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_description(data: object) -> CreateProcessModelRequestDescriptionType1 | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                description_type_1 = CreateProcessModelRequestDescriptionType1.from_dict(data)

                return description_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateProcessModelRequestDescriptionType1 | str, data)

        description = _parse_description(d.pop("description"))

        parent_folder_uuid = d.pop("parentFolderUuid")

        error_alert_group_uuid = d.pop("errorAlertGroupUuid")

        app_uuid = d.pop("appUuid")

        nodes = []
        _nodes = d.pop("nodes")
        for nodes_item_data in _nodes:
            nodes_item = ProcessModelNodeInput.from_dict(nodes_item_data)

            nodes.append(nodes_item)

        def _parse_start_form(data: object) -> CreateProcessModelRequestStartFormType1 | FormConfig | None | Unset:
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
                start_form_type_1 = CreateProcessModelRequestStartFormType1.from_dict(data)

                return start_form_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateProcessModelRequestStartFormType1 | FormConfig | None | Unset, data)

        start_form = _parse_start_form(d.pop("startForm", UNSET))

        _process_variables = d.pop("processVariables", UNSET)
        process_variables: list[ProcessModelVariable] | Unset = UNSET
        if _process_variables is not UNSET:
            process_variables = []
            for process_variables_item_data in _process_variables:
                process_variables_item = ProcessModelVariable.from_dict(process_variables_item_data)

                process_variables.append(process_variables_item)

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

        def _parse_process_display_name(data: object) -> CreateProcessModelRequestProcessDisplayNameType1 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                process_display_name_type_1 = CreateProcessModelRequestProcessDisplayNameType1.from_dict(data)

                return process_display_name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateProcessModelRequestProcessDisplayNameType1 | str | Unset, data)

        process_display_name = _parse_process_display_name(d.pop("processDisplayName", UNSET))

        _cleanup_action = d.pop("cleanupAction", UNSET)
        cleanup_action: CreateProcessModelRequestCleanupAction | Unset
        if isinstance(_cleanup_action, Unset):
            cleanup_action = UNSET
        else:
            cleanup_action = CreateProcessModelRequestCleanupAction(_cleanup_action)

        auto_archive_delay = d.pop("autoArchiveDelay", UNSET)

        auto_delete_delay = d.pop("autoDeleteDelay", UNSET)

        alert_configured = d.pop("alertConfigured", UNSET)

        alert_uses_groups = d.pop("alertUsesGroups", UNSET)

        alert_recipient_expression = d.pop("alertRecipientExpression", UNSET)

        create_process_model_request = cls(
            name=name,
            description=description,
            parent_folder_uuid=parent_folder_uuid,
            error_alert_group_uuid=error_alert_group_uuid,
            app_uuid=app_uuid,
            nodes=nodes,
            start_form=start_form,
            process_variables=process_variables,
            lanes=lanes,
            process_display_name=process_display_name,
            cleanup_action=cleanup_action,
            auto_archive_delay=auto_archive_delay,
            auto_delete_delay=auto_delete_delay,
            alert_configured=alert_configured,
            alert_uses_groups=alert_uses_groups,
            alert_recipient_expression=alert_recipient_expression,
        )

        return create_process_model_request
