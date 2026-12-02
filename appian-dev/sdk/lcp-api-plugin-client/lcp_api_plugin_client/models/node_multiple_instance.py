from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.node_multiple_instance_continue_on import NodeMultipleInstanceContinueOn
from ..models.node_multiple_instance_instances import NodeMultipleInstanceInstances
from ..types import UNSET, Unset

T = TypeVar("T", bound="NodeMultipleInstance")


@_attrs_define
class NodeMultipleInstance:
    """Multiple Node Instances configuration — the modeler's "Other" tab.

    MNI loops one node over a collection: the node is spawned once per instance, either
    one after another (`parallel: false`) or all at once (`parallel: true`). It is a
    property of the node rather than of its activity class, so it is independent of the
    Data, Forms and Assignment tabs and applies to activities, gateways and events alike.

    The block is replaced as a whole on write: a field the block omits takes its default,
    it does not keep the previous block's value. Send `multipleInstance: null` to turn MNI
    off. Omitting the field entirely leaves the node's existing MNI config alone.

    Node recurrence (the Schedule tab) shares Appian's underlying structure with this
    config but is not exposed by this API; writing MNI leaves any recurrence config intact.

        Attributes:
            instances (NodeMultipleInstanceInstances): How the number of instances is determined. `value` is read
                differently for each:

                - `FIXED_COUNT` — `value` is the count, e.g. "3"
                - `PROCESS_VARIABLE_VALUE` — `value` names an integer process variable holding the count
                - `PROCESS_VARIABLE_ITEM_COUNT` — `value` names a multiple-valued process variable; one instance per item
                - `ASSIGNEE_COUNT` — one instance per assignee of this node; `value` must be omitted. Attended nodes only.
                - `EXPRESSION` — `value` is an expression returning the count
                 Example: PROCESS_VARIABLE_ITEM_COUNT.
            value (str | Unset): The instance count, read under the meaning `instances` gives it. Required for
                every type except `ASSIGNEE_COUNT`, which refuses it.

                A process-variable name is stored bare; the `pv!name` spelling is accepted and
                read back without its prefix. An expression is stored with the leading `=` Appian
                uses and read back without it. A `FIXED_COUNT` may be sent as a JSON number and
                must be a whole number greater than 0.
                 Example: items.
            only_new_items (bool | Unset): Spawn instances only for items added since the last spawn, rather than for the
                whole collection. Only meaningful with `PROCESS_VARIABLE_ITEM_COUNT`; not
                reported for the other types, which do not store it. Default false.
                 Default: False.
            parallel (bool | Unset): true = spawn every instance at once, false = run them one after another.
                Default false.
                 Default: False.
            continue_on (NodeMultipleInstanceContinueOn | Unset): When the flow leaves this node. Applies to parallel
                execution only.

                - `EACH_INSTANCE` — the next node runs once for every spawned instance
                - `FIRST_INSTANCE` — the next node runs once, as soon as any instance finishes
                - `ALL_INSTANCES` — the next node runs once every instance has finished
                - `EXPRESSION` — the next node runs once `continueExpression`-many instances
                  have finished

                Defaults to `EACH_INSTANCE` when `parallel` is true and this is omitted; left
                unset for sequential execution.
                 Example: ALL_INSTANCES.
            continue_expression (str | Unset): How many instances must finish before the flow moves on, as an expression
                returning a whole number. Required by, and used only with,
                `continueOn: EXPRESSION`. Stored with the leading `=` Appian uses and read back
                without it.

                This is a *count*, not a predicate — Appian evaluates it once, when the node
                spawns, at the same time as the instance count, and fails the instance at
                runtime if the result is below 1 or above the total number of instances. It is
                therefore evaluated before any instance has run and cannot see per-instance
                progress: only process-level bindings (`pv!`, `pp!`, `ac!`) are in scope.
                 Example: count(pv!items) - 1.
            allow_batching (bool | Unset): Run the spawned instances in batches rather than all at once. Appian applies this
                only to a subprocess node configured with `continueOn: ALL_INSTANCES` that also
                deletes completed instances — a combination this API cannot fully express — so on
                any other node it is stored and reported faithfully but has no runtime effect.
                Default false.
                 Default: False.
    """

    instances: NodeMultipleInstanceInstances
    value: str | Unset = UNSET
    only_new_items: bool | Unset = False
    parallel: bool | Unset = False
    continue_on: NodeMultipleInstanceContinueOn | Unset = UNSET
    continue_expression: str | Unset = UNSET
    allow_batching: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        instances = self.instances.value

        value = self.value

        only_new_items = self.only_new_items

        parallel = self.parallel

        continue_on: str | Unset = UNSET
        if not isinstance(self.continue_on, Unset):
            continue_on = self.continue_on.value

        continue_expression = self.continue_expression

        allow_batching = self.allow_batching

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "instances": instances,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value
        if only_new_items is not UNSET:
            field_dict["onlyNewItems"] = only_new_items
        if parallel is not UNSET:
            field_dict["parallel"] = parallel
        if continue_on is not UNSET:
            field_dict["continueOn"] = continue_on
        if continue_expression is not UNSET:
            field_dict["continueExpression"] = continue_expression
        if allow_batching is not UNSET:
            field_dict["allowBatching"] = allow_batching

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        instances = NodeMultipleInstanceInstances(d.pop("instances"))

        value = d.pop("value", UNSET)

        only_new_items = d.pop("onlyNewItems", UNSET)

        parallel = d.pop("parallel", UNSET)

        _continue_on = d.pop("continueOn", UNSET)
        continue_on: NodeMultipleInstanceContinueOn | Unset
        if isinstance(_continue_on, Unset):
            continue_on = UNSET
        else:
            continue_on = NodeMultipleInstanceContinueOn(_continue_on)

        continue_expression = d.pop("continueExpression", UNSET)

        allow_batching = d.pop("allowBatching", UNSET)

        node_multiple_instance = cls(
            instances=instances,
            value=value,
            only_new_items=only_new_items,
            parallel=parallel,
            continue_on=continue_on,
            continue_expression=continue_expression,
            allow_batching=allow_batching,
        )

        return node_multiple_instance
