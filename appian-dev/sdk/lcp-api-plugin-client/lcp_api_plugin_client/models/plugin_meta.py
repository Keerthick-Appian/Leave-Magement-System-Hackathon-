from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_market_status import AppMarketStatus


T = TypeVar("T", bound="PluginMeta")


@_attrs_define
class PluginMeta:
    """Identity and build provenance of the deployed plugin.

    Only `name` and `version` are guaranteed: plugin versions predating build-provenance reporting return just those
    two, and this endpoint must stay parseable by and about any version, since identifying an out-of-date plugin is its
    purpose. `key` comes from the descriptor and is present on any plugin that reports provenance at all. The remaining
    fields come from a BUILD-INFO.txt packaged at build time and read `unknown` if it is missing, so consumers must
    tolerate that value.

        Attributes:
            name (str): Plugin display name from the descriptor Example: Appian Dev MCP.
            version (str): Plugin version from the descriptor Example: 26.6.80.
            key (str | Unset): Plugin key from the descriptor; matched against App Market listings Example:
                com.appiancorp.plugins.lcp.api.retrofit.
            read_only (bool | Unset): True on the read-only build, which answers 405 to every POST, PUT and
                DELETE and to any GET path ending `/test`. Reported so a client can say up front
                that a site will refuse a write rather than discovering it at the first save.

                Emitted on every plugin that reports it at all, including as `false`. Absent means this
                plugin predates the field — NOT that the site accepts writes — so a client seeing nothing
                must keep treating a 405 with a read-only error body as the ground truth.
                 Example: False.
            features (list[str] | Unset): What this build accepts that an older one silently ignores, so a client can refuse
                up front a value an older plugin would drop and answer 200 over. Always emitted; absent
                means a plugin older than every feature. `relationshipUpdateBehavior`: the relationship
                routes store a requested updateBehavior. `relationshipDesignerDefault`: a relationship
                whose request leaves updateBehavior out gets the record type designer's default for it,
                where an older plugin gives CASCADING to a ONE_TO_MANY and NON_CASCADING otherwise.
                 Example: ['relationshipUpdateBehavior', 'relationshipDesignerDefault'].
            build_timestamp (str | Unset): When this plugin was built, or "unknown" Example: 20260803-125144.
            plugin_src_sha (str | Unset): Hash of the plugin Java source that was compiled. Example: fa266fb48665afc4.
            mcp_src_sha (str | Unset): Hash of the Python source in this plugin's embedded MCP bundle. An
                installed MCP server reporting a different value came from another build and should
                be re-downloaded from this plugin.
                 Example: de34e7b50531b834.
            composer_commit (str | Unset): composer commit this plugin was built from, or "unknown" Example:
                153d31d5043443672ffe22324e1aa74b2ac1c0da.
            composer_branch (str | Unset): composer branch this plugin was built from. Omitted entirely for a
                mainline (dev-mcp) build, so its presence means this is a branch build whose
                behavior may not match released DevMCP.
                 Example: my-feature-branch.
            ae_commit (str | Unset): ae (platform) commit this plugin was built against, or "unknown" Example:
                a59e3d7e17d98bc43681edf1b74bc9aa8d31fb18.
            app_market (AppMarketStatus | Unset): Whether a newer version of this plugin is available on the Appian App
                Market.

                Always present, but the check is best-effort: it requires an outbound fetch of the
                site-configured plugin metadata feed, which is unavailable on self-managed sites. A
                failure is reported as status `UNKNOWN` rather than failing the request, so `UNKNOWN`
                must never be read as "up to date".
    """

    name: str
    version: str
    key: str | Unset = UNSET
    read_only: bool | Unset = UNSET
    features: list[str] | Unset = UNSET
    build_timestamp: str | Unset = UNSET
    plugin_src_sha: str | Unset = UNSET
    mcp_src_sha: str | Unset = UNSET
    composer_commit: str | Unset = UNSET
    composer_branch: str | Unset = UNSET
    ae_commit: str | Unset = UNSET
    app_market: AppMarketStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        version = self.version

        key = self.key

        read_only = self.read_only

        features: list[str] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features

        build_timestamp = self.build_timestamp

        plugin_src_sha = self.plugin_src_sha

        mcp_src_sha = self.mcp_src_sha

        composer_commit = self.composer_commit

        composer_branch = self.composer_branch

        ae_commit = self.ae_commit

        app_market: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_market, Unset):
            app_market = self.app_market.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "version": version,
            }
        )
        if key is not UNSET:
            field_dict["key"] = key
        if read_only is not UNSET:
            field_dict["readOnly"] = read_only
        if features is not UNSET:
            field_dict["features"] = features
        if build_timestamp is not UNSET:
            field_dict["buildTimestamp"] = build_timestamp
        if plugin_src_sha is not UNSET:
            field_dict["pluginSrcSha"] = plugin_src_sha
        if mcp_src_sha is not UNSET:
            field_dict["mcpSrcSha"] = mcp_src_sha
        if composer_commit is not UNSET:
            field_dict["composerCommit"] = composer_commit
        if composer_branch is not UNSET:
            field_dict["composerBranch"] = composer_branch
        if ae_commit is not UNSET:
            field_dict["aeCommit"] = ae_commit
        if app_market is not UNSET:
            field_dict["appMarket"] = app_market

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_market_status import AppMarketStatus  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        version = d.pop("version")

        key = d.pop("key", UNSET)

        read_only = d.pop("readOnly", UNSET)

        features = cast(list[str], d.pop("features", UNSET))

        build_timestamp = d.pop("buildTimestamp", UNSET)

        plugin_src_sha = d.pop("pluginSrcSha", UNSET)

        mcp_src_sha = d.pop("mcpSrcSha", UNSET)

        composer_commit = d.pop("composerCommit", UNSET)

        composer_branch = d.pop("composerBranch", UNSET)

        ae_commit = d.pop("aeCommit", UNSET)

        _app_market = d.pop("appMarket", UNSET)
        app_market: AppMarketStatus | Unset
        if isinstance(_app_market, Unset):
            app_market = UNSET
        else:
            app_market = AppMarketStatus.from_dict(_app_market)

        plugin_meta = cls(
            name=name,
            version=version,
            key=key,
            read_only=read_only,
            features=features,
            build_timestamp=build_timestamp,
            plugin_src_sha=plugin_src_sha,
            mcp_src_sha=mcp_src_sha,
            composer_commit=composer_commit,
            composer_branch=composer_branch,
            ae_commit=ae_commit,
            app_market=app_market,
        )

        plugin_meta.additional_properties = d
        return plugin_meta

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
