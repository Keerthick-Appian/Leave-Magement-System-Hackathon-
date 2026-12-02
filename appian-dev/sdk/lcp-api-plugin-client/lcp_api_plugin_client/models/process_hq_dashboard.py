from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProcessHQDashboard")


@_attrs_define
class ProcessHQDashboard:
    """A Process HQ dashboard: a named arrangement of Process HQ reports, and a legal site page target.

    No path serves this schema. A dashboard is listed by `GET /applications/{appUuid}/manifest` under `objectType:
    PHQ_DASHBOARD` and its body is returned by `POST /objects/batch` — there is no `GET /phq-dashboards/{uuid}`, and no
    create, update or delete: this API is download-only for Process HQ objects. That is a choice, not a platform limit —
    `SsaDashboardService.create` and `.update` both exist — so a write surface is possible later. It is declared here so
    the body the batch returns has a documented shape.

    Security can be read (`GET /objects/{uuid}/security`) and not written: the service interface has a role-map getter
    and no setter. That one IS a platform limit.

        Attributes:
            uuid (str): The dashboard's unique identifier, assigned by the server. A plain UUID, not the content-style
                `_a-…_nnn` id most design objects carry: a dashboard is not a content object and is not addressed by a content
                id anywhere. Example: 7c3a1f55-0b42-4d18-9ae6-2f81d0c4b731.
            name (str): Display name of the dashboard Example: Cycle time overview.
            config_json (str): The dashboard's whole configuration, as the JSON string the platform stores: which reports it
                arranges, their widths and the filters above them. Reported as a string rather than as parsed JSON deliberately
                — the platform's own export persists this column and nothing else, so re-serializing it through a parser would
                reorder keys and change the bytes a client diffs. Treat it as opaque: its internal shape is Process HQ's and is
                not part of this contract. Example: {"items":[{"type":"kpi","width":"HALF"}],"filters":[]}.
            description (str | Unset): Description of the dashboard Example: Median cycle time and the slowest steps, by
                month.
            config_format_version (int | Unset): The schema version of `configJson`, which is what the stored entity calls
                its version id. It says how to read that string and it is NOT a change token — it does not move when the
                dashboard is edited. `versionId` is the change token. Example: 0.
            version_id (str | Unset): The dashboard's change token: a UUID minted fresh on every update, and on a role-map
                change. Compare it for equality against a stored baseline and nothing else. It is not a version number — the
                platform keeps no numbered history for a dashboard, so `GET /objects/{uuid}/versions` refuses one. Example:
                4f81c2ab-97d5-4e6a-b0d1-2c7e5a91f3b8.
            report_uuids (list[str] | Unset): UUIDs of the Process HQ reports this dashboard displays, sorted, as the
                platform resolves them — not as this API parses `configJson`. The reference lives in that string under two
                different keys depending on its schema version (`analyticUuid` in one, `id`/`sourceId` in another), and the
                platform rebuilds this set from it on every write, so `SsaDashboardService.getReferencedReports` is the
                authority and a client should not read the string itself.

                An empty array means the dashboard displays no reports. The key being **absent** means something different and
                is not the same answer: the reference lookup failed, and the dashboard is being served without it rather than
                dropped from the batch. Distinguish the two before concluding a dashboard has no reports. Example:
                ['1d6e84b0-5c27-4a93-8f10-63b7ae2c95df', '9b02f7cc-41ad-4e56-b3d8-7ea15c60824a'].
    """

    uuid: str
    name: str
    config_json: str
    description: str | Unset = UNSET
    config_format_version: int | Unset = UNSET
    version_id: str | Unset = UNSET
    report_uuids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        config_json = self.config_json

        description = self.description

        config_format_version = self.config_format_version

        version_id = self.version_id

        report_uuids: list[str] | Unset = UNSET
        if not isinstance(self.report_uuids, Unset):
            report_uuids = self.report_uuids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "configJson": config_json,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if config_format_version is not UNSET:
            field_dict["configFormatVersion"] = config_format_version
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if report_uuids is not UNSET:
            field_dict["reportUuids"] = report_uuids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        config_json = d.pop("configJson")

        description = d.pop("description", UNSET)

        config_format_version = d.pop("configFormatVersion", UNSET)

        version_id = d.pop("versionId", UNSET)

        report_uuids = cast(list[str], d.pop("reportUuids", UNSET))

        process_hq_dashboard = cls(
            uuid=uuid,
            name=name,
            config_json=config_json,
            description=description,
            config_format_version=config_format_version,
            version_id=version_id,
            report_uuids=report_uuids,
        )

        process_hq_dashboard.additional_properties = d
        return process_hq_dashboard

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
