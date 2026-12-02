"""Shared Pydantic models for MCP tool parameter schemas.

These models replace the generic ``JsonListOfDicts`` type annotations on tool
parameters that accept typed inputs or process model variables.  Each field
carries a ``Field(description=...)`` so the JSON schema exposed to agents
documents every attribute individually.
"""

import re
from typing import Annotated, Any, Literal

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, model_validator

from . import _coerce_json_str_to_dict


class StrictModel(BaseModel):
    """Base for every write model here: a key this API does not have is refused by name.

    Pydantic's default is to drop an unrecognised key silently, which turns a
    mis-keyed object into a write that applies the fields it recognised and discards
    the rest. The failure that motivated this is a whole response arriving re-keyed to
    snake_case (see BUG-nullable-enum-key-flip.md): every field of it is unrecognised,
    so a "successful" write would set none of them — including the read-only flags the
    server uses to refuse a write it cannot make faithfully. ``forbid`` makes that a
    validation error naming the offending key, which an agent can act on.

    The cost is that a response echoed back unchanged must not carry a key no write
    model declares. Where a read reports something it does not accept back, the field
    is declared here with ``exclude=True`` — accepted for the echo's sake, and left out
    of the request exactly as before. ``test_write_models_accept_their_read_shape``
    holds that set complete against the spec.
    """

    model_config = ConfigDict(extra="forbid")


_UUID_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)

_TYPE_DESCRIPTION = (
    "Appian type. Built-in types by name: Text, Number (Integer), Number (Decimal), "
    "Boolean, Date, Time, Date and Time, User, Group, Document, Folder, Encrypted Text, "
    "Map, Password, SafeURI. For Custom Data Types (CDTs): use the typeReference from "
    "getCustomDataType, e.g. '{urn:com:appian:types:MyApp}TypeName'. "
    "For developer-defined types (e.g. record types): use the "
    "typeReference string from getRecordType. Other Appian types are also supported."
)


class ProcessModelVariableInput(StrictModel):
    """Schema for a process model variable supplied by the agent."""

    name: str = Field(description="Variable name")
    type: str = Field(description=_TYPE_DESCRIPTION)
    isParameter: bool | None = Field(
        default=None,
        description="Expose as a process parameter (visible to callers like record actions, subprocesses, and start forms)",
    )
    isRequired: bool | None = Field(default=None, description="Whether this parameter is required")
    multiple: bool | None = Field(
        default=None,
        description="Whether this variable holds a list of values. Defaults to false.",
    )
    value: str | None = Field(
        default=None,
        description=(
            "Optional default-value expression, evaluated when the process is initiated. "
            'Provide without a leading "=" (e.g. "now()" or "rule!blankCase()"). '
            "For a plain literal use initialValue instead — they are two different "
            "platform fields and a variable may carry both."
        ),
    )
    initialValue: Any | None = Field(
        default=None,
        description=(
            "Optional stored literal value, as JSON (a number, string, boolean, list or "
            "map) of the variable's declared type — not an expression. This is what a "
            "designer sets by typing into the Value column, and it is a separate field "
            "from value above: a variable may carry a literal and an expression at once. "
            "Omit it to leave the slot empty. Worth setting because a variable holding a "
            "value writes a row into the process's start block and an empty one writes "
            "none: in three exported customer applications every Number (Integer) "
            "variable stored one."
        ),
    )
    isHidden: bool | None = Field(
        default=None,
        description=(
            "Keep this variable out of the process's audit history and out of analytics. "
            "Defaults to false. Not a display setting: a hidden variable still holds its "
            "value, but the process records no history row for it — neither its "
            "start-block declaration nor any write a node performs — so a run's history "
            "will not show it changing. Set it only to reproduce an existing model; read "
            "it before concluding that a variable a process clearly set was never set."
        ),
    )


class TypedInput(StrictModel):
    """Schema for an expression rule or interface input supplied by the agent."""

    name: str = Field(description="Input name")
    type: str = Field(description=_TYPE_DESCRIPTION)
    multiple: bool | None = Field(
        default=None,
        description="Whether this input accepts a list. Defaults to false.",
    )
    description: str | None = Field(default=None, description="Optional description of this input")


class TestInput(StrictModel):
    """Schema for test input values used during validation."""

    name: str = Field(description="Input parameter name (must match an input in the 'inputs' array)")
    value: str = Field(
        description=(
            "SAIL expression representing the test value — it is evaluated, not treated as "
            "a literal, so text needs embedded quotes: '\"text\"', '123', 'true()', "
            "'date(2026, 3, 20)'"
        )
    )
    type: str | None = Field(
        default=None,
        description="Appian type name (optional, inferred from inputs if not provided)",
    )


class DataStoreEntityInput(StrictModel):
    """One entity of a data store: a Custom Data Type mapped onto a table."""

    typeReference: str = Field(
        description=(
            "Qualified name of the Custom Data Type to map, e.g. "
            "'{urn:com:appian:types:MyApp}OrderItem'. Copy it verbatim from a "
            "listCustomDataTypes, getCustomDataType or createCustomDataType response; "
            "the numeric type id is a per-version pointer and is not accepted. One data "
            "store may not map the same type twice."
        )
    )
    name: str | None = Field(
        default=None,
        description=(
            "Entity name, which is what an expression uses to address the mapping. "
            "Defaults to the Custom Data Type's own name. Two entities in one store may "
            "not share a name."
        ),
    )
    uuid: str | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. The entity's own uuid, as getDataStore reports it. Accepted so a "
            "store's entities can be sent straight back — updateDataStore takes the "
            "complete list, so echoing the read is the documented way to keep an existing "
            "entity — and dropped from the request: an entity is addressed by its type."
        ),
    )
    typeId: int | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. The Custom Data Type's numeric id at the time of the read, which "
            "getDataStore reports alongside typeReference. Accepted for the same echo and "
            "dropped from the request: the id is a per-version pointer that a CDT write "
            "rotates, so typeReference is what identifies the type."
        ),
    )


class GroupMemberReference(StrictModel):
    """Reference to a group member for add/remove operations."""

    type: str = Field(description="Member type: 'user' or 'group'")
    id: str = Field(description="Username for users, group UUID for groups")


class PackageObjectReference(StrictModel):
    """Reference to a design object being added to or removed from a package.

    Removal matches on the (uuid, type) pair, not the UUID alone, so ``type`` is
    required on remove as well as add.
    """

    uuid: str = Field(description="Design object UUID")
    type: str = Field(
        description=(
            "Design object type. One of: RECORD_TYPE, INTERFACE, EXPRESSION_RULE, "
            "PROCESS_MODEL, SITE, PORTAL, CONSTANT, DATA_TYPE, GROUP, WEB_API, "
            "CONNECTED_SYSTEM, INTEGRATION, FOLDER, DOCUMENT, DATA_STORE, DECISION. "
            "Case-insensitive."
        )
    )


class RoleAssignment(StrictModel):
    """One role's assignments for object security.

    Omitting a side leaves it as it is; passing an empty list clears it. So a role
    naming only groupUuids does not disturb the object's direct user grants.
    """

    roleName: Annotated[
        str,
        Field(description="Use getObjectSecurity to see valid roles for the object type."),
    ]
    groupUuids: Annotated[
        list[str] | None,
        Field(
            description=(
                "UUIDs of the groups to hold this role. Omit to leave the role's groups "
                "unchanged; pass [] to remove all of them."
            )
        ),
    ] = None
    userNames: Annotated[
        list[str] | None,
        Field(
            description=(
                "Usernames to hold this role directly, as distinct from through a group. "
                "Omit to leave the role's direct user grants unchanged; pass [] to revoke "
                "them all, which is the only way to remove one."
            )
        ),
    ] = None
    inheritedGroupUuids: list[str] | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. Group UUIDs that hold this role through the parent chain, as "
            "getObjectSecurity reports them. Accepted so its output can be sent straight "
            "back, and dropped from the request: inheritance is a property of the parent, "
            "not something this role assignment can set."
        ),
    )
    inheritedUserNames: list[str] | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. Usernames that hold this role through the parent chain, on the same "
            "terms as inheritedGroupUuids."
        ),
    )


class FacetOptionInput(StrictModel):
    """Bucket option for LIST_OF_VALUES user filters."""

    labelExpression: str = Field(
        description="Display label for this option. Bare text is auto-quoted as a SAIL string literal."
    )
    operator: str = Field(description="EQUALS (=), NOT_EQUALS (<>), or BETWEEN")
    value: str | None = Field(
        default=None,
        description="Expression for the filter value. Used by EQUALS and NOT_EQUALS operators.",
    )
    lowerLimitExpression: str | None = Field(default=None, description="Lower bound expression for BETWEEN operator")
    upperLimitExpression: str | None = Field(default=None, description="Upper bound expression for BETWEEN operator")


class RecordFieldInput(StrictModel):
    """Field definition for a record type."""

    fieldName: str
    fieldType: str = Field(
        description=(
            "The field data type. Valid values: TEXT, NUMBER, INTEGER, DECIMAL, "
            "DATE, DATETIME, BOOLEAN, USER, GROUP, DOCUMENT, EXTRA_LONG_TEXT. "
            "There is no TIME: these fields become real table columns and Appian's data "
            "modeling layer has no time-of-day type. Use DATETIME, or TEXT for a free-form "
            "string."
        )
    )
    sourceFieldName: str | None = Field(
        default=None,
        description="Backing store field/column name (defaults to snake_case of fieldName)",
    )
    displayName: str | None = None
    description: str | None = None
    isPrimaryKey: bool | None = None
    isUnique: bool | None = None
    length: int | None = Field(default=None, description="Column length for TEXT fields (0 = default)")


class SourceFieldMappingInput(StrictModel):
    """How one existing database column maps to one record field.

    Used by createRecordType with createTable=False, where the entries are the columns
    to map, and by changeRecordTypeSource, where they override how an already-mapped
    field is matched. A record field name never has to equal its column name:
    sourceFieldName always names the real column, fieldName names the record field
    that reads it.
    """

    sourceFieldName: str = Field(
        description=(
            "The database column, matched case-insensitively. A column the table does not "
            "have is an error listing the ones it does. See listDatabaseTableColumns."
        )
    )
    fieldName: str | None = Field(
        default=None,
        description=(
            "The record field name (defaults to the column name in camelCase). On a source "
            "change, this names the EXISTING field to move onto this column."
        ),
    )
    displayName: str | None = Field(
        default=None,
        description="The field's label (defaults to the column name in Title Case)",
    )
    description: str | None = Field(
        default=None,
        description="Field description explaining the field's purpose",
    )
    type: str | None = Field(
        default=None,
        description=(
            "Read the column as this Appian type instead of the recommended one. Only a type "
            "the column reports as interchangeable is accepted — listDatabaseTableColumns "
            "reports both. Valid values: TEXT, NUMBER, INTEGER, DECIMAL, DATE, DATETIME, "
            "BOOLEAN, USER, GROUP, DOCUMENT, EXTRA_LONG_TEXT."
        ),
    )
    include: bool | None = Field(
        default=None,
        description=(
            "changeRecordTypeSource only: set to False to stop a target column being added as "
            "a new field. A column an existing field would have matched cannot be left out — "
            "that would drop the field. Not accepted by createRecordType, where fieldMappings "
            "is the list of columns to map, so a column you do not want is one you leave out."
        ),
    )


class RelationshipInput(StrictModel):
    """Relationship definition using field names as placeholders for UUIDs."""

    relationshipName: str = Field(description="Display name for the relationship")
    sourceFieldName: str = Field(description="Field name on THIS record type (resolved to UUID from creation response)")
    targetRecordTypeUuid: str = Field(description="UUID of the target record type (must already exist)")
    targetFieldName: str = Field(
        default="id",
        description="Field name on the TARGET record type to join to (default: 'id')",
    )
    relationshipType: str = Field(
        default="MANY_TO_ONE",
        description="ONE_TO_MANY | MANY_TO_ONE | ONE_TO_ONE",
    )


SitePageType = Literal[
    "INTERFACE",
    "RECORD_LIST",
    "ACTION",
    "TEMPO_REPORT",
    "TASK_REPORT",
    "DATA_FABRIC_INSIGHTS",
    "PHQ_DASHBOARD",
    "PAGE_GROUP",
]
"""The writable page kinds.

The platform's vocabulary for a page target is ``UiObjectType``, which has exactly
seven members; ``PAGE_GROUP`` is the eighth kind here because a group targets nothing
and holds children instead. ``UNKNOWN`` is deliberately absent: it is how a GET reports
a target kind this build has no name for, and the server refuses it on write.

``RECORD_LIST`` and ``ACTION`` are the platform's ``RECORD_TYPE`` and ``PROCESS_MODAL``
under the names this API shipped with.
"""

_TARGETLESS_PAGE_TYPES = ("PAGE_GROUP", "DATA_FABRIC_INSIGHTS")

_PAGE_TYPE_DESCRIPTION = (
    "Page type. INTERFACE (default) displays an interface object. "
    "RECORD_LIST displays a record type's configured record list. "
    "ACTION displays a process model's start form, which the model must have. "
    "TEMPO_REPORT and TASK_REPORT display a report (see getTempoReport — the two are "
    "one stored object distinguished by a flag). "
    "PHQ_DASHBOARD displays a Process HQ dashboard. "
    "DATA_FABRIC_INSIGHTS displays a Data Fabric Insights home page: it targets "
    "nothing, so pass dfiConfig instead of targetUuid. "
    "PAGE_GROUP targets nothing either — it is a tab holding child pages, and needs "
    "an iconId, which is how the platform recognises a group."
)

_TARGET_UUID_DESCRIPTION = (
    "UUID of the target design object for this page. "
    "For INTERFACE pages, pass an interface UUID. "
    "For RECORD_LIST pages, pass a record type UUID. "
    "For ACTION pages, pass a process model UUID. "
    "For TEMPO_REPORT and TASK_REPORT pages, pass a report UUID. "
    "For PHQ_DASHBOARD pages, pass a dashboard UUID. "
    "Must be omitted for DATA_FABRIC_INSIGHTS and PAGE_GROUP pages, which target "
    "nothing."
)


class DfiConfigInput(StrictModel):
    """What a DATA_FABRIC_INSIGHTS page shows.

    The one page kind with no ``targetUuid``, so this config is the whole of its
    configuration and a page of that kind without one is refused.
    """

    contextType: Literal["FULL", "FILTERED"] = Field(
        description=(
            "FULL puts every record type the viewer can see in scope. FILTERED limits "
            "it to the record types named by contextRecordTypeUuids."
        )
    )
    contextRecordTypeUuids: list[str] | None = Field(
        default=None,
        description=(
            "The record types in scope. Required when contextType is FILTERED; "
            "empty when it is FULL."
        ),
    )

    @model_validator(mode="after")
    def _filtered_needs_record_types(self) -> "DfiConfigInput":
        if self.contextType == "FILTERED" and not self.contextRecordTypeUuids:
            raise ValueError(
                "contextType FILTERED requires at least one record type in "
                "contextRecordTypeUuids. Use FULL for every record type."
            )
        return self


def _page_shape_errors(page, *, new: bool) -> list[str]:
    """What is wrong with a page entry, in the server's own terms.

    ``new`` is False for an updateSite entry carrying a uuid, which merges onto a stored
    page: there, an absent field keeps its current value, so nothing is *missing* and
    only the contradictions are checkable here.
    """
    errors: list[str] = []
    if page.name and page.titleExpr:
        errors.append(
            "A page has one title. Send name for a static title or titleExpr for an "
            "expression title, not both."
        )
    # An omitted type is INTERFACE on a new page, and on an existing one keeps whatever
    # the page already is — which this side cannot see, so only an explicit type is
    # checked against the target.
    page_type = page.type or ("INTERFACE" if new else None)
    if page_type in _TARGETLESS_PAGE_TYPES and page.targetUuid:
        errors.append(
            f"{page_type} pages do not target an object"
            + (
                "; a group holds children instead."
                if page_type == "PAGE_GROUP"
                else "; configure it with dfiConfig instead."
            )
        )
    if page.children and page_type not in (None, "PAGE_GROUP"):
        errors.append(
            "Only a PAGE_GROUP holds children. Set type to PAGE_GROUP, or remove "
            "children."
        )
    if not new:
        return errors

    missing = []
    if not page.name and not page.titleExpr:
        missing.append("name")
    if page_type not in _TARGETLESS_PAGE_TYPES and not page.targetUuid:
        missing.append("targetUuid")
    if missing:
        errors.append("requires " + " and ".join(missing) + ".")
    if page_type == "PAGE_GROUP" and not page.iconId:
        errors.append(
            "A PAGE_GROUP requires an iconId: a group is recognised by having no "
            "target and an icon."
        )
    if page_type == "DATA_FABRIC_INSIGHTS" and not page.dfiConfig:
        errors.append(
            "A DATA_FABRIC_INSIGHTS page requires dfiConfig: it names no target "
            "object, so the config is the whole of what the page shows."
        )
    return errors


class SitePageInput(StrictModel):
    """Page definition for a new site's page.

    Used by createSite, where every page is new. Page UUIDs are assigned by the
    server, so there is no ``uuid`` field here — see ``SitePageUpdateInput`` for
    the updateSite form, which merges onto an existing page by uuid.

    ``name`` and ``targetUuid`` are declared optional because two page kinds target
    nothing and a page's title may be an expression instead of a name; which
    combination a given ``type`` needs is enforced by the validator, so the refusal can
    name the kind rather than a missing key.
    """

    name: str | None = Field(
        default=None,
        description=(
            "Static display name of the page. Give this or titleExpr, not both."
        ),
    )
    titleExpr: str | None = Field(
        default=None,
        description=(
            "SAIL expression producing the page's title, for a title that varies. A "
            "page's title is one stored column, so this and name are alternatives: a "
            "page titled by an expression reads back with an empty name and its "
            "expression here."
        ),
    )
    targetUuid: str | None = Field(default=None, description=_TARGET_UUID_DESCRIPTION)
    type: SitePageType | None = Field(
        default=None, description=_PAGE_TYPE_DESCRIPTION
    )
    children: list["SitePageInput"] | None = Field(
        default=None,
        description=(
            "Child pages, for a PAGE_GROUP only. A group is a tab that opens onto its "
            "children rather than a page of its own."
        ),
    )
    dfiConfig: DfiConfigInput | None = Field(
        default=None,
        description=(
            "Configuration for a DATA_FABRIC_INSIGHTS page, which is required there "
            "and meaningless on any other kind."
        ),
    )
    targetTypeQname: str | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. The raw platform QName of the page's target kind, reported so "
            "that a page whose type reads back as UNKNOWN still says what it points "
            "at. Accepted here only so a GET can be echoed back unchanged."
        ),
    )
    description: str | None = None
    webAddressIdentifier: str | None = Field(
        default=None,
        description=("The page's URL stub, which becomes part of its web address. Leave unset to have one generated."),
    )
    iconId: str | None = Field(
        default=None,
        description=(
            "Icon for the page tab, as a Font Awesome icon ID. Common values: "
            "f015 (home), f03a (list), f080 (analytics), f013 (settings), "
            "f0c0 (users), f073 (calendar), f07b (files), f002 (search), "
            "f01c (inbox), f05a (info), f0f3 (notifications), f041 (map), "
            "f155 (finance), f1da (history). Other Font Awesome IDs are accepted."
        ),
    )
    visibilityExpr: str | None = Field(
        default=None,
        description=(
            "SAIL expression controlling page visibility, "
            "e.g. 'if(isUserMemberOfGroup(...), true, false)'. "
            "Defaults to always visible."
        ),
    )

    @model_validator(mode="after")
    def _check_page_shape(self) -> "SitePageInput":
        errors = _page_shape_errors(self, new=True)
        if errors:
            raise ValueError(
                f"A page of type {self.type or 'INTERFACE'} " + " ".join(errors)
            )
        return self


class SitePageUpdateInput(SitePageInput):
    """Page entry for updateSite, where every field is optional.

    A page is matched to an existing page by ``uuid`` and merged, so passing only
    ``uuid`` keeps that page exactly as it is — name, target, URL stub, icon,
    description and visibility all preserved. Set only the fields you want to
    change. Omit ``uuid`` to add a new page, which then needs ``name`` and
    ``targetUuid``.
    """

    uuid: str | None = Field(
        default=None,
        description=(
            "The page to update, taken from getSite. Fields you leave unset keep "
            "their current values. Must be a uuid that already exists on this "
            "site — do not invent one. Omit it to add a new page."
        ),
    )
    name: str | None = Field(
        default=None,
        description=(
            "Static display name of the page. Leave unset to keep the page's current "
            "title. Required when adding a new page, unless you give titleExpr "
            "instead. A page whose title is an expression reads back with an empty "
            "name — do not send that empty name back, or the expression is replaced "
            "by an empty static title."
        ),
    )
    targetUuid: str | None = Field(
        default=None,
        description=(
            _TARGET_UUID_DESCRIPTION
            + " Leave unset to keep the page's current target. Required when adding a "
            "new page of a kind that targets something."
        ),
    )
    children: list["SitePageUpdateInput"] | None = Field(
        default=None,
        description=(
            "Child pages of a PAGE_GROUP. Leave unset to keep the group's current "
            "children; passing the key replaces the whole set, and each child follows "
            "the same uuid-merge rule as a top-level page."
        ),
    )
    webAddressIdentifier: str | None = Field(
        default=None,
        description=(
            "The page's URL stub. Leave unset to keep the page's current stub — "
            "page URLs are user-visible and may be bookmarked, so only set this "
            "when deliberately changing the page's address. Left unset on a new "
            "page, a stub is generated. Two pages cannot share a stub."
        ),
    )
    iconId: str | None = Field(
        default=None,
        description=(
            "Icon for the page tab, as a Font Awesome icon ID. Leave unset to keep "
            "the page's current icon. Common values: f015 (home), f03a (list), "
            "f080 (analytics), f013 (settings), f0c0 (users), f073 (calendar), "
            "f07b (files), f002 (search), f01c (inbox), f05a (info), "
            "f0f3 (notifications), f041 (map), f155 (finance), f1da (history). "
            "Other Font Awesome IDs are accepted, which is what lets a page "
            "configured in the designer round-trip unchanged."
        ),
    )
    visibilityExpr: str | None = Field(
        default=None,
        description=(
            "SAIL expression controlling page visibility, "
            "e.g. 'if(isUserMemberOfGroup(...), true, false)'. "
            "Leave unset to keep the page's current value."
        ),
    )

    # Overrides the base class's validator by name, so a merge entry is checked as a
    # merge rather than twice — once as a merge and once as a new page.
    @model_validator(mode="after")
    def _check_page_shape(self) -> "SitePageUpdateInput":
        if self.uuid is not None and not _UUID_RE.match(self.uuid):
            # An invented id would otherwise be sent to the server, which rejects
            # it; failing here says so in terms the caller can act on.
            raise ValueError(
                f"uuid {self.uuid!r} is not a valid UUID. Pass a page uuid from "
                "getSite, or omit uuid to add a new page."
            )
        new = self.uuid is None
        errors = _page_shape_errors(self, new=new)
        if errors:
            raise ValueError(
                ("A new page (no uuid) " if new else f"Page {self.uuid} ")
                + " ".join(errors)
                + (
                    " To update an existing page instead, pass its uuid."
                    if new
                    else ""
                )
            )
        return self


class PortalPageInput(StrictModel):
    """Page definition for a new portal's page.

    Used by createPortal, where every page is new. Page UUIDs are assigned by the
    server, so there is no ``uuid`` field here — see ``PortalPageUpdateInput`` for
    the updatePortal form, which merges onto an existing page by uuid.

    A portal page always displays an interface, so there is no ``type`` field as
    there is for a site page.
    """

    name: str
    targetUuid: str = Field(description="UUID of the interface this page displays.")
    description: str | None = None
    webAddressIdentifier: str | None = Field(
        default=None,
        description=(
            "The page's URL stub, which becomes part of its public web address. Leave unset to have one generated."
        ),
    )
    iconId: str | None = Field(
        default=None,
        description=(
            "Icon for the page tab, as a Font Awesome icon ID. Common values: "
            "f015 (home), f03a (list), f080 (analytics), f013 (settings), "
            "f0c0 (users), f073 (calendar), f07b (files), f002 (search), "
            "f01c (inbox), f05a (info), f0f3 (notifications), f041 (map), "
            "f155 (finance), f1da (history). Other Font Awesome IDs are accepted."
        ),
    )
    width: Literal["NARROW", "STANDARD", "WIDE", "FULL"] | None = Field(
        default=None,
        description="Page content width. Defaults to STANDARD.",
    )
    visibilityExpr: str | None = Field(
        default=None,
        description=(
            "SAIL expression controlling page visibility. A portal page takes a "
            "bare boolean expression, not a site's '=true' form — e.g. "
            "'if(isUserMemberOfGroup(...), true, false)'. Defaults to always "
            "visible."
        ),
    )


class PortalPageUpdateInput(PortalPageInput):
    """Page entry for updatePortal, where every field is optional.

    A page is matched to an existing page by ``uuid`` and merged, so passing only
    ``uuid`` keeps that page exactly as it is — name, target, URL stub, icon,
    width, description and visibility all preserved. Set only the fields you want
    to change. Omit ``uuid`` to add a new page, which then needs ``name`` and
    ``targetUuid``.
    """

    uuid: str | None = Field(
        default=None,
        description=(
            "The page to update, taken from getPortal. Fields you leave unset keep "
            "their current values. Must be a uuid that already exists on this "
            "portal — do not invent one. Omit it to add a new page."
        ),
    )
    name: str | None = Field(
        default=None,
        description=(
            "Display name of the page. Leave unset to keep the page's current name. Required when adding a new page."
        ),
    )
    targetUuid: str | None = Field(
        default=None,
        description=(
            "UUID of the interface this page displays. Leave unset to keep the "
            "page's current target. Required when adding a new page."
        ),
    )
    webAddressIdentifier: str | None = Field(
        default=None,
        description=(
            "The page's URL stub. Leave unset to keep the page's current stub — "
            "page URLs are part of a published portal's public address and may be "
            "bookmarked, so only set this when deliberately changing the page's "
            "address. Left unset on a new page, a stub is generated. Two pages "
            "cannot share a stub."
        ),
    )
    iconId: str | None = Field(
        default=None,
        description=(
            "Icon for the page tab, as a Font Awesome icon ID. Leave unset to keep "
            "the page's current icon. Common values: f015 (home), f03a (list), "
            "f080 (analytics), f013 (settings), f0c0 (users), f073 (calendar), "
            "f07b (files), f002 (search), f01c (inbox), f05a (info), "
            "f0f3 (notifications), f041 (map), f155 (finance), f1da (history). "
            "Other Font Awesome IDs are accepted, which is what lets a page "
            "configured in the designer round-trip unchanged."
        ),
    )
    width: Literal["NARROW", "STANDARD", "WIDE", "FULL"] | None = Field(
        default=None,
        description="Page content width. Leave unset to keep the page's current width.",
    )
    visibilityExpr: str | None = Field(
        default=None,
        description=(
            "SAIL expression controlling page visibility (a bare boolean "
            "expression, not a site's '=true' form). Leave unset to keep the "
            "page's current value."
        ),
    )

    @model_validator(mode="after")
    def _check_uuid_and_new_page_fields(self) -> "PortalPageUpdateInput":
        if self.uuid is None:
            missing = [f for f, v in (("name", self.name), ("targetUuid", self.targetUuid)) if not v]
            if missing:
                raise ValueError(
                    f"A new page (no uuid) requires {' and '.join(missing)}. "
                    "To update an existing page instead, pass its uuid."
                )
        elif not _UUID_RE.match(self.uuid):
            # An invented id would otherwise be sent to the server, which rejects
            # it; failing here says so in terms the caller can act on.
            raise ValueError(
                f"uuid {self.uuid!r} is not a valid UUID. Pass a page uuid from "
                "getPortal, or omit uuid to add a new page."
            )
        return self


class RuleInputItem(StrictModel):
    """Maps an interface input to a process variable."""

    name: str
    typeQName: str = Field(
        description=("Type qualified name in Appian format, e.g. '{urn:com:appian:recordtype:datatype}UUID'")
    )
    value: str = Field(description="Mapping expression, typically a process variable reference, e.g. 'pv!order'")


class InterfaceInfoInput(StrictModel):
    """Start form interface details for automatic form expression generation."""

    name: str
    uuid: str
    ruleInputs: list[RuleInputItem] | None = None


# ── Process model node models ────────────────────────────────────────────


class FormConfigInput(StrictModel):
    """Form configuration for attended nodes (Forms tab) or process start forms."""

    interfaceUuid: str = Field(description="Interface UUID")
    inputMap: dict[str, str] | None = Field(
        default=None,
        description=(
            "Maps interface inputs to their data sources. Keys are interface input"
            " names (without ri! prefix). Values are PV names (without pv! prefix)"
            " for start forms, or ACP names (without ac! prefix) from customInputs"
            " for task forms. Existing configurations may use expressions (prefixed"
            " with =) as values — preserve these when editing, but prefer ACPs when"
            " creating new nodes."
        ),
    )


class NodeInputParam(StrictModel):
    """An input parameter on a node (schema-defined or custom)."""

    name: str = Field(description="Input name from getProcessModelNodeTypeSchema")
    type: str | None = Field(
        default=None,
        description=(
            "Type of a CUSTOM input only — a schema-defined input's type is fixed by"
            " the node type and cannot be changed, so declaring a different one is"
            " refused with a 400 rather than silently ignored; omit it, or send the"
            " type getProcessModelNodeTypeSchema reports. Either a primitive name (TEXT,"
            " BOOLEAN, INTEGER, DECIMAL, DATE, DATETIME) or, for a record type, the"
            " typeReference getRecordType returns, used verbatim:"
            " {urn:com:appian:recordtype:datatype}<record-type-uuid> — nothing before"
            " the brace and no record type name after the UUID. 'recordType!{uuid}Name'"
            " is an expression reference to a record type, not the name of a type, and"
            " is not accepted here. If omitted, the custom input has no declared type."
        ),
    )
    expression: str | None = Field(default=None, description="SAIL expression")
    value: str | int | float | bool | None = Field(default=None, description="Literal value")
    saveInto: str | None = Field(
        default=None,
        description=(
            "PV to save into, e.g. pv!result. For record-typed PVs, target a specific"
            " field with the UUID-qualified reference:"
            " myVar['recordType!{uuid}Name.fields.{fieldUuid}fieldName']"
        ),
    )
    required: bool | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. Whether the node type declares this input as required — a read"
            " reports it on every input. Accepted so a node can be sent back unchanged,"
            " and dropped from the request: the node type decides it, not the caller."
        ),
    )


class NodeOutputParam(StrictModel):
    """An output parameter on a node."""

    name: str | None = Field(default=None, description="Output name from schema (absent for customOutputs)")
    expression: str | None = Field(default=None, description="Expression to evaluate (for customOutputs)")
    saveInto: str | None = Field(
        default=None,
        description=(
            "PV to save into, e.g. pv!result. For record-typed PVs, target a specific"
            " field with the UUID-qualified reference:"
            " myVar['recordType!{uuid}Name.fields.{fieldUuid}fieldName']"
        ),
    )
    # A read reports outputs and inputs through one schema, so an echoed output can carry
    # either of these. Both come from the node type, so neither is writable.
    type: str | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. The output's type, as the node type declares it. Accepted so a"
            " node can be sent back unchanged, and dropped from the request."
        ),
    )
    required: bool | None = Field(
        default=None,
        exclude=True,
        description=("Read-only. Accepted so a node can be sent back unchanged, and dropped from the request."),
    )


class NodeDataInput(StrictModel):
    """Data/Setup tab configuration for activity and event nodes.
    Do NOT use ac! references in downstream nodes — ac! is scoped to the node it belongs to."""

    inputs: list[NodeInputParam] | None = Field(
        default=None,
        description=(
            "Inputs the node type itself declares. Every name"
            " getProcessModelNodeTypeSchema lists under inputs belongs here, matched by"
            " name — including required ones like Records on a Write Records node. Do"
            " not put them in customInputs: parameter names must be unique across"
            " custom and non-custom parameters, so a duplicate is refused."
        ),
    )
    outputs: list[NodeOutputParam] | None = Field(
        default=None,
        description=(
            "Outputs the node type itself declares, matched by name against"
            " getProcessModelNodeTypeSchema. Set saveInto to wire one to a PV."
        ),
    )
    customInputs: list[NodeInputParam] | None = Field(
        default=None,
        description=(
            "Extra input parameters you are adding to this node, for names the node type"
            " does NOT declare — e.g. arguments to a Script Task, or values a task form"
            " reads via ac!. Give each a name and type. If"
            " getProcessModelNodeTypeSchema already lists the name, use inputs instead."
        ),
    )
    customOutputs: list[NodeOutputParam] | None = Field(
        default=None,
        description=(
            "Extra output expressions you are adding to this node, each needing both"
            " expression and saveInto. These have no name — to wire an output the node"
            " type declares, use outputs."
        ),
    )


class GatewayConditionInput(StrictModel):
    """A condition rule on an XOR or OR gateway."""

    expression: str = Field(description="SAIL boolean expression")
    targetNodeId: int = Field(description="Target node ID when condition is true")
    label: str | None = None


class NodeDecisionInput(StrictModel):
    """Decision tab configuration for XOR and OR gateways."""

    conditions: list[GatewayConditionInput] = Field(
        description="Ordered conditions evaluated top-to-bottom, first match wins"
    )
    defaultPath: int = Field(description="Target node ID when no condition matches")


class NodeAssignmentInput(StrictModel):
    """Assignment tab configuration for activity nodes.

    Specify exactly one of: assignTo (expression), assignToUsers (direct users), or assignToGroups (direct groups).
    Omit all to leave the node unassigned.
    """

    attended: bool | None = Field(
        default=None,
        description="true=user task, false=system executes. Required for ATTENDED_OR_UNATTENDED node types.",
    )
    assignTo: str | None = Field(
        default=None,
        description="SAIL expression for assignee(s), e.g. pp!initiator. Mutually exclusive with assignToUsers/assignToGroups.",
    )
    assignToUsers: list[str] | None = Field(
        default=None,
        description="Direct user assignment by username(s). Mutually exclusive with assignTo/assignToGroups.",
    )
    assignToGroups: list[str] | None = Field(
        default=None,
        description="Direct group assignment by group UUID(s). Mutually exclusive with assignTo/assignToUsers.",
    )
    reassignPrivileges: str | None = Field(
        default=None,
        description="NONE, REJECT_ONLY, REASSIGN_WITHIN_POOL, or REASSIGN_TO_ANY (default)",
    )
    runAs: str | None = Field(
        default=None,
        description="INITIATOR (default) or DESIGNER, for unattended nodes",
    )
    overrideLane: bool | None = Field(default=None, description="Override swimlane assignment")


class ProcessModelConnectionInput(StrictModel):
    """An outgoing connection (flow/arrow) from a node to a target node."""

    targetNodeId: int = Field(
        description="ID of the node this connection points to. Must already exist in the process model."
    )
    activityChained: bool = Field(
        description=(
            "Whether the flow is activity-chained. When true, on form submit the engine follows this "
            "connection and runs the next node synchronously while the user waits (as if part of a wizard) "
            "until the process ends, a non-chained connection is reached, or another attended node is "
            "encountered. If that node is assigned to the same user, they are taken there from the form "
            "they submitted. Required: decide explicitly for every connection (most flows are false)."
        )
    )
    overridesAssignment: bool = Field(
        default=False,
        description=(
            "When chained, whether to override the next attended activity's assignment so it is shown to "
            "the current user. Only meaningful when activityChained is true."
        ),
    )
    synchronizeData: bool = Field(
        default=False,
        description="Whether to synchronize process variables across this flow.",
    )
    label: str | None = Field(
        default=None, description="Optional flow label shown on the connection."
    )
    fromAnchor: int | None = Field(
        default=None,
        description=(
            "The face of this node the flow leaves from: 0 top, 1 right, 2 bottom, 3 left, "
            "4 exception. Omit to let Appian pick the pair of faces from the two nodes' "
            "coordinates. Set it when two flows out of one node would otherwise be drawn on top "
            "of each other — a gateway branch that skips ahead to the end event is the usual "
            "case, and pinning it to the top face routes it over the model instead of along the "
            "same line as its sibling. Note that 0 is the top face and not an absence: an "
            "unanchored flow is one straight line between the two node centres."
        ),
    )
    toAnchor: int | None = Field(
        default=None,
        description=(
            "The face of the target node the flow arrives at, same encoding as fromAnchor. "
            "Independent of it: one end can be pinned and the other left to Appian."
        ),
    )


class NodeMultipleInstanceInput(StrictModel):
    """Multiple Node Instances ("Other" tab) — loops one node over a collection.

    The node is spawned once per instance, either one after another (parallel=False) or all
    at once (parallel=True). This is a property of the node, independent of its Data, Forms
    and Assignment tabs.
    """

    instances: str = Field(
        description=(
            "How the instance count is determined, and how 'value' is read: "
            "FIXED_COUNT (value is the count), "
            "PROCESS_VARIABLE_VALUE (value names an integer PV holding the count), "
            "PROCESS_VARIABLE_ITEM_COUNT (value names a multiple-valued PV; one instance per item), "
            "ASSIGNEE_COUNT (one instance per assignee; attended nodes only, value must be omitted), "
            "EXPRESSION (value is an expression returning the count)."
        )
    )
    value: str | None = Field(
        default=None,
        description=(
            "The instance count, read under the meaning 'instances' gives it. Required for every "
            "type except ASSIGNEE_COUNT, which refuses it. A PV name is stored bare (the pv! "
            "spelling is accepted); an expression is written without a leading '='; a FIXED_COUNT "
            "must be a whole number greater than 0."
        ),
    )
    onlyNewItems: bool | None = Field(
        default=None,
        description=(
            "Spawn only for items added since the last spawn. Only meaningful with "
            "PROCESS_VARIABLE_ITEM_COUNT. Default false."
        ),
    )
    parallel: bool | None = Field(
        default=None,
        description="true=spawn every instance at once, false=one after another. Default false.",
    )
    continueOn: str | None = Field(
        default=None,
        description=(
            "When the flow leaves this node; parallel execution only. "
            "EACH_INSTANCE (next node runs once per instance), "
            "FIRST_INSTANCE (as soon as any instance finishes), "
            "ALL_INSTANCES (once every instance has finished), "
            "EXPRESSION (once continueExpression-many instances have finished). "
            "Defaults to EACH_INSTANCE when parallel is true."
        ),
    )
    continueExpression: str | None = Field(
        default=None,
        description=(
            "How many instances must finish before the flow moves on, as an expression "
            "returning a whole number, e.g. 'count(pv!items) - 1'. Required by, and used "
            "only with, continueOn=EXPRESSION. Written without a leading '='. This is a "
            "count, not a predicate: Appian evaluates it once when the node spawns, so it "
            "runs before any instance has and can only read pv!/pp!/ac! bindings. A result "
            "below 1 or above the total instance count fails the instance at runtime."
        ),
    )
    allowBatching: bool | None = Field(
        default=None,
        description=(
            "Run spawned instances in batches. Appian applies this only to a subprocess node "
            "with continueOn=ALL_INSTANCES that also deletes completed instances, so elsewhere "
            "it is stored but has no runtime effect. Default false."
        ),
    )


class EventPropertyMappingInput(StrictModel):
    """One property mapping on a Send Message event — a row of the message's data."""

    name: str = Field(
        description=(
            "The property name. DestinationPMUUID, DestinationPMID, DestinationProcessID and "
            "DestinationEventPersistentID are Appian's own and carry the destination; any other "
            "name is a message property of your choosing, and must begin with a letter and "
            "contain only letters, digits and underscores."
        )
    )
    type: str | None = Field(
        default=None,
        description=(
            "The Appian type of the value, in the vocabulary node inputs use, with a ' (List)' "
            "suffix for a multiple-value property — 'Text', 'Text (List)', "
            "'Process Model (List)', 'Number (Integer)'. Required for a property of your own; "
            "optional for one of the standard mappings, whose type the API already knows."
        ),
    )
    value: Any | None = Field(
        default=None,
        description=(
            "A literal value; a list type takes an array. A reference type such as Process Model "
            "takes the object's UUID, as a node input does."
        ),
    )
    expression: str | None = Field(
        default=None,
        description=(
            "An expression evaluated when the event fires, used instead of 'value' — sending "
            "both is refused. Written and read without a leading '='."
        ),
    )


class NodeEventProducerInput(StrictModel):
    """One event producer on a node — an event it fires as flow reaches it."""

    type: str = Field(
        description=(
            "SEND_MESSAGE (publishes a message, addressed and carried by mappings) or "
            "TERMINATE (stops every active flow in the process; it has no configuration, so "
            "topic, body and mappings must be omitted)."
        )
    )
    name: str | None = Field(
        default=None,
        description=(
            "The event's label. Optional. Event names are one namespace across the whole process "
            "model — triggers, producers and escalation timers all share it — so omitting this "
            "gets the name the designer would generate: 'Send Message_1' or 'Terminate "
            "Process_1', or the first index no other event in the model is using. A name you "
            "pass is stored as sent, duplicate or not, exactly as the designer allows."
        ),
    )
    persistentId: str | None = Field(
        default=None,
        description=(
            "The event's stable identifier, which is how a Receive Message event names it as a "
            "destination. Assigned by Appian when omitted."
        ),
    )
    topic: str | None = Field(
        default=None,
        description=(
            "SEND_MESSAGE — the destination channel. Defaults to 'Process', which is what a "
            "process-to-process message uses."
        ),
    )
    body: str | None = Field(
        default=None,
        description="SEND_MESSAGE — the message body; usually empty for process-to-process.",
    )
    mappings: list[EventPropertyMappingInput] | None = Field(
        default=None,
        description=(
            "SEND_MESSAGE — the message's typed data, including its destination. Required, "
            "since that is where the destination lives.\n\n"
            "Appian's validator is specific about addressing: one of DestinationPMUUID, "
            "DestinationPMID or DestinationEventPersistentID must carry a non-empty value, or "
            "DestinationProcessID a value or an expression. An expression on one of the other "
            "three satisfies half of Appian's check and fails the other, so a model addressed "
            "only that way saves and then refuses to publish; this API refuses it up front.\n\n"
            "Give a process-model destination once, as its UUID, under either DestinationPMUUID "
            "or DestinationPMID: both mappings are written and the numeric ids resolved from the "
            "UUIDs. Appian discards both lists if they are not the same LENGTH, but never "
            "compares their entries — the designer itself writes ids into DestinationPMID beside "
            "a row of nulls in DestinationPMUUID — so send both only at equal length, and an "
            "equal-length pair is stored exactly as sent.\n\n"
            "A process model is not the destination the designer recommends: put a "
            "receive-message event trigger on the target's start node and address that via "
            "DestinationEventPersistentID. Starting a process by Send Message Event is "
            "deprecated in the modeler and slated for removal (messaging a running process from "
            "an escalation is not). Both are writable here; prefer the receive trigger.\n\n"
            "The nine mappings the designer writes on every Send Message event (JMSType, "
            "EventType, OriginProcessID, OriginProcessModelID, UserName and the four "
            "destination keys) are seeded on write and need not be sent; a mapping sent under "
            "one of those names overrides the seeded one, and any other name is added."
        ),
    )


class EscalationRecipientInput(StrictModel):
    """One recipient of a Reassign or Notify escalation."""

    type: str = Field(
        description=(
            "USER (value is a username or user UUID), "
            "GROUP (value is a group UUID), "
            "EXPRESSION (value is a SAIL expression returning users/groups, without a leading '='). "
            "FUNCTION and ACTOR are echo-only: reported on read, and accepted on write only "
            "when the whole escalation is sent back exactly as it was read."
        )
    )
    value: str = Field(description="The recipient, read under the meaning 'type' gives it.")


class NodeEscalationInput(StrictModel):
    """One escalation on a node — a timed action that fires while an attended node waits."""

    type: str = Field(
        description=(
            "REASSIGN (moves the task to recipients), "
            "NOTIFY (sends message/subject to recipients), "
            "PRIORITY (changes the task priority via typeOfChange + priority), "
            "EVENT_PRODUCER (fires the event in eventProducer instead of a built-in action)."
        )
    )
    name: str | None = Field(
        default=None,
        description=(
            "The escalation's label (its timer trigger's name). Optional; omit it and you get the "
            "designer's generated name, 'escalation_timer_1', 'escalation_timer_2' and so on — "
            "the first index no other event in the model is using, since an event name is one "
            "namespace across the whole model. An EVENT_PRODUCER escalation's eventProducer.name "
            "is generated as 'escalation_message_1', the designer's prefix there, but Appian "
            "stores no name on an escalation's event, so a read reports none either way — this "
            "name is the label you will see again."
        ),
    )
    delay: dict = Field(
        description=(
            "The 'when', as a flat object using the Timer node's delay vocabulary: "
            "delayUntil (absolute timestamp expression); "
            "delayFor + delayUnit (MINUTES/HOURS/DAYS/WEEKS/MONTHS/YEARS) for one unit; "
            "or delayMinutes/delayHours/delayDays/delayWeeks/delayMonths/delayYears summed "
            "across several units. The forms cannot be mixed. An amount is either a number "
            "(a literal) or an '='-prefixed string (an expression) — delayFor: 2 or "
            "delayFor: '=2+1'. The '=' is required: this object has one value per key, so "
            "nothing else tells an expression from a count. delayUnit is a plain enum string "
            "and delayUntil is always an expression. Required."
        )
    )
    recipients: list[EscalationRecipientInput] | None = Field(
        default=None, description="REASSIGN and NOTIFY — who the escalation acts on."
    )
    message: str | None = Field(
        default=None,
        description="NOTIFY — the notification body. A leading '=' stores it as an expression.",
    )
    subject: str | None = Field(
        default=None,
        description="NOTIFY — the notification subject. A leading '=' stores it as an expression.",
    )
    typeOfChange: int | None = Field(
        default=None,
        description=(
            "PRIORITY — how the priority changes, and what 'priority' beside it means: "
            "0 sets it outright and 'priority' is the LEVEL to set; 1 raises and 2 lowers it, "
            "and 'priority' is then a NUMBER OF LEVELS to move. Required with 'priority' for a "
            "PRIORITY escalation. The designer only offers 'raise/lower by a single level', so "
            "it never writes a magnitude other than 1."
        ),
    )
    priority: int | None = Field(
        default=None,
        description=(
            "PRIORITY — a priority level when typeOfChange is 0, or a number of levels to move "
            "when it is 1 or 2. Required with 'typeOfChange'. The levels are the server's "
            "registered priorities: 0 Low, 1 Medium (the default), 2 High out of the box. They "
            "come from a server config file, so a customized server can register others."
        ),
    )
    eventProducer: NodeEventProducerInput | None = Field(
        default=None,
        description=(
            "EVENT_PRODUCER — the event this escalation fires, in the same shape a node's own "
            "eventProducers carry, so the addressing rules there apply here unchanged. Required "
            "for an EVENT_PRODUCER escalation, and its type must be SEND_MESSAGE: an escalation "
            "can only fire a message, and a TERMINATE event belongs on a node of its own. Its name "
            "is optional and may not be readable back — the designer names these "
            "'escalation_message', but a live round trip did not return the name, so do not rely "
            "on reading one you set. An "
            "escalation read back with no eventProducer is one whose event this API could not "
            "describe; send that one back unchanged to keep it."
        ),
    )


class NodeDeadlineInput(StrictModel):
    """Task deadline configuration (Other tab).

    Marks when a task is considered overdue. Does not branch the flow — that is the exception
    flow's job. A RELATIVE deadline is a duration (expression + units); an ABSOLUTE deadline is
    an expression evaluating to a Date and Time.
    """

    type: str = Field(
        description=(
            "How the deadline is expressed: NONE (clear/disable), RELATIVE (duration from task "
            "start), or ABSOLUTE (a specific Date and Time from an expression)."
        )
    )
    time: str | None = Field(
        default=None,
        description=(
            "The deadline value as an expression. For RELATIVE: evaluates to a number "
            "(e.g. '2', 'pv!days'). For ABSOLUTE: evaluates to a Date and Time "
            "(e.g. 'todatetime(pv!dueDate)')."
        ),
    )
    units: str | None = Field(
        default=None,
        description="For RELATIVE deadlines: MINUTES, HOURS, DAYS, WEEKS, or MONTHS. Required when type is RELATIVE.",
    )


class NodeExceptionFlowInput(StrictModel):
    """Timer-driven exception flow (Other tab).

    Branches execution to a different node when a timer fires. Unlike escalations (which fire
    built-in actions like reassign or notify without branching), an exception flow creates an
    alternative execution path.
    """

    targetNodeId: int = Field(
        description="The node this flow branches to when the timer fires. Must exist in the process model."
    )
    delay: dict | None = Field(
        default=None,
        description=(
            "Timer delay before the exception flow fires. Use delayFor + delayUnit for a "
            'single-unit duration (e.g. {"delayFor": 48, "delayUnit": "HOURS"}), per-unit '
            "fields (delayMinutes, delayHours, delayDays, delayWeeks, delayMonths, delayYears) "
            "for a mixed duration, or delayUntil for an absolute datetime expression. "
            "Null when unsupported is true."
        ),
    )
    unsupported: bool | None = Field(
        default=None,
        description=(
            "Read-only. True when the exception flow uses a trigger type this API cannot rebuild. "
            "The flow is reported so the agent knows it exists; sending it back unchanged preserves it."
        ),
    )


class ProcessModelNodeInput(StrictModel):
    """A node in a process model flow."""

    id: int = Field(description="Node ID, unique within the process model")
    type: str = Field(
        description="Node type ID from listProcessModelNodeTypes, e.g. core.0, internal3.integration, event.timer"
    )
    name: Annotated[
        str | dict[str, str],
        BeforeValidator(_coerce_json_str_to_dict),
    ] = Field(
        description="Label shown on the process modeler canvas. Can be a simple string (stored in site's primary locale) or a dict mapping locale codes to localized names."
    )
    description: Annotated[
        str | dict[str, str] | None,
        BeforeValidator(_coerce_json_str_to_dict),
    ] = Field(
        default=None,
        description=(
            "Optional per-node description. "
            "Distinct from the process-model-level description. Use it to document an individual node "
            "(e.g. why a gateway branches, or what a script node does). "
            "A simple string (site's primary locale) or a dict of locale codes to localized text "
            "(e.g., {'en_US': 'Routes high-value orders to manager'})."
        ),
    )
    coordinates: list[int] = Field(description="Canvas position [x, y]")
    connections: list[ProcessModelConnectionInput] = Field(
        default=[],
        description=(
            "Outgoing connections. Each specifies targetNodeId and activityChained (required), plus "
            "optional overridesAssignment, synchronizeData, label, and the fromAnchor/toAnchor faces "
            "the flow is pinned to. Empty for End Event."
        ),
    )
    data: NodeDataInput | None = Field(
        default=None,
        description="Data/Setup tab. Use getProcessModelNodeTypeSchema to discover inputs/outputs for the node type.",
    )
    decision: NodeDecisionInput | None = Field(default=None, description="Decision tab for gateways.")
    assignment: NodeAssignmentInput | None = Field(default=None, description="Assignment tab for activity nodes.")
    forms: Annotated[
        FormConfigInput | dict[str, FormConfigInput] | None,
        BeforeValidator(_coerce_json_str_to_dict),
    ] = Field(
        default=None,
        description="Forms tab for attended activity nodes. Can be a single FormConfig (stored in site's primary locale) or a dict mapping locale codes to FormConfig objects.",
    )
    multipleInstance: NodeMultipleInstanceInput | None = Field(
        default=None,
        description=(
            "Other tab — Multiple Node Instances. Loops this node over a collection. Omit for a node that runs once."
        ),
    )
    escalations: list[NodeEscalationInput] | None = Field(
        default=None,
        description=(
            "Escalations (an attended task's Escalations tab) — timed actions that fire while "
            "the node waits. Omit for a node with none. An escalation this API cannot build — one "
            "with a FUNCTION/ACTOR recipient, or an EVENT_PRODUCER one a read returned with no "
            "eventProducer — may only be echoed back unchanged: send it exactly as read to keep "
            "it, since editing one is refused."
        ),
    )
    eventProducers: list[NodeEventProducerInput] | None = Field(
        default=None,
        description=(
            "Event producers — events the node fires as flow reaches it, rather than after a "
            "delay. Omit for a node with none. A Send Message "
            "Event node (type event.sendMessage) is configured entirely here."
        ),
    )
    deadline: NodeDeadlineInput | None = Field(
        default=None,
        description=(
            "Task deadline config (Other tab) — marks when a task is considered overdue. Does not "
            "branch the flow. Set to null to clear. Omit to leave unchanged "
            "on update."
        ),
    )
    exceptionFlow: NodeExceptionFlowInput | None = Field(
        default=None,
        description=(
            "Timer-driven exception flow (Other tab) — branches to a target node when a timer "
            "fires. Unlike escalations, this creates an alternative execution path. Set to null "
            "to clear. Omit to leave unchanged on update."
        ),
    )
    lane: int | None = Field(
        default=None,
        description="Index into the process model's lanes array. Assigns this node to a swimlane.",
    )
    # A read reports both of these on every node. They are accepted so a node can be sent
    # back unchanged, and dropped from the request — which is what has always happened to
    # them; a node is addressed by `id`, and `typeName` is the node type's own label.
    uuid: str | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. The node's import/export identity, as a read reports it. Accepted"
            " so a node can be sent back unchanged, and dropped from the request."
        ),
    )
    typeName: str | None = Field(
        default=None,
        exclude=True,
        description=(
            "Read-only. The node type's display name, as a read reports it. Accepted so a"
            " node can be sent back unchanged, and dropped from the request; `type` is what"
            " selects the node type."
        ),
    )


# ── Lane model ───────────────────────────────────────────────────────────


class LaneLabelStyleInput(StrictModel):
    """Font styling for a swimlane's label."""

    fontColor: str | None = Field(default=None, description="Font color (hex)")
    fontFamily: str | None = Field(default=None, description="Font family name")
    fontSize: int | None = Field(default=None, description="Font size in pixels")
    bold: bool | None = Field(default=None)
    italics: bool | None = Field(default=None)
    underline: bool | None = Field(default=None)


class ProcessModelLaneInput(StrictModel):
    """A swimlane in a process model for visual role-based organization."""

    label: str = Field(description="Display name of the lane")
    color: str | None = Field(default=None, description="Background color (hex, e.g. '#E3F2FD')")
    dimension: int | None = Field(default=None, description="Lane width/height in pixels")
    isVertical: bool | None = Field(default=None, description="true for vertical orientation")
    isLaneAssignment: bool | None = Field(
        default=None,
        description="Whether this lane defines default task assignment for its nodes",
    )
    attended: bool | None = Field(
        default=None,
        description="true=attended (task), false=unattended (system); only if isLaneAssignment=true",
    )
    assignTo: str | None = Field(
        default=None,
        description="SAIL expression for assignee(s); only if isLaneAssignment=true and attended=true",
    )
    runAs: str | None = Field(
        default=None,
        description="INITIATOR or DESIGNER; only if isLaneAssignment=true and attended=false",
    )
    labelStyle: LaneLabelStyleInput | None = Field(default=None, description="Font styling for the lane's label")


# ── Record-level security models ─────────────────────────────────────────


class FilterConditionInput(StrictModel):
    """One node of a security rule's row filter.

    Either a comparison against a field, or a nested set of conditions joined by their
    own operator. The two shapes share no keys, so which one a node is follows from the
    keys it carries: `conditions` makes it a set, and a node carrying both a comparison
    key and `conditions` is refused. A set is the only way to mix AND with OR.

    Nothing here is required, because a set has no field, operator or value and the two
    null-check operators have no value. The server validates the combination and names
    what is missing.
    """

    field: str | None = Field(
        default=None,
        description="Record field UUID to compare. A comparison only — a nested set of conditions has none. May name a field on a related record type, in which case relationshipPath says how to reach it.",
    )
    operator: str | None = Field(
        default=None,
        description="Comparison operator, one of =, <>, >, >=, <, <=, in, not in, is null, not null — exactly that spelling, lower case, with the spaces. A comparison only. 'in' and 'not in' need valueType CONSTANT, because the list of values has to come from a constant object. 'is null' and 'not null' take no value; every other operator needs one.",
    )
    value: str | int | float | bool | None = Field(
        default=None,
        description="Comparison value. For valueType CONSTANT, the UUID of a constant object. Omit for 'is null' and 'not null', which compare against nothing, and for a nested set of conditions.",
    )
    valueType: str | None = Field(
        default=None,
        description="LITERAL (the default) if value holds the comparison value itself, or CONSTANT if value is the UUID of a constant object whose value is compared.",
    )
    # Spelled per-condition, unlike the rule-level relationshipPaths map the membership half
    # carries. Both spellings are the stored configuration's.
    relationshipPath: list[str] | None = Field(
        default=None,
        description="The relationship UUIDs traversed to reach `field`. Omit for a field on this record type. Up to 5 relationships may be traversed, and each hop must be a relationship of the record type the hop before it reaches.",
    )
    conditionOperator: str | None = Field(
        default=None,
        description="AND or OR, joining this node's own conditions when it is a nested set rather than a comparison. Defaults to AND.",
    )
    conditions: list["FilterConditionInput"] | None = Field(
        default=None,
        description="Present when this node is a nested set rather than a comparison: the conditions it joins with its own conditionOperator, each of which may itself be another set. This is how AND and OR are mixed — a rule with conditionOperator AND whose second condition is an OR set over two comparisons reads as 'A and (B or C)'. An empty list is refused. Nesting is written up to 10 levels deep.",
    )


class SecurityRuleInput(StrictModel):
    """Record-level security rule defining who can see which records."""

    membershipType: Literal["GROUPS", "FIELDS", "RELATED_RECORDS"] = Field(
        description="Who the rule admits: GROUPS (members of groupUuids), FIELDS (users named by fieldUuids) or RELATED_RECORDS (whoever can see the record reached by relationshipUuid). COMBINED and MEMBERSHIP_ALL are view/action security only."
    )
    uuid: str | None = Field(
        default=None,
        description="The rule's own identifier. Echo the one a read reported to update that rule in place; a rule sent without one is created fresh under a new identity, which breaks anything referencing the old one. Every rule in the list must carry a distinct uuid.",
    )
    isActive: bool | None = Field(
        default=None,
        description="Whether the rule is enforced. Omitted means enabled, so a rule read back as disabled and echoed unchanged stays disabled. Send false to stop enforcing a rule without deleting it.",
    )
    groupUuids: list[str] | None = Field(
        default=None,
        description="Group UUIDs. GROUPS membership only. Rule applies to members of the specified groups.",
    )
    fieldUuids: list[str] | None = Field(
        default=None,
        description="User or Group field UUIDs — direct fields or related record fields. FIELDS membership only. Rule applies to any users found in the specified fields.",
    )
    relationshipUuid: str | None = Field(
        default=None,
        description="Relationship UUID. RELATED_RECORDS membership only. Rule applies to any users who have access to the related record.",
    )
    relationshipPaths: dict[str, list[str]] | None = Field(
        default=None,
        description="Field UUID -> the relationship UUIDs traversed to reach that field. FIELDS membership only. Omit for a field on this record type. Only fields listed in fieldUuids may appear. Up to 5 relationships may be traversed, and each hop must be a relationship of the record type the hop before it reaches.",
    )
    conditionOperator: str | None = Field(
        default=None,
        description="AND or OR, joining conditions when there is more than one. Defaults to AND; ignored for a single condition.",
    )
    conditions: list[FilterConditionInput] | None = Field(
        default=None,
        description="Row conditions further limiting which rows the rule admits. All are persisted, joined by conditionOperator. A condition may itself be a nested set of conditions with its own operator, which is how AND and OR are mixed.",
    )
    # Reported by a read, never authored. They are accepted here so that a rule read and
    # sent back unchanged still carries them: the server refuses a flagged rule, because
    # what was read is not the whole of what is stored. Omitting them from this model
    # would strip them on the way through and turn that refusal into a silent truncating
    # write.
    unsupportedFilter: bool | None = Field(
        default=None,
        description="Read-only. Reported by a read when the stored data filter is beyond this model. Pass it through unchanged; a rule carrying it is refused on write.",
    )
    unsupportedMembership: bool | None = Field(
        default=None,
        description="Read-only. Reported by a read when the stored membership is beyond this model. Pass it through unchanged; a rule carrying it is refused on write.",
    )


class UiSecurityRuleInput(StrictModel):
    """The Security Rules configuration of a record view or record action.

    Separate from SecurityRuleInput because the two surfaces accept different
    membership types. The record type designer stores a view or action rule only as
    COMBINED or MEMBERSHIP_ALL, and there is no RELATED_RECORDS membership here — so
    relationshipUuid is absent from this model rather than offered and refused. So are
    uuid and isActive: a view or action holds one rule, stored without an identifier of
    its own and without a toggle. To stop restricting a view or action, send
    membershipType MEMBERSHIP_ALL with no conditions.
    """

    membershipType: Literal["COMBINED", "MEMBERSHIP_ALL"] = Field(
        description="COMBINED (restrict to the union of groupUuids and fieldUuids) or MEMBERSHIP_ALL (admit every user, restricting only through conditions). To restrict a view or action to groups, send COMBINED with groupUuids — not GROUPS, which is record-level security only, as are FIELDS and RELATED_RECORDS."
    )
    groupUuids: list[str] | None = Field(
        default=None,
        description="Group UUIDs. COMBINED only. Members of these groups can see the view or action.",
    )
    fieldUuids: list[str] | None = Field(
        default=None,
        description="User or Group field UUIDs — direct fields or related record fields. COMBINED only. Users found in these fields can see the view or action. Joined with groupUuids by OR.",
    )
    relationshipPaths: dict[str, list[str]] | None = Field(
        default=None,
        description="Field UUID -> the relationship UUIDs traversed to reach that field. Omit for a field on this record type. Only fields listed in fieldUuids may appear. Up to 5 relationships may be traversed, and each hop must be a relationship of the record type the hop before it reaches.",
    )
    conditionOperator: str | None = Field(
        default=None,
        description="AND or OR, joining conditions when there is more than one. Defaults to AND; ignored for a single condition.",
    )
    conditions: list[FilterConditionInput] | None = Field(
        default=None,
        description="Row conditions further limiting when the rule applies. All are persisted, joined by conditionOperator. A condition may itself be a nested set of conditions with its own operator, which is how AND and OR are mixed.",
    )
    # See SecurityRuleInput: accepted so a rule read and sent back unchanged still carries
    # them, which is what lets the server refuse a rule it could not read in full.
    unsupportedFilter: bool | None = Field(
        default=None,
        description="Read-only. Reported by a read when the stored data filter is beyond this model. Pass it through unchanged; a rule carrying it is refused on write.",
    )
    unsupportedMembership: bool | None = Field(
        default=None,
        description="Read-only. Reported by a read when the stored membership is beyond this model. Pass it through unchanged; a rule carrying it is refused on write.",
    )


class AiSkillExampleInput(StrictModel):
    """One few-shot example inside an AI skill's model configuration.

    At least one half must be present: a pair with neither is a row the designer opened
    and never filled, which a read drops rather than serving.
    """

    input: str | None = Field(default=None, description="The example input.")
    output: str | None = Field(
        default=None,
        description=(
            "The expected output. A stored null means an input the designer has not "
            "answered yet, which the AI skill designer allows saving."
        ),
    )


class AiSkillModelPatch(StrictModel):
    """One model configuration of a generative AI skill, patched by its id.

    Every field but ``id`` is optional and omitting one leaves the stored value: this is a
    patch of what the AI Skills service exported, not a replacement. ``id`` is required
    because it is what the entry is paired against — there is no matching by position,
    which would apply a patch to the wrong model the moment the service exports them in
    another order. The whole set must be named: an omitted model is refused rather than
    read as a deletion, because no route removes a model from a skill.
    """

    id: str = Field(
        description=(
            "The stored model's UUID, as a read served it. Minted by the service — an id "
            "the skill does not hold cannot be created by sending it."
        )
    )
    kind: str | None = Field(
        default=None,
        description=(
            "The service's discriminator for the model's shape. Accepted only when it "
            "equals the stored tag, so an echo of a read is not refused; it cannot be "
            "changed."
        ),
    )
    model: str | None = Field(
        default=None,
        description=(
            "The text model, named in this site's own runtime catalogue. Checked for "
            "being non-blank and nothing else — two sites legitimately offer different "
            "models, and an unknown name is stored as UnsupportedModel and fails later, "
            "at inference, rather than being refused here."
        ),
    )
    multimodalModel: str | None = Field(
        default=None,
        description="The model used when operationMode is MULTIMODAL. Non-blank.",
    )
    operationMode: Literal["TEXT", "MULTIMODAL"] | None = Field(
        default=None,
        description=(
            "TEXT or MULTIMODAL. Closed here because the service defaults an "
            "unrecognised mode to TEXT, so a typo would retype a multimodal skill "
            "instead of failing."
        ),
    )
    temperature: int | None = Field(
        default=None,
        ge=0,
        le=100,
        description=(
            "A whole number 0-100 — the designer's slider range, NOT the 0-to-1 "
            "convention other model APIs use. 0 is the bottom of that range and a "
            "deliberate setting."
        ),
    )
    extendedThinking: bool | None = Field(
        default=None,
        description="Whether the model is asked to reason before answering.",
    )
    templateVersion: int | None = Field(
        default=None,
        ge=0,
        description="The prompt template's version. Omit to leave the stored one.",
    )
    prompt: str | None = Field(
        default=None,
        description=(
            "The prompt text. Cannot be blank: the prompt is the whole of what the skill "
            "asks the model to do."
        ),
    )
    examples: list[AiSkillExampleInput] | None = Field(
        default=None,
        description=(
            "The few-shot examples, as the whole list rather than a patch — pass [] to "
            "remove them all, or omit the key to leave them."
        ),
    )
    metadata: dict[str, str] | None = Field(
        default=None,
        description=(
            "The service's opaque map, as a whole rather than a patch — pass {} to clear "
            "every key but the two reserved ones, or omit the key to leave it. Its two reserved version-routing keys "
            "(anthropic_version, multimodal_anthropic_version) may be echoed and not "
            "changed, and a map that leaves one out keeps it."
        ),
    )
