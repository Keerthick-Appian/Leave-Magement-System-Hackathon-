from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserProfileSummary")


@_attrs_define
class UserProfileSummary:
    """One person in the site's directory. Every field except `username` may be null, and null means the site holds nothing
    there; no text field is ever an empty string (see the `GET /users` description). `socialSecurityNumber` is never
    returned.

        Attributes:
            username (str): The stable identifier for a user, and the key group membership names them by.
            uuid (None | str | Unset):
            first_name (None | str | Unset):
            middle_name (None | str | Unset):
            last_name (None | str | Unset):
            display_name (None | str | Unset): Frequently null. The bean holds a display name only when one was set
                explicitly; it is not derived from the first and last name, and the evaluator reports null for it on an ordinary
                user.
            email (None | str | Unset):
            status (int | Unset): The engine's integer status code, not a name — this is what the bean answers and what
                `user(username, "status")` returns.
            user_locked (bool | Unset):
            user_type_id (int | Unset):
            user_type_name (str | Unset):  Example: Administrator.
            title_id (int | None | Unset):
            title_name (None | str | Unset): `"None"` is the platform's representation of "no title" and is a real string,
                not an absence.
            supervisor_name (None | str | Unset):
            created_at (datetime.datetime | None | Unset):
            modified_at (datetime.datetime | None | Unset):
            locale (None | str | Unset): Spelled as `Locale.toString()` spells it — `en_US`, not `en-US`. Null when the user
                has no explicit locale, which is the common case; the site's default applies then.
                 Example: en_US.
            time_zone (None | str | Unset): A time zone ID, which is what a caller has to hand back to reproduce a
                rendering. Null when the user has no explicit zone.
                 Example: America/New_York.
            blurb (None | str | Unset):
            address1 (None | str | Unset):
            address2 (None | str | Unset):
            address3 (None | str | Unset):
            city (None | str | Unset):
            state (None | str | Unset):
            province (None | str | Unset):
            zip_code (None | str | Unset):
            country (None | str | Unset):
            phone_home (None | str | Unset):
            phone_mobile (None | str | Unset):
            phone_office (None | str | Unset):
            custom_field_1 (None | str | Unset):
            custom_field_2 (None | str | Unset):
            custom_field_3 (None | str | Unset):
            custom_field_4 (None | str | Unset):
            custom_field_5 (None | str | Unset):
            custom_field_6 (None | str | Unset):
            custom_field_7 (None | str | Unset):
            custom_field_8 (None | str | Unset):
            custom_field_9 (None | str | Unset):
            custom_field_10 (None | str | Unset):
    """

    username: str
    uuid: None | str | Unset = UNSET
    first_name: None | str | Unset = UNSET
    middle_name: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    status: int | Unset = UNSET
    user_locked: bool | Unset = UNSET
    user_type_id: int | Unset = UNSET
    user_type_name: str | Unset = UNSET
    title_id: int | None | Unset = UNSET
    title_name: None | str | Unset = UNSET
    supervisor_name: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    modified_at: datetime.datetime | None | Unset = UNSET
    locale: None | str | Unset = UNSET
    time_zone: None | str | Unset = UNSET
    blurb: None | str | Unset = UNSET
    address1: None | str | Unset = UNSET
    address2: None | str | Unset = UNSET
    address3: None | str | Unset = UNSET
    city: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    province: None | str | Unset = UNSET
    zip_code: None | str | Unset = UNSET
    country: None | str | Unset = UNSET
    phone_home: None | str | Unset = UNSET
    phone_mobile: None | str | Unset = UNSET
    phone_office: None | str | Unset = UNSET
    custom_field_1: None | str | Unset = UNSET
    custom_field_2: None | str | Unset = UNSET
    custom_field_3: None | str | Unset = UNSET
    custom_field_4: None | str | Unset = UNSET
    custom_field_5: None | str | Unset = UNSET
    custom_field_6: None | str | Unset = UNSET
    custom_field_7: None | str | Unset = UNSET
    custom_field_8: None | str | Unset = UNSET
    custom_field_9: None | str | Unset = UNSET
    custom_field_10: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        username = self.username

        uuid: None | str | Unset
        if isinstance(self.uuid, Unset):
            uuid = UNSET
        else:
            uuid = self.uuid

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        middle_name: None | str | Unset
        if isinstance(self.middle_name, Unset):
            middle_name = UNSET
        else:
            middle_name = self.middle_name

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        status = self.status

        user_locked = self.user_locked

        user_type_id = self.user_type_id

        user_type_name = self.user_type_name

        title_id: int | None | Unset
        if isinstance(self.title_id, Unset):
            title_id = UNSET
        else:
            title_id = self.title_id

        title_name: None | str | Unset
        if isinstance(self.title_name, Unset):
            title_name = UNSET
        else:
            title_name = self.title_name

        supervisor_name: None | str | Unset
        if isinstance(self.supervisor_name, Unset):
            supervisor_name = UNSET
        else:
            supervisor_name = self.supervisor_name

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        modified_at: None | str | Unset
        if isinstance(self.modified_at, Unset):
            modified_at = UNSET
        elif isinstance(self.modified_at, datetime.datetime):
            modified_at = self.modified_at.isoformat()
        else:
            modified_at = self.modified_at

        locale: None | str | Unset
        if isinstance(self.locale, Unset):
            locale = UNSET
        else:
            locale = self.locale

        time_zone: None | str | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        else:
            time_zone = self.time_zone

        blurb: None | str | Unset
        if isinstance(self.blurb, Unset):
            blurb = UNSET
        else:
            blurb = self.blurb

        address1: None | str | Unset
        if isinstance(self.address1, Unset):
            address1 = UNSET
        else:
            address1 = self.address1

        address2: None | str | Unset
        if isinstance(self.address2, Unset):
            address2 = UNSET
        else:
            address2 = self.address2

        address3: None | str | Unset
        if isinstance(self.address3, Unset):
            address3 = UNSET
        else:
            address3 = self.address3

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        province: None | str | Unset
        if isinstance(self.province, Unset):
            province = UNSET
        else:
            province = self.province

        zip_code: None | str | Unset
        if isinstance(self.zip_code, Unset):
            zip_code = UNSET
        else:
            zip_code = self.zip_code

        country: None | str | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        else:
            country = self.country

        phone_home: None | str | Unset
        if isinstance(self.phone_home, Unset):
            phone_home = UNSET
        else:
            phone_home = self.phone_home

        phone_mobile: None | str | Unset
        if isinstance(self.phone_mobile, Unset):
            phone_mobile = UNSET
        else:
            phone_mobile = self.phone_mobile

        phone_office: None | str | Unset
        if isinstance(self.phone_office, Unset):
            phone_office = UNSET
        else:
            phone_office = self.phone_office

        custom_field_1: None | str | Unset
        if isinstance(self.custom_field_1, Unset):
            custom_field_1 = UNSET
        else:
            custom_field_1 = self.custom_field_1

        custom_field_2: None | str | Unset
        if isinstance(self.custom_field_2, Unset):
            custom_field_2 = UNSET
        else:
            custom_field_2 = self.custom_field_2

        custom_field_3: None | str | Unset
        if isinstance(self.custom_field_3, Unset):
            custom_field_3 = UNSET
        else:
            custom_field_3 = self.custom_field_3

        custom_field_4: None | str | Unset
        if isinstance(self.custom_field_4, Unset):
            custom_field_4 = UNSET
        else:
            custom_field_4 = self.custom_field_4

        custom_field_5: None | str | Unset
        if isinstance(self.custom_field_5, Unset):
            custom_field_5 = UNSET
        else:
            custom_field_5 = self.custom_field_5

        custom_field_6: None | str | Unset
        if isinstance(self.custom_field_6, Unset):
            custom_field_6 = UNSET
        else:
            custom_field_6 = self.custom_field_6

        custom_field_7: None | str | Unset
        if isinstance(self.custom_field_7, Unset):
            custom_field_7 = UNSET
        else:
            custom_field_7 = self.custom_field_7

        custom_field_8: None | str | Unset
        if isinstance(self.custom_field_8, Unset):
            custom_field_8 = UNSET
        else:
            custom_field_8 = self.custom_field_8

        custom_field_9: None | str | Unset
        if isinstance(self.custom_field_9, Unset):
            custom_field_9 = UNSET
        else:
            custom_field_9 = self.custom_field_9

        custom_field_10: None | str | Unset
        if isinstance(self.custom_field_10, Unset):
            custom_field_10 = UNSET
        else:
            custom_field_10 = self.custom_field_10

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "username": username,
            }
        )
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if middle_name is not UNSET:
            field_dict["middleName"] = middle_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if email is not UNSET:
            field_dict["email"] = email
        if status is not UNSET:
            field_dict["status"] = status
        if user_locked is not UNSET:
            field_dict["userLocked"] = user_locked
        if user_type_id is not UNSET:
            field_dict["userTypeId"] = user_type_id
        if user_type_name is not UNSET:
            field_dict["userTypeName"] = user_type_name
        if title_id is not UNSET:
            field_dict["titleId"] = title_id
        if title_name is not UNSET:
            field_dict["titleName"] = title_name
        if supervisor_name is not UNSET:
            field_dict["supervisorName"] = supervisor_name
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if modified_at is not UNSET:
            field_dict["modifiedAt"] = modified_at
        if locale is not UNSET:
            field_dict["locale"] = locale
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if blurb is not UNSET:
            field_dict["blurb"] = blurb
        if address1 is not UNSET:
            field_dict["address1"] = address1
        if address2 is not UNSET:
            field_dict["address2"] = address2
        if address3 is not UNSET:
            field_dict["address3"] = address3
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if province is not UNSET:
            field_dict["province"] = province
        if zip_code is not UNSET:
            field_dict["zipCode"] = zip_code
        if country is not UNSET:
            field_dict["country"] = country
        if phone_home is not UNSET:
            field_dict["phoneHome"] = phone_home
        if phone_mobile is not UNSET:
            field_dict["phoneMobile"] = phone_mobile
        if phone_office is not UNSET:
            field_dict["phoneOffice"] = phone_office
        if custom_field_1 is not UNSET:
            field_dict["customField1"] = custom_field_1
        if custom_field_2 is not UNSET:
            field_dict["customField2"] = custom_field_2
        if custom_field_3 is not UNSET:
            field_dict["customField3"] = custom_field_3
        if custom_field_4 is not UNSET:
            field_dict["customField4"] = custom_field_4
        if custom_field_5 is not UNSET:
            field_dict["customField5"] = custom_field_5
        if custom_field_6 is not UNSET:
            field_dict["customField6"] = custom_field_6
        if custom_field_7 is not UNSET:
            field_dict["customField7"] = custom_field_7
        if custom_field_8 is not UNSET:
            field_dict["customField8"] = custom_field_8
        if custom_field_9 is not UNSET:
            field_dict["customField9"] = custom_field_9
        if custom_field_10 is not UNSET:
            field_dict["customField10"] = custom_field_10

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        username = d.pop("username")

        def _parse_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uuid = _parse_uuid(d.pop("uuid", UNSET))

        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("firstName", UNSET))

        def _parse_middle_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        middle_name = _parse_middle_name(d.pop("middleName", UNSET))

        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("lastName", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        status = d.pop("status", UNSET)

        user_locked = d.pop("userLocked", UNSET)

        user_type_id = d.pop("userTypeId", UNSET)

        user_type_name = d.pop("userTypeName", UNSET)

        def _parse_title_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        title_id = _parse_title_id(d.pop("titleId", UNSET))

        def _parse_title_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title_name = _parse_title_name(d.pop("titleName", UNSET))

        def _parse_supervisor_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supervisor_name = _parse_supervisor_name(d.pop("supervisorName", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))

        def _parse_modified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modified_at_type_0 = datetime.datetime.fromisoformat(data)

                return modified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        modified_at = _parse_modified_at(d.pop("modifiedAt", UNSET))

        def _parse_locale(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locale = _parse_locale(d.pop("locale", UNSET))

        def _parse_time_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_blurb(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        blurb = _parse_blurb(d.pop("blurb", UNSET))

        def _parse_address1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address1 = _parse_address1(d.pop("address1", UNSET))

        def _parse_address2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address2 = _parse_address2(d.pop("address2", UNSET))

        def _parse_address3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address3 = _parse_address3(d.pop("address3", UNSET))

        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_province(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province = _parse_province(d.pop("province", UNSET))

        def _parse_zip_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        zip_code = _parse_zip_code(d.pop("zipCode", UNSET))

        def _parse_country(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country = _parse_country(d.pop("country", UNSET))

        def _parse_phone_home(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_home = _parse_phone_home(d.pop("phoneHome", UNSET))

        def _parse_phone_mobile(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_mobile = _parse_phone_mobile(d.pop("phoneMobile", UNSET))

        def _parse_phone_office(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_office = _parse_phone_office(d.pop("phoneOffice", UNSET))

        def _parse_custom_field_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_1 = _parse_custom_field_1(d.pop("customField1", UNSET))

        def _parse_custom_field_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_2 = _parse_custom_field_2(d.pop("customField2", UNSET))

        def _parse_custom_field_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_3 = _parse_custom_field_3(d.pop("customField3", UNSET))

        def _parse_custom_field_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_4 = _parse_custom_field_4(d.pop("customField4", UNSET))

        def _parse_custom_field_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_5 = _parse_custom_field_5(d.pop("customField5", UNSET))

        def _parse_custom_field_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_6 = _parse_custom_field_6(d.pop("customField6", UNSET))

        def _parse_custom_field_7(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_7 = _parse_custom_field_7(d.pop("customField7", UNSET))

        def _parse_custom_field_8(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_8 = _parse_custom_field_8(d.pop("customField8", UNSET))

        def _parse_custom_field_9(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_9 = _parse_custom_field_9(d.pop("customField9", UNSET))

        def _parse_custom_field_10(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        custom_field_10 = _parse_custom_field_10(d.pop("customField10", UNSET))

        user_profile_summary = cls(
            username=username,
            uuid=uuid,
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            display_name=display_name,
            email=email,
            status=status,
            user_locked=user_locked,
            user_type_id=user_type_id,
            user_type_name=user_type_name,
            title_id=title_id,
            title_name=title_name,
            supervisor_name=supervisor_name,
            created_at=created_at,
            modified_at=modified_at,
            locale=locale,
            time_zone=time_zone,
            blurb=blurb,
            address1=address1,
            address2=address2,
            address3=address3,
            city=city,
            state=state,
            province=province,
            zip_code=zip_code,
            country=country,
            phone_home=phone_home,
            phone_mobile=phone_mobile,
            phone_office=phone_office,
            custom_field_1=custom_field_1,
            custom_field_2=custom_field_2,
            custom_field_3=custom_field_3,
            custom_field_4=custom_field_4,
            custom_field_5=custom_field_5,
            custom_field_6=custom_field_6,
            custom_field_7=custom_field_7,
            custom_field_8=custom_field_8,
            custom_field_9=custom_field_9,
            custom_field_10=custom_field_10,
        )

        user_profile_summary.additional_properties = d
        return user_profile_summary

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
