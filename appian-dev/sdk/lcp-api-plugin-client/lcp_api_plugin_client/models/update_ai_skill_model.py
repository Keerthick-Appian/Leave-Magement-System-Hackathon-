from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.update_ai_skill_model_operation_mode import UpdateAISkillModelOperationMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_skill_example import AISkillExample
    from ..models.update_ai_skill_model_metadata import UpdateAISkillModelMetadata


T = TypeVar("T", bound="UpdateAISkillModel")


@_attrs_define
class UpdateAISkillModel:
    """One model configuration to patch, inside an `UpdateAiSkillRequest`.

    Mirrors `AiSkillModel` minus the fields that are not writable, and `id` is required because it is what the entry is
    paired against: there is no matching by position, since a positional match would apply a body to the wrong model the
    moment the service exports them in another order.

        Attributes:
            id (str): The stored model's own UUID, as the read served it. Minted by the service — an id the skill does not
                hold cannot be created by sending it.
                 Example: aaaaaaaa-0000-4000-9000-000000000010.
            kind (str | Unset): Accepted only when it equals the stored tag, so an echo of the read is not refused. It is
                the service's own discriminator for the model's shape and cannot be changed.
                 Example: genAI.
            model (str | Unset): The text model, named in this site's own runtime catalogue. Checked for being non-blank and
                nothing else: two Appian sites legitimately offer different models, and the service does not validate a name at
                import either — an unknown one becomes `UnsupportedModel` and fails later, at inference.
                 Example: appian/anthropic.claude-sonnet-4-5.
            multimodal_model (str | Unset): The model used when `operationMode` is `MULTIMODAL`. Non-blank. Example:
                appian/anthropic.claude-sonnet-4-5.
            operation_mode (UpdateAISkillModelOperationMode | Unset): Validated against these two values, because the
                service defaults an unrecognised mode to `TEXT` — a typo would silently retype a multimodal skill rather than
                fail.
                 Example: TEXT.
            temperature (int | Unset): A whole number 0–100 — the designer's slider range, **not** the 0-to-1 convention
                other model APIs use. `0` is the bottom of that range and a deliberate setting.
                 Example: 50.
            extended_thinking (bool | Unset): Whether the model is asked to reason before answering. Example: False.
            template_version (int | Unset): The prompt template's version. Omit to leave the stored one, including a null.
                Example: 1.
            prompt (str | Unset): The prompt text. Cannot be blank: the prompt is the whole of what the skill asks the model
                to do.
                 Example: Summarise the support note in two sentences..
            examples (list[AISkillExample] | Unset): The few-shot examples, as the whole list rather than a patch — send
                `[]` to remove them all, or omit the key to leave them. Each entry needs at least one of `input` and `output`,
                since a pair with neither half is not served by a read either.
            metadata (UpdateAISkillModelMetadata | Unset): The opaque map, as a whole rather than a patch — send `{}` to
                clear every key but the two reserved ones, or omit the key to leave it. Two preservations make read-then-write
                lossless over a map this API does not own: a value repeated unchanged keeps its *stored* type (so a number the
                read rendered as text goes back a number), and a stored key whose value is JSON null is kept, because a read
                omits it and a faithful echo therefore cannot name it. The service's two reserved version-routing keys —
                `anthropic_version` and `multimodal_anthropic_version` — may be echoed and not changed, and a map that leaves
                one out keeps it.
                 Example: {'anthropic_version': '2024-10-22'}.
    """

    id: str
    kind: str | Unset = UNSET
    model: str | Unset = UNSET
    multimodal_model: str | Unset = UNSET
    operation_mode: UpdateAISkillModelOperationMode | Unset = UNSET
    temperature: int | Unset = UNSET
    extended_thinking: bool | Unset = UNSET
    template_version: int | Unset = UNSET
    prompt: str | Unset = UNSET
    examples: list[AISkillExample] | Unset = UNSET
    metadata: UpdateAISkillModelMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind

        model = self.model

        multimodal_model = self.multimodal_model

        operation_mode: str | Unset = UNSET
        if not isinstance(self.operation_mode, Unset):
            operation_mode = self.operation_mode.value

        temperature = self.temperature

        extended_thinking = self.extended_thinking

        template_version = self.template_version

        prompt = self.prompt

        examples: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.examples, Unset):
            examples = []
            for examples_item_data in self.examples:
                examples_item = examples_item_data.to_dict()
                examples.append(examples_item)

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind
        if model is not UNSET:
            field_dict["model"] = model
        if multimodal_model is not UNSET:
            field_dict["multimodalModel"] = multimodal_model
        if operation_mode is not UNSET:
            field_dict["operationMode"] = operation_mode
        if temperature is not UNSET:
            field_dict["temperature"] = temperature
        if extended_thinking is not UNSET:
            field_dict["extendedThinking"] = extended_thinking
        if template_version is not UNSET:
            field_dict["templateVersion"] = template_version
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if examples is not UNSET:
            field_dict["examples"] = examples
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ai_skill_example import AISkillExample  # noqa: PLC0415
        from ..models.update_ai_skill_model_metadata import UpdateAISkillModelMetadata  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        kind = d.pop("kind", UNSET)

        model = d.pop("model", UNSET)

        multimodal_model = d.pop("multimodalModel", UNSET)

        _operation_mode = d.pop("operationMode", UNSET)
        operation_mode: UpdateAISkillModelOperationMode | Unset
        if isinstance(_operation_mode, Unset):
            operation_mode = UNSET
        else:
            operation_mode = UpdateAISkillModelOperationMode(_operation_mode)

        temperature = d.pop("temperature", UNSET)

        extended_thinking = d.pop("extendedThinking", UNSET)

        template_version = d.pop("templateVersion", UNSET)

        prompt = d.pop("prompt", UNSET)

        _examples = d.pop("examples", UNSET)
        examples: list[AISkillExample] | Unset = UNSET
        if _examples is not UNSET:
            examples = []
            for examples_item_data in _examples:
                examples_item = AISkillExample.from_dict(examples_item_data)

                examples.append(examples_item)

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateAISkillModelMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateAISkillModelMetadata.from_dict(_metadata)

        update_ai_skill_model = cls(
            id=id,
            kind=kind,
            model=model,
            multimodal_model=multimodal_model,
            operation_mode=operation_mode,
            temperature=temperature,
            extended_thinking=extended_thinking,
            template_version=template_version,
            prompt=prompt,
            examples=examples,
            metadata=metadata,
        )

        return update_ai_skill_model
