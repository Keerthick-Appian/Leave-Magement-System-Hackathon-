from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_user_request_user_type import CreateUserRequestUserType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateUserRequest")


@_attrs_define
class CreateUserRequest:
    """Request body for creating a new Appian user

    Attributes:
        username (str): The username for the new user account Example: john.doe.
        password (str): The password for the new user account. Must meet the site's complexity requirements. Example:
            SecureP@ss123.
        first_name (None | str | Unset): The user's first name (optional) Example: John.
        last_name (None | str | Unset): The user's last name (optional) Example: Doe.
        email (None | str | Unset): The user's email address (optional) Example: john.doe@example.com.
        user_type (CreateUserRequestUserType | Unset): The type of user account to create (default BASIC) Default:
            CreateUserRequestUserType.BASIC. Example: BASIC.
        temporary_password (bool | Unset): Whether the password is temporary and must be changed on first login (default
            false) Default: False. Example: False.
    """

    username: str
    password: str
    first_name: None | str | Unset = UNSET
    last_name: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    user_type: CreateUserRequestUserType | Unset = CreateUserRequestUserType.BASIC
    temporary_password: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        username = self.username

        password = self.password

        first_name: None | str | Unset
        if isinstance(self.first_name, Unset):
            first_name = UNSET
        else:
            first_name = self.first_name

        last_name: None | str | Unset
        if isinstance(self.last_name, Unset):
            last_name = UNSET
        else:
            last_name = self.last_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        user_type: str | Unset = UNSET
        if not isinstance(self.user_type, Unset):
            user_type = self.user_type.value

        temporary_password = self.temporary_password

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "username": username,
                "password": password,
            }
        )
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if last_name is not UNSET:
            field_dict["lastName"] = last_name
        if email is not UNSET:
            field_dict["email"] = email
        if user_type is not UNSET:
            field_dict["userType"] = user_type
        if temporary_password is not UNSET:
            field_dict["temporaryPassword"] = temporary_password

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        username = d.pop("username")

        password = d.pop("password")

        def _parse_first_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_name = _parse_first_name(d.pop("firstName", UNSET))

        def _parse_last_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_name = _parse_last_name(d.pop("lastName", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        _user_type = d.pop("userType", UNSET)
        user_type: CreateUserRequestUserType | Unset
        if isinstance(_user_type, Unset):
            user_type = UNSET
        else:
            user_type = CreateUserRequestUserType(_user_type)

        temporary_password = d.pop("temporaryPassword", UNSET)

        create_user_request = cls(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email,
            user_type=user_type,
            temporary_password=temporary_password,
        )

        return create_user_request
