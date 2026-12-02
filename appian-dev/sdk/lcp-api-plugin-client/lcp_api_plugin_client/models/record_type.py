from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_type_source_type import RecordTypeSourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_security_rule import RecordSecurityRule
    from ..models.record_type_field_detail import RecordTypeFieldDetail
    from ..models.record_type_relationship_detail import RecordTypeRelationshipDetail
    from ..models.record_type_search_config import RecordTypeSearchConfig
    from ..models.record_type_search_summary import RecordTypeSearchSummary
    from ..models.rest_metadata import RestMetadata


T = TypeVar("T", bound="RecordType")


@_attrs_define
class RecordType:
    """Comprehensive record type metadata

    Attributes:
        uuid (str | Unset): The universally unique identifier of the record type Example: abc-123-def-456.
        name (str | Unset): The display name of the record type Example: Customer.
        description (str | Unset): A text description of the record type's purpose Example: Customer records.
        plural_name (str | Unset): The plural form of the record type name Example: Customers.
        url_stub (str | Unset): Read-only. The short token that addresses this record type in a URL, minted by the
            server and unique across the environment. A related action's link carries it as `recordTypeStub`, so a caller
            that renders record links needs it. Neither the create nor the update request accepts one.
             Example: Ge92ig.
        type_reference (str | Unset): Type reference string for this record type, usable as the `type` field when
            creating expression rule inputs, interface inputs, or process model variables. Format:
            {urn:com:appian:recordtype:datatype}<uuid>. Absent if the type reference cannot be resolved.
             Example: {urn:com:appian:recordtype:datatype}abc-123-def-456.
        source_type (RecordTypeSourceType | Unset): The type of data source backing this record type. Absent if the
            source cannot be determined. Example: DATABASE.
        table_name (str | Unset): Database table name. Only present for DATABASE-backed record types. Example: customer.
        data_source_name (str | Unset): The data source the table is in — a JNDI-style key, from `GET /data-sources`.
            Only present for DATABASE-backed record types. Example: jdbc/Appian.
        schema (str | Unset): Database schema name. Only present when explicitly set. Example: public.
        fields (list[RecordTypeFieldDetail] | None | Unset): All source and custom fields defined on this record type,
            in the record type's own declared order — which is persisted, and is the order a query with no projection
            returns its columns in. Source fields come in the source table's column order and custom fields follow in the
            order they were created. Every projection of this list (this route, `/record-types/{uuid}/fields`, and the batch
            route's `fields` section) reports the same order.
        relationships (list[RecordTypeRelationshipDetail] | Unset): Relationships to other record types
        has_record_events (bool | Unset): Whether this record type has record events configured Example: False.
        security_rules (list[RecordSecurityRule] | Unset): Record-level security rules in evaluation order (first match
            wins); absent if none configured
        security_expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
            (parse + eval). Invalid expressions are rejected with HTTP 400.
        title_expression (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass validation
            (parse + eval). Invalid expressions are rejected with HTTP 400.
        hide_record_header (bool | Unset): Whether the default record header is hidden on record views. Read from the
            first configured record view's header config; absent when the record type has no record views.
        hide_news_view (bool | Unset): Whether the News view tab is hidden on this record type
        hide_related_actions_view (bool | Unset): Whether the Related Actions view tab is hidden on this record type
        search_configuration (RecordTypeSearchConfig | Unset): A record type's search configuration: which of its field
            values a search box matches, and what the box says before anybody types.

            Read-only — no create or update request accepts one. It is reported because it is the only place the answer
            lives: the fields a typed term is matched against are not the record list's or the grid's columns, so a caller
            rendering a search box cannot derive them.
        is_synced (bool | Unset): Read-only. Whether this record type's data is replicated into the sync store.

            A different axis from `sourceType`, which says where the rows come from — a table, Snowflake, a process — and
            nothing about whether they are replicated. The two are read from different fields of the record type and neither
            implies the other.

            **Absent is not false.** Absent means this plugin could not read the state; false means the server says the data
            is not synced. A caller that treats the two alike inverts every check that reads this key, and those checks are
            the ones that decide whether a component renders and whether a write is allowed to land.
        is_data_fabric (bool | Unset): Read-only. Whether this is a data fabric record type at all — synced, or the
            unsynced kind.

            Implied by `isSynced`, so `isSynced: true` with `isDataFabric: false` is not a state that exists. Both are
            reported rather than collapsed into one because nine of the platform's own rules read them under these two
            names, and the distinction between "synced" and "data fabric but unsynced" is load-bearing: `a!kpiField` and the
            write gate accept the first and refuse the second.

            Absent is not false, for the reason given on `isSynced`.
        can_use_field_references (bool | Unset): Read-only. Whether this record type has been updated to support field
            references — one bit of its enabled-features mask, and the third of the three checks
            `a!getRecordTypeReferenceWithValidations` runs over a record-backed component's `data`.

            Absent is not false, for the reason given on `isSynced`.
        list_columns (list[str] | Unset): Field UUIDs representing which fields appear as columns in the record list
            grid, in display order.

            A projection of `listViewTemplateExpr`, not a separate configuration: the UUIDs are read out of that
            expression's text, and it is reported under its own key because it is the form create and update accept.

            It is a PARTIAL reading, and reliably so. A column is seen here only if its LABEL is that field's `displayName`
            reference — the form Appian Designer's column picker and this API's own writer emit. A column labelled with
            typed text is a real column that this array does not name: measured over one environment's 169 grid record
            lists, 104 reported an empty `listColumns` while every one of them did configure columns. So an empty array is
            not a record list without columns, and the count here is a floor, not a total. `listViewTemplateExpr` is the
            complete account.
             Example: ['field-uuid-1', 'field-uuid-2'].
        list_view_template_expr (str | Unset): An Appian SAIL expression. Validated on create/update via two-pass
            validation (parse + eval). Invalid expressions are rejected with HTTP 400.
        search_config (RecordTypeSearchSummary | Unset): The search box settings of a record type's record list, reduced
            to whether each was customized — what the design quality checks need. Reported as RecordType.searchConfig. Its
            own schema rather than inline so that a generated client does not name the inline object RecordTypeSearchConfig,
            which is the schema behind RecordType.searchConfiguration.
        is_system (bool | Unset): Whether this is a system record type built in to the Appian platform. System record
            types use default configurations that should not be flagged by quality checks. GET-only.
        version_id (str | Unset): Version ID for optimistic concurrency control. Include in PUT/DELETE requests to
            prevent stale writes.
        field_rest (RestMetadata | Unset): Response metadata including the Designer URL for this object. Present on get,
            create, and update responses for design objects.
        field_warnings (list[str] | Unset): Optional array of warning messages from the server. Present when the
            operation succeeded but produced non-blocking advisory feedback (e.g. listColumns configured on a record type
            with no summary view). Absent when there are no warnings.
             Example: ['List columns are defined but this record type has no summary view. Record links will not work until
            the record type has a summary view.'].
    """

    uuid: str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    plural_name: str | Unset = UNSET
    url_stub: str | Unset = UNSET
    type_reference: str | Unset = UNSET
    source_type: RecordTypeSourceType | Unset = UNSET
    table_name: str | Unset = UNSET
    data_source_name: str | Unset = UNSET
    schema: str | Unset = UNSET
    fields: list[RecordTypeFieldDetail] | None | Unset = UNSET
    relationships: list[RecordTypeRelationshipDetail] | Unset = UNSET
    has_record_events: bool | Unset = UNSET
    security_rules: list[RecordSecurityRule] | Unset = UNSET
    security_expression: str | Unset = UNSET
    title_expression: str | Unset = UNSET
    hide_record_header: bool | Unset = UNSET
    hide_news_view: bool | Unset = UNSET
    hide_related_actions_view: bool | Unset = UNSET
    search_configuration: RecordTypeSearchConfig | Unset = UNSET
    is_synced: bool | Unset = UNSET
    is_data_fabric: bool | Unset = UNSET
    can_use_field_references: bool | Unset = UNSET
    list_columns: list[str] | Unset = UNSET
    list_view_template_expr: str | Unset = UNSET
    search_config: RecordTypeSearchSummary | Unset = UNSET
    is_system: bool | Unset = UNSET
    version_id: str | Unset = UNSET
    field_rest: RestMetadata | Unset = UNSET
    field_warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = self.uuid

        name = self.name

        description = self.description

        plural_name = self.plural_name

        url_stub = self.url_stub

        type_reference = self.type_reference

        source_type: str | Unset = UNSET
        if not isinstance(self.source_type, Unset):
            source_type = self.source_type.value

        table_name = self.table_name

        data_source_name = self.data_source_name

        schema = self.schema

        fields: list[dict[str, Any]] | None | Unset
        if isinstance(self.fields, Unset):
            fields = UNSET
        elif isinstance(self.fields, list):
            fields = []
            for fields_type_0_item_data in self.fields:
                fields_type_0_item = fields_type_0_item_data.to_dict()
                fields.append(fields_type_0_item)

        else:
            fields = self.fields

        relationships: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.relationships, Unset):
            relationships = []
            for relationships_item_data in self.relationships:
                relationships_item = relationships_item_data.to_dict()
                relationships.append(relationships_item)

        has_record_events = self.has_record_events

        security_rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.security_rules, Unset):
            security_rules = []
            for security_rules_item_data in self.security_rules:
                security_rules_item = security_rules_item_data.to_dict()
                security_rules.append(security_rules_item)

        security_expression = self.security_expression

        title_expression = self.title_expression

        hide_record_header = self.hide_record_header

        hide_news_view = self.hide_news_view

        hide_related_actions_view = self.hide_related_actions_view

        search_configuration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_configuration, Unset):
            search_configuration = self.search_configuration.to_dict()

        is_synced = self.is_synced

        is_data_fabric = self.is_data_fabric

        can_use_field_references = self.can_use_field_references

        list_columns: list[str] | Unset = UNSET
        if not isinstance(self.list_columns, Unset):
            list_columns = self.list_columns

        list_view_template_expr = self.list_view_template_expr

        search_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.search_config, Unset):
            search_config = self.search_config.to_dict()

        is_system = self.is_system

        version_id = self.version_id

        field_rest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_rest, Unset):
            field_rest = self.field_rest.to_dict()

        field_warnings: list[str] | Unset = UNSET
        if not isinstance(self.field_warnings, Unset):
            field_warnings = self.field_warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if uuid is not UNSET:
            field_dict["uuid"] = uuid
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if plural_name is not UNSET:
            field_dict["pluralName"] = plural_name
        if url_stub is not UNSET:
            field_dict["urlStub"] = url_stub
        if type_reference is not UNSET:
            field_dict["typeReference"] = type_reference
        if source_type is not UNSET:
            field_dict["sourceType"] = source_type
        if table_name is not UNSET:
            field_dict["tableName"] = table_name
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if schema is not UNSET:
            field_dict["schema"] = schema
        if fields is not UNSET:
            field_dict["fields"] = fields
        if relationships is not UNSET:
            field_dict["relationships"] = relationships
        if has_record_events is not UNSET:
            field_dict["hasRecordEvents"] = has_record_events
        if security_rules is not UNSET:
            field_dict["securityRules"] = security_rules
        if security_expression is not UNSET:
            field_dict["securityExpression"] = security_expression
        if title_expression is not UNSET:
            field_dict["titleExpression"] = title_expression
        if hide_record_header is not UNSET:
            field_dict["hideRecordHeader"] = hide_record_header
        if hide_news_view is not UNSET:
            field_dict["hideNewsView"] = hide_news_view
        if hide_related_actions_view is not UNSET:
            field_dict["hideRelatedActionsView"] = hide_related_actions_view
        if search_configuration is not UNSET:
            field_dict["searchConfiguration"] = search_configuration
        if is_synced is not UNSET:
            field_dict["isSynced"] = is_synced
        if is_data_fabric is not UNSET:
            field_dict["isDataFabric"] = is_data_fabric
        if can_use_field_references is not UNSET:
            field_dict["canUseFieldReferences"] = can_use_field_references
        if list_columns is not UNSET:
            field_dict["listColumns"] = list_columns
        if list_view_template_expr is not UNSET:
            field_dict["listViewTemplateExpr"] = list_view_template_expr
        if search_config is not UNSET:
            field_dict["searchConfig"] = search_config
        if is_system is not UNSET:
            field_dict["isSystem"] = is_system
        if version_id is not UNSET:
            field_dict["versionId"] = version_id
        if field_rest is not UNSET:
            field_dict["_rest"] = field_rest
        if field_warnings is not UNSET:
            field_dict["_warnings"] = field_warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_security_rule import RecordSecurityRule  # noqa: PLC0415
        from ..models.record_type_field_detail import RecordTypeFieldDetail  # noqa: PLC0415
        from ..models.record_type_relationship_detail import RecordTypeRelationshipDetail  # noqa: PLC0415
        from ..models.record_type_search_config import RecordTypeSearchConfig  # noqa: PLC0415
        from ..models.record_type_search_summary import RecordTypeSearchSummary  # noqa: PLC0415
        from ..models.rest_metadata import RestMetadata  # noqa: PLC0415

        d = dict(src_dict)
        uuid = d.pop("uuid", UNSET)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        plural_name = d.pop("pluralName", UNSET)

        url_stub = d.pop("urlStub", UNSET)

        type_reference = d.pop("typeReference", UNSET)

        _source_type = d.pop("sourceType", UNSET)
        source_type: RecordTypeSourceType | Unset
        if isinstance(_source_type, Unset):
            source_type = UNSET
        else:
            source_type = RecordTypeSourceType(_source_type)

        table_name = d.pop("tableName", UNSET)

        data_source_name = d.pop("dataSourceName", UNSET)

        schema = d.pop("schema", UNSET)

        def _parse_fields(data: object) -> list[RecordTypeFieldDetail] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fields_type_0 = []
                _fields_type_0 = data
                for fields_type_0_item_data in _fields_type_0:
                    fields_type_0_item = RecordTypeFieldDetail.from_dict(fields_type_0_item_data)

                    fields_type_0.append(fields_type_0_item)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecordTypeFieldDetail] | None | Unset, data)

        fields = _parse_fields(d.pop("fields", UNSET))

        _relationships = d.pop("relationships", UNSET)
        relationships: list[RecordTypeRelationshipDetail] | Unset = UNSET
        if _relationships is not UNSET:
            relationships = []
            for relationships_item_data in _relationships:
                relationships_item = RecordTypeRelationshipDetail.from_dict(relationships_item_data)

                relationships.append(relationships_item)

        has_record_events = d.pop("hasRecordEvents", UNSET)

        _security_rules = d.pop("securityRules", UNSET)
        security_rules: list[RecordSecurityRule] | Unset = UNSET
        if _security_rules is not UNSET:
            security_rules = []
            for security_rules_item_data in _security_rules:
                security_rules_item = RecordSecurityRule.from_dict(security_rules_item_data)

                security_rules.append(security_rules_item)

        security_expression = d.pop("securityExpression", UNSET)

        title_expression = d.pop("titleExpression", UNSET)

        hide_record_header = d.pop("hideRecordHeader", UNSET)

        hide_news_view = d.pop("hideNewsView", UNSET)

        hide_related_actions_view = d.pop("hideRelatedActionsView", UNSET)

        _search_configuration = d.pop("searchConfiguration", UNSET)
        search_configuration: RecordTypeSearchConfig | Unset
        if isinstance(_search_configuration, Unset):
            search_configuration = UNSET
        else:
            search_configuration = RecordTypeSearchConfig.from_dict(_search_configuration)

        is_synced = d.pop("isSynced", UNSET)

        is_data_fabric = d.pop("isDataFabric", UNSET)

        can_use_field_references = d.pop("canUseFieldReferences", UNSET)

        list_columns = cast(list[str], d.pop("listColumns", UNSET))

        list_view_template_expr = d.pop("listViewTemplateExpr", UNSET)

        _search_config = d.pop("searchConfig", UNSET)
        search_config: RecordTypeSearchSummary | Unset
        if isinstance(_search_config, Unset):
            search_config = UNSET
        else:
            search_config = RecordTypeSearchSummary.from_dict(_search_config)

        is_system = d.pop("isSystem", UNSET)

        version_id = d.pop("versionId", UNSET)

        _field_rest = d.pop("_rest", UNSET)
        field_rest: RestMetadata | Unset
        if isinstance(_field_rest, Unset):
            field_rest = UNSET
        else:
            field_rest = RestMetadata.from_dict(_field_rest)

        field_warnings = cast(list[str], d.pop("_warnings", UNSET))

        record_type = cls(
            uuid=uuid,
            name=name,
            description=description,
            plural_name=plural_name,
            url_stub=url_stub,
            type_reference=type_reference,
            source_type=source_type,
            table_name=table_name,
            data_source_name=data_source_name,
            schema=schema,
            fields=fields,
            relationships=relationships,
            has_record_events=has_record_events,
            security_rules=security_rules,
            security_expression=security_expression,
            title_expression=title_expression,
            hide_record_header=hide_record_header,
            hide_news_view=hide_news_view,
            hide_related_actions_view=hide_related_actions_view,
            search_configuration=search_configuration,
            is_synced=is_synced,
            is_data_fabric=is_data_fabric,
            can_use_field_references=can_use_field_references,
            list_columns=list_columns,
            list_view_template_expr=list_view_template_expr,
            search_config=search_config,
            is_system=is_system,
            version_id=version_id,
            field_rest=field_rest,
            field_warnings=field_warnings,
        )

        record_type.additional_properties = d
        return record_type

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
