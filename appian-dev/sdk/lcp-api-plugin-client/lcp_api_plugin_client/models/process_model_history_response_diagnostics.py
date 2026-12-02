from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.process_model_history_response_diagnostics_locations import (
        ProcessModelHistoryResponseDiagnosticsLocations,
    )
    from ..models.process_model_history_response_diagnostics_process_ids_considered import (
        ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered,
    )


T = TypeVar("T", bound="ProcessModelHistoryResponseDiagnostics")


@_attrs_define
class ProcessModelHistoryResponseDiagnostics:
    """
    Attributes:
        row_count (int | Unset): Number of rows returned
        partial_count (int | Unset): How many of them the engine recorded as diffs and this endpoint folded
        fold_error_count (int | Unset): How many rows carry a `foldError`. Non-zero means the stream is incomplete.
        render_error_count (int | Unset): How many rows carry a `renderError`
        expression_error_count (int | Unset): How many rows carry an `expressionError`. Non-zero does not make the
            stream incomplete — those rows still have a `value` — it means that many values cannot be replayed from this
            reading.
        unknown_dom_keys (list[str] | Unset): The distinct `pp!`/`tp!` keys this build does not recognise. Non-empty
            means the server is newer than the plugin, and is a prompt to rebuild rather than an error.
        read_timed_out (bool | Unset): The engine gave up mid-stream. The rows returned are a prefix of the history, not
            all of it — a truncated history is not a short one.
        error_count (int | Unset): Errors the engine's own reader counted while streaming
        duration_ms (int | Unset): Server-side duration of the whole read
        recording_disabled (bool | Unset): The process's history cannot be read. **Three different situations set this**
            — history switched off for the process, a Kafka offset recovery in progress, and a history not yet written
            through to Kafka — and `pendingInAuditLog` separates the last from the first two. Treat it as "cannot grade this
            run", never as "this run did nothing".
        history_location (str | Unset): Which engine holds the history, as the platform names it Example: KAFKA_HISTORY.
        pending_in_audit_log (bool | Unset): The history is still being written. Re-reading later will return more rows;
            this is the one `recordingDisabled` cause that resolves on its own.
        viewable (bool | Unset): Whether the platform considers this history viewable at all
        location_error (str | Unset): Present when the location could not be read, which loses the ability to tell an
            empty history from a disabled one but not the rows themselves.
        subprocesses (bool | Unset): Whether the read followed into subprocesses
        process_ids_considered (ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered | Unset): The model's
            processes the engine reported in each history store, as a hint only. Both lists are gathered for one store each,
            `KAFKA_HISTORY` and `K_HISTORY`, so a process mid-migration appears in neither and two empty lists do **not**
            prove the model has no history. `locations` is the authoritative answer.
        locations (ProcessModelHistoryResponseDiagnosticsLocations | Unset): Per-process location and recording status,
            keyed by process id as a string. Reported per process because one disabled process among ten readable ones makes
            the response partly ungradeable, and a single flag over the set would either hide that or condemn the nine.
    """

    row_count: int | Unset = UNSET
    partial_count: int | Unset = UNSET
    fold_error_count: int | Unset = UNSET
    render_error_count: int | Unset = UNSET
    expression_error_count: int | Unset = UNSET
    unknown_dom_keys: list[str] | Unset = UNSET
    read_timed_out: bool | Unset = UNSET
    error_count: int | Unset = UNSET
    duration_ms: int | Unset = UNSET
    recording_disabled: bool | Unset = UNSET
    history_location: str | Unset = UNSET
    pending_in_audit_log: bool | Unset = UNSET
    viewable: bool | Unset = UNSET
    location_error: str | Unset = UNSET
    subprocesses: bool | Unset = UNSET
    process_ids_considered: ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered | Unset = UNSET
    locations: ProcessModelHistoryResponseDiagnosticsLocations | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        row_count = self.row_count

        partial_count = self.partial_count

        fold_error_count = self.fold_error_count

        render_error_count = self.render_error_count

        expression_error_count = self.expression_error_count

        unknown_dom_keys: list[str] | Unset = UNSET
        if not isinstance(self.unknown_dom_keys, Unset):
            unknown_dom_keys = self.unknown_dom_keys

        read_timed_out = self.read_timed_out

        error_count = self.error_count

        duration_ms = self.duration_ms

        recording_disabled = self.recording_disabled

        history_location = self.history_location

        pending_in_audit_log = self.pending_in_audit_log

        viewable = self.viewable

        location_error = self.location_error

        subprocesses = self.subprocesses

        process_ids_considered: dict[str, Any] | Unset = UNSET
        if not isinstance(self.process_ids_considered, Unset):
            process_ids_considered = self.process_ids_considered.to_dict()

        locations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.locations, Unset):
            locations = self.locations.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if row_count is not UNSET:
            field_dict["rowCount"] = row_count
        if partial_count is not UNSET:
            field_dict["partialCount"] = partial_count
        if fold_error_count is not UNSET:
            field_dict["foldErrorCount"] = fold_error_count
        if render_error_count is not UNSET:
            field_dict["renderErrorCount"] = render_error_count
        if expression_error_count is not UNSET:
            field_dict["expressionErrorCount"] = expression_error_count
        if unknown_dom_keys is not UNSET:
            field_dict["unknownDomKeys"] = unknown_dom_keys
        if read_timed_out is not UNSET:
            field_dict["readTimedOut"] = read_timed_out
        if error_count is not UNSET:
            field_dict["errorCount"] = error_count
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if recording_disabled is not UNSET:
            field_dict["recordingDisabled"] = recording_disabled
        if history_location is not UNSET:
            field_dict["historyLocation"] = history_location
        if pending_in_audit_log is not UNSET:
            field_dict["pendingInAuditLog"] = pending_in_audit_log
        if viewable is not UNSET:
            field_dict["viewable"] = viewable
        if location_error is not UNSET:
            field_dict["locationError"] = location_error
        if subprocesses is not UNSET:
            field_dict["subprocesses"] = subprocesses
        if process_ids_considered is not UNSET:
            field_dict["processIdsConsidered"] = process_ids_considered
        if locations is not UNSET:
            field_dict["locations"] = locations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.process_model_history_response_diagnostics_locations import (
            ProcessModelHistoryResponseDiagnosticsLocations,  # noqa: PLC0415
        )
        from ..models.process_model_history_response_diagnostics_process_ids_considered import (
            ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered,  # noqa: PLC0415
        )

        d = dict(src_dict)
        row_count = d.pop("rowCount", UNSET)

        partial_count = d.pop("partialCount", UNSET)

        fold_error_count = d.pop("foldErrorCount", UNSET)

        render_error_count = d.pop("renderErrorCount", UNSET)

        expression_error_count = d.pop("expressionErrorCount", UNSET)

        unknown_dom_keys = cast(list[str], d.pop("unknownDomKeys", UNSET))

        read_timed_out = d.pop("readTimedOut", UNSET)

        error_count = d.pop("errorCount", UNSET)

        duration_ms = d.pop("durationMs", UNSET)

        recording_disabled = d.pop("recordingDisabled", UNSET)

        history_location = d.pop("historyLocation", UNSET)

        pending_in_audit_log = d.pop("pendingInAuditLog", UNSET)

        viewable = d.pop("viewable", UNSET)

        location_error = d.pop("locationError", UNSET)

        subprocesses = d.pop("subprocesses", UNSET)

        _process_ids_considered = d.pop("processIdsConsidered", UNSET)
        process_ids_considered: ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered | Unset
        if isinstance(_process_ids_considered, Unset):
            process_ids_considered = UNSET
        else:
            process_ids_considered = ProcessModelHistoryResponseDiagnosticsProcessIdsConsidered.from_dict(
                _process_ids_considered
            )

        _locations = d.pop("locations", UNSET)
        locations: ProcessModelHistoryResponseDiagnosticsLocations | Unset
        if isinstance(_locations, Unset):
            locations = UNSET
        else:
            locations = ProcessModelHistoryResponseDiagnosticsLocations.from_dict(_locations)

        process_model_history_response_diagnostics = cls(
            row_count=row_count,
            partial_count=partial_count,
            fold_error_count=fold_error_count,
            render_error_count=render_error_count,
            expression_error_count=expression_error_count,
            unknown_dom_keys=unknown_dom_keys,
            read_timed_out=read_timed_out,
            error_count=error_count,
            duration_ms=duration_ms,
            recording_disabled=recording_disabled,
            history_location=history_location,
            pending_in_audit_log=pending_in_audit_log,
            viewable=viewable,
            location_error=location_error,
            subprocesses=subprocesses,
            process_ids_considered=process_ids_considered,
            locations=locations,
        )

        process_model_history_response_diagnostics.additional_properties = d
        return process_model_history_response_diagnostics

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
