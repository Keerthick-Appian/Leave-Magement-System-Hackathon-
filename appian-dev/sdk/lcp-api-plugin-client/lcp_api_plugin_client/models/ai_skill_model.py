from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ai_skill_model_operation_mode import AISkillModelOperationMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_skill_example import AISkillExample
    from ..models.ai_skill_model_metadata_type_0 import AISkillModelMetadataType0


T = TypeVar("T", bound="AISkillModel")


@_attrs_define
class AISkillModel:
    """One model configuration inside an AI skill — the generative family's, which is the family this API models.

    **Two things about the values that are easy to get wrong.**

    `temperature` is an integer 0–100, **not** the 0–1 convention every LLM API uses. The service declares it 0–100, the
    designer renders it as a slider over that range, and the runtime divides by 100 on the way to the model.
    `temperature: 0` is the bottom of the designer's range — a deliberate setting, not "unset" — and both AI skills in
    the measured customer set read 0. A client that treated 0 as absent and substituted a default would silently
    reconfigure them.

    `kind` is the export's own type tag, and the service has a latent inconsistency in it: the advanced-IDP export class
    is annotated with the *generative* tag while being registered under its own. So `kind` must not be taken as
    identifying the shape — the four shapes have disjoint fields, and that is what this API dispatches on.

    **Standard versus Advanced editor mode has no key here** and never will: it is session UI state in the designer, not
    stored configuration. In Advanced mode the prompt may contain rule input references; those travel inside the
    `prompt` string.

        Attributes:
            id (None | str | Unset): The model's own UUID, distinct from the skill's. Stable across exports. Example:
                aaaaaaaa-0000-4000-9000-000000000010.
            kind (None | str | Unset): The export's type tag, verbatim — `genAI` for this shape. See the caveat above: it is
                reported, not trusted.
                 Example: genAI.
            model (None | str | Unset): The text model, named in **this site's own runtime catalogue** rather than by any
                enumeration this API holds: two Appian sites legitimately offer different models, filtered by region and by what
                is enabled for the tenant. Carried through verbatim and never validated here.
                 Example: appian/anthropic.claude-sonnet-4-5.
            multimodal_model (None | str | Unset): The model used when `operationMode` is `MULTIMODAL`. **Present even on a
                skill whose mode is `TEXT`** — both measured customer skills carry one — so its presence says nothing about
                which mode is active.
                 Example: appian/anthropic.claude-sonnet-4-5.
            operation_mode (AISkillModelOperationMode | Unset): Whether the skill reads text or documents and images. Unlike
                the model names this is a closed vocabulary in the service's own model with no catalogue behind it, which makes
                it the one value here worth validating.
                 Example: TEXT.
            temperature (int | None | Unset): 0–100, default 50. See above — 0 is a value, not an absence. Example: 50.
            extended_thinking (bool | None | Unset): Whether the model is asked to reason before answering. Example: False.
            template_version (int | None | Unset): The prompt template's version, or null. Null on both measured skills, and
                omitted rather than defaulted: guessing a version would change which template the prompt routes to.
            prompt (None | str | Unset): The designer's prompt text. Stored encrypted and decrypted by the export, so this
                is the designer's own text.
                 Example: Summarise the support note in two sentences..
            examples (list[AISkillExample] | None | Unset): Few-shot examples, in stored order. Empty for a skill with none.
            metadata (AISkillModelMetadataType0 | None | Unset): An opaque string map the remote service owns. **Carried
                through verbatim and never interpreted:** the service reserves two keys that route the skill to a model version
                and forbids reusing them, so a client that rewrote this map could break the skill's model routing. Null on both
                measured skills. A value whose type this API did not expect is carried as its JSON text rather than dropped.
                 Example: {'anthropic_version': '2024-10-22'}.
    """

    id: None | str | Unset = UNSET
    kind: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    multimodal_model: None | str | Unset = UNSET
    operation_mode: AISkillModelOperationMode | Unset = UNSET
    temperature: int | None | Unset = UNSET
    extended_thinking: bool | None | Unset = UNSET
    template_version: int | None | Unset = UNSET
    prompt: None | str | Unset = UNSET
    examples: list[AISkillExample] | None | Unset = UNSET
    metadata: AISkillModelMetadataType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.ai_skill_model_metadata_type_0 import AISkillModelMetadataType0  # noqa: PLC0415

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        multimodal_model: None | str | Unset
        if isinstance(self.multimodal_model, Unset):
            multimodal_model = UNSET
        else:
            multimodal_model = self.multimodal_model

        operation_mode: str | Unset = UNSET
        if not isinstance(self.operation_mode, Unset):
            operation_mode = self.operation_mode.value

        temperature: int | None | Unset
        if isinstance(self.temperature, Unset):
            temperature = UNSET
        else:
            temperature = self.temperature

        extended_thinking: bool | None | Unset
        if isinstance(self.extended_thinking, Unset):
            extended_thinking = UNSET
        else:
            extended_thinking = self.extended_thinking

        template_version: int | None | Unset
        if isinstance(self.template_version, Unset):
            template_version = UNSET
        else:
            template_version = self.template_version

        prompt: None | str | Unset
        if isinstance(self.prompt, Unset):
            prompt = UNSET
        else:
            prompt = self.prompt

        examples: list[dict[str, Any]] | None | Unset
        if isinstance(self.examples, Unset):
            examples = UNSET
        elif isinstance(self.examples, list):
            examples = []
            for examples_type_0_item_data in self.examples:
                examples_type_0_item = examples_type_0_item_data.to_dict()
                examples.append(examples_type_0_item)

        else:
            examples = self.examples

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, AISkillModelMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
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
        from ..models.ai_skill_model_metadata_type_0 import AISkillModelMetadataType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_multimodal_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        multimodal_model = _parse_multimodal_model(d.pop("multimodalModel", UNSET))

        _operation_mode = d.pop("operationMode", UNSET)
        operation_mode: AISkillModelOperationMode | Unset
        if isinstance(_operation_mode, Unset):
            operation_mode = UNSET
        else:
            operation_mode = AISkillModelOperationMode(_operation_mode)

        def _parse_temperature(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        temperature = _parse_temperature(d.pop("temperature", UNSET))

        def _parse_extended_thinking(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        extended_thinking = _parse_extended_thinking(d.pop("extendedThinking", UNSET))

        def _parse_template_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        template_version = _parse_template_version(d.pop("templateVersion", UNSET))

        def _parse_prompt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prompt = _parse_prompt(d.pop("prompt", UNSET))

        def _parse_examples(data: object) -> list[AISkillExample] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                examples_type_0 = []
                _examples_type_0 = data
                for examples_type_0_item_data in _examples_type_0:
                    examples_type_0_item = AISkillExample.from_dict(examples_type_0_item_data)

                    examples_type_0.append(examples_type_0_item)

                return examples_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AISkillExample] | None | Unset, data)

        examples = _parse_examples(d.pop("examples", UNSET))

        def _parse_metadata(data: object) -> AISkillModelMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = AISkillModelMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AISkillModelMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        ai_skill_model = cls(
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

        ai_skill_model.additional_properties = d
        return ai_skill_model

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
