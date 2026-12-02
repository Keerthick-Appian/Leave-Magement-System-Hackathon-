from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.object_batch_item_status import ObjectBatchItemStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_batch_item_object import ObjectBatchItemObject
    from ..models.record_action import RecordAction
    from ..models.record_field import RecordField
    from ..models.record_view import RecordView
    from ..models.security_response import SecurityResponse
    from ..models.test_case import TestCase
    from ..models.user_filter import UserFilter


T = TypeVar("T", bound="ObjectBatchItem")


@_attrs_define
class ObjectBatchItem:
    """The outcome for one requested UUID. Exactly one of `object` or `message` is present, selected by `status`.

    Every remaining property is a *section* — extra per-object data requested through `includeSections`, carried beside
    `object` rather than inside it so the definition stays byte-identical to the single-object `GET`'s. Each has three
    distinguishable states and none of them is silence: the section present is authoritative and an empty array means
    the object genuinely has none; `<section>-error` present means the read failed and that data is unknown; both absent
    means either the section was not requested or this object's type does not have it. A client must not collapse the
    last two into "none" and store that as fact.

        Attributes:
            uuid (str): The requested UUID, echoed back. The key to match this item to a request. Example:
                _a-0000e5bd-0e0e-8000-4d53-01ef9001ef90_6844.
            status (ObjectBatchItemStatus): Whether this object was returned. Example: ok.
            object_type (str | Unset): The object's category, using the same values as `ObjectManifestEntry.objectType`.
                Absent on an error item when the type could not be determined — which is the usual case for an object that could
                not be found or resolved at all.
                 Example: EXPRESSION_RULE.
            object_ (ObjectBatchItemObject | Unset): The object's full definition when `status` is `ok`, otherwise absent.
                The shape depends on `objectType` and is identical to the body of the corresponding single-object `GET`
                (`ExpressionRule`, `Interface`, `Constant`, `Document`, `Folder`, `IntegrationDetail`, `ConnectedSystemDetail`,
                `ProcessModel`, `RecordType`, `Site`, `WebApi`, `Group`, `DataType`) — with the exception that designer URLs are
                omitted. Left as a free-form object rather than a `oneOf` so that a client can store or forward a definition of
                a type it does not model.
            message (str | Unset): Why this object could not be returned, when `status` is `error`, otherwise absent. Common
                causes: the object does not exist or the caller cannot view it; the object type has no definition endpoint; or
                rendering failed. An error here concerns one object only and says nothing about the rest of the chunk.
                 Example: Object not found or access denied.
            test_cases (list[TestCase] | Unset): The object's test cases, when `test-cases` was requested in
                `includeSections` and the read succeeded. Identical to the `testCases` array of `GET /{collection}/{uuid}/test-
                cases` for the object's current version, rendered through the same code path.

                Three states are distinguishable and none of them is silence. `test-cases` present is authoritative — an empty
                array means the object genuinely has none. `test-cases-error` present means the read failed and the object's
                test cases are unknown. Both absent means the object's *type* has no test cases (only expression rules and
                interfaces do). A client must not collapse the second or third into "no test cases" and store that as fact.
            test_cases_error (str | Unset): Why this object's test cases could not be read, when `test-cases` was requested
                and the read or the render failed. Mutually exclusive with `test-cases`. Present on an `ok` item as well as an
                `error` one: the definition can be returned when its test cases cannot.
                 Example: Test cases could not be read: the object's version log is not set.
            fields (list[RecordField] | Unset): A record type's fields in the *type-system* vocabulary, when `fields` was
                requested in `includeSections`. Identical to `GET /record-types/{uuid}/fields`, rendered through the same code
                path.

                This is not a duplicate of the definition's own `fields[]`. The two are different projections of the same fields
                and share only `uuid`: the definition speaks the write vocabulary (`fieldName`, `fieldType`, `sourceFieldName`),
                while this one carries `isCustomField`, `expression`, `calculationType` and `fieldMetaData` — a custom field's
                expression exists nowhere else, `isCustomField` decides which write route a field belongs to, and a slot's
                interface mapping is what a `…fields.title.ui.input` reference resolves through. A client that needs to round-
                trip a record type needs both.
            fields_error (str | Unset): Why this record type's fields could not be projected, when `fields` was requested
                and building it failed. Mutually exclusive with `fields`, and present on an `ok` item as well as an `error` one.
                 Example: Section could not be read: field configuration is not available.
            views (list[RecordView] | Unset): A record type's detail views, when `views` was requested in `includeSections`.
                Identical to `GET /record-types/{uuid}/views`, rendered through the same code path. Absent from the definition
                entirely, so this is the only place they appear.

                **Order is state.** Views are tabs, they have their own reorder endpoint, and this is the stored order — do not
                sort it.
            views_error (str | Unset): Why this record type's views could not be projected, when `views` was requested and
                building it failed. Mutually exclusive with `views`.
                 Example: Section could not be read: a stored view has no URL stub.
            actions (list[RecordAction] | Unset): A record type's list actions followed by its related actions, when
                `actions` was requested in `includeSections`. Identical to `GET /record-types/{uuid}/actions`, rendered through
                the same code path; `actionType` distinguishes the two kinds. Absent from the definition entirely.
            actions_error (str | Unset): Why this record type's actions could not be projected, when `actions` was requested
                and building it failed. Mutually exclusive with `actions`.
                 Example: Section could not be read: a related action has no target.
            user_filters (list[UserFilter] | Unset): A record type's user filters in stored filter order, when `user-
                filters` was requested in `includeSections`. Identical to `GET /record-types/{uuid}/user-filters`, rendered
                through the same code path. Absent from the definition entirely.
            user_filters_error (str | Unset): Why this record type's user filters could not be projected, when `user-
                filters` was requested and building it failed. Mutually exclusive with `user-filters`.
                 Example: Section could not be read: a facet has no field configuration.
            security (SecurityResponse | Unset):
            security_error (str | Unset): Why this object's security could not be read, when `security` was requested and
                the read failed. Mutually exclusive with `security`, and present on an `ok` item as well as an `error` one: the
                definition can be returned when its role map cannot.

                A failed read is never reported as a role map with roles missing, for the reason above — a client writing that
                back would revoke whatever the read dropped.
                 Example: Security could not be read: the object has no stored role map.
    """

    uuid: str
    status: ObjectBatchItemStatus
    object_type: str | Unset = UNSET
    object_: ObjectBatchItemObject | Unset = UNSET
    message: str | Unset = UNSET
    test_cases: list[TestCase] | Unset = UNSET
    test_cases_error: str | Unset = UNSET
    fields: list[RecordField] | Unset = UNSET
    fields_error: str | Unset = UNSET
    views: list[RecordView] | Unset = UNSET
    views_error: str | Unset = UNSET
    actions: list[RecordAction] | Unset = UNSET
    actions_error: str | Unset = UNSET
    user_filters: list[UserFilter] | Unset = UNSET
    user_filters_error: str | Unset = UNSET
    security: SecurityResponse | Unset = UNSET
    security_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        status = self.status.value

        object_type = self.object_type

        object_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.object_, Unset):
            object_ = self.object_.to_dict()

        message = self.message

        test_cases: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.test_cases, Unset):
            test_cases = []
            for test_cases_item_data in self.test_cases:
                test_cases_item = test_cases_item_data.to_dict()
                test_cases.append(test_cases_item)

        test_cases_error = self.test_cases_error

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        fields_error = self.fields_error

        views: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.views, Unset):
            views = []
            for views_item_data in self.views:
                views_item = views_item_data.to_dict()
                views.append(views_item)

        views_error = self.views_error

        actions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.actions, Unset):
            actions = []
            for actions_item_data in self.actions:
                actions_item = actions_item_data.to_dict()
                actions.append(actions_item)

        actions_error = self.actions_error

        user_filters: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.user_filters, Unset):
            user_filters = []
            for user_filters_item_data in self.user_filters:
                user_filters_item = user_filters_item_data.to_dict()
                user_filters.append(user_filters_item)

        user_filters_error = self.user_filters_error

        security: dict[str, Any] | Unset = UNSET
        if not isinstance(self.security, Unset):
            security = self.security.to_dict()

        security_error = self.security_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "status": status,
            }
        )
        if object_type is not UNSET:
            field_dict["objectType"] = object_type
        if object_ is not UNSET:
            field_dict["object"] = object_
        if message is not UNSET:
            field_dict["message"] = message
        if test_cases is not UNSET:
            field_dict["test-cases"] = test_cases
        if test_cases_error is not UNSET:
            field_dict["test-cases-error"] = test_cases_error
        if fields is not UNSET:
            field_dict["fields"] = fields
        if fields_error is not UNSET:
            field_dict["fields-error"] = fields_error
        if views is not UNSET:
            field_dict["views"] = views
        if views_error is not UNSET:
            field_dict["views-error"] = views_error
        if actions is not UNSET:
            field_dict["actions"] = actions
        if actions_error is not UNSET:
            field_dict["actions-error"] = actions_error
        if user_filters is not UNSET:
            field_dict["user-filters"] = user_filters
        if user_filters_error is not UNSET:
            field_dict["user-filters-error"] = user_filters_error
        if security is not UNSET:
            field_dict["security"] = security
        if security_error is not UNSET:
            field_dict["security-error"] = security_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_batch_item_object import ObjectBatchItemObject  # noqa: PLC0415
        from ..models.record_action import RecordAction  # noqa: PLC0415
        from ..models.record_field import RecordField  # noqa: PLC0415
        from ..models.record_view import RecordView  # noqa: PLC0415
        from ..models.security_response import SecurityResponse  # noqa: PLC0415
        from ..models.test_case import TestCase  # noqa: PLC0415
        from ..models.user_filter import UserFilter  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid")

        status = ObjectBatchItemStatus(d.pop("status"))

        object_type = d.pop("objectType", UNSET)

        _object_ = d.pop("object", UNSET)
        object_: ObjectBatchItemObject | Unset
        if isinstance(_object_, Unset):
            object_ = UNSET
        else:
            object_ = ObjectBatchItemObject.from_dict(_object_)

        message = d.pop("message", UNSET)

        _test_cases = d.pop("test-cases", UNSET)
        test_cases: list[TestCase] | Unset = UNSET
        if _test_cases is not UNSET:
            test_cases = []
            for test_cases_item_data in _test_cases:
                test_cases_item = TestCase.from_dict(test_cases_item_data)

                test_cases.append(test_cases_item)

        test_cases_error = d.pop("test-cases-error", UNSET)

        _fields = d.pop("fields", UNSET)
        fields: list[RecordField] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = RecordField.from_dict(fields_item_data)

                fields.append(fields_item)

        fields_error = d.pop("fields-error", UNSET)

        _views = d.pop("views", UNSET)
        views: list[RecordView] | Unset = UNSET
        if _views is not UNSET:
            views = []
            for views_item_data in _views:
                views_item = RecordView.from_dict(views_item_data)

                views.append(views_item)

        views_error = d.pop("views-error", UNSET)

        _actions = d.pop("actions", UNSET)
        actions: list[RecordAction] | Unset = UNSET
        if _actions is not UNSET:
            actions = []
            for actions_item_data in _actions:
                actions_item = RecordAction.from_dict(actions_item_data)

                actions.append(actions_item)

        actions_error = d.pop("actions-error", UNSET)

        _user_filters = d.pop("user-filters", UNSET)
        user_filters: list[UserFilter] | Unset = UNSET
        if _user_filters is not UNSET:
            user_filters = []
            for user_filters_item_data in _user_filters:
                user_filters_item = UserFilter.from_dict(user_filters_item_data)

                user_filters.append(user_filters_item)

        user_filters_error = d.pop("user-filters-error", UNSET)

        _security = d.pop("security", UNSET)
        security: SecurityResponse | Unset
        if isinstance(_security, Unset):
            security = UNSET
        else:
            security = SecurityResponse.from_dict(_security)

        security_error = d.pop("security-error", UNSET)

        object_batch_item = cls(
            uuid=uuid,
            status=status,
            object_type=object_type,
            object_=object_,
            message=message,
            test_cases=test_cases,
            test_cases_error=test_cases_error,
            fields=fields,
            fields_error=fields_error,
            views=views,
            views_error=views_error,
            actions=actions,
            actions_error=actions_error,
            user_filters=user_filters,
            user_filters_error=user_filters_error,
            security=security,
            security_error=security_error,
        )

        object_batch_item.additional_properties = d
        return object_batch_item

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
