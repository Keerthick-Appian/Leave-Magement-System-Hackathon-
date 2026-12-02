from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="NotificationSettings")


@_attrs_define
class NotificationSettings:
    """A process model's *alert* recipients — who hears about the process, not who does its work. Node assignees are
    `nodes[].assignment`, a different thing entirely.

    Read-only: no request body accepts it. The `errorAlertGroupUuid` on a create request is what writes the initial
    recipient, and it reads back here as `notifyGroups`.

    The flags are reported alongside the recipients because they are what say whether a recipient is used. A
    `recipientsExpression` can be stored while `notifyRecipientsInExpression` is false, and reading the expression on
    its own would name an alert recipient for a process that alerts someone else.

        Attributes:
            custom_settings (bool | Unset): Whether this model overrides the site's default alert settings. When false the
                rest of this object is what Appian stores but not what it acts on. Example: True.
            notify_initiator (bool | Unset): Alert whoever started the process Example: False.
            notify_owner (bool | Unset): Alert the process model's owner Example: False.
            notify_recipients_in_expression (bool | Unset): Whether `recipientsExpression` is used Example: True.
            notify_users_and_groups (bool | Unset): Whether `notifyUsers` and `notifyGroups` are used Example: False.
            recipients_expression (None | str | Unset): SAIL expression naming the alert recipients. May reference other
                design objects, which is why it is reported. Example: =rule!AT_alertRecipients().
            notify_users (list[str] | None | Unset): Usernames of directly named recipients. Split from `notifyGroups`
                rather than reported as Appian's single list, because a username and a group UUID are different kinds of
                identifier and one list of bare strings could not be read back unambiguously. `nodes[].assignment` splits the
                same pair the same way. Example: ['designer.user'].
            notify_groups (list[str] | None | Unset): UUIDs of directly named recipient groups. A group whose id no longer
                resolves is omitted rather than reported by its per-site numeric id. Example:
                ['_a-0000abc1-2345-8000-0000-000000000000_1234'].
    """

    custom_settings: bool | Unset = UNSET
    notify_initiator: bool | Unset = UNSET
    notify_owner: bool | Unset = UNSET
    notify_recipients_in_expression: bool | Unset = UNSET
    notify_users_and_groups: bool | Unset = UNSET
    recipients_expression: None | str | Unset = UNSET
    notify_users: list[str] | None | Unset = UNSET
    notify_groups: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        custom_settings = self.custom_settings

        notify_initiator = self.notify_initiator

        notify_owner = self.notify_owner

        notify_recipients_in_expression = self.notify_recipients_in_expression

        notify_users_and_groups = self.notify_users_and_groups

        recipients_expression: None | str | Unset
        if isinstance(self.recipients_expression, Unset):
            recipients_expression = UNSET
        else:
            recipients_expression = self.recipients_expression

        notify_users: list[str] | None | Unset
        if isinstance(self.notify_users, Unset):
            notify_users = UNSET
        elif isinstance(self.notify_users, list):
            notify_users = self.notify_users

        else:
            notify_users = self.notify_users

        notify_groups: list[str] | None | Unset
        if isinstance(self.notify_groups, Unset):
            notify_groups = UNSET
        elif isinstance(self.notify_groups, list):
            notify_groups = self.notify_groups

        else:
            notify_groups = self.notify_groups

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if custom_settings is not UNSET:
            field_dict["customSettings"] = custom_settings
        if notify_initiator is not UNSET:
            field_dict["notifyInitiator"] = notify_initiator
        if notify_owner is not UNSET:
            field_dict["notifyOwner"] = notify_owner
        if notify_recipients_in_expression is not UNSET:
            field_dict["notifyRecipientsInExpression"] = notify_recipients_in_expression
        if notify_users_and_groups is not UNSET:
            field_dict["notifyUsersAndGroups"] = notify_users_and_groups
        if recipients_expression is not UNSET:
            field_dict["recipientsExpression"] = recipients_expression
        if notify_users is not UNSET:
            field_dict["notifyUsers"] = notify_users
        if notify_groups is not UNSET:
            field_dict["notifyGroups"] = notify_groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        custom_settings = d.pop("customSettings", UNSET)

        notify_initiator = d.pop("notifyInitiator", UNSET)

        notify_owner = d.pop("notifyOwner", UNSET)

        notify_recipients_in_expression = d.pop("notifyRecipientsInExpression", UNSET)

        notify_users_and_groups = d.pop("notifyUsersAndGroups", UNSET)

        def _parse_recipients_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recipients_expression = _parse_recipients_expression(d.pop("recipientsExpression", UNSET))

        def _parse_notify_users(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notify_users_type_0 = cast(list[str], data)

                return notify_users_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        notify_users = _parse_notify_users(d.pop("notifyUsers", UNSET))

        def _parse_notify_groups(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                notify_groups_type_0 = cast(list[str], data)

                return notify_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        notify_groups = _parse_notify_groups(d.pop("notifyGroups", UNSET))

        notification_settings = cls(
            custom_settings=custom_settings,
            notify_initiator=notify_initiator,
            notify_owner=notify_owner,
            notify_recipients_in_expression=notify_recipients_in_expression,
            notify_users_and_groups=notify_users_and_groups,
            recipients_expression=recipients_expression,
            notify_users=notify_users,
            notify_groups=notify_groups,
        )

        notification_settings.additional_properties = d
        return notification_settings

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
