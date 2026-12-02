from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MergedObjectRef")


@_attrs_define
class MergedObjectRef:
    """One object a merge attempted, and what happened to it.

    Reported after the write, so `outcome` is a fact rather than an intention.

        Attributes:
            outcome (str): What the merge did to this object. `created`, `merged`, `unchanged` and `deleted` mean it reached
                the site; every other value — including one a newer client invents — is read as not written, because reading an
                unknown outcome as success would put an object in the package that may never have been written. Example: merged.
            type_ (str | Unset): Design object type, matched case-insensitively against this API's object type names. A type
                this plugin does not recognise costs the object its package row and is reported in `skipped`; it does not fail
                the call. Example: EXPRESSION_RULE.
            uuid (str | Unset): UUID of the object. Absent means the object cannot be packaged, and it is reported in
                `skipped`. Example: 3f8a1b2c-4d5e-6f70-8192-a3b4c5d6e7f8.
            name (str | Unset): Object name, written last on its log line so that a name containing spaces survives a reader
                splitting on the first three columns. Example: myRule.
    """

    outcome: str
    type_: str | Unset = UNSET
    uuid: str | Unset = UNSET
    name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        outcome = self.outcome

        type_ = self.type_

        uuid = self.uuid

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "outcome": outcome,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        outcome = d.pop("outcome")

        type_ = d.pop("type", UNSET)

        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        merged_object_ref = cls(
            outcome=outcome,
            type_=type_,
            uuid=uuid,
            name=name,
        )

        return merged_object_ref
