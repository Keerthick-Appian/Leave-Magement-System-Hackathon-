from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_mining_insights_job_status import ProcessMiningInsightsJobStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_mining_generated_insights_report import ProcessMiningGeneratedInsightsReport


T = TypeVar("T", bound="ProcessMiningInsightsJob")


@_attrs_define
class ProcessMiningInsightsJob:
    """
    Attributes:
        job_id (UUID):
        status (ProcessMiningInsightsJobStatus):
        kpi_ids (list[UUID] | Unset):
        response (list[ProcessMiningGeneratedInsightsReport] | Unset): Per-KPI results — present when status is
            completed
    """

    job_id: UUID
    status: ProcessMiningInsightsJobStatus
    kpi_ids: list[UUID] | Unset = UNSET
    response: list[ProcessMiningGeneratedInsightsReport] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = str(self.job_id)

        status = self.status.value

        kpi_ids: list[str] | Unset = UNSET
        if not isinstance(self.kpi_ids, Unset):
            kpi_ids = []
            for kpi_ids_item_data in self.kpi_ids:
                kpi_ids_item = str(kpi_ids_item_data)
                kpi_ids.append(kpi_ids_item)

        response: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = []
            for response_item_data in self.response:
                response_item = response_item_data.to_dict()
                response.append(response_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobId": job_id,
                "status": status,
            }
        )
        if kpi_ids is not UNSET:
            field_dict["kpiIds"] = kpi_ids
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_mining_generated_insights_report import ProcessMiningGeneratedInsightsReport  # noqa: PLC0415

        d = dict(src_dict)
        job_id = UUID(d.pop("jobId"))

        status = ProcessMiningInsightsJobStatus(d.pop("status"))

        _kpi_ids = d.pop("kpiIds", UNSET)
        kpi_ids: list[UUID] | Unset = UNSET
        if _kpi_ids is not UNSET:
            kpi_ids = []
            for kpi_ids_item_data in _kpi_ids:
                kpi_ids_item = UUID(kpi_ids_item_data)

                kpi_ids.append(kpi_ids_item)

        _response = d.pop("response", UNSET)
        response: list[ProcessMiningGeneratedInsightsReport] | Unset = UNSET
        if _response is not UNSET:
            response = []
            for response_item_data in _response:
                response_item = ProcessMiningGeneratedInsightsReport.from_dict(response_item_data)

                response.append(response_item)

        process_mining_insights_job = cls(
            job_id=job_id,
            status=status,
            kpi_ids=kpi_ids,
            response=response,
        )

        process_mining_insights_job.additional_properties = d
        return process_mining_insights_job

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
