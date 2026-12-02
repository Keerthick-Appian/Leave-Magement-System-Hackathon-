from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_ai_skill_model import UpdateAISkillModel


T = TypeVar("T", bound="UpdateAISkillRequest")


@_attrs_define
class UpdateAISkillRequest:
    """Request body for updating an AI skill's name, description or generative model configuration.

    **A patch, not a replacement.** The skill's whole definition is exported from the AI Skills service, the fields
    named here are applied to it, and the definition goes back. Every key this body does not name survives untouched —
    which is the only way the configuration this API does not model (`learned_mappings`, `featuresEnabled`, `metadata`'s
    reserved version keys, a stored JSON null) outlives a write to the part it does. So an omitted field means "leave
    what is stored", and there is no way to spell "clear it" except with a value: **an explicit `null` is refused
    wherever it appears**, because with "absent means leave it" a null has no second meaning left, and the two readings
    a caller might have in mind are opposites. The one exception is `description`, which is cleared by sending `""`.

    **What cannot be written, and why each is refused by name.** A skill of the `extraction` type is refused outright —
    not even its name — because importing one deletes the reconciliation data the service has learned from every
    document a person has reviewed and restores it from a key this API does not carry, failing silently when it is
    absent. `models` is refused on a skill whose family this API does not model (the one whose read carries
    `configurationNotModelled`), though its name and description are writable. `aiSkillType` cannot be changed, and
    `models` can neither add nor remove a model: the service mints a model's id and has no route for either, so an id
    the skill does not hold is refused and an omitted one is refused rather than read as a deletion.

    **Nothing is written unless everything is accepted**, and every reason is reported at once: a caller fixing one
    field at a time pays a round trip into the remote service per attempt.

    **There is no concurrency token.** A skill's `versionId` reads as null — `rdo_id` holds no change stamp of any kind
    — so an update overwrites unconditionally, and `versionId` in this body is refused rather than ignored.

    **The response is the skill re-exported**, not this request echoed. It has to be: the service's import status is no
    report of whether anything was stored (a name or description write always comes back `NOT_CHANGED` having
    persisted), and the service normalises what it accepts — a model name this site's catalogue does not offer is stored
    as `UnsupportedModel` rather than refused, and only a read shows that.

        Attributes:
            name (str | Unset): The skill's new name. Omit to keep the stored name; it cannot be blank or cleared, since it
                is how a designer finds the skill.
                 Example: Summarise a support note.
            description (str | Unset): The new description. Omit to keep the stored one, or send `""` to clear it. A `null`
                is refused, because it would be ambiguous between those two.
                 Example: Produces a two-sentence summary of a support note.
            ai_skill_type (str | Unset): Accepted only when it equals the stored type, so that a client writing back what it
                read is not refused for saying nothing. A *changed* value is refused: the type decides which family of
                configuration the skill holds, and the service answers a changed one with a conflict only after the import has
                already run.
                 Example: text_generation.
            models (list[UpdateAISkillModel] | Unset): The model configurations to patch, each naming one the skill already
                holds by its `id`. **Every stored model must appear** — an omission is refused rather than read as a deletion —
                and each entry patches only the keys it carries. Omit `models` entirely to leave the configuration byte-
                identical, which is what a name-or-description-only write does.
    """

    name: str | Unset = UNSET
    description: str | Unset = UNSET
    ai_skill_type: str | Unset = UNSET
    models: list[UpdateAISkillModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        ai_skill_type = self.ai_skill_type

        models: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.models, Unset):
            models = []
            for models_item_data in self.models:
                models_item = models_item_data.to_dict()
                models.append(models_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if ai_skill_type is not UNSET:
            field_dict["aiSkillType"] = ai_skill_type
        if models is not UNSET:
            field_dict["models"] = models

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_ai_skill_model import UpdateAISkillModel  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        ai_skill_type = d.pop("aiSkillType", UNSET)

        _models = d.pop("models", UNSET)
        models: list[UpdateAISkillModel] | Unset = UNSET
        if _models is not UNSET:
            models = []
            for models_item_data in _models:
                models_item = UpdateAISkillModel.from_dict(models_item_data)

                models.append(models_item)

        update_ai_skill_request = cls(
            name=name,
            description=description,
            ai_skill_type=ai_skill_type,
            models=models,
        )

        return update_ai_skill_request
