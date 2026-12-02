from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.validate_design_objects_response_200_batch import ValidateDesignObjectsResponse200Batch
    from ..models.validate_design_objects_response_200_lint import ValidateDesignObjectsResponse200Lint
    from ..models.validate_design_objects_response_200_objects_item import ValidateDesignObjectsResponse200ObjectsItem


T = TypeVar("T", bound="ValidateDesignObjectsResponse200")


@_attrs_define
class ValidateDesignObjectsResponse200:
    """
    Attributes:
        object_uuid (str | Unset): Single-object scope only
        object_name (str | Unset): Single-object scope only
        object_type (str | Unset): Single-object scope only
        batch (ValidateDesignObjectsResponse200Batch | Unset): App/package scope only — pagination cursor
        check (Any | Unset): Single object: a validation result object. App/package: an array of {uuid, name, errors,
            warnings} for objects with check findings.
        test (Any | Unset): Single object: a test-run result object. App/package: an array of {uuid, name, testErrors}
            for objects with test failures.
        lint (ValidateDesignObjectsResponse200Lint | Unset): Single object: {findings: [{key, severity, message}]}. App/
            package: {total, byKey: [{key, severity, count, message, uuids?}]}.
        finding_key (str | Unset): findingKey mode only — echoes the requested key
        count (int | Unset): findingKey mode only — number of affected objects
        objects (list[ValidateDesignObjectsResponse200ObjectsItem] | Unset): findingKey mode only — the affected objects
        field_warnings (list[str] | Unset):
        field_message (str | Unset): Present when a batch had no findings at all
    """

    object_uuid: str | Unset = UNSET
    object_name: str | Unset = UNSET
    object_type: str | Unset = UNSET
    batch: ValidateDesignObjectsResponse200Batch | Unset = UNSET
    check: Any | Unset = UNSET
    test: Any | Unset = UNSET
    lint: ValidateDesignObjectsResponse200Lint | Unset = UNSET
    finding_key: str | Unset = UNSET
    count: int | Unset = UNSET
    objects: list[ValidateDesignObjectsResponse200ObjectsItem] | Unset = UNSET
    field_warnings: list[str] | Unset = UNSET
    field_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_uuid = self.object_uuid

        object_name = self.object_name

        object_type = self.object_type

        batch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.batch, Unset):
            batch = self.batch.to_dict()

        check = self.check

        test = self.test

        lint: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lint, Unset):
            lint = self.lint.to_dict()

        finding_key = self.finding_key

        count = self.count

        objects: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.objects, Unset):
            objects = []
            for objects_item_data in self.objects:
                objects_item = objects_item_data.to_dict()
                objects.append(objects_item)

        field_warnings: list[str] | Unset = UNSET
        if not isinstance(self.field_warnings, Unset):
            field_warnings = self.field_warnings

        field_message = self.field_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if object_uuid is not UNSET:
            field_dict["objectUuid"] = object_uuid
        if object_name is not UNSET:
            field_dict["objectName"] = object_name
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if batch is not UNSET:
            field_dict["batch"] = batch
        if check is not UNSET:
            field_dict["check"] = check
        if test is not UNSET:
            field_dict["test"] = test
        if lint is not UNSET:
            field_dict["lint"] = lint
        if finding_key is not UNSET:
            field_dict["findingKey"] = finding_key
        if count is not UNSET:
            field_dict["count"] = count
        if objects is not UNSET:
            field_dict["objects"] = objects
        if field_warnings is not UNSET:
            field_dict["_warnings"] = field_warnings
        if field_message is not UNSET:
            field_dict["_message"] = field_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.validate_design_objects_response_200_batch import ValidateDesignObjectsResponse200Batch  # noqa: PLC0415
        from ..models.validate_design_objects_response_200_lint import ValidateDesignObjectsResponse200Lint  # noqa: PLC0415
        from ..models.validate_design_objects_response_200_objects_item import (
            ValidateDesignObjectsResponse200ObjectsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_uuid = d.pop("objectUuid", UNSET)

        object_name = d.pop("objectName", UNSET)

        object_type = d.pop("objectType", UNSET)

        _batch = d.pop("batch", UNSET)
        batch: ValidateDesignObjectsResponse200Batch | Unset
        if isinstance(_batch, Unset):
            batch = UNSET
        else:
            batch = ValidateDesignObjectsResponse200Batch.from_dict(_batch)

        check = d.pop("check", UNSET)

        test = d.pop("test", UNSET)

        _lint = d.pop("lint", UNSET)
        lint: ValidateDesignObjectsResponse200Lint | Unset
        if isinstance(_lint, Unset):
            lint = UNSET
        else:
            lint = ValidateDesignObjectsResponse200Lint.from_dict(_lint)

        finding_key = d.pop("findingKey", UNSET)

        count = d.pop("count", UNSET)

        _objects = d.pop("objects", UNSET)
        objects: list[ValidateDesignObjectsResponse200ObjectsItem] | Unset = UNSET
        if _objects is not UNSET:
            objects = []
            for objects_item_data in _objects:
                objects_item = ValidateDesignObjectsResponse200ObjectsItem.from_dict(objects_item_data)

                objects.append(objects_item)

        field_warnings = cast(list[str], d.pop("_warnings", UNSET))

        field_message = d.pop("_message", UNSET)

        validate_design_objects_response_200 = cls(
            object_uuid=object_uuid,
            object_name=object_name,
            object_type=object_type,
            batch=batch,
            check=check,
            test=test,
            lint=lint,
            finding_key=finding_key,
            count=count,
            objects=objects,
            field_warnings=field_warnings,
            field_message=field_message,
        )

        validate_design_objects_response_200.additional_properties = d
        return validate_design_objects_response_200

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
