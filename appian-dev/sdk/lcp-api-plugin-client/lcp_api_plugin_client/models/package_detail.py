from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.package_detail_icf_status import PackageDetailIcfStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.package_object_ref import PackageObjectRef


T = TypeVar("T", bound="PackageDetail")


@_attrs_define
class PackageDetail:
    """Full package detail — all summary fields plus objects list and additional metadata.

    Attributes:
        uuid (str | Unset):
        name (str | Unset):
        app_uuid (str | Unset):
        description (str | Unset):
        ticket_link (str | Unset):
        object_count (int | Unset):
        database_script_count (int | Unset):
        plugin_count (int | Unset):
        has_customization_file (bool | Unset):
        created_timestamp (datetime.datetime | Unset):
        last_modified_timestamp (datetime.datetime | Unset):
        release_name (None | str | Unset):
        release_uuid (None | str | Unset):
        created_by_user_uuid (str | Unset):
        optimistic_lock_version (int | Unset): JPA optimistic-lock counter, incremented on every write. Not a version of
            the package's contents — there is no such thing for a package.
        icf_status (PackageDetailIcfStatus | Unset): Whether the import customization file is current. NOT_PRESENT,
            IS_RECOMMENDED (the package holds objects that need customizing and has no ICF), UP_TO_DATE, or OUTDATED
            (objects changed since the ICF was uploaded).
        datasource_uuid (str | Unset):
        objects (list[PackageObjectRef] | Unset):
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
    release_name: None | str | Unset = UNSET
    release_uuid: None | str | Unset = UNSET
    created_by_user_uuid: str | Unset = UNSET
    optimistic_lock_version: int | Unset = UNSET
    icf_status: PackageDetailIcfStatus | Unset = UNSET
    datasource_uuid: str | Unset = UNSET
    objects: list[PackageObjectRef] | Unset = UNSET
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

        created_by_user_uuid = self.created_by_user_uuid

        optimistic_lock_version = self.optimistic_lock_version

        icf_status: str | Unset = UNSET
        if not isinstance(self.icf_status, Unset):
            icf_status = self.icf_status.value

        datasource_uuid = self.datasource_uuid

        objects: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.objects, Unset):
            objects = []
            for objects_item_data in self.objects:
                objects_item = objects_item_data.to_dict()
                objects.append(objects_item)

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
        if release_name is not UNSET:
            field_dict["releaseName"] = release_name
        if release_uuid is not UNSET:
            field_dict["releaseUuid"] = release_uuid
        if created_by_user_uuid is not UNSET:
            field_dict["createdByUserUuid"] = created_by_user_uuid
        if optimistic_lock_version is not UNSET:
            field_dict["optimisticLockVersion"] = optimistic_lock_version
        if icf_status is not UNSET:
            field_dict["icfStatus"] = icf_status
        if datasource_uuid is not UNSET:
            field_dict["datasourceUuid"] = datasource_uuid
        if objects is not UNSET:
            field_dict["objects"] = objects

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.package_object_ref import PackageObjectRef  # noqa: PLC0415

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

        created_by_user_uuid = d.pop("createdByUserUuid", UNSET)

        optimistic_lock_version = d.pop("optimisticLockVersion", UNSET)

        _icf_status = d.pop("icfStatus", UNSET)
        icf_status: PackageDetailIcfStatus | Unset
        if isinstance(_icf_status, Unset):
            icf_status = UNSET
        else:
            icf_status = PackageDetailIcfStatus(_icf_status)

        datasource_uuid = d.pop("datasourceUuid", UNSET)

        _objects = d.pop("objects", UNSET)
        objects: list[PackageObjectRef] | Unset = UNSET
        if _objects is not UNSET:
            objects = []
            for objects_item_data in _objects:
                objects_item = PackageObjectRef.from_dict(objects_item_data)

                objects.append(objects_item)

        package_detail = cls(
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
            release_name=release_name,
            release_uuid=release_uuid,
            created_by_user_uuid=created_by_user_uuid,
            optimistic_lock_version=optimistic_lock_version,
            icf_status=icf_status,
            datasource_uuid=datasource_uuid,
            objects=objects,
        )

        package_detail.additional_properties = d
        return package_detail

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
