from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_market_status_status import AppMarketStatusStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AppMarketStatus")


@_attrs_define
class AppMarketStatus:
    """Whether a newer version of this plugin is available on the Appian App Market.

    Always present, but the check is best-effort: it requires an outbound fetch of the
    site-configured plugin metadata feed, which is unavailable on self-managed sites. A
    failure is reported as status `UNKNOWN` rather than failing the request, so `UNKNOWN`
    must never be read as "up to date".

        Attributes:
            status (AppMarketStatusStatus): Result of the check:
                * `UPDATE_AVAILABLE` - a newer version is listed and installable on this Appian version * `UP_TO_DATE` - the
                listed version matches the installed one * `UPDATE_REQUIRES_NEWER_APPIAN` - a newer version exists but needs a
                newer Appian than this site runs, so it cannot be installed here * `AHEAD_OF_APP_MARKET` - the installed version
                is newer than the listing; normal for a development build * `UNKNOWN` - the check could not be performed; see
                `detail`
                 Example: UP_TO_DATE.
            latest_version (str | Unset): Version listed on the App Market. Absent when the check could not be performed.
                Example: 26.6.80.
            download_link (str | Unset): URL of the newer plugin JAR. Present only for status `UPDATE_AVAILABLE`.
            detail (str | Unset): Why the check could not be performed. Present only for status `UNKNOWN`. Example: App
                Market metadata is not available on self-managed sites.
    """

    status: AppMarketStatusStatus
    latest_version: str | Unset = UNSET
    download_link: str | Unset = UNSET
    detail: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        latest_version = self.latest_version

        download_link = self.download_link

        detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if latest_version is not UNSET:
            field_dict["latestVersion"] = latest_version
        if download_link is not UNSET:
            field_dict["downloadLink"] = download_link
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = AppMarketStatusStatus(d.pop("status"))

        latest_version = d.pop("latestVersion", UNSET)

        download_link = d.pop("downloadLink", UNSET)

        detail = d.pop("detail", UNSET)

        app_market_status = cls(
            status=status,
            latest_version=latest_version,
            download_link=download_link,
            detail=detail,
        )

        app_market_status.additional_properties = d
        return app_market_status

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
