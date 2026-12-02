from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.checkpoint_status import CheckpointStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.checkpoint_object_detail import CheckpointObjectDetail
    from ..models.checkpoint_summary import CheckpointSummary


T = TypeVar("T", bound="CheckpointDetailResponse")


@_attrs_define
class CheckpointDetailResponse:
    """Full details of a checkpoint, including its lifecycle status and per-object
    health indicators (modifications, deletions).

        Attributes:
            uuid (UUID): Unique identifier for the checkpoint.
            status (CheckpointStatus): The lifecycle status of a checkpoint.
                - `ACTIVE` — Checkpoint is live and restore is available.
                - `COMPLETED` — Checkpoint was marked as completed via the /complete endpoint.
                - `RESTORED` — Checkpoint was restored (all or partial) — also terminates the checkpoint.
            created_at (datetime.datetime): When the checkpoint was created.
            created_by (str): Username or identifier of the user who created the checkpoint.
            objects (list[CheckpointObjectDetail]): Per-object detail including version comparison and existence status.
            summary (CheckpointSummary | Unset): Aggregate counts providing a quick health check of the checkpoint without
                inspecting each object individually.
    """

    uuid: UUID
    status: CheckpointStatus
    created_at: datetime.datetime
    created_by: str
    objects: list[CheckpointObjectDetail]
    summary: CheckpointSummary | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        status = self.status.value

        created_at = self.created_at.isoformat()

        created_by = self.created_by

        objects = []
        for objects_item_data in self.objects:
            objects_item = objects_item_data.to_dict()
            objects.append(objects_item)

        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "status": status,
                "createdAt": created_at,
                "createdBy": created_by,
                "objects": objects,
            }
        )
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.checkpoint_object_detail import CheckpointObjectDetail  # noqa: PLC0415
        from ..models.checkpoint_summary import CheckpointSummary  # noqa: PLC0415

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        status = CheckpointStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        created_by = d.pop("createdBy")

        objects = []
        _objects = d.pop("objects")
        for objects_item_data in _objects:
            objects_item = CheckpointObjectDetail.from_dict(objects_item_data)

            objects.append(objects_item)

        _summary = d.pop("summary", UNSET)
        summary: CheckpointSummary | Unset
        if isinstance(_summary, Unset):
            summary = UNSET
        else:
            summary = CheckpointSummary.from_dict(_summary)

        checkpoint_detail_response = cls(
            uuid=uuid,
            status=status,
            created_at=created_at,
            created_by=created_by,
            objects=objects,
            summary=summary,
        )

        checkpoint_detail_response.additional_properties = d
        return checkpoint_detail_response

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
