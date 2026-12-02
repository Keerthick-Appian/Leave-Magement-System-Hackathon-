from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AgentRunStepWrite")


@_attrs_define
class AgentRunStepWrite:
    """Request body for sending a user message into an agent run.

    Attributes:
        content (str): The user message text.
    """

    content: str

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content = d.pop("content")

        agent_run_step_write = cls(
            content=content,
        )

        return agent_run_step_write
