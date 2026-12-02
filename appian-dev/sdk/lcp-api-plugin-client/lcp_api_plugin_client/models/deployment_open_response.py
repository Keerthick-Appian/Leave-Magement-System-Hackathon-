from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.deployment_open_response_status import DeploymentOpenResponseStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentOpenResponse")


@_attrs_define
class DeploymentOpenResponse:
    """The opened deployment record and the branch's package.

    Attributes:
        uuid (str): UUID of the deployment, to be passed to POST /deployments/{uuid}/complete Example:
            7c0d1f2e-3a4b-5c6d-7e8f-9a0b1c2d3e4f.
        name (str): Deployment name, `DevMCP Local - <branch>`. An ASCII hyphen, never a colon: this name is embedded in
            the log document's name and a colon is refused there. Example: DevMCP Local - feature-42.
        status (DeploymentOpenResponseStatus): Always IN_PROGRESS at this point — the batch has not run yet Example:
            IN_PROGRESS.
        type_ (str): Always INCOMING_MANUAL Example: INCOMING_MANUAL.
        app_uuid (str | Unset): The application the record was opened against Example:
            _a-0000f020-147f-8000-9bc8-011c48011c48_18187.
        package_uuid (str | Unset): UUID of the branch's deployment package. The same value on every merge of the same
            branch — the package is reused rather than recreated. Example: 2b3c4d5e-6f70-4812-9345-6789abcdef01.
        package_name (str | Unset): Package name, the same string as the deployment's name Example: DevMCP Local -
            feature-42.
        requester_uuid (str | Unset): UUID of the calling user, recorded as the deployment's requester Example:
            b9f1a4c2-8d3e-4f50-a617-2c8d9e0f1a2b.
    """

    uuid: str
    name: str
    status: DeploymentOpenResponseStatus
    type_: str
    app_uuid: str | Unset = UNSET
    package_uuid: str | Unset = UNSET
    package_name: str | Unset = UNSET
    requester_uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        status = self.status.value

        type_ = self.type_

        app_uuid = self.app_uuid

        package_uuid = self.package_uuid

        package_name = self.package_name

        requester_uuid = self.requester_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "status": status,
                "type": type_,
            }
        )
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if package_uuid is not UNSET:
            field_dict["packageUuid"] = package_uuid
        if package_name is not UNSET:
            field_dict["packageName"] = package_name
        if requester_uuid is not UNSET:
            field_dict["requesterUuid"] = requester_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        status = DeploymentOpenResponseStatus(d.pop("status"))

        type_ = d.pop("type")

        app_uuid = d.pop("appUuid", UNSET)

        package_uuid = d.pop("packageUuid", UNSET)

        package_name = d.pop("packageName", UNSET)

        requester_uuid = d.pop("requesterUuid", UNSET)

        deployment_open_response = cls(
            uuid=uuid,
            name=name,
            status=status,
            type_=type_,
            app_uuid=app_uuid,
            package_uuid=package_uuid,
            package_name=package_name,
            requester_uuid=requester_uuid,
        )

        deployment_open_response.additional_properties = d
        return deployment_open_response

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
