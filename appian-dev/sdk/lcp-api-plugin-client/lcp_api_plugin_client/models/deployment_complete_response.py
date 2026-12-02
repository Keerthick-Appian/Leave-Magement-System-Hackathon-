from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deployment_complete_response_status import DeploymentCompleteResponseStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.skipped_object import SkippedObject


T = TypeVar("T", bound="DeploymentCompleteResponse")


@_attrs_define
class DeploymentCompleteResponse:
    """The completed deployment's status, its log document and what reached its package.

    Attributes:
        uuid (str): UUID of the deployment Example: 7c0d1f2e-3a4b-5c6d-7e8f-9a0b1c2d3e4f.
        status (DeploymentCompleteResponseStatus): The terminal status, derived from the objects' own outcomes:
            COMPLETED if something was written and nothing failed, COMPLETED_WITH_IMPORT_ERRORS if both, FAILED if nothing
            was written and something was attempted. Example: COMPLETED.
        log_document_id (int | None | Unset): Numeric id of the log document. Null means the log could not be written —
            reported in `skipped`, and the deployment still records its status. Read the text back through GET
            /deployments/{uuid}: this document has no UUID, so the document routes cannot reach it. Example: 87231.
        package_uuid (None | str | Unset): UUID of the branch's deployment package Example:
            2b3c4d5e-6f70-4812-9345-6789abcdef01.
        objects_logged (int | Unset): How many objects the log document lists — every entry in the request's `objects`,
            written or not Example: 2.
        package_objects_added (int | Unset): How many of this merge's successful objects the package lists as a result
            of this call. Not rows inserted: a re-merge of the same branch re-adding an object the package already holds is
            a no-op, so this counts what the package holds. Example: 2.
        skipped (list[SkippedObject] | Unset): Anything that could not be recorded. Empty on a clean call.
    """

    uuid: str
    status: DeploymentCompleteResponseStatus
    log_document_id: int | None | Unset = UNSET
    package_uuid: None | str | Unset = UNSET
    objects_logged: int | Unset = UNSET
    package_objects_added: int | Unset = UNSET
    skipped: list[SkippedObject] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        status = self.status.value

        log_document_id: int | None | Unset
        if isinstance(self.log_document_id, Unset):
            log_document_id = UNSET
        else:
            log_document_id = self.log_document_id

        package_uuid: None | str | Unset
        if isinstance(self.package_uuid, Unset):
            package_uuid = UNSET
        else:
            package_uuid = self.package_uuid

        objects_logged = self.objects_logged

        package_objects_added = self.package_objects_added

        skipped: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item = skipped_item_data.to_dict()
                skipped.append(skipped_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "status": status,
            }
        )
        if log_document_id is not UNSET:
            field_dict["logDocumentId"] = log_document_id
        if package_uuid is not UNSET:
            field_dict["packageUuid"] = package_uuid
        if objects_logged is not UNSET:
            field_dict["objectsLogged"] = objects_logged
        if package_objects_added is not UNSET:
            field_dict["packageObjectsAdded"] = package_objects_added
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skipped_object import SkippedObject  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        status = DeploymentCompleteResponseStatus(d.pop("status"))

        def _parse_log_document_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        log_document_id = _parse_log_document_id(d.pop("logDocumentId", UNSET))

        def _parse_package_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_uuid = _parse_package_uuid(d.pop("packageUuid", UNSET))

        objects_logged = d.pop("objectsLogged", UNSET)

        package_objects_added = d.pop("packageObjectsAdded", UNSET)

        _skipped = d.pop("skipped", UNSET)
        skipped: list[SkippedObject] | Unset = UNSET
        if _skipped is not UNSET:
            skipped = []
            for skipped_item_data in _skipped:
                skipped_item = SkippedObject.from_dict(skipped_item_data)

                skipped.append(skipped_item)

        deployment_complete_response = cls(
            uuid=uuid,
            status=status,
            log_document_id=log_document_id,
            package_uuid=package_uuid,
            objects_logged=objects_logged,
            package_objects_added=package_objects_added,
            skipped=skipped,
        )

        deployment_complete_response.additional_properties = d
        return deployment_complete_response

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
