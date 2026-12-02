from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.workflow_definition import WorkflowDefinition
    from ..models.workflow_task import WorkflowTask


T = TypeVar("T", bound="Workflow")


@_attrs_define
class Workflow:
    """
    Attributes:
        uuid (UUID):
        name (str):
        workflow_definition (WorkflowDefinition | Unset):
        tasks (list[WorkflowTask] | None | Unset):
    """

    uuid: UUID
    name: str
    workflow_definition: WorkflowDefinition | Unset = UNSET
    tasks: list[WorkflowTask] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        name = self.name

        workflow_definition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workflow_definition, Unset):
            workflow_definition = self.workflow_definition.to_dict()

        tasks: list[dict[str, Any]] | None | Unset
        if isinstance(self.tasks, Unset):
            tasks = UNSET
        elif isinstance(self.tasks, list):
            tasks = []
            for tasks_type_0_item_data in self.tasks:
                tasks_type_0_item = tasks_type_0_item_data.to_dict()
                tasks.append(tasks_type_0_item)

        else:
            tasks = self.tasks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
            }
        )
        if workflow_definition is not UNSET:
            field_dict["workflowDefinition"] = workflow_definition
        if tasks is not UNSET:
            field_dict["tasks"] = tasks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_definition import WorkflowDefinition  # noqa: PLC0415
        from ..models.workflow_task import WorkflowTask  # noqa: PLC0415

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        _workflow_definition = d.pop("workflowDefinition", UNSET)
        workflow_definition: WorkflowDefinition | Unset
        if isinstance(_workflow_definition, Unset):
            workflow_definition = UNSET
        else:
            workflow_definition = WorkflowDefinition.from_dict(_workflow_definition)

        def _parse_tasks(data: object) -> list[WorkflowTask] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tasks_type_0 = []
                _tasks_type_0 = data
                for tasks_type_0_item_data in _tasks_type_0:
                    tasks_type_0_item = WorkflowTask.from_dict(tasks_type_0_item_data)

                    tasks_type_0.append(tasks_type_0_item)

                return tasks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WorkflowTask] | None | Unset, data)

        tasks = _parse_tasks(d.pop("tasks", UNSET))

        workflow = cls(
            uuid=uuid,
            name=name,
            workflow_definition=workflow_definition,
            tasks=tasks,
        )

        workflow.additional_properties = d
        return workflow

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
