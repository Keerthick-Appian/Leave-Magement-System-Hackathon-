from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.portal_publish_result_operation import PortalPublishResultOperation
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.portal_publish_status import PortalPublishStatus


T = TypeVar("T", bound="PortalPublishResult")


@_attrs_define
class PortalPublishResult:
    """Outcome of a publish or unpublish request.

    `completed` is what distinguishes the two operations. Unpublish runs inline, so it is true and `publish` is the
    final state. Publish is normally queued, so it is false and `publish` is the state as of the moment the request was
    accepted — poll GET /portals/{uuid} for the outcome.

        Attributes:
            uuid (str | Unset): The portal's UUID Example: 8c1f5b02-3d47-4a91-9f2e-6b0d4a7c1e83.
            operation (PortalPublishResultOperation | Unset): Which operation was requested Example: publish.
            completed (bool | Unset): Whether the operation finished. False means it was accepted and is running in the
                background, so `publish` is not yet the outcome. Example: False.
            message (str | Unset): What happened, in a form suitable for showing to a user Example: Publish requested.
                Publishing runs in the background; call getPortal to see whether it succeeded..
            error (str | Unset): Set when a completed publish left the portal serving an error page rather than its content.
                The publish itself succeeded, so this is not an HTTP error.
            publish (PortalPublishStatus | Unset): Publish state of a portal, as reported on reads.

                Read-only: the state is changed by POST /portals/{uuid}/publish and POST /portals/{uuid}/unpublish, not by
                writing these fields.
            version_id (str | Unset): The portal's version token for optimistic concurrency control Example:
                4f81c2ab-97d5-4e6a-b0d1-2c7e5a91f3b8.
    """

    uuid: str | Unset = UNSET
    operation: PortalPublishResultOperation | Unset = UNSET
    completed: bool | Unset = UNSET
    message: str | Unset = UNSET
    error: str | Unset = UNSET
    publish: PortalPublishStatus | Unset = UNSET
    version_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        operation: str | Unset = UNSET
        if not isinstance(self.operation, Unset):
            operation = self.operation.value

        completed = self.completed

        message = self.message

        error = self.error

        publish: dict[str, Any] | Unset = UNSET
        if not isinstance(self.publish, Unset):
            publish = self.publish.to_dict()

        version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if operation is not UNSET:
            field_dict["operation"] = operation
        if completed is not UNSET:
            field_dict["completed"] = completed
        if message is not UNSET:
            field_dict["message"] = message
        if error is not UNSET:
            field_dict["error"] = error
        if publish is not UNSET:
            field_dict["publish"] = publish
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.portal_publish_status import PortalPublishStatus  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        _operation = d.pop("operation", UNSET)
        operation: PortalPublishResultOperation | Unset
        if isinstance(_operation, Unset):
            operation = UNSET
        else:
            operation = PortalPublishResultOperation(_operation)

        completed = d.pop("completed", UNSET)

        message = d.pop("message", UNSET)

        error = d.pop("error", UNSET)

        _publish = d.pop("publish", UNSET)
        publish: PortalPublishStatus | Unset
        if isinstance(_publish, Unset):
            publish = UNSET
        else:
            publish = PortalPublishStatus.from_dict(_publish)

        version_id = d.pop("versionId", UNSET)

        portal_publish_result = cls(
            uuid=uuid,
            operation=operation,
            completed=completed,
            message=message,
            error=error,
            publish=publish,
            version_id=version_id,
        )

        portal_publish_result.additional_properties = d
        return portal_publish_result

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
