from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdatePackageRequest")


@_attrs_define
class UpdatePackageRequest:
    """
    Attributes:
        name (str | Unset):
        description (str | Unset):
        ticket_link (str | Unset): URL for the associated ticket (e.g. Jira link).
        release_uuid (str | Unset): UUID of the release to associate. Pass empty string to clear.
        data_source_uuid (str | Unset): UUID of the data source for database scripts in this package.
        include_app_config (bool | Unset): Whether to include Admin Console application configuration settings.
        icf_content (str | Unset): Raw .properties content for the import customization file. Empty string removes it.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    ticket_link: str | Unset = UNSET
    release_uuid: str | Unset = UNSET
    data_source_uuid: str | Unset = UNSET
    include_app_config: bool | Unset = UNSET
    icf_content: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        ticket_link = self.ticket_link

        release_uuid = self.release_uuid

        data_source_uuid = self.data_source_uuid

        include_app_config = self.include_app_config

        icf_content = self.icf_content

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if ticket_link is not UNSET:
            field_dict["ticketLink"] = ticket_link
        if release_uuid is not UNSET:
            field_dict["releaseUuid"] = release_uuid
        if data_source_uuid is not UNSET:
            field_dict["dataSourceUuid"] = data_source_uuid
        if include_app_config is not UNSET:
            field_dict["includeAppConfig"] = include_app_config
        if icf_content is not UNSET:
            field_dict["icfContent"] = icf_content

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        ticket_link = d.pop("ticketLink", UNSET)

        release_uuid = d.pop("releaseUuid", UNSET)

        data_source_uuid = d.pop("dataSourceUuid", UNSET)

        include_app_config = d.pop("includeAppConfig", UNSET)

        icf_content = d.pop("icfContent", UNSET)

        update_package_request = cls(
            name=name,
            description=description,
            ticket_link=ticket_link,
            release_uuid=release_uuid,
            data_source_uuid=data_source_uuid,
            include_app_config=include_app_config,
            icf_content=icf_content,
        )

        return update_package_request
