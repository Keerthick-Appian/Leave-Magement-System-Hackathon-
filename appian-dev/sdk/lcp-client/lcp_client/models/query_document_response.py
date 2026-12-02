from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="QueryDocumentResponse")


@_attrs_define
class QueryDocumentResponse:
    """
    Attributes:
        document_id (int): Integer ID of the document
        result (str): The result of the NLP query against the document
        ai_actions_consumed (float | Unset): Number of AI actions consumed by this document tool invocation
    """

    document_id: int
    result: str
    ai_actions_consumed: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_id = self.document_id

        result = self.result

        ai_actions_consumed = self.ai_actions_consumed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "documentId": document_id,
                "result": result,
            }
        )
        if ai_actions_consumed is not UNSET:
            field_dict["aiActionsConsumed"] = ai_actions_consumed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_id = d.pop("documentId")

        result = d.pop("result")

        ai_actions_consumed = d.pop("aiActionsConsumed", UNSET)

        query_document_response = cls(
            document_id=document_id,
            result=result,
            ai_actions_consumed=ai_actions_consumed,
        )

        query_document_response.additional_properties = d
        return query_document_response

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
