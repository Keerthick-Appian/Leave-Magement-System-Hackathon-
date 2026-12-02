from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.build_task_status import BuildTaskStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.build_task_design_object_ref import BuildTaskDesignObjectRef


T = TypeVar("T", bound="UpdateBuildTaskRequest")


@_attrs_define
class UpdateBuildTaskRequest:
    """
    Attributes:
        task_index (int | None | Unset):
        description (None | str | Unset):
        object_type (None | str | Unset):
        object_name (None | str | Unset):
        object_uuid (None | str | Unset):
        modifies_object (bool | None | Unset):
        implementation_notes (None | str | Unset):
        status (BuildTaskStatus | None | Unset):
        execution_source (None | str | Unset):
        depends_on_json (None | str | Unset):
        result_json (None | str | Unset):
        discovered_context_json (None | str | Unset):
        tool (None | str | Unset):
        design_object_refs (list[BuildTaskDesignObjectRef] | None | Unset):
    """

    task_index: int | None | Unset = UNSET
    description: None | str | Unset = UNSET
    object_type: None | str | Unset = UNSET
    object_name: None | str | Unset = UNSET
    object_uuid: None | str | Unset = UNSET
    modifies_object: bool | None | Unset = UNSET
    implementation_notes: None | str | Unset = UNSET
    status: BuildTaskStatus | None | Unset = UNSET
    execution_source: None | str | Unset = UNSET
    depends_on_json: None | str | Unset = UNSET
    result_json: None | str | Unset = UNSET
    discovered_context_json: None | str | Unset = UNSET
    tool: None | str | Unset = UNSET
    design_object_refs: list[BuildTaskDesignObjectRef] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        task_index: int | None | Unset
        if isinstance(self.task_index, Unset):
            task_index = UNSET
        else:
            task_index = self.task_index

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        object_type: None | str | Unset
        if isinstance(self.object_type, Unset):
            object_type = UNSET
        else:
            object_type = self.object_type

        object_name: None | str | Unset
        if isinstance(self.object_name, Unset):
            object_name = UNSET
        else:
            object_name = self.object_name

        object_uuid: None | str | Unset
        if isinstance(self.object_uuid, Unset):
            object_uuid = UNSET
        else:
            object_uuid = self.object_uuid

        modifies_object: bool | None | Unset
        if isinstance(self.modifies_object, Unset):
            modifies_object = UNSET
        else:
            modifies_object = self.modifies_object

        implementation_notes: None | str | Unset
        if isinstance(self.implementation_notes, Unset):
            implementation_notes = UNSET
        else:
            implementation_notes = self.implementation_notes

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, BuildTaskStatus):
            status = self.status.value
        else:
            status = self.status

        execution_source: None | str | Unset
        if isinstance(self.execution_source, Unset):
            execution_source = UNSET
        else:
            execution_source = self.execution_source

        depends_on_json: None | str | Unset
        if isinstance(self.depends_on_json, Unset):
            depends_on_json = UNSET
        else:
            depends_on_json = self.depends_on_json

        result_json: None | str | Unset
        if isinstance(self.result_json, Unset):
            result_json = UNSET
        else:
            result_json = self.result_json

        discovered_context_json: None | str | Unset
        if isinstance(self.discovered_context_json, Unset):
            discovered_context_json = UNSET
        else:
            discovered_context_json = self.discovered_context_json

        tool: None | str | Unset
        if isinstance(self.tool, Unset):
            tool = UNSET
        else:
            tool = self.tool

        design_object_refs: list[dict[str, Any]] | None | Unset
        if isinstance(self.design_object_refs, Unset):
            design_object_refs = UNSET
        elif isinstance(self.design_object_refs, list):
            design_object_refs = []
            for design_object_refs_type_0_item_data in self.design_object_refs:
                design_object_refs_type_0_item = design_object_refs_type_0_item_data.to_dict()
                design_object_refs.append(design_object_refs_type_0_item)

        else:
            design_object_refs = self.design_object_refs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if task_index is not UNSET:
            field_dict["taskIndex"] = task_index
        if description is not UNSET:
            field_dict["description"] = description
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if object_name is not UNSET:
            field_dict["objectName"] = object_name
        if object_uuid is not UNSET:
            field_dict["objectUuid"] = object_uuid
        if modifies_object is not UNSET:
            field_dict["modifiesObject"] = modifies_object
        if implementation_notes is not UNSET:
            field_dict["implementationNotes"] = implementation_notes
        if status is not UNSET:
            field_dict["status"] = status
        if execution_source is not UNSET:
            field_dict["executionSource"] = execution_source
        if depends_on_json is not UNSET:
            field_dict["dependsOnJson"] = depends_on_json
        if result_json is not UNSET:
            field_dict["resultJson"] = result_json
        if discovered_context_json is not UNSET:
            field_dict["discoveredContextJson"] = discovered_context_json
        if tool is not UNSET:
            field_dict["tool"] = tool
        if design_object_refs is not UNSET:
            field_dict["designObjectRefs"] = design_object_refs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build_task_design_object_ref import BuildTaskDesignObjectRef  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_task_index(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        task_index = _parse_task_index(d.pop("taskIndex", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_object_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_type = _parse_object_type(d.pop("objectType", UNSET))

        def _parse_object_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_name = _parse_object_name(d.pop("objectName", UNSET))

        def _parse_object_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_uuid = _parse_object_uuid(d.pop("objectUuid", UNSET))

        def _parse_modifies_object(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        modifies_object = _parse_modifies_object(d.pop("modifiesObject", UNSET))

        def _parse_implementation_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        implementation_notes = _parse_implementation_notes(d.pop("implementationNotes", UNSET))

        def _parse_status(data: object) -> BuildTaskStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = BuildTaskStatus(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BuildTaskStatus | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_execution_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        execution_source = _parse_execution_source(d.pop("executionSource", UNSET))

        def _parse_depends_on_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        depends_on_json = _parse_depends_on_json(d.pop("dependsOnJson", UNSET))

        def _parse_result_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result_json = _parse_result_json(d.pop("resultJson", UNSET))

        def _parse_discovered_context_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discovered_context_json = _parse_discovered_context_json(d.pop("discoveredContextJson", UNSET))

        def _parse_tool(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tool = _parse_tool(d.pop("tool", UNSET))

        def _parse_design_object_refs(data: object) -> list[BuildTaskDesignObjectRef] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                design_object_refs_type_0 = []
                _design_object_refs_type_0 = data
                for design_object_refs_type_0_item_data in _design_object_refs_type_0:
                    design_object_refs_type_0_item = BuildTaskDesignObjectRef.from_dict(
                        design_object_refs_type_0_item_data
                    )

                    design_object_refs_type_0.append(design_object_refs_type_0_item)

                return design_object_refs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BuildTaskDesignObjectRef] | None | Unset, data)

        design_object_refs = _parse_design_object_refs(d.pop("designObjectRefs", UNSET))

        update_build_task_request = cls(
            task_index=task_index,
            description=description,
            object_type=object_type,
            object_name=object_name,
            object_uuid=object_uuid,
            modifies_object=modifies_object,
            implementation_notes=implementation_notes,
            status=status,
            execution_source=execution_source,
            depends_on_json=depends_on_json,
            result_json=result_json,
            discovered_context_json=discovered_context_json,
            tool=tool,
            design_object_refs=design_object_refs,
        )

        update_build_task_request.additional_properties = d
        return update_build_task_request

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
