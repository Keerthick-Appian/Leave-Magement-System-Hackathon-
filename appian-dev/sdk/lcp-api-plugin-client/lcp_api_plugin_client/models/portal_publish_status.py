from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.portal_publish_status_status import PortalPublishStatusStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PortalPublishStatus")


@_attrs_define
class PortalPublishStatus:
    """Publish state of a portal, as reported on reads.

    Read-only: the state is changed by POST /portals/{uuid}/publish and POST /portals/{uuid}/unpublish, not by writing
    these fields.

        Attributes:
            should_publish (bool | Unset): The portal's own request flag - whether it is meant to be published Example:
                True.
            status (PortalPublishStatusStatus | Unset): The last request sent to the publish subsystem, not a confirmed
                outcome. NEW means no publish has been requested. Absent if the portal has no publish state recorded at all.
                Example: PUBLISH_REQUEST_SENT.
            published (bool | Unset): Whether the portal is currently published or republished Example: True.
            url (str | Unset): The portal's last known full public URL. Absent until the portal has been published. Example:
                https://example.appianportals.com/support.
            published_web_address_identifier (str | Unset): The web address the portal is currently served at — the one it
                had when it was last published. It differs from the portal's own `webAddressIdentifier` from the moment that is
                edited until the next publish. Absent until the portal has been published. Example: support.
            error (str | Unset): The most recent publish failure, as JSON, if one occurred
    """

    should_publish: bool | Unset = UNSET
    status: PortalPublishStatusStatus | Unset = UNSET
    published: bool | Unset = UNSET
    url: str | Unset = UNSET
    published_web_address_identifier: str | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        should_publish = self.should_publish

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        published = self.published

        url = self.url

        published_web_address_identifier = self.published_web_address_identifier

        error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if should_publish is not UNSET:
            field_dict["shouldPublish"] = should_publish
        if status is not UNSET:
            field_dict["status"] = status
        if published is not UNSET:
            field_dict["published"] = published
        if url is not UNSET:
            field_dict["url"] = url
        if published_web_address_identifier is not UNSET:
            field_dict["publishedWebAddressIdentifier"] = published_web_address_identifier
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        should_publish = d.pop("shouldPublish", UNSET)

        _status = d.pop("status", UNSET)
        status: PortalPublishStatusStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = PortalPublishStatusStatus(_status)

        published = d.pop("published", UNSET)

        url = d.pop("url", UNSET)

        published_web_address_identifier = d.pop("publishedWebAddressIdentifier", UNSET)

        error = d.pop("error", UNSET)

        portal_publish_status = cls(
            should_publish=should_publish,
            status=status,
            published=published,
            url=url,
            published_web_address_identifier=published_web_address_identifier,
            error=error,
        )

        portal_publish_status.additional_properties = d
        return portal_publish_status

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
