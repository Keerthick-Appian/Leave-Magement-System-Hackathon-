from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.node_escalation_type import NodeEscalationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.escalation_recipient import EscalationRecipient
    from ..models.node_escalation_delay import NodeEscalationDelay
    from ..models.node_event_producer import NodeEventProducer


T = TypeVar("T", bound="NodeEscalation")


@_attrs_define
class NodeEscalation:
    """One escalation on a node — a row of an attended task's "Escalations" tab in the
    designer.

    An escalation fires an action after a delay while an attended node waits: it reassigns
    the task, sends a notification, or raises the task's priority. Appian models it as a
    timer (the "when", a schedule identical in shape to a Timer Event node's) plus one
    built-in action, so this carries a `delay` shared with the timer surface plus a set of
    type-specific fields.

    Fields that do not belong to the escalation's `type` must be omitted on write; sending
    one is refused rather than silently dropped. The whole list is replaced on write: send
    `escalations: null` or `[]` to clear a node's escalations, omit the field to leave them
    alone.

        Attributes:
            type_ (NodeEscalationType): - `REASSIGN` — moves the task to `recipients`.
                - `NOTIFY` — sends `message`/`subject` to `recipients`.
                - `PRIORITY` — changes the task priority (`typeOfChange` + `priority`).
                - `EVENT_PRODUCER` — fires the event in `eventProducer` instead of a built-in
                  action, so a delayed Send Message is authored exactly like an immediate one. The
                  event must be a `SEND_MESSAGE`; see `eventProducer`.
                 Example: NOTIFY.
            delay (NodeEscalationDelay): The "when" — the same vocabulary a Timer Event node's `data.inputs` use, but as a
                flat object:

                - `delayUntil` — an absolute timestamp expression.
                - `delayFor` + `delayUnit` (`MINUTES`, `HOURS`, `DAYS`, `WEEKS`, `MONTHS`, `YEARS`)
                  — a relative delay in one unit.
                - `delayMinutes`/`delayHours`/`delayDays`/`delayWeeks`/`delayMonths`/`delayYears` —
                  a relative delay summed across several units.

                The forms cannot be mixed. An amount is either a number (a literal) or an
                `=`-prefixed string (an expression) — `delayFor: 2` or `delayFor: "=2+1"`. The `=` is
                required, because this flat object has one value per key and nothing else distinguishes
                an expression from a count; a read emits it for the same reason, so the object a `GET`
                returns can be sent straight back. `delayUnit` is a plain enum string, and `delayUntil`
                is always an expression. Required on write: an escalation with no "when" is not a valid
                config.
                 Example: {'delayFor': 2, 'delayUnit': 'HOURS'}.
            name (None | str | Unset): The escalation's label (its timer trigger's name). Optional on write; omit it and you
                get the designer's generated name, `escalation_timer_1`, `escalation_timer_2` and so
                on — the first index no other event in the model is using, because an event name is
                one namespace across the whole model. A name you pass is stored as sent. See
                `NodeEventProducer.name`.

                An `EVENT_PRODUCER` escalation's `eventProducer.name` is generated from a different
                prefix, `escalation_message_1`, which is the one the designer uses there — but Appian
                stores no name on an escalation's event, so a read reports none either way. This
                escalation's own `name` is the label you will see again.
                 Example: Overdue reminder.
            recipients (list[EscalationRecipient] | None | Unset): REASSIGN and NOTIFY — who the escalation acts on.
            message (None | str | Unset): NOTIFY — the notification body. A leading `=` stores it as an expression.
            subject (None | str | Unset): NOTIFY — the notification subject. A leading `=` stores it as an expression.
            type_of_change (int | None | Unset): PRIORITY — how the priority changes, and what `priority` beside it *means*:

                - `0` — set the priority outright, and `priority` is the **level** to set.
                - `1` — raise it, and `priority` is a **number of levels**.
                - `2` — lower it, and `priority` is a **number of levels**.

                Required with `priority` for a PRIORITY escalation. The designer offers only "raise /
                lower priority by a single level", so it never writes a magnitude other than `1`;
                larger ones are accepted here but are a shape no modeler produces.
                 Example: 0.
            priority (int | None | Unset): PRIORITY — a priority level when `typeOfChange` is `0`, or a number of levels to
                move
                when it is `1` or `2`. Required with `typeOfChange`.

                The levels are the server's registered priorities, `0` Low, `1` Medium (the default)
                and `2` High out of the box. They come from a server-side config file, so a customized
                server can register others; a level this server does not have is not diagnosed here.
                 Example: 2.
            event_producer (NodeEventProducer | None | Unset): EVENT_PRODUCER — the event this escalation fires. Required
                for an `EVENT_PRODUCER`
                escalation on write, and the same shape a node's own `eventProducers` carry, so the
                addressing rules in `NodeEventProducer` apply here unchanged.

                Its `type` must be `SEND_MESSAGE`. An escalation can only fire a message: the designer
                names this escalation type `MESSAGE` and can build nothing else for it, Appian's own
                import recognizes an event escalation *by* finding a message producer and rejects one
                without it, and a server's process-design engine does not survive a `TERMINATE` here. A
                terminate event belongs on a node of its own, where it is entirely valid.

                Its `name` is optional, and a read may not return it. The designer names every
                escalation message producer (`escalation_message`) and Appian's XML converter carries
                that name, so one is accepted here. But a live create-then-read did not return it, while
                the same name on a node's own producer survived — so do not rely on reading back a name
                you set.

                An escalation read back with no `eventProducer` is one whose event this API could not
                describe; such an entry is accepted on write only as a verbatim echo, which keeps the
                escalation untouched.
    """

    type_: NodeEscalationType
    delay: NodeEscalationDelay
    name: None | str | Unset = UNSET
    recipients: list[EscalationRecipient] | None | Unset = UNSET
    message: None | str | Unset = UNSET
    subject: None | str | Unset = UNSET
    type_of_change: int | None | Unset = UNSET
    priority: int | None | Unset = UNSET
    event_producer: NodeEventProducer | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.node_event_producer import NodeEventProducer  # noqa: PLC0415

        type_ = self.type_.value

        delay = self.delay.to_dict()

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        recipients: list[dict[str, Any]] | None | Unset
        if isinstance(self.recipients, Unset):
            recipients = UNSET
        elif isinstance(self.recipients, list):
            recipients = []
            for recipients_type_0_item_data in self.recipients:
                recipients_type_0_item = recipients_type_0_item_data.to_dict()
                recipients.append(recipients_type_0_item)

        else:
            recipients = self.recipients

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        type_of_change: int | None | Unset
        if isinstance(self.type_of_change, Unset):
            type_of_change = UNSET
        else:
            type_of_change = self.type_of_change

        priority: int | None | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        event_producer: dict[str, Any] | None | Unset
        if isinstance(self.event_producer, Unset):
            event_producer = UNSET
        elif isinstance(self.event_producer, NodeEventProducer):
            event_producer = self.event_producer.to_dict()
        else:
            event_producer = self.event_producer

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "delay": delay,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if recipients is not UNSET:
            field_dict["recipients"] = recipients
        if message is not UNSET:
            field_dict["message"] = message
        if subject is not UNSET:
            field_dict["subject"] = subject
        if type_of_change is not UNSET:
            field_dict["typeOfChange"] = type_of_change
        if priority is not UNSET:
            field_dict["priority"] = priority
        if event_producer is not UNSET:
            field_dict["eventProducer"] = event_producer

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.escalation_recipient import EscalationRecipient  # noqa: PLC0415
        from ..models.node_escalation_delay import NodeEscalationDelay  # noqa: PLC0415
        from ..models.node_event_producer import NodeEventProducer  # noqa: PLC0415

        d = dict(src_dict)
        type_ = NodeEscalationType(d.pop("type"))

        delay = NodeEscalationDelay.from_dict(d.pop("delay"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_recipients(data: object) -> list[EscalationRecipient] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                recipients_type_0 = []
                _recipients_type_0 = data
                for recipients_type_0_item_data in _recipients_type_0:
                    recipients_type_0_item = EscalationRecipient.from_dict(recipients_type_0_item_data)

                    recipients_type_0.append(recipients_type_0_item)

                return recipients_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EscalationRecipient] | None | Unset, data)

        recipients = _parse_recipients(d.pop("recipients", UNSET))

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))

        def _parse_type_of_change(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        type_of_change = _parse_type_of_change(d.pop("typeOfChange", UNSET))

        def _parse_priority(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))

        def _parse_event_producer(data: object) -> NodeEventProducer | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                event_producer_type_1 = NodeEventProducer.from_dict(data)

                return event_producer_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NodeEventProducer | None | Unset, data)

        event_producer = _parse_event_producer(d.pop("eventProducer", UNSET))

        node_escalation = cls(
            type_=type_,
            delay=delay,
            name=name,
            recipients=recipients,
            message=message,
            subject=subject,
            type_of_change=type_of_change,
            priority=priority,
            event_producer=event_producer,
        )

        return node_escalation
