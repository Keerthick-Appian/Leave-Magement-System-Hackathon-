from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AISkillExample")


@_attrs_define
class AISkillExample:
    """One input/output pair a designer added to a generative AI skill's few-shot examples.

    Both halves are free text the designer typed, and both are stored in the skill's *encrypted* column alongside the
    prompt itself. The export decrypts them, so they are served in the clear exactly as the designer's own editor shows
    them.

        Attributes:
            input_ (None | str | Unset): The example input. Example: The customer cannot log in after the password reset
                email expired..
            output (None | str | Unset): The expected output, or null for an input the designer has not answered yet — a
                state the designer allows saving. A pair with neither half is a row the designer opened and never filled, and is
                dropped rather than served.
                 Example: Login blocked; reset link expired..
    """

    input_: None | str | Unset = UNSET
    output: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        input_: None | str | Unset
        if isinstance(self.input_, Unset):
            input_ = UNSET
        else:
            input_ = self.input_

        output: None | str | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        else:
            output = self.output

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_input_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        input_ = _parse_input_(d.pop("input", UNSET))

        def _parse_output(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        ai_skill_example = cls(
            input_=input_,
            output=output,
        )

        return ai_skill_example
