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
    from ..models.update_process_model_node_request_description_type_1 import (
        UpdateProcessModelNodeRequestDescriptionType1,
    )
    from ..models.update_process_model_node_request_forms_type_1 import UpdateProcessModelNodeRequestFormsType1
    from ..models.update_process_model_node_request_name_type_1 import UpdateProcessModelNodeRequestNameType1


T = TypeVar("T", bound="UpdateProcessModelNodeRequest")


@_attrs_define
class UpdateProcessModelNodeRequest:
    """Request body for updating a node. Only provided fields are changed;
    omitted fields are preserved. type and id cannot be changed.

        Attributes:
            name (str | Unset | UpdateProcessModelNodeRequestNameType1): Developer-defined instance label shown on the
                process modeler canvas.
                Can be a simple string (stored in site's primary locale) or a map of locale codes to localized names.
            description (str | Unset | UpdateProcessModelNodeRequestDescriptionType1): Optional per-node description.
                Distinct from the process-model-level description. Can be a simple string (stored in site's primary locale) or a
                map of locale codes to localized text.
            coordinates (list[int] | Unset): Canvas position as [x, y]
            connections (list[NodeConnection] | Unset): Outgoing edges — replaces all existing connections when provided.
                Each connection
                specifies its `targetNodeId` and `activityChained` flag (required), plus optional
                `overridesAssignment`, `synchronizeData`, `label`, and the `fromAnchor`/`toAnchor` faces
                the flow's two ends are pinned to.
            decision (NodeDecision | None | Unset):
            data (NodeData | None | Unset):
            forms (FormConfig | None | Unset | UpdateProcessModelNodeRequestFormsType1): Can be a simple FormConfig (stored
                in site's primary locale) OR a map of locale codes to FormConfig objects.
            assignment (NodeAssignment | None | Unset):
            multiple_instance (NodeMultipleInstance | None | Unset): Multiple Node Instances config (Other tab) — replaces
                the whole block when
                provided. Send null to turn MNI off; omit to leave the node's MNI config alone.
            escalations (list[NodeEscalation] | None | Unset): Escalations (an attended task's "Escalations" tab) — replaces
                the whole list when provided.
                Send null or `[]` to clear a node's escalations; omit to leave them alone. An
                escalation this API cannot build — one with a `FUNCTION`/`ACTOR` recipient, or an
                `EVENT_PRODUCER` one a read returned with no `eventProducer` — may be included only as
                a verbatim echo of what that read returned. That keeps it untouched, so editing the
                rest of the node still works; creating or changing one is refused.
            event_producers (list[NodeEventProducer] | None | Unset): Event producers — the events the node fires as flow
                reaches it. Replaces the whole
                list when provided. Send null or `[]` to clear a node's event producers; omit to leave them
                alone. Clearing them on a Send Message Event node leaves a node that fires nothing.
            deadline (NodeDeadline | None | Unset): Task deadline config (Other tab) — marks when a task is considered
                overdue. Does not branch the flow. Set to null to clear the deadline; omit to leave it unchanged.
            exception_flow (NodeExceptionFlow | None | Unset): Timer-driven exception flow (Other tab) — branches to a
                target node when a timer fires. Set to null to clear the exception flow; omit to leave it unchanged. When
                unsupported is true, sending it back unchanged preserves it.
            lane (int | None | Unset): Index into the process model's lanes array. Omit to leave the node's current lane
                unchanged. Required on create when the process model defines lanes, since Appian rejects a node that is in no
                lane.
                 Example: 0.
    """

    name: str | Unset | UpdateProcessModelNodeRequestNameType1 = UNSET
    description: str | Unset | UpdateProcessModelNodeRequestDescriptionType1 = UNSET
    coordinates: list[int] | Unset = UNSET
    connections: list[NodeConnection] | Unset = UNSET
    decision: NodeDecision | None | Unset = UNSET
    data: NodeData | None | Unset = UNSET
    forms: FormConfig | None | Unset | UpdateProcessModelNodeRequestFormsType1 = UNSET
    assignment: NodeAssignment | None | Unset = UNSET
    multiple_instance: NodeMultipleInstance | None | Unset = UNSET
    escalations: list[NodeEscalation] | None | Unset = UNSET
    event_producers: list[NodeEventProducer] | None | Unset = UNSET
    deadline: NodeDeadline | None | Unset = UNSET
    exception_flow: NodeExceptionFlow | None | Unset = UNSET
    lane: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.form_config import FormConfig  # noqa: PLC0415
        from ..models.node_assignment import NodeAssignment  # noqa: PLC0415
        from ..models.node_data import NodeData  # noqa: PLC0415
        from ..models.node_deadline import NodeDeadline  # noqa: PLC0415
        from ..models.node_decision import NodeDecision  # noqa: PLC0415
        from ..models.node_exception_flow import NodeExceptionFlow  # noqa: PLC0415
        from ..models.node_multiple_instance import NodeMultipleInstance  # noqa: PLC0415
        from ..models.update_process_model_node_request_description_type_1 import (
            UpdateProcessModelNodeRequestDescriptionType1,  # noqa: PLC0415
        )
        from ..models.update_process_model_node_request_forms_type_1 import UpdateProcessModelNodeRequestFormsType1  # noqa: PLC0415
        from ..models.update_process_model_node_request_name_type_1 import UpdateProcessModelNodeRequestNameType1  # noqa: PLC0415

        name: dict[str, Any] | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        elif isinstance(self.name, UpdateProcessModelNodeRequestNameType1):
            name = self.name.to_dict()
        else:
            name = self.name

        description: dict[str, Any] | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        elif isinstance(self.description, UpdateProcessModelNodeRequestDescriptionType1):
            description = self.description.to_dict()
        else:
            description = self.description

        coordinates: list[int] | Unset = UNSET
        if not isinstance(self.coordinates, Unset):
            coordinates = self.coordinates

        connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = []
            for connections_item_data in self.connections:
                connections_item = connections_item_data.to_dict()
                connections.append(connections_item)

        decision: dict[str, Any] | None | Unset
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(self.decision, NodeDecision):
            decision = self.decision.to_dict()
        else:
            decision = self.decision

        data: dict[str, Any] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, NodeData):
            data = self.data.to_dict()
        else:
            data = self.data

        forms: dict[str, Any] | None | Unset
        if isinstance(self.forms, Unset):
            forms = UNSET
        elif isinstance(self.forms, FormConfig):
            forms = self.forms.to_dict()
        elif isinstance(self.forms, UpdateProcessModelNodeRequestFormsType1):
            forms = self.forms.to_dict()
        else:
            forms = self.forms

        assignment: dict[str, Any] | None | Unset
        if isinstance(self.assignment, Unset):
            assignment = UNSET
        elif isinstance(self.assignment, NodeAssignment):
            assignment = self.assignment.to_dict()
        else:
            assignment = self.assignment

        multiple_instance: dict[str, Any] | None | Unset
        if isinstance(self.multiple_instance, Unset):
            multiple_instance = UNSET
        elif isinstance(self.multiple_instance, NodeMultipleInstance):
            multiple_instance = self.multiple_instance.to_dict()
        else:
            multiple_instance = self.multiple_instance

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

        lane: int | None | Unset
        if isinstance(self.lane, Unset):
            lane = UNSET
        else:
            lane = self.lane

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if coordinates is not UNSET:
            field_dict["coordinates"] = coordinates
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
        from ..models.update_process_model_node_request_description_type_1 import (
            UpdateProcessModelNodeRequestDescriptionType1,  # noqa: PLC0415
        )
        from ..models.update_process_model_node_request_forms_type_1 import UpdateProcessModelNodeRequestFormsType1  # noqa: PLC0415
        from ..models.update_process_model_node_request_name_type_1 import UpdateProcessModelNodeRequestNameType1  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_name(data: object) -> str | Unset | UpdateProcessModelNodeRequestNameType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                name_type_1 = UpdateProcessModelNodeRequestNameType1.from_dict(data)

                return name_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | Unset | UpdateProcessModelNodeRequestNameType1, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> str | Unset | UpdateProcessModelNodeRequestDescriptionType1:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                description_type_1 = UpdateProcessModelNodeRequestDescriptionType1.from_dict(data)

                return description_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(str | Unset | UpdateProcessModelNodeRequestDescriptionType1, data)

        description = _parse_description(d.pop("description", UNSET))

        coordinates = cast(list[int], d.pop("coordinates", UNSET))

        _connections = d.pop("connections", UNSET)
        connections: list[NodeConnection] | Unset = UNSET
        if _connections is not UNSET:
            connections = []
            for connections_item_data in _connections:
                connections_item = NodeConnection.from_dict(connections_item_data)

                connections.append(connections_item)

        def _parse_decision(data: object) -> NodeDecision | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decision_type_1 = NodeDecision.from_dict(data)

                return decision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeDecision | None | Unset, data)

        decision = _parse_decision(d.pop("decision", UNSET))

        def _parse_data(data: object) -> NodeData | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_1 = NodeData.from_dict(data)

                return data_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeData | None | Unset, data)

        data = _parse_data(d.pop("data", UNSET))

        def _parse_forms(data: object) -> FormConfig | None | Unset | UpdateProcessModelNodeRequestFormsType1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                forms_type_0 = FormConfig.from_dict(data)

                return forms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                forms_type_1 = UpdateProcessModelNodeRequestFormsType1.from_dict(data)

                return forms_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FormConfig | None | Unset | UpdateProcessModelNodeRequestFormsType1, data)

        forms = _parse_forms(d.pop("forms", UNSET))

        def _parse_assignment(data: object) -> NodeAssignment | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                assignment_type_1 = NodeAssignment.from_dict(data)

                return assignment_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeAssignment | None | Unset, data)

        assignment = _parse_assignment(d.pop("assignment", UNSET))

        def _parse_multiple_instance(data: object) -> NodeMultipleInstance | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                multiple_instance_type_1 = NodeMultipleInstance.from_dict(data)

                return multiple_instance_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeMultipleInstance | None | Unset, data)

        multiple_instance = _parse_multiple_instance(d.pop("multipleInstance", UNSET))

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

        def _parse_lane(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lane = _parse_lane(d.pop("lane", UNSET))

        update_process_model_node_request = cls(
            name=name,
            description=description,
            coordinates=coordinates,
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

        return update_process_model_node_request
