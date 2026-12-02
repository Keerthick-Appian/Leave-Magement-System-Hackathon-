from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskReport")


@_attrs_define
class TaskReport:
    """A task report design object: a single interface rule reference, rendered under a URL stub of its own. A legal value
    for a `TASK_REPORT` constant.

        Attributes:
            uuid (str): The report's unique identifier, assigned by the server. Returned by GET, create and update. Do not
                send it in a request body, because the request schemas accept no unknown fields and a `uuid` in a create or
                update body is rejected with a 400. An update names the report in the URL path. Example:
                _a-0000f020-147f-8000-9bc8-011c48011c48_20134.
            name (str): Display name of the report Example: Expense Summary.
            url_stub (str): URL stub for the report, unique across the environment. Becomes part of the report's web
                address, which is user-visible and may be bookmarked. Example: expense-summary.
            ui_expr (str): The single interface rule reference the report renders, e.g. `rule!ACME_expenseSummaryReport()`.
                Always a lone `rule!` reference with no inputs — a task report points at one interface and that interface cannot
                take rule inputs. The rule may be named (`rule!MyInterface`) or referenced by UUID (`rule!{<uuid>}MyInterface`),
                optionally prefixed with `=` and with an empty argument list. Example: rule!ACME_expenseSummaryReport().
            description (str | Unset): Description of the report Example: Spend by category for the current quarter.
            version_id (str | Unset): Optimistic concurrency token. Pass it to PUT or DELETE to be refused with a 409 if the
                report changed in the meantime. It is not a version number: a task report has no numbered history, so this is
                the only version the object has. Every successful write mints a new one and returns it. Example:
                4f81c2ab-97d5-4e6a-b0d1-2c7e5a91f3b8.
    """

    uuid: str
    name: str
    url_stub: str
    ui_expr: str
    description: str | Unset = UNSET
    version_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        url_stub = self.url_stub

        ui_expr = self.ui_expr

        description = self.description

        version_id = self.version_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "urlStub": url_stub,
                "uiExpr": ui_expr,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        url_stub = d.pop("urlStub")

        ui_expr = d.pop("uiExpr")

        description = d.pop("description", UNSET)

        version_id = d.pop("versionId", UNSET)

        task_report = cls(
            uuid=uuid,
            name=name,
            url_stub=url_stub,
            ui_expr=ui_expr,
            description=description,
            version_id=version_id,
        )

        return task_report
