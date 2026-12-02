from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.process_history_row_dom import ProcessHistoryRowDom
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_history_row_name_type_0 import ProcessHistoryRowNameType0


T = TypeVar("T", bound="ProcessHistoryRow")


@_attrs_define
class ProcessHistoryRow:
    """One recorded assignment to a process variable, process property or task property.

    Rows are ordered by `order` within a process. Absent optional fields mean the engine did not record them; a field
    present and null means it recorded no value.

        Attributes:
            order (int | Unset): Position in this process's stream, from zero. Per process — rows from different processes
                are not comparable by `order`.
            timestamp_ms (int | None | Unset): When the assignment was recorded, in epoch milliseconds. Null if the engine
                recorded no timestamp, which happens and is not an error.
            timestamp (None | str | Unset): The same instant in ISO-8601 UTC, for reading. Derived from `timestampMs`; where
                the two could ever disagree, `timestampMs` is the one to compare.
                 Example: 2024-08-30T06:40:00.350Z.
            user (None | str | Unset): UUID of the user the assignment is attributed to. An empty string for work the engine
                did on nobody's behalf, such as an unattended node's own writes.
            username (None | str | Unset): Always null. The engine deliberately does not resolve uuids to usernames while
                streaming history — it is documented as too heavyweight per row. Reported so that its emptiness is a stated fact
                rather than a missing field; use `user`, which is also the stable identity.
            dom (ProcessHistoryRowDom | Unset): Domain of the assigned name
            key (str | Unset): Name within the domain, e.g. a process variable's own name Example: total.
            dom_key (str | Unset): `dom!key`, lowercased — the identity a partial value is folded against. This, not `key`,
                is what to group or compare on.
                 Example: pv!total.
            name (None | ProcessHistoryRowNameType0 | Unset): The row's display name as a map of locale to text, where the
                engine recorded a localized one. Null otherwise — including when the name is an expression or plain text, which
                are reported as `nameExpression` and `nameText`. At most one of the three is ever populated.
                 Example: {'en_US': 'Total'}.
            name_expression (None | str | Unset): Present instead of `name` when the display name is an expression rather
                than stored text. Reported unevaluated.
            name_text (None | str | Unset): Present instead of `name` when the display name is locale-insensitive plain
                text, which is what the engine's own process-upgrade history rows carry. Reported as its own field rather than
                under a made-up locale key, which would be indistinguishable from a real translation.
            process_id (int | None | Unset): The process this row belongs to
            process_model_id (int | None | Unset): Numeric id of the model the process was started from
            process_model_uuid (None | str | Unset): UUID of the model, where the engine recorded it
            task_id (int | None | Unset): The task this row belongs to, for `tp!` rows. Null for `pv!` and `pp!`.
            declared_type_id (int | None | Unset): The Appian type the *platform declares* for this key, for the known
                process and task properties. Null for every `pv!` row, because a process variable's type is the model's to
                declare, not the platform's — its absence there is not a finding. Compare against `typeId` to catch a value that
                is not the shape its key is supposed to hold.
            was_partial (bool | Unset): True if the engine recorded this row as a diff against the previous value of the
                same `domKey` rather than as a whole value. The diff has already been applied — `value` is complete either way —
                but a client comparing two runs should know which rows depended on their predecessors.
            type_id (int | None | Unset): Appian type id of the folded value. Null when the row has no value to report, in
                which case `foldError` or `renderError` says why. For a record row this number is *this site's* — see
                `typeName`.
            type_name (str | Unset): The type spelled as a name, present only on the rows whose `typeId` this site assigned
                and therefore absent on most: a record type's proxy datatype id is minted when the record type is published, so
                the same record type is 4922 here and a different number on every other site. Reported as
                `{urn:com:appian:recordtype:datatype}<recordTypeUuid>`, with ` (List)` appended for a list of rows — the same
                spelling this API reports a process variable's declared `type` with, and one `POST`/`PUT` accepts back.

                **Compare this in preference to `typeId` wherever it is present.** Two readings of one run taken against
                different sites, or against an application download (which carries the record type's `typeReference` and no
                number at all), disagree on `typeId` for every record row and there is nothing in the number to say so. The
                presence of this field is what marks `typeId` as site-local. Its absence means the opposite: a built-in type's
                id is a platform constant, identical everywhere, so no name is reported for one. A custom CDT's id is site-
                assigned in the same way as a record type's and is *not* covered.
            value (Any | Unset): The folded value, rendered the way the expression endpoints render results.
            storage (Any | Unset): The same value in its storage form, present only where that differs from `value` — the
                second of the two facts the plugin reports about any value, and the one to compare when `value` has been through
                a display conversion.
            expression (str | Unset): The value spelled as an **Appian expression that re-evaluates to it** — the platform's
                own `toexpression` conversion. `value` and `storage` say what the value *meant*; this says how to *produce it
                again*, and it is the only one of the three a client can hand back to something.

                Two properties make it the field to take a value from. It is **type preserving**: a three-entry map comes back
                as `a!map(status: "In Review", dueDate: fn!date(2089, 10, 4), count: 3)`, where `value` renders every one of
                Text, Email Address, Date, Date and Time and User inside a map as a JSON string with nothing to tell them apart.
                And it is **site independent for a record row**, which is written `'recordType!{<recordTypeUuid>}<Name>'(field:
                …)` — keyed by the record type's UUID, not by the proxy datatype id that `typeId` reports and that every site
                mints differently (see `typeName`).

                A structured value with no readable spelling falls back to `fn!internalize("<hex>")`, which is correct and re-
                evaluable but opaque and carries type *ids*; the conversion is asked for the readable form of every map,
                dictionary, CDT and record row, so in practice the fallback is reached only for a type outside those four
                families. Absent when the row has no value; if the conversion itself failed, `expressionError` is present
                instead.
            expression_error (str | Unset): Present when the value was folded and rendered but could not be spelled as an
                expression, and carries the reason. Reported per row and never fatal to the row — `value` and `storage` are
                still there. The usual cause is a record row whose record type or field name this server could not resolve,
                which the converter raises rather than declining. Reported rather than swallowed so that "the conversion failed
                here" is distinguishable from "this row had no value to spell".
            unknown_key (bool | Unset): Present and true when a `pp!` or `tp!` key is not in the platform vocabulary this
                plugin was built against, i.e. the server knows a property this build does not. Never set for `pv!`. Also
                collected into `diagnostics.unknownDomKeys`.
            fold_error (str | Unset): Present when this row's partial value could not be applied, and therefore that the row
                has *no value*, not an empty one. Usually a `minTimestamp` that excluded the complete row the diff builds on.
                Re-read without one.
            render_error (str | Unset): Present when the value was folded but could not be converted for the response. The
                row's absence of a value says nothing about what the process held.
    """

    order: int | Unset = UNSET
    timestamp_ms: int | None | Unset = UNSET
    timestamp: None | str | Unset = UNSET
    user: None | str | Unset = UNSET
    username: None | str | Unset = UNSET
    dom: ProcessHistoryRowDom | Unset = UNSET
    key: str | Unset = UNSET
    dom_key: str | Unset = UNSET
    name: None | ProcessHistoryRowNameType0 | Unset = UNSET
    name_expression: None | str | Unset = UNSET
    name_text: None | str | Unset = UNSET
    process_id: int | None | Unset = UNSET
    process_model_id: int | None | Unset = UNSET
    process_model_uuid: None | str | Unset = UNSET
    task_id: int | None | Unset = UNSET
    declared_type_id: int | None | Unset = UNSET
    was_partial: bool | Unset = UNSET
    type_id: int | None | Unset = UNSET
    type_name: str | Unset = UNSET
    value: Any | Unset = UNSET
    storage: Any | Unset = UNSET
    expression: str | Unset = UNSET
    expression_error: str | Unset = UNSET
    unknown_key: bool | Unset = UNSET
    fold_error: str | Unset = UNSET
    render_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.process_history_row_name_type_0 import ProcessHistoryRowNameType0  # noqa: PLC0415

        order = self.order

        timestamp_ms: int | None | Unset
        if isinstance(self.timestamp_ms, Unset):
            timestamp_ms = UNSET
        else:
            timestamp_ms = self.timestamp_ms

        timestamp: None | str | Unset
        if isinstance(self.timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = self.timestamp

        user: None | str | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        username: None | str | Unset
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        dom: str | Unset = UNSET
        if not isinstance(self.dom, Unset):
            dom = self.dom.value

        key = self.key

        dom_key = self.dom_key

        name: dict[str, Any] | None | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        elif isinstance(self.name, ProcessHistoryRowNameType0):
            name = self.name.to_dict()
        else:
            name = self.name

        name_expression: None | str | Unset
        if isinstance(self.name_expression, Unset):
            name_expression = UNSET
        else:
            name_expression = self.name_expression

        name_text: None | str | Unset
        if isinstance(self.name_text, Unset):
            name_text = UNSET
        else:
            name_text = self.name_text

        process_id: int | None | Unset
        if isinstance(self.process_id, Unset):
            process_id = UNSET
        else:
            process_id = self.process_id

        process_model_id: int | None | Unset
        if isinstance(self.process_model_id, Unset):
            process_model_id = UNSET
        else:
            process_model_id = self.process_model_id

        process_model_uuid: None | str | Unset
        if isinstance(self.process_model_uuid, Unset):
            process_model_uuid = UNSET
        else:
            process_model_uuid = self.process_model_uuid

        task_id: int | None | Unset
        if isinstance(self.task_id, Unset):
            task_id = UNSET
        else:
            task_id = self.task_id

        declared_type_id: int | None | Unset
        if isinstance(self.declared_type_id, Unset):
            declared_type_id = UNSET
        else:
            declared_type_id = self.declared_type_id

        was_partial = self.was_partial

        type_id: int | None | Unset
        if isinstance(self.type_id, Unset):
            type_id = UNSET
        else:
            type_id = self.type_id

        type_name = self.type_name

        value = self.value

        storage = self.storage

        expression = self.expression

        expression_error = self.expression_error

        unknown_key = self.unknown_key

        fold_error = self.fold_error

        render_error = self.render_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if order is not UNSET:
            field_dict["order"] = order
        if timestamp_ms is not UNSET:
            field_dict["timestampMs"] = timestamp_ms
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp
        if user is not UNSET:
            field_dict["user"] = user
        if username is not UNSET:
            field_dict["username"] = username
        if dom is not UNSET:
            field_dict["dom"] = dom
        if key is not UNSET:
            field_dict["key"] = key
        if dom_key is not UNSET:
            field_dict["domKey"] = dom_key
        if name is not UNSET:
            field_dict["name"] = name
        if name_expression is not UNSET:
            field_dict["nameExpression"] = name_expression
        if name_text is not UNSET:
            field_dict["nameText"] = name_text
        if process_id is not UNSET:
            field_dict["processId"] = process_id
        if process_model_id is not UNSET:
            field_dict["processModelId"] = process_model_id
        if process_model_uuid is not UNSET:
            field_dict["processModelUuid"] = process_model_uuid
        if task_id is not UNSET:
            field_dict["taskId"] = task_id
        if declared_type_id is not UNSET:
            field_dict["declaredTypeId"] = declared_type_id
        if was_partial is not UNSET:
            field_dict["wasPartial"] = was_partial
        if type_id is not UNSET:
            field_dict["typeId"] = type_id
        if type_name is not UNSET:
            field_dict["typeName"] = type_name
        if value is not UNSET:
            field_dict["value"] = value
        if storage is not UNSET:
            field_dict["storage"] = storage
        if expression is not UNSET:
            field_dict["expression"] = expression
        if expression_error is not UNSET:
            field_dict["expressionError"] = expression_error
        if unknown_key is not UNSET:
            field_dict["unknownKey"] = unknown_key
        if fold_error is not UNSET:
            field_dict["foldError"] = fold_error
        if render_error is not UNSET:
            field_dict["renderError"] = render_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_history_row_name_type_0 import ProcessHistoryRowNameType0  # noqa: PLC0415

        d = dict(src_dict)
        order = d.pop("order", UNSET)

        def _parse_timestamp_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timestamp_ms = _parse_timestamp_ms(d.pop("timestampMs", UNSET))

        def _parse_timestamp(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timestamp = _parse_timestamp(d.pop("timestamp", UNSET))

        def _parse_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        def _parse_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        username = _parse_username(d.pop("username", UNSET))

        _dom = d.pop("dom", UNSET)
        dom: ProcessHistoryRowDom | Unset
        if isinstance(_dom, Unset):
            dom = UNSET
        else:
            dom = ProcessHistoryRowDom(_dom)

        key = d.pop("key", UNSET)

        dom_key = d.pop("domKey", UNSET)

        def _parse_name(data: object) -> None | ProcessHistoryRowNameType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                name_type_0 = ProcessHistoryRowNameType0.from_dict(data)

                return name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProcessHistoryRowNameType0 | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_name_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_expression = _parse_name_expression(d.pop("nameExpression", UNSET))

        def _parse_name_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_text = _parse_name_text(d.pop("nameText", UNSET))

        def _parse_process_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        process_id = _parse_process_id(d.pop("processId", UNSET))

        def _parse_process_model_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        process_model_id = _parse_process_model_id(d.pop("processModelId", UNSET))

        def _parse_process_model_uuid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        process_model_uuid = _parse_process_model_uuid(d.pop("processModelUuid", UNSET))

        def _parse_task_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        task_id = _parse_task_id(d.pop("taskId", UNSET))

        def _parse_declared_type_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        declared_type_id = _parse_declared_type_id(d.pop("declaredTypeId", UNSET))

        was_partial = d.pop("wasPartial", UNSET)

        def _parse_type_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_id = _parse_type_id(d.pop("typeId", UNSET))

        type_name = d.pop("typeName", UNSET)

        value = d.pop("value", UNSET)

        storage = d.pop("storage", UNSET)

        expression = d.pop("expression", UNSET)

        expression_error = d.pop("expressionError", UNSET)

        unknown_key = d.pop("unknownKey", UNSET)

        fold_error = d.pop("foldError", UNSET)

        render_error = d.pop("renderError", UNSET)

        process_history_row = cls(
            order=order,
            timestamp_ms=timestamp_ms,
            timestamp=timestamp,
            user=user,
            username=username,
            dom=dom,
            key=key,
            dom_key=dom_key,
            name=name,
            name_expression=name_expression,
            name_text=name_text,
            process_id=process_id,
            process_model_id=process_model_id,
            process_model_uuid=process_model_uuid,
            task_id=task_id,
            declared_type_id=declared_type_id,
            was_partial=was_partial,
            type_id=type_id,
            type_name=type_name,
            value=value,
            storage=storage,
            expression=expression,
            expression_error=expression_error,
            unknown_key=unknown_key,
            fold_error=fold_error,
            render_error=render_error,
        )

        process_history_row.additional_properties = d
        return process_history_row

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
