#!/usr/bin/env bash
#
# install-skills.sh — install the bundled Appian skill corpus into your AI client(s).
#
# Ships in the Dev MCP bundle's bin/ and resolves the skill corpus from its own
# location (../skills/appian). Installs into each detected client under
# <client>/skills/appian, namespaced so it never collides with your own skills.
#
# Behavior (see AP-73129):
#   - Detects Kiro (~/.kiro), Claude (~/.claude), Codex (~/.codex) by their skills dirs.
#   - Easy mode (default): installs into ALL detected clients. First install is a clean
#     copy. Update where you have NOT edited the installed skills replaces them wholesale.
#   - If you HAVE edited an installed copy, it does NOT overwrite: it stages the new
#     version to <client>/skills/appian.incoming and tells you what changed, so you merge.
#
# Flags:
#   --skills-client kiro|claude|codex   Limit to one client (repeatable).
#   --skills-dir PATH                   Install into an explicit dir (its skills/appian).
#   --force                             Replace even when local edits are detected.
#   -h | --help
#
set -euo pipefail

# --- resolve the bundled skill corpus relative to this script ---
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$(cd "${SCRIPT_DIR}/.." && pwd)/skills/appian"

usage() { sed -n '3,26p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }

if [ ! -d "$SKILLS_SRC" ]; then
  echo "error: skill corpus not found at $SKILLS_SRC (is this the extracted bundle?)" >&2
  exit 1
fi

# --- args ---
CLIENTS=()
EXPLICIT_DIR=""
FORCE=0
while [ $# -gt 0 ]; do
  case "$1" in
    --skills-client) CLIENTS+=("$2"); shift 2 ;;
    --skills-dir)    EXPLICIT_DIR="$2"; shift 2 ;;
    --force)         FORCE=1; shift ;;
    -h|--help)       usage 0 ;;
    *) echo "unknown argument: $1" >&2; usage 1 ;;
  esac
done

# sha256 helper — shasum on mac, sha256sum on linux
_sha() {
  if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1" | awk '{print $1}';
  else shasum -a 256 "$1" | awk '{print $1}'; fi
}

# --- determine target client skills dirs ---
# Each entry is "label:parentdir". A client is a candidate if its dir exists,
# unless the user named clients explicitly (then only those, created if missing).
declare -a TARGETS=()
add_target_if() { # label  parent
  local label="$1" parent="$2"
  if [ -n "$EXPLICIT_DIR" ]; then return 0; fi
  if [ ${#CLIENTS[@]} -gt 0 ]; then
    for c in "${CLIENTS[@]}"; do
      [ "$c" = "$label" ] && TARGETS+=("$label:$parent")
    done
  elif [ -d "$parent" ]; then
    TARGETS+=("$label:$parent")
  fi
  return 0
}
add_target_if kiro   "$HOME/.kiro"
add_target_if claude "$HOME/.claude"
add_target_if codex  "$HOME/.codex"

if [ -n "$EXPLICIT_DIR" ]; then
  TARGETS=("custom:$EXPLICIT_DIR")
fi

if [ ${#TARGETS[@]} -eq 0 ]; then
  echo "No AI client detected (looked for ~/.kiro, ~/.claude, ~/.codex)."
  echo "Re-run with --skills-dir PATH to choose a location, or --skills-client kiro|claude|codex."
  exit 1
fi

# --- rsync availability (we prefer it for --delete semantics) ---
HAVE_RSYNC=0; command -v rsync >/dev/null 2>&1 && HAVE_RSYNC=1

# Replace dest/appian wholesale from SKILLS_SRC, removing files dropped upstream.
_replace() { # dest_appian
  local dest="$1"
  mkdir -p "$dest"
  if [ "$HAVE_RSYNC" -eq 1 ]; then
    rsync -a --delete "$SKILLS_SRC"/ "$dest"/
  else
    rm -rf "$dest"; mkdir -p "$dest"; cp -R "$SKILLS_SRC"/. "$dest"/
  fi
}

# Compare an installed dir against ITS OWN manifest to see if the user edited it.
# Returns 0 (pristine) or 1 (modified). Missing manifest => treat as modified
# (we can't prove it's pristine, so we don't clobber).
_is_pristine() { # dest_appian
  local dest="$1" manifest="$1/.bundle-manifest"
  [ -f "$manifest" ] || return 1
  local rc=0
  while read -r want rel; do
    [ -z "$want" ] && continue
    case "$want" in version=*) continue ;; esac
    local f="$dest/$rel"
    if [ ! -f "$f" ]; then rc=1; break; fi
    if [ "$(_sha "$f")" != "$want" ]; then rc=1; break; fi
  done < "$manifest"
  [ "$rc" -ne 0 ] && return 1
  # Also fail if the installed tree has files NOT in the manifest (user-added):
  # otherwise the pristine path's `rsync --delete` would silently remove them.
  local rel
  while IFS= read -r f; do
    rel="${f#"$dest"/}"
    [ "$rel" = ".bundle-manifest" ] && continue
    # A manifest line ends with "  <rel>"; match that exact suffix.
    grep -qF "  $rel" "$manifest" || return 1
  done < <(find "$dest" -type f ! -name '.*')
  return 0
}

BUNDLE_VERSION="$(sed -n 's/^version=//p' "$SKILLS_SRC/.bundle-manifest" 2>/dev/null | head -1)"
[ -n "$BUNDLE_VERSION" ] || BUNDLE_VERSION="unknown"

echo "Appian skills — bundle version ${BUNDLE_VERSION}"
echo "Source: $SKILLS_SRC"
echo ""

for entry in "${TARGETS[@]}"; do
  label="${entry%%:*}"; parent="${entry#*:}"
  dest="$parent/skills/appian"
  printf '• %s (%s)\n' "$label" "$dest"

  # If the destination (or a parent of it) is a symlink, it points somewhere the
  # user chose deliberately — commonly a git repo or a dotfiles checkout. Writing
  # through it would clobber that target, so refuse and let the user decide.
  if [ -L "$dest" ] || [ -L "$parent/skills" ]; then
    linktarget="$(readlink "$dest" 2>/dev/null || readlink "$parent/skills" 2>/dev/null)"
    echo "    Skipped — $dest is a symlink (-> ${linktarget:-?})."
    echo "    Not writing through it. Update that location directly, or remove the"
    echo "    symlink and re-run to install a managed copy here."
    continue
  fi

  if [ ! -e "$dest" ]; then
    _replace "$dest"
    echo "    installed (new)."
    continue
  fi

  # An empty (or effectively empty) dir has nothing to protect — install into it.
  if [ -z "$(find "$dest" -type f ! -name '.*' 2>/dev/null | head -1)" ]; then
    _replace "$dest"
    echo "    installed (nothing to preserve at destination)."
    continue
  fi

  if _is_pristine "$dest"; then
    _replace "$dest"
    echo "    updated (no local edits detected)."
    continue
  fi

  # Not pristine and not --force: stage alongside, hands off.
  if [ "$FORCE" -eq 1 ]; then
    _replace "$dest"
    echo "    replaced (--force)."
    continue
  fi

  incoming="$parent/skills/appian.incoming"
  rm -rf "$incoming"; mkdir -p "$incoming"
  cp -R "$SKILLS_SRC"/. "$incoming"/

  if [ ! -f "$dest/.bundle-manifest" ]; then
    # No manifest: these skills were not installed by this bundle system (e.g. an
    # earlier manual clone), so we cannot tell whether you have edited them. We do
    # not overwrite. This is expected on the FIRST install of the bundled flow.
    echo "    Existing skills found, but no install manifest — can't tell if you've"
    echo "    edited them, so not overwriting."
    echo "    The new version is staged at: $incoming"
    echo "    Run with --force for a clean copy, or update your local copy yourself."
  else
    # Manifest present and some files diverge from it — genuine local edits.
    changed=0
    while read -r want rel; do
      [ -z "$want" ] && continue
      case "$want" in version=*) continue ;; esac
      f="$dest/$rel"
      if [ ! -f "$f" ] || [ "$(_sha "$f")" != "$want" ]; then changed=$((changed + 1)); fi
    done < "$dest/.bundle-manifest"
    # Also count user-added files (present on disk, absent from the manifest).
    while IFS= read -r f; do
      rel="${f#"$dest"/}"
      [ "$rel" = ".bundle-manifest" ] && continue
      grep -qF "  $rel" "$dest/.bundle-manifest" || changed=$((changed + 1))
    done < <(find "$dest" -type f ! -name '.*')
    echo "    LOCAL EDITS DETECTED (${changed} skill file(s) changed) — not overwriting."
    echo "    The new version is staged at: $incoming"
    echo "    Merge it in as you see fit, or re-run with --force to replace your copy."
  fi
done

echo ""
echo "Done."
