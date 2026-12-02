from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_skill_model import AISkillModel


T = TypeVar("T", bound="AISkill")


@_attrs_define
class AISkill:
    """An Appian AI skill — a configured call to a generative or document-understanding model, invoked by an `a!aiSkill`
    smart service and used by AI agents as a tool.

    **An AI skill does not live on this site.** It is a *remote design object*: this site holds a UUID and a type id,
    and the configuration lives in a service Appian runs elsewhere, on its own release train. There is no per-property
    read — one call returns the whole object — which is why there is no `GET /ai-skills/{uuid}`: a manifest entry lists
    a skill and `POST /objects/batch` returns this body.

    **Updatable, but not creatable or deletable**, because neither exists to route to: the service mints a skill and its
    model ids, so `PUT /ai-skills/{uuid}` is the whole write surface and it is a patch — see `UpdateAiSkillRequest`. Its
    *security* is not writable at all, unlike every other type in this API: a skill's role map is held by the remote
    service, so reading it means exporting the skill and setting it means re-importing one, and `GET` and `PUT`
    `/objects/{uuid}/security` both refuse an AI skill by name.

    **What this surface models, and what it declines to.** The service offers 19 skill types, which the designer
    presents as 7 families. This body models the *generative* family — 16 of the 19 types, and the only family that is
    wholly configuration. A skill of any other family arrives with `models` absent and `configurationNotModelled` set to
    a sentence naming which of three reasons applies: a trained model (no file could ever hold it), a set of fields this
    API does not model yet (the gap is here), or no exported configuration at all (which is also what an unpublished
    skill looks like). Those invite opposite actions, so they do not share a sentence.

    **The raw exported configuration is deliberately not served.** A classification skill's export inlines the trained
    binary model as a base64 byte array in the same JSON, so passing the configuration through would serve megabytes of
    model weights as an object's definition.

    **`featuresEnabled` has no key here on purpose.** The service computes it once, at creation, from the *creating*
    Appian site's capability bitmask; no designer control sets it. Serving it would offer a client a toggle no designer
    has, over a value a write would falsify.

        Attributes:
            uuid (str): The skill's Appian UUID. Example: 3f7c1a80-0000-4000-9000-000000000001.
            name (str): The designer-authored name. Example: Summarise a support note.
            description (None | str | Unset): The designer-authored description, or null. Example: Produces a two-sentence
                summary of a support note.
            ai_skill_type (None | str | Unset): The skill's type, verbatim from the remote service — `text_generation`,
                `extraction`, `classification`, … **Deliberately not an enum.** The service enumerates 19 values and the Appian
                platform's own copy enumerates 18, because the two are released independently; the service's `main` already
                carries a type the platform does not know. Any closed vocabulary derived from the platform would therefore
                refuse a skill a site legitimately holds. A bad value is refused by the service on write, which cannot go stale.
                Null only when the configuration could not be read at all.
                 Example: text_generation.
            models (list[AISkillModel] | None | Unset): The generative family's model configurations, in stored order.
                **Absent — not empty — for a skill whose family this API does not model**, in which case
                `configurationNotModelled` says why. An empty list would read as "configured with nothing", which a client could
                act on by filling it in.
            configuration_not_modelled (None | str | Unset): Why this skill's configuration is absent, in a sentence a
                client can act on. Null when `models` is populated. **Never both** — a body carrying each would leave a reader
                with no way to choose between them.
                 Example: This skill's configuration is a trained model (type: classification), not a set of fields, so it is
                not served here and cannot be authored in a file.
                .
            version_id (None | str | Unset): **Always null for an AI skill**, which is this API's way of saying "assume
                changed" for an object with no cheap change token. Null for a reason rather than for want of a value: the remote
                object's row holds a UUID, a type id and an id and no stamp of any kind, so the manifest cannot answer one,
                while the export *does* carry a version UUID. Serving that here while the manifest answers null would hand a
                client two tokens that can never agree — and the one it compares before deciding to download is the manifest's.
    """

    uuid: str
    name: str
    description: None | str | Unset = UNSET
    ai_skill_type: None | str | Unset = UNSET
    models: list[AISkillModel] | None | Unset = UNSET
    configuration_not_modelled: None | str | Unset = UNSET
    version_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        ai_skill_type: None | str | Unset
        if isinstance(self.ai_skill_type, Unset):
            ai_skill_type = UNSET
        else:
            ai_skill_type = self.ai_skill_type

        models: list[dict[str, Any]] | None | Unset
        if isinstance(self.models, Unset):
            models = UNSET
        elif isinstance(self.models, list):
            models = []
            for models_type_0_item_data in self.models:
                models_type_0_item = models_type_0_item_data.to_dict()
                models.append(models_type_0_item)

        else:
            models = self.models

        configuration_not_modelled: None | str | Unset
        if isinstance(self.configuration_not_modelled, Unset):
            configuration_not_modelled = UNSET
        else:
            configuration_not_modelled = self.configuration_not_modelled

        version_id: None | str | Unset
        if isinstance(self.version_id, Unset):
            version_id = UNSET
        else:
            version_id = self.version_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if ai_skill_type is not UNSET:
            field_dict["aiSkillType"] = ai_skill_type
        if models is not UNSET:
            field_dict["models"] = models
        if configuration_not_modelled is not UNSET:
            field_dict["configurationNotModelled"] = configuration_not_modelled
        if version_id is not UNSET:
            field_dict["versionId"] = version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ai_skill_model import AISkillModel  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_ai_skill_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ai_skill_type = _parse_ai_skill_type(d.pop("aiSkillType", UNSET))

        def _parse_models(data: object) -> list[AISkillModel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                models_type_0 = []
                _models_type_0 = data
                for models_type_0_item_data in _models_type_0:
                    models_type_0_item = AISkillModel.from_dict(models_type_0_item_data)

                    models_type_0.append(models_type_0_item)

                return models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AISkillModel] | None | Unset, data)

        models = _parse_models(d.pop("models", UNSET))

        def _parse_configuration_not_modelled(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        configuration_not_modelled = _parse_configuration_not_modelled(d.pop("configurationNotModelled", UNSET))

        def _parse_version_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_id = _parse_version_id(d.pop("versionId", UNSET))

        ai_skill = cls(
            uuid=uuid,
            name=name,
            description=description,
            ai_skill_type=ai_skill_type,
            models=models,
            configuration_not_modelled=configuration_not_modelled,
            version_id=version_id,
        )

        ai_skill.additional_properties = d
        return ai_skill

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
