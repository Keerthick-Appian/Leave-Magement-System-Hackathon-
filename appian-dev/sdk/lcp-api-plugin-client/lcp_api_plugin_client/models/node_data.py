from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.node_input_output import NodeInputOutput


T = TypeVar("T", bound="NodeData")


@_attrs_define
class NodeData:
    """Activity node data (Data tab) — inputs, outputs, and custom parameters.

    On a Subprocess node (internal.38) the schema is enriched from the child process model
    named by the `pmUUID` input, and the two directions accept different names. An `inputs`
    entry may name only a child **parameter**, since that is all the platform can set at
    start. An `outputs` entry may name **any** variable the child declares, parameter or
    not — mapping back a value the child computed is the normal case — and its `saveInto`
    is the parent variable that receives it.

        Attributes:
            inputs (list[NodeInputOutput] | Unset): Inputs the node type itself declares (partial update on write). Every
                name GET /process-models/node-types/{type} lists as an input belongs here, matched by name — including required
                ones. Sending one in customInputs instead is refused: ACP names must be unique across custom and non-custom
                parameters.
            custom_inputs (list[NodeInputOutput] | Unset): Extra input ACPs added to this node, for names the node type does
                NOT declare (full replacement on write) — e.g. Script Task arguments, or values a task form reads via ac!. Each
                needs a name and type.
            outputs (list[NodeInputOutput] | Unset): Outputs the node type itself declares (partial update on write),
                matched by name. Set saveInto to wire one to a process variable.
            custom_outputs (list[NodeInputOutput] | Unset): Extra output expressions added to this node (full replacement on
                write). Each needs both expression and saveInto, and has no name.
    """

    inputs: list[NodeInputOutput] | Unset = UNSET
    custom_inputs: list[NodeInputOutput] | Unset = UNSET
    outputs: list[NodeInputOutput] | Unset = UNSET
    custom_outputs: list[NodeInputOutput] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        custom_inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.custom_inputs, Unset):
            custom_inputs = []
            for custom_inputs_item_data in self.custom_inputs:
                custom_inputs_item = custom_inputs_item_data.to_dict()
                custom_inputs.append(custom_inputs_item)

        outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.outputs, Unset):
            outputs = []
            for outputs_item_data in self.outputs:
                outputs_item = outputs_item_data.to_dict()
                outputs.append(outputs_item)

        custom_outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.custom_outputs, Unset):
            custom_outputs = []
            for custom_outputs_item_data in self.custom_outputs:
                custom_outputs_item = custom_outputs_item_data.to_dict()
                custom_outputs.append(custom_outputs_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if custom_inputs is not UNSET:
            field_dict["customInputs"] = custom_inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs
        if custom_outputs is not UNSET:
            field_dict["customOutputs"] = custom_outputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.node_input_output import NodeInputOutput  # noqa: PLC0415

        d = dict(src_dict)
        _inputs = d.pop("inputs", UNSET)
        inputs: list[NodeInputOutput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = NodeInputOutput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _custom_inputs = d.pop("customInputs", UNSET)
        custom_inputs: list[NodeInputOutput] | Unset = UNSET
        if _custom_inputs is not UNSET:
            custom_inputs = []
            for custom_inputs_item_data in _custom_inputs:
                custom_inputs_item = NodeInputOutput.from_dict(custom_inputs_item_data)

                custom_inputs.append(custom_inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[NodeInputOutput] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = NodeInputOutput.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        _custom_outputs = d.pop("customOutputs", UNSET)
        custom_outputs: list[NodeInputOutput] | Unset = UNSET
        if _custom_outputs is not UNSET:
            custom_outputs = []
            for custom_outputs_item_data in _custom_outputs:
                custom_outputs_item = NodeInputOutput.from_dict(custom_outputs_item_data)

                custom_outputs.append(custom_outputs_item)

        node_data = cls(
            inputs=inputs,
            custom_inputs=custom_inputs,
            outputs=outputs,
            custom_outputs=custom_outputs,
        )

        return node_data
