from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_model_cleanup_action import ProcessModelCleanupAction
from ..models.process_model_execution_environment import ProcessModelExecutionEnvironment
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_settings import NotificationSettings
    from ..models.process_model_description import ProcessModelDescription
    from ..models.process_model_lane import ProcessModelLane
    from ..models.process_model_name import ProcessModelName
    from ..models.process_model_node_input import ProcessModelNodeInput
    from ..models.process_model_process_display_name_type_1 import ProcessModelProcessDisplayNameType1
    from ..models.process_model_runtime_name_type_0 import ProcessModelRuntimeNameType0
    from ..models.process_model_start_form import ProcessModelStartForm
    from ..models.process_model_variable import ProcessModelVariable
    from ..models.rest_metadata import RestMetadata


T = TypeVar("T", bound="ProcessModel")


@_attrs_define
class ProcessModel:
    """An Appian Process Model design object.

    Unlike most design objects, process model name and description are locale-aware. On input, both accept a simple
    string (stored in the site's primary locale) or a locale map. On output (GET/list), they are always returned as a
    locale map of all configured locales.

        Attributes:
            uuid (str): Appian UUID for the process model in Appian's custom format.
                This is NOT a standard UUID and cannot be parsed by standard UUID libraries.
                 Example: _a-0000ef01-4394-8000-fc94-7f0000014e7a_12345.
            name (ProcessModelName): Process model name, ALWAYS a map of locale code to the localized name — the mapper runs
                it through LocaleStringSerializer.toMap, so a single-locale model comes back as {en_US: "…"} and never as a bare
                string. Creation and update requests may send either a bare string (stored in the primary locale of the site) or
                a map; see CreateProcessModelRequest.name. Example: {'en_US': 'Order Approval Process'}.
            description (ProcessModelDescription): Process model description, a locale map for the same reason as name.
                Present and empty ({}) rather than absent when the model has no description. Example: {'en_US': 'Handles order
                approval workflow'}.
            parent_folder_uuid (str | Unset): Parent folder UUID. Required for creation requests (POST). Returned in GET and
                PUT responses when the folder is accessible, and absent otherwise.
            error_alert_group_uuid (str | Unset): Error alert group UUID. Required for creation requests (POST), absent from
                GET responses.
            start_form (ProcessModelStartForm | Unset): Start form configuration, ALWAYS a map of locale code (e.g. en_US)
                to FormConfig — never a bare FormConfig, even when only one locale is configured. Absent if no start form is
                configured. Creation and update requests may send either shape (see CreateProcessModelRequest.startForm); a bare
                FormConfig is stored in the site's primary locale and read back under that locale's key. Example: {'en_US':
                {'interfaceUuid': '_a-0000ef29-ff98-8000-9bc1-011c48011c48_37561', 'inputMap': {'orderId': 'orderId'}}}.
            process_variables (list[ProcessModelVariable] | Unset): List of process variables defined in the process model.
                Each variable includes name, type (SCREAMING_SNAKE_CASE enum: TEXT, INTEGER, DECIMAL, DATE, DATETIME, BOOLEAN,
                USERNAME, GROUP, DOCUMENT, RECORD_TYPE), and flags for isParameter, isRequired and isHidden.
            nodes (list[ProcessModelNodeInput] | Unset): List of process nodes (activities, gateways, events) in the process
                model.
                Each node includes a `typeName` field (read-only) with the static display name.
            lanes (list[ProcessModelLane] | Unset): List of swimlanes for visual role-based organization. Array order is
                visual
                order (top-to-bottom for horizontal, left-to-right for vertical). Nodes
                reference their lane by the lane's index in this array. Optional — omit or
                pass empty array for process models without lanes.
            creator (None | str | Unset): Username of the process model's creator (response only). Reported by the server
                and accepted by no request body. Example: admin.user.
            version_id (str | Unset): Version ID for optimistic concurrency control. Include in PUT/DELETE requests to
                prevent stale writes.
            runtime_name (None | ProcessModelRuntimeNameType0 | Unset): The name a running *instance* of this model takes,
                which is not the model's own `name`. Appian documents it as "the name of the process when this process model is
                executed", and it may be an expression. A map of locale code to value, and read-only: no request body accepts
                it.

                A leading `=` marks the value as an expression rather than a literal, and is the only thing that distinguishes
                the two — so it is reported as stored rather than stripped. Process models created through this API get
                `="<model name> - " & pp!starttime`, matching what Appian's own tooling writes.

                Omitted from list responses: reading it costs a further read of each model's detail. Example: {'en_US': '="Order
                Approval Process - " & pp!starttime'}.
            notification_settings (None | NotificationSettings | Unset): Who the process alerts. Read-only, and omitted from
                list responses for the same reason as `runtimeName`.
            time_zone_id (None | str | Unset): The fixed timezone this model's date arithmetic uses, as a Java zone id, or
                empty when the model names none. Read-only, and omitted from list responses for the same reason as
                `runtimeName`.

                **Read it together with `useProcessInitiatorTimeZone`, which overrides it.** The two are stored independently
                and either one read alone is wrong about a large share of models: measured over 123 customer models, 44 carry
                `timeZoneId: GMT` *and* `useProcessInitiatorTimeZone: true`, so the id alone reports GMT for a model that
                actually follows whoever started it. 21 more carry an empty id with the flag false, which is a model that
                configures no zone at all and takes the site's.

                This is what `pp!timeZone` and `pm!timeZone` read, and it is a design-time setting: the zone a client happens to
                be evaluating in is not a substitute for it. Example: America/New_York.
            use_process_initiator_time_zone (bool | None | Unset): Whether the model uses the timezone of whoever starts the
                process, in which case `timeZoneId` is not the zone in effect. Read-only, and omitted from list responses for
                the same reason as `runtimeName` — where it is absent rather than false, because false would claim the model
                uses a fixed zone. Example: False.
            priority (int | None | Unset): The precedence a running instance takes — the number `pp!priority` answers — or 0
                when the model carries none. Read-only, and omitted from list responses for the same reason as `runtimeName`.

                This is the priority's **effective** id, which differs from its configured id only for a priority that has been
                deregistered; the platform binds the effective one, so the configured id would be right about the configuration
                and wrong about the run. Priorities are site configuration, so the number means what the site says it means and
                `priorityName` is the portable half. Every one of 123 customer models is at the default. Example: 1.
            priority_name (None | str | Unset): The priority's label, e.g. `Normal`. Read-only, and omitted from list
                responses for the same reason as `runtimeName`. Example: Normal.
            last_modified_by (None | str | Unset): Username of whoever last modified the model. Read-only, and omitted from
                list responses for the same reason as `runtimeName`.

                This is what `pp!designer` holds, and it is a different person from `creator`: a model somebody else created and
                you last edited reports you here and them there. Example: designer.user.
            execution_environment (ProcessModelExecutionEnvironment | Unset): Which engine executes the model. Read-only,
                and omitted from list responses for the same reason as `runtimeName`.

                The platform's own two values, `K_EXEC_ENVIRONMENT` (0) and `AUTOSCALE_EXEC_ENVIRONMENT` (1). Absent rather than
                `CLASSIC` when the server answers a value that is neither, because naming an unknown third environment CLASSIC
                would be a guess presented as a reading. Example: CLASSIC.
            process_display_name (ProcessModelProcessDisplayNameType1 | str | Unset): Display name for running process
                instances — typically an expression (e.g. ="Order Approval - " & pp!starttime). Locale map on read, same pattern
                as name/description.
            cleanup_action (ProcessModelCleanupAction | Unset): Cleanup action for completed process instances: NO_CLEANUP,
                AUTO_ARCHIVE, AUTO_DELETE, or SYSTEM_DEFAULT.
            auto_archive_delay (int | Unset): Days until completed process instances are auto-archived.
            auto_delete_delay (int | Unset): Days until archived process instances are auto-deleted.
            alert_configured (bool | Unset): Whether custom alert/notification settings are configured on this process model
                (true) or it uses system defaults (false).
            alert_uses_groups (bool | Unset): Whether alert recipients are specified as groups (true) or expressions
                (false). Only meaningful when alertConfigured is true.
            field_rest (RestMetadata | Unset): Response metadata including the Designer URL for this object. Present on get,
                create, and update responses for design objects.
    """

    uuid: str
    name: ProcessModelName
    description: ProcessModelDescription
    parent_folder_uuid: str | Unset = UNSET
    error_alert_group_uuid: str | Unset = UNSET
    start_form: ProcessModelStartForm | Unset = UNSET
    process_variables: list[ProcessModelVariable] | Unset = UNSET
    nodes: list[ProcessModelNodeInput] | Unset = UNSET
    lanes: list[ProcessModelLane] | Unset = UNSET
    creator: None | str | Unset = UNSET
    version_id: str | Unset = UNSET
    runtime_name: None | ProcessModelRuntimeNameType0 | Unset = UNSET
    notification_settings: None | NotificationSettings | Unset = UNSET
    time_zone_id: None | str | Unset = UNSET
    use_process_initiator_time_zone: bool | None | Unset = UNSET
    priority: int | None | Unset = UNSET
    priority_name: None | str | Unset = UNSET
    last_modified_by: None | str | Unset = UNSET
    execution_environment: ProcessModelExecutionEnvironment | Unset = UNSET
    process_display_name: ProcessModelProcessDisplayNameType1 | str | Unset = UNSET
    cleanup_action: ProcessModelCleanupAction | Unset = UNSET
    auto_archive_delay: int | Unset = UNSET
    auto_delete_delay: int | Unset = UNSET
    alert_configured: bool | Unset = UNSET
    alert_uses_groups: bool | Unset = UNSET
    field_rest: RestMetadata | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_settings import NotificationSettings  # noqa: PLC0415
        from ..models.process_model_process_display_name_type_1 import ProcessModelProcessDisplayNameType1  # noqa: PLC0415
        from ..models.process_model_runtime_name_type_0 import ProcessModelRuntimeNameType0  # noqa: PLC0415

        uuid = self.uuid

        name = self.name.to_dict()

        description = self.description.to_dict()

        parent_folder_uuid = self.parent_folder_uuid

        error_alert_group_uuid = self.error_alert_group_uuid

        start_form: dict[str, Any] | Unset = UNSET
        if not isinstance(self.start_form, Unset):
            start_form = self.start_form.to_dict()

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

        lanes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lanes, Unset):
            lanes = []
            for lanes_item_data in self.lanes:
                lanes_item = lanes_item_data.to_dict()
                lanes.append(lanes_item)

        creator: None | str | Unset
        if isinstance(self.creator, Unset):
            creator = UNSET
        else:
            creator = self.creator

        version_id = self.version_id

        runtime_name: dict[str, Any] | None | Unset
        if isinstance(self.runtime_name, Unset):
            runtime_name = UNSET
        elif isinstance(self.runtime_name, ProcessModelRuntimeNameType0):
            runtime_name = self.runtime_name.to_dict()
        else:
            runtime_name = self.runtime_name

        notification_settings: dict[str, Any] | None | Unset
        if isinstance(self.notification_settings, Unset):
            notification_settings = UNSET
        elif isinstance(self.notification_settings, NotificationSettings):
            notification_settings = self.notification_settings.to_dict()
        else:
            notification_settings = self.notification_settings

        time_zone_id: None | str | Unset
        if isinstance(self.time_zone_id, Unset):
            time_zone_id = UNSET
        else:
            time_zone_id = self.time_zone_id

        use_process_initiator_time_zone: bool | None | Unset
        if isinstance(self.use_process_initiator_time_zone, Unset):
            use_process_initiator_time_zone = UNSET
        else:
            use_process_initiator_time_zone = self.use_process_initiator_time_zone

        priority: int | None | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        priority_name: None | str | Unset
        if isinstance(self.priority_name, Unset):
            priority_name = UNSET
        else:
            priority_name = self.priority_name

        last_modified_by: None | str | Unset
        if isinstance(self.last_modified_by, Unset):
            last_modified_by = UNSET
        else:
            last_modified_by = self.last_modified_by

        execution_environment: str | Unset = UNSET
        if not isinstance(self.execution_environment, Unset):
            execution_environment = self.execution_environment.value

        process_display_name: dict[str, Any] | str | Unset
        if isinstance(self.process_display_name, Unset):
            process_display_name = UNSET
        elif isinstance(self.process_display_name, ProcessModelProcessDisplayNameType1):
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

        field_rest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_rest, Unset):
            field_rest = self.field_rest.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "description": description,
            }
        )
        if parent_folder_uuid is not UNSET:
            field_dict["parentFolderUuid"] = parent_folder_uuid
        if error_alert_group_uuid is not UNSET:
            field_dict["errorAlertGroupUuid"] = error_alert_group_uuid
        if start_form is not UNSET:
            field_dict["startForm"] = start_form
        if process_variables is not UNSET:
            field_dict["processVariables"] = process_variables
        if nodes is not UNSET:
            field_dict["nodes"] = nodes
        if lanes is not UNSET:
            field_dict["lanes"] = lanes
        if creator is not UNSET:
            field_dict["creator"] = creator
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if runtime_name is not UNSET:
            field_dict["runtimeName"] = runtime_name
        if notification_settings is not UNSET:
            field_dict["notificationSettings"] = notification_settings
        if time_zone_id is not UNSET:
            field_dict["timeZoneId"] = time_zone_id
        if use_process_initiator_time_zone is not UNSET:
            field_dict["useProcessInitiatorTimeZone"] = use_process_initiator_time_zone
        if priority is not UNSET:
            field_dict["priority"] = priority
        if priority_name is not UNSET:
            field_dict["priorityName"] = priority_name
        if last_modified_by is not UNSET:
            field_dict["lastModifiedBy"] = last_modified_by
        if execution_environment is not UNSET:
            field_dict["executionEnvironment"] = execution_environment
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
        if field_rest is not UNSET:
            field_dict["_rest"] = field_rest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_settings import NotificationSettings  # noqa: PLC0415
        from ..models.process_model_description import ProcessModelDescription  # noqa: PLC0415
        from ..models.process_model_lane import ProcessModelLane  # noqa: PLC0415
        from ..models.process_model_name import ProcessModelName  # noqa: PLC0415
        from ..models.process_model_node_input import ProcessModelNodeInput  # noqa: PLC0415
        from ..models.process_model_process_display_name_type_1 import ProcessModelProcessDisplayNameType1  # noqa: PLC0415
        from ..models.process_model_runtime_name_type_0 import ProcessModelRuntimeNameType0  # noqa: PLC0415
        from ..models.process_model_start_form import ProcessModelStartForm  # noqa: PLC0415
        from ..models.process_model_variable import ProcessModelVariable  # noqa: PLC0415
        from ..models.rest_metadata import RestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = ProcessModelName.from_dict(d.pop("name"))

        description = ProcessModelDescription.from_dict(d.pop("description"))

        parent_folder_uuid = d.pop("parentFolderUuid", UNSET)

        error_alert_group_uuid = d.pop("errorAlertGroupUuid", UNSET)

        _start_form = d.pop("startForm", UNSET)
        start_form: ProcessModelStartForm | Unset
        if isinstance(_start_form, Unset):
            start_form = UNSET
        else:
            start_form = ProcessModelStartForm.from_dict(_start_form)

        _process_variables = d.pop("processVariables", UNSET)
        process_variables: list[ProcessModelVariable] | Unset = UNSET
        if _process_variables is not UNSET:
            process_variables = []
            for process_variables_item_data in _process_variables:
                process_variables_item = ProcessModelVariable.from_dict(process_variables_item_data)

                process_variables.append(process_variables_item)

        _nodes = d.pop("nodes", UNSET)
        nodes: list[ProcessModelNodeInput] | Unset = UNSET
        if _nodes is not UNSET:
            nodes = []
            for nodes_item_data in _nodes:
                nodes_item = ProcessModelNodeInput.from_dict(nodes_item_data)

                nodes.append(nodes_item)

        _lanes = d.pop("lanes", UNSET)
        lanes: list[ProcessModelLane] | Unset = UNSET
        if _lanes is not UNSET:
            lanes = []
            for lanes_item_data in _lanes:
                lanes_item = ProcessModelLane.from_dict(lanes_item_data)

                lanes.append(lanes_item)

        def _parse_creator(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        creator = _parse_creator(d.pop("creator", UNSET))

        version_id = d.pop("versionId", UNSET)

        def _parse_runtime_name(data: object) -> None | ProcessModelRuntimeNameType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                runtime_name_type_0 = ProcessModelRuntimeNameType0.from_dict(data)

                return runtime_name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProcessModelRuntimeNameType0 | Unset, data)

        runtime_name = _parse_runtime_name(d.pop("runtimeName", UNSET))

        def _parse_notification_settings(data: object) -> None | NotificationSettings | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                notification_settings_type_1 = NotificationSettings.from_dict(data)

                return notification_settings_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationSettings | Unset, data)

        notification_settings = _parse_notification_settings(d.pop("notificationSettings", UNSET))

        def _parse_time_zone_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_zone_id = _parse_time_zone_id(d.pop("timeZoneId", UNSET))

        def _parse_use_process_initiator_time_zone(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_process_initiator_time_zone = _parse_use_process_initiator_time_zone(
            d.pop("useProcessInitiatorTimeZone", UNSET)
        )

        def _parse_priority(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))

        def _parse_priority_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        priority_name = _parse_priority_name(d.pop("priorityName", UNSET))

        def _parse_last_modified_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_modified_by = _parse_last_modified_by(d.pop("lastModifiedBy", UNSET))

        _execution_environment = d.pop("executionEnvironment", UNSET)
        execution_environment: ProcessModelExecutionEnvironment | Unset
        if isinstance(_execution_environment, Unset):
            execution_environment = UNSET
        else:
            execution_environment = ProcessModelExecutionEnvironment(_execution_environment)

        def _parse_process_display_name(data: object) -> ProcessModelProcessDisplayNameType1 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                process_display_name_type_1 = ProcessModelProcessDisplayNameType1.from_dict(data)

                return process_display_name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ProcessModelProcessDisplayNameType1 | str | Unset, data)

        process_display_name = _parse_process_display_name(d.pop("processDisplayName", UNSET))

        _cleanup_action = d.pop("cleanupAction", UNSET)
        cleanup_action: ProcessModelCleanupAction | Unset
        if isinstance(_cleanup_action, Unset):
            cleanup_action = UNSET
        else:
            cleanup_action = ProcessModelCleanupAction(_cleanup_action)

        auto_archive_delay = d.pop("autoArchiveDelay", UNSET)

        auto_delete_delay = d.pop("autoDeleteDelay", UNSET)

        alert_configured = d.pop("alertConfigured", UNSET)

        alert_uses_groups = d.pop("alertUsesGroups", UNSET)

        _field_rest = d.pop("_rest", UNSET)
        field_rest: RestMetadata | Unset
        if isinstance(_field_rest, Unset):
            field_rest = UNSET
        else:
            field_rest = RestMetadata.from_dict(_field_rest)

        process_model = cls(
            uuid=uuid,
            name=name,
            description=description,
            parent_folder_uuid=parent_folder_uuid,
            error_alert_group_uuid=error_alert_group_uuid,
            start_form=start_form,
            process_variables=process_variables,
            nodes=nodes,
            lanes=lanes,
            creator=creator,
            version_id=version_id,
            runtime_name=runtime_name,
            notification_settings=notification_settings,
            time_zone_id=time_zone_id,
            use_process_initiator_time_zone=use_process_initiator_time_zone,
            priority=priority,
            priority_name=priority_name,
            last_modified_by=last_modified_by,
            execution_environment=execution_environment,
            process_display_name=process_display_name,
            cleanup_action=cleanup_action,
            auto_archive_delay=auto_archive_delay,
            auto_delete_delay=auto_delete_delay,
            alert_configured=alert_configured,
            alert_uses_groups=alert_uses_groups,
            field_rest=field_rest,
        )

        process_model.additional_properties = d
        return process_model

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
