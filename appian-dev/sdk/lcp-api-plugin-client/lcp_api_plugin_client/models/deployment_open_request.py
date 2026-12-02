from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeploymentOpenRequest")


@_attrs_define
class DeploymentOpenRequest:
    """Opens a deployment record for a merge that is about to run.

    Only the application and the branch are needed. The name, the description and the log document's name are all
    derived from the branch, so that a reader of the history can tell what a row is without opening it.

        Attributes:
            app_uuid (str): UUID of the application whose objects the merge will write Example:
                _a-0000f020-147f-8000-9bc8-011c48011c48_18187.
            branch_name (str): Name of the local branch being merged. Appears in the deployment's name, its description and
                its log document's name; forbidden document-name characters are replaced rather than dropped, so two branches
                differing only in punctuation keep different log names. Example: feature-42.
            description (str | Unset): Optional sentence from the caller, kept as the first half of the deployment's
                description. The second half is added by the API and says which mechanism wrote the objects, and that any patch
                package attached to the record was exported from them afterwards rather than imported to write them. Example:
                Applied 3 objects from a local branch.
    """

    app_uuid: str
    branch_name: str
    description: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        app_uuid = self.app_uuid

        branch_name = self.branch_name

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "appUuid": app_uuid,
                "branchName": branch_name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_uuid = d.pop("appUuid")

        branch_name = d.pop("branchName")

        description = d.pop("description", UNSET)

        deployment_open_request = cls(
            app_uuid=app_uuid,
            branch_name=branch_name,
            description=description,
        )

        return deployment_open_request
