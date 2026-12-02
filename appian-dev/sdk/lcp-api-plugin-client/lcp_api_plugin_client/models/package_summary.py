from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PackageSummary")


@_attrs_define
class PackageSummary:
    """Package summary matching the public Application Package Details REST API response shape.

    Attributes:
        uuid (str | Unset):
        name (str | Unset):
        app_uuid (str | Unset): UUID of the application the package belongs to. Not in the public response, but a
            package UUID alone otherwise gives no way to tell which application addPackageObjects will modify.
        description (str | Unset):
        ticket_link (str | Unset): URL for the ticket specified in the package UI.
        object_count (int | Unset): Number of design objects in the package.
        database_script_count (int | Unset): Number of database scripts in the package.
        plugin_count (int | Unset): Number of plug-ins in the package.
        has_customization_file (bool | Unset): Whether an import customization file is specified in the package.
        created_timestamp (datetime.datetime | Unset): ISO-8601 instant when the package was created, matching the
            public API's format (Instant.ofEpochMilli(...).toString()). Example: 2026-09-25T14:03:11.472Z.
        last_modified_timestamp (datetime.datetime | Unset): ISO-8601 instant when the package was last modified.
            Example: 2026-09-25T14:03:11.472Z.
        datasource_uuid (str | Unset): Data source for the package's database scripts, empty when unset. Despite the
            name this is not a UUID — it is a JNDI-style data source name (see listDataSources).
        release_name (None | str | Unset): Name of the release associated with the package, or null.
        release_uuid (None | str | Unset): UUID of the release associated with the package, or null.
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    app_uuid: str | Unset = UNSET
    description: str | Unset = UNSET
    ticket_link: str | Unset = UNSET
    object_count: int | Unset = UNSET
    database_script_count: int | Unset = UNSET
    plugin_count: int | Unset = UNSET
    has_customization_file: bool | Unset = UNSET
    created_timestamp: datetime.datetime | Unset = UNSET
    last_modified_timestamp: datetime.datetime | Unset = UNSET
    datasource_uuid: str | Unset = UNSET
    release_name: None | str | Unset = UNSET
    release_uuid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        app_uuid = self.app_uuid

        description = self.description

        ticket_link = self.ticket_link

        object_count = self.object_count

        database_script_count = self.database_script_count

        plugin_count = self.plugin_count

        has_customization_file = self.has_customization_file

        created_timestamp: str | Unset = UNSET
        if not isinstance(self.created_timestamp, Unset):
            created_timestamp = self.created_timestamp.isoformat()

        last_modified_timestamp: str | Unset = UNSET
        if not isinstance(self.last_modified_timestamp, Unset):
            last_modified_timestamp = self.last_modified_timestamp.isoformat()

        datasource_uuid = self.datasource_uuid

        release_name: None | str | Unset
        if isinstance(self.release_name, Unset):
            release_name = UNSET
        else:
            release_name = self.release_name

        release_uuid: None | str | Unset
        if isinstance(self.release_uuid, Unset):
            release_uuid = UNSET
        else:
            release_uuid = self.release_uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if app_uuid is not UNSET:
            field_dict["appUuid"] = app_uuid
        if description is not UNSET:
            field_dict["description"] = description
        if ticket_link is not UNSET:
            field_dict["ticketLink"] = ticket_link
        if object_count is not UNSET:
            field_dict["objectCount"] = object_count
        if database_script_count is not UNSET:
            field_dict["databaseScriptCount"] = database_script_count
        if plugin_count is not UNSET:
            field_dict["pluginCount"] = plugin_count
        if has_customization_file is not UNSET:
            field_dict["hasCustomizationFile"] = has_customization_file
        if created_timestamp is not UNSET:
            field_dict["createdTimestamp"] = created_timestamp
        if last_modified_timestamp is not UNSET:
            field_dict["lastModifiedTimestamp"] = last_modified_timestamp
        if datasource_uuid is not UNSET:
            field_dict["datasourceUuid"] = datasource_uuid
        if release_name is not UNSET:
            field_dict["releaseName"] = release_name
        if release_uuid is not UNSET:
            field_dict["releaseUuid"] = release_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        app_uuid = d.pop("appUuid", UNSET)

        description = d.pop("description", UNSET)

        ticket_link = d.pop("ticketLink", UNSET)

        object_count = d.pop("objectCount", UNSET)

        database_script_count = d.pop("databaseScriptCount", UNSET)

        plugin_count = d.pop("pluginCount", UNSET)

        has_customization_file = d.pop("hasCustomizationFile", UNSET)

        _created_timestamp = d.pop("createdTimestamp", UNSET)
        created_timestamp: datetime.datetime | Unset
        if isinstance(_created_timestamp, Unset):
            created_timestamp = UNSET
        else:
            created_timestamp = datetime.datetime.fromisoformat(_created_timestamp)

        _last_modified_timestamp = d.pop("lastModifiedTimestamp", UNSET)
        last_modified_timestamp: datetime.datetime | Unset
        if isinstance(_last_modified_timestamp, Unset):
            last_modified_timestamp = UNSET
        else:
            last_modified_timestamp = datetime.datetime.fromisoformat(_last_modified_timestamp)

        datasource_uuid = d.pop("datasourceUuid", UNSET)

        def _parse_release_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        release_name = _parse_release_name(d.pop("releaseName", UNSET))

        def _parse_release_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        release_uuid = _parse_release_uuid(d.pop("releaseUuid", UNSET))

        package_summary = cls(
            uuid=uuid,
            name=name,
            app_uuid=app_uuid,
            description=description,
            ticket_link=ticket_link,
            object_count=object_count,
            database_script_count=database_script_count,
            plugin_count=plugin_count,
            has_customization_file=has_customization_file,
            created_timestamp=created_timestamp,
            last_modified_timestamp=last_modified_timestamp,
            datasource_uuid=datasource_uuid,
            release_name=release_name,
            release_uuid=release_uuid,
        )

        package_summary.additional_properties = d
        return package_summary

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
