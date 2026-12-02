from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.node_event_producer_type import NodeEventProducerType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_property_mapping import EventPropertyMapping


T = TypeVar("T", bound="NodeEventProducer")


@_attrs_define
class NodeEventProducer:
    """One event producer on a node — an event the node fires the moment flow reaches it,
    rather than after a delay the way an escalation does. It is not a tab of its own: on an
    event node the producer *is* the node, and the designer edits it directly. The other
    place one appears is as the action of an `EVENT_PRODUCER` escalation.

    A Send Message Event node (`type: event.sendMessage`) is nothing but a `SEND_MESSAGE`
    producer, and a terminating End Event is a `TERMINATE` one; a producer can also sit on an
    ordinary node alongside its escalations.

    The whole list is replaced on write: send `eventProducers: null` or `[]` to clear a
    node's event producers, omit the field to leave them alone.

    ## Addressing a Send Message event

    A message must say where it is going, and Appian's validator is specific about how: one
    of `DestinationPMUUID`, `DestinationPMID` or `DestinationEventPersistentID` must carry a
    non-empty *value*, or `DestinationProcessID` a value or an expression. An expression on
    one of the other three satisfies half of Appian's check and fails the other, so a model
    addressed only that way saves and then refuses to publish; this API refuses it up front
    instead.

    Appian stores a process-model destination twice — once as UUIDs and once as the numeric
    ids of the same models — and discards *both* lists if they are not the same **length**.
    It never compares their entries, so the two need not agree: the designer's own
    destination picker writes the model ids into `DestinationPMID` and a parallel row of
    `null`s into `DestinationPMUUID`, which the import/export layer fills in later. The
    simplest thing to send is the destination once, as its UUID, under either key: the other
    is mirrored from it and the numeric list resolved on write. Send both only at equal
    length; an equal-length pair is stored exactly as sent, nulls and all.

    A process model is not the destination the designer recommends. Its own guidance is to
    put a receive-message event trigger on the target process's start node and address that,
    via `DestinationEventPersistentID` — starting a process by Send Message Event is
    deprecated in the modeler and slated for removal (escalation-driven messaging to a
    running process is not). Both shapes are writable here; prefer the receive trigger for
    anything new.

    ## The standard mappings

    The designer writes nine mappings on every Send Message event, most of them empty
    (`JMSType`, `EventType`, `OriginProcessID`, `OriginProcessModelID`, `UserName`, and the
    four destination keys). Those are seeded on write and need not be sent; anything sent
    under one of those names overrides the seeded mapping, and any other name is added as a
    message property. A read reports all of them, so a read followed by an unchanged write is
    faithful.

    `JMSType` is seeded `Process to Process`, the only message type a server without JMS
    configured offers. Overriding it is allowed but ungraded: the destination rule above is a
    process-to-process rule and is not applied to another type, and what that type requires
    instead comes from its own property schemas, which this API cannot see.

        Attributes:
            type_ (NodeEventProducerType): - `SEND_MESSAGE` — publishes a message, addressed and carried by `mappings`.
                - `TERMINATE` — stops every active flow in the process. It has no configuration, so
                  `topic`, `body` and `mappings` must be omitted.
                 Example: SEND_MESSAGE.
            name (None | str | Unset): The event's label. Optional on write.

                Event names are one namespace across the whole process model — every trigger,
                producer, exception trigger and escalation timer shares it. Omit this and you get the
                name the designer would generate: the event type's label with the first index no
                other event in the model is using, `Send Message_1` or `Terminate Process_1`, then
                `_2` and so on.

                A name you do pass is stored exactly as sent, duplicate or not. The designer works
                the same way — it generates unique names but does not police typed ones, and no
                server-side validator objects — so a model that already has a repeated name still
                reads and writes here.
                 Example: Send Message_1.
            persistent_id (None | str | Unset): The event's stable identifier, which is how a Receive Message event names it
                as a
                destination. Assigned by Appian when omitted on write.
                 Example: 0005ed88-3e0c-8000-fb00-7f0000014e7a.
            topic (None | str | Unset): SEND_MESSAGE — the destination channel. Defaults to `Process`, which is what a
                process-to-process message uses.
                 Example: Process.
            body (None | str | Unset): SEND_MESSAGE — the message body; usually empty for process-to-process.
            mappings (list[EventPropertyMapping] | None | Unset): SEND_MESSAGE — the message's typed data, including its
                destination. Required on
                write for a `SEND_MESSAGE` producer, since that is where the destination lives.
    """

    type_: NodeEventProducerType
    name: None | str | Unset = UNSET
    persistent_id: None | str | Unset = UNSET
    topic: None | str | Unset = UNSET
    body: None | str | Unset = UNSET
    mappings: list[EventPropertyMapping] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        persistent_id: None | str | Unset
        if isinstance(self.persistent_id, Unset):
            persistent_id = UNSET
        else:
            persistent_id = self.persistent_id

        topic: None | str | Unset
        if isinstance(self.topic, Unset):
            topic = UNSET
        else:
            topic = self.topic

        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body

        mappings: list[dict[str, Any]] | None | Unset
        if isinstance(self.mappings, Unset):
            mappings = UNSET
        elif isinstance(self.mappings, list):
            mappings = []
            for mappings_type_0_item_data in self.mappings:
                mappings_type_0_item = mappings_type_0_item_data.to_dict()
                mappings.append(mappings_type_0_item)

        else:
            mappings = self.mappings

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if persistent_id is not UNSET:
            field_dict["persistentId"] = persistent_id
        if topic is not UNSET:
            field_dict["topic"] = topic
        if body is not UNSET:
            field_dict["body"] = body
        if mappings is not UNSET:
            field_dict["mappings"] = mappings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_property_mapping import EventPropertyMapping  # noqa: PLC0415

        d = dict(src_dict)
        type_ = NodeEventProducerType(d.pop("type"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_persistent_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        persistent_id = _parse_persistent_id(d.pop("persistentId", UNSET))

        def _parse_topic(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        topic = _parse_topic(d.pop("topic", UNSET))

        def _parse_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body = _parse_body(d.pop("body", UNSET))

        def _parse_mappings(data: object) -> list[EventPropertyMapping] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                mappings_type_0 = []
                _mappings_type_0 = data
                for mappings_type_0_item_data in _mappings_type_0:
                    mappings_type_0_item = EventPropertyMapping.from_dict(mappings_type_0_item_data)

                    mappings_type_0.append(mappings_type_0_item)

                return mappings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EventPropertyMapping] | None | Unset, data)

        mappings = _parse_mappings(d.pop("mappings", UNSET))

        node_event_producer = cls(
            type_=type_,
            name=name,
            persistent_id=persistent_id,
            topic=topic,
            body=body,
            mappings=mappings,
        )

        return node_event_producer
