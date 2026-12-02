from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.form_config import FormConfig
    from ..models.node_assignment import NodeAssignment
    from ..models.node_connection import NodeConnection
    from ..models.node_data import NodeData
    from ..models.node_deadline import NodeDeadline
    from ..models.node_decision import NodeDecision
    from ..models.node_escalation import NodeEscalation
    from ..models.node_event_producer import NodeEventProducer
    from ..models.node_exception_flow import NodeExceptionFlow
    from ..models.node_multiple_instance import NodeMultipleInstance
    from ..models.process_model_node_input_description_type_1 import ProcessModelNodeInputDescriptionType1
    from ..models.process_model_node_input_forms_type_1 import ProcessModelNodeInputFormsType1
    from ..models.process_model_node_input_name_type_1 import ProcessModelNodeInputNameType1


T = TypeVar("T", bound="ProcessModelNodeInput")


@_attrs_define
class ProcessModelNodeInput:
    """A node in a process model graph.

    The `type` field is a node type identifier. Use `listProcessModelNodeTypes`
    to discover available types and `getProcessModelNodeTypeSchema` to get the
    input/output schema for a specific type.

    Nodes are connected via an adjacency list: each node's `connections` array
    lists the IDs of nodes it has outgoing edges to.

        Attributes:
            id (int): Node ID, must be unique within the process model Example: 1.
            type_ (str): Activity class schema ID. For new nodes, use one of the supported
                current-version IDs. For round-trip updates, pass the value from GET
                unchanged to preserve the node version. A node's type cannot be changed
                on update; a payload naming a different type for an existing node is
                rejected.
                 Example: core.0.
            name (ProcessModelNodeInputNameType1 | str): Developer-defined instance label shown on the process modeler
                canvas.
                Can be a simple string (stored in site's primary locale) or a map of locale codes to localized names.
                When viewing nodes (GET), always returns as a locale map showing all configured locales.
            coordinates (list[int]): Canvas position as [x, y] Example: [100, 200].
            uuid (str | Unset): Node UUID — the node's identity to import/export. Read-only, returned on
                GET responses only; ignored on create/update. A node keeps its UUID across
                an update, so comparing UUIDs before and after a write shows whether the
                node was edited in place or replaced.
                 Example: 11111111-1111-1111-1111-111111111111.
            type_name (str | Unset): Static display name from the activity schema (e.g., "Send E-Mail",
                "Write Records and Related Records"). Read-only, returned on GET
                responses only. Ignored on create/update.
                 Example: Start Event.
            description (ProcessModelNodeInputDescriptionType1 | str | Unset): Optional per-node description. Distinct from
                the process-model-level description. Use it to document an individual node (e.g. why a gateway branches, or what
                a script node does).
                Can be a simple string (stored in site's primary locale) or a map of locale codes to localized text. When
                viewing nodes (GET), always returns as a locale map.
            connections (list[NodeConnection] | Unset): Outgoing edges: the connections from this node to target nodes. Each
                connection
                specifies its `targetNodeId` and its `activityChained` flag (required), plus optional
                `overridesAssignment`, `synchronizeData`, `label`, and the `fromAnchor`/`toAnchor` faces
                the flow's two ends are pinned to. Direction is always from this node to the target.
                Defaults to empty array if omitted. Use an empty array (or omit) for terminal nodes (e.g., End Event).

                IMPORTANT: All target node IDs must already exist in the process model.
                When creating multiple connected nodes, either:
                1. Create nodes without connections first, then use updateProcessModelNode to wire connections after all nodes
                exist, OR
                2. Create nodes in reverse-dependency order (create target nodes before source nodes)
                 Example: [{'targetNodeId': 2, 'activityChained': False}].
            decision (NodeDecision | Unset): Decision tab configuration for gateway nodes (XOR, OR).
            data (NodeData | Unset): Activity node data (Data tab) — inputs, outputs, and custom parameters.

                On a Subprocess node (internal.38) the schema is enriched from the child process model
                named by the `pmUUID` input, and the two directions accept different names. An `inputs`
                entry may name only a child **parameter**, since that is all the platform can set at
                start. An `outputs` entry may name **any** variable the child declares, parameter or
                not — mapping back a value the child computed is the normal case — and its `saveInto`
                is the parent variable that receives it.
            forms (FormConfig | ProcessModelNodeInputFormsType1 | Unset): Form configuration (Forms tab). Present on
                attended activity nodes
                (e.g., User Input Task). Absent for unattended nodes, gateways, and events.

                **INPUT**: Can be a simple FormConfig (stored in site's primary locale) OR a map of locale codes to FormConfig
                objects for multi-locale support.
                **OUTPUT**: Always returns as a map of locale codes to FormConfig objects, showing all configured locales.
            assignment (NodeAssignment | Unset): Assignment tab configuration for activity nodes.

                Specify exactly one of: assignTo (expression), assignToUsers (direct users), or assignToGroups (direct groups).
                Omit all to leave the node unassigned.
            multiple_instance (NodeMultipleInstance | Unset): Multiple Node Instances configuration — the modeler's "Other"
                tab.

                MNI loops one node over a collection: the node is spawned once per instance, either
                one after another (`parallel: false`) or all at once (`parallel: true`). It is a
                property of the node rather than of its activity class, so it is independent of the
                Data, Forms and Assignment tabs and applies to activities, gateways and events alike.

                The block is replaced as a whole on write: a field the block omits takes its default,
                it does not keep the previous block's value. Send `multipleInstance: null` to turn MNI
                off. Omitting the field entirely leaves the node's existing MNI config alone.

                Node recurrence (the Schedule tab) shares Appian's underlying structure with this
                config but is not exposed by this API; writing MNI leaves any recurrence config intact.
            escalations (list[NodeEscalation] | None | Unset): Escalations (an attended task's "Escalations" tab) — timed
                actions that fire while
                the node waits. Null (or absent) on a node with no escalations.
            event_producers (list[NodeEventProducer] | None | Unset): Event producers — events the node fires as flow
                reaches it, rather than after a
                delay. Null (or absent) on a node with none. A Send Message Event node's whole
                configuration lives here.
            deadline (NodeDeadline | None | Unset): Task deadline config (Other tab) — marks when a task is considered
                overdue. Does not branch the flow. Null (or absent) on a node with no deadline. Set to null to clear the
                deadline. Omit to leave it unchanged on update.
            exception_flow (NodeExceptionFlow | None | Unset): Timer-driven exception flow (Other tab) — branches execution
                to a different node when a timer fires. Unlike escalations (which fire a built-in action without branching), an
                exception flow creates an alternative execution path. Null (or absent) on a node with no exception flow. Set to
                null to clear the exception flow. Omit to leave it unchanged on update. When unsupported is true, the node has
                an exception flow this API cannot rebuild; sending it back unchanged preserves it.
            lane (int | Unset): Index into the process model's lanes array. Example: 0.
    """

    id: int
    type_: str
    name: ProcessModelNodeInputNameType1 | str
    coordinates: list[int]
    uuid: str | Unset = UNSET
    type_name: str | Unset = UNSET
    description: ProcessModelNodeInputDescriptionType1 | str | Unset = UNSET
    connections: list[NodeConnection] | Unset = UNSET
    decision: NodeDecision | Unset = UNSET
    data: NodeData | Unset = UNSET
    forms: FormConfig | ProcessModelNodeInputFormsType1 | Unset = UNSET
    assignment: NodeAssignment | Unset = UNSET
    multiple_instance: NodeMultipleInstance | Unset = UNSET
    escalations: list[NodeEscalation] | None | Unset = UNSET
    event_producers: list[NodeEventProducer] | None | Unset = UNSET
    deadline: NodeDeadline | None | Unset = UNSET
    exception_flow: NodeExceptionFlow | None | Unset = UNSET
    lane: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.form_config import FormConfig  # noqa: PLC0415
        from ..models.node_deadline import NodeDeadline  # noqa: PLC0415
        from ..models.node_exception_flow import NodeExceptionFlow  # noqa: PLC0415
        from ..models.process_model_node_input_description_type_1 import ProcessModelNodeInputDescriptionType1  # noqa: PLC0415
        from ..models.process_model_node_input_name_type_1 import ProcessModelNodeInputNameType1  # noqa: PLC0415

        id = self.id

        type_ = self.type_

        name: dict[str, Any] | str
        if isinstance(self.name, ProcessModelNodeInputNameType1):
            name = self.name.to_dict()
        else:
            name = self.name

        coordinates = self.coordinates

        uuid = self.uuid

        type_name = self.type_name

        description: dict[str, Any] | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        elif isinstance(self.description, ProcessModelNodeInputDescriptionType1):
            description = self.description.to_dict()
        else:
            description = self.description

        connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = []
            for connections_item_data in self.connections:
                connections_item = connections_item_data.to_dict()
                connections.append(connections_item)

        decision: dict[str, Any] | Unset = UNSET
        if not isinstance(self.decision, Unset):
            decision = self.decision.to_dict()

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        forms: dict[str, Any] | Unset
        if isinstance(self.forms, Unset):
            forms = UNSET
        elif isinstance(self.forms, FormConfig):
            forms = self.forms.to_dict()
        else:
            forms = self.forms.to_dict()

        assignment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assignment, Unset):
            assignment = self.assignment.to_dict()

        multiple_instance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.multiple_instance, Unset):
            multiple_instance = self.multiple_instance.to_dict()

        escalations: list[dict[str, Any]] | None | Unset
        if isinstance(self.escalations, Unset):
            escalations = UNSET
        elif isinstance(self.escalations, list):
            escalations = []
            for escalations_type_0_item_data in self.escalations:
                escalations_type_0_item = escalations_type_0_item_data.to_dict()
                escalations.append(escalations_type_0_item)

        else:
            escalations = self.escalations

        event_producers: list[dict[str, Any]] | None | Unset
        if isinstance(self.event_producers, Unset):
            event_producers = UNSET
        elif isinstance(self.event_producers, list):
            event_producers = []
            for event_producers_type_0_item_data in self.event_producers:
                event_producers_type_0_item = event_producers_type_0_item_data.to_dict()
                event_producers.append(event_producers_type_0_item)

        else:
            event_producers = self.event_producers

        deadline: dict[str, Any] | None | Unset
        if isinstance(self.deadline, Unset):
            deadline = UNSET
        elif isinstance(self.deadline, NodeDeadline):
            deadline = self.deadline.to_dict()
        else:
            deadline = self.deadline

        exception_flow: dict[str, Any] | None | Unset
        if isinstance(self.exception_flow, Unset):
            exception_flow = UNSET
        elif isinstance(self.exception_flow, NodeExceptionFlow):
            exception_flow = self.exception_flow.to_dict()
        else:
            exception_flow = self.exception_flow

        lane = self.lane

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "name": name,
                "coordinates": coordinates,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if type_name is not UNSET:
            field_dict["typeName"] = type_name
        if description is not UNSET:
            field_dict["description"] = description
        if connections is not UNSET:
            field_dict["connections"] = connections
        if decision is not UNSET:
            field_dict["decision"] = decision
        if data is not UNSET:
            field_dict["data"] = data
        if forms is not UNSET:
            field_dict["forms"] = forms
        if assignment is not UNSET:
            field_dict["assignment"] = assignment
        if multiple_instance is not UNSET:
            field_dict["multipleInstance"] = multiple_instance
        if escalations is not UNSET:
            field_dict["escalations"] = escalations
        if event_producers is not UNSET:
            field_dict["eventProducers"] = event_producers
        if deadline is not UNSET:
            field_dict["deadline"] = deadline
        if exception_flow is not UNSET:
            field_dict["exceptionFlow"] = exception_flow
        if lane is not UNSET:
            field_dict["lane"] = lane

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_config import FormConfig  # noqa: PLC0415
        from ..models.node_assignment import NodeAssignment  # noqa: PLC0415
        from ..models.node_connection import NodeConnection  # noqa: PLC0415
        from ..models.node_data import NodeData  # noqa: PLC0415
        from ..models.node_deadline import NodeDeadline  # noqa: PLC0415
        from ..models.node_decision import NodeDecision  # noqa: PLC0415
        from ..models.node_escalation import NodeEscalation  # noqa: PLC0415
        from ..models.node_event_producer import NodeEventProducer  # noqa: PLC0415
        from ..models.node_exception_flow import NodeExceptionFlow  # noqa: PLC0415
        from ..models.node_multiple_instance import NodeMultipleInstance  # noqa: PLC0415
        from ..models.process_model_node_input_description_type_1 import ProcessModelNodeInputDescriptionType1  # noqa: PLC0415
        from ..models.process_model_node_input_forms_type_1 import ProcessModelNodeInputFormsType1  # noqa: PLC0415
        from ..models.process_model_node_input_name_type_1 import ProcessModelNodeInputNameType1  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        def _parse_name(data: object) -> ProcessModelNodeInputNameType1 | str:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                name_type_1 = ProcessModelNodeInputNameType1.from_dict(data)

                return name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ProcessModelNodeInputNameType1 | str, data)

        name = _parse_name(d.pop("name"))

        coordinates = cast(list[int], d.pop("coordinates"))

        uuid = d.pop("uuid", UNSET)

        type_name = d.pop("typeName", UNSET)

        def _parse_description(data: object) -> ProcessModelNodeInputDescriptionType1 | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                description_type_1 = ProcessModelNodeInputDescriptionType1.from_dict(data)

                return description_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ProcessModelNodeInputDescriptionType1 | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _connections = d.pop("connections", UNSET)
        connections: list[NodeConnection] | Unset = UNSET
        if _connections is not UNSET:
            connections = []
            for connections_item_data in _connections:
                connections_item = NodeConnection.from_dict(connections_item_data)

                connections.append(connections_item)

        _decision = d.pop("decision", UNSET)
        decision: NodeDecision | Unset
        if isinstance(_decision, Unset):
            decision = UNSET
        else:
            decision = NodeDecision.from_dict(_decision)

        _data = d.pop("data", UNSET)
        data: NodeData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = NodeData.from_dict(_data)

        def _parse_forms(data: object) -> FormConfig | ProcessModelNodeInputFormsType1 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                forms_type_0 = FormConfig.from_dict(data)

                return forms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            forms_type_1 = ProcessModelNodeInputFormsType1.from_dict(data)

            return forms_type_1

        forms = _parse_forms(d.pop("forms", UNSET))

        _assignment = d.pop("assignment", UNSET)
        assignment: NodeAssignment | Unset
        if isinstance(_assignment, Unset):
            assignment = UNSET
        else:
            assignment = NodeAssignment.from_dict(_assignment)

        _multiple_instance = d.pop("multipleInstance", UNSET)
        multiple_instance: NodeMultipleInstance | Unset
        if isinstance(_multiple_instance, Unset):
            multiple_instance = UNSET
        else:
            multiple_instance = NodeMultipleInstance.from_dict(_multiple_instance)

        def _parse_escalations(data: object) -> list[NodeEscalation] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                escalations_type_0 = []
                _escalations_type_0 = data
                for escalations_type_0_item_data in _escalations_type_0:
                    escalations_type_0_item = NodeEscalation.from_dict(escalations_type_0_item_data)

                    escalations_type_0.append(escalations_type_0_item)

                return escalations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NodeEscalation] | None | Unset, data)

        escalations = _parse_escalations(d.pop("escalations", UNSET))

        def _parse_event_producers(data: object) -> list[NodeEventProducer] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                event_producers_type_0 = []
                _event_producers_type_0 = data
                for event_producers_type_0_item_data in _event_producers_type_0:
                    event_producers_type_0_item = NodeEventProducer.from_dict(event_producers_type_0_item_data)

                    event_producers_type_0.append(event_producers_type_0_item)

                return event_producers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NodeEventProducer] | None | Unset, data)

        event_producers = _parse_event_producers(d.pop("eventProducers", UNSET))

        def _parse_deadline(data: object) -> NodeDeadline | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deadline_type_1 = NodeDeadline.from_dict(data)

                return deadline_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeDeadline | None | Unset, data)

        deadline = _parse_deadline(d.pop("deadline", UNSET))

        def _parse_exception_flow(data: object) -> NodeExceptionFlow | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                exception_flow_type_1 = NodeExceptionFlow.from_dict(data)

                return exception_flow_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeExceptionFlow | None | Unset, data)

        exception_flow = _parse_exception_flow(d.pop("exceptionFlow", UNSET))

        lane = d.pop("lane", UNSET)

        process_model_node_input = cls(
            id=id,
            type_=type_,
            name=name,
            coordinates=coordinates,
            uuid=uuid,
            type_name=type_name,
            description=description,
            connections=connections,
            decision=decision,
            data=data,
            forms=forms,
            assignment=assignment,
            multiple_instance=multiple_instance,
            escalations=escalations,
            event_producers=event_producers,
            deadline=deadline,
            exception_flow=exception_flow,
            lane=lane,
        )

        return process_model_node_input
