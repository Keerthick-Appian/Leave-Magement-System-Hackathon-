#!/bin/bash
#
# One-time setup for this bundle's command-line tools on macOS. Safe to re-run: it
# re-checks everything and only acts on what is actually wrong.
#
# TOOLS below names every tool the bundle can carry. Whichever files are actually
# here get installed; a file that is absent is reported and skipped, because a
# bundle that does not carry one of those tools legitimately does not ship its
# binary. A bundle carrying none of them is a broken download and stops the
# script.
#
# Two problems it solves, both consequences of shipping unsigned binaries in a
# tarball rather than an installer:
#
#   1. Quarantine. A binary that arrived inside a download is quarantined by
#      Gatekeeper, which refuses to run it with "cannot be opened because the
#      developer cannot be verified" — wording that sounds like a corrupt file
#      rather than a missing signature, so people re-download instead of fixing
#      it. (The flag comes from the DOWNLOAD, not the build: a locally compiled
#      binary has no quarantine attribute at all.)
#
#   2. The name. Each binary is platform-suffixed (appian-dev-darwin-arm64), so no
#      documented command line is copy-pasteable and nothing finds it by name.
#
# On PATH: this deliberately does NOT edit .zshrc/.bash_profile/.profile. Which
# file to edit depends on shell and on login-vs-interactive, editing it is not
# idempotent, and it only affects shells started afterward. Instead the symlinks
# go in a directory that is ALREADY on PATH: /usr/local/bin is line 1 of
# /etc/paths, so path_helper puts it on every macOS user's PATH with no dotfile
# involved.

set -euo pipefail

# One entry per tool: <command>:<file the bundle ships>. The command is what
# documented command lines say and what lands on PATH; the file is
# platform-suffixed, which is why nothing finds it by name until this runs.
TOOLS=(
  "appian-dev:appian-dev-darwin-arm64"
  "sail:sail-darwin-arm64"
)

# /usr/local/bin first (system default, needs no dotfile), ~/.local/bin as the
# fallback for a machine where /usr/local/bin is absent and creating it would
# need sudo. The fallback is NOT guaranteed to be on PATH, so we say so.
PRIMARY_DIR="/usr/local/bin"
FALLBACK_DIR="$HOME/.local/bin"

say()  { printf '%s\n' "$*"; }
warn() { printf '%s\n' "$*" >&2; }
die()  { printf 'error: %s\n' "$*" >&2; exit 1; }

# other_copies <command> <the copy this script installed> — every OTHER file on
# PATH answering to that name, comma-separated, or nothing.
#
# It is what decides whether to mention the shell's command hash. A shell that was
# already running when this script linked the binary remembers where it last found
# the name and does not search PATH again, so the terminal this was typed in can
# keep running an older copy while every check here passes — which is the one way
# this script reports success over a command the user still cannot call.
#
# Only worth saying when another copy exists: with nothing else on PATH by that
# name there is no stale entry to flush, and a remembered path whose file is gone
# sends the shell back to PATH by itself.
#
# -ef rather than a string compare, so the installed copy is recognised however
# its PATH entry is spelled. `type -aP` and not `command -v`: it lists every match
# and searches PATH rather than answering from this shell's own hash.
other_copies() {
  local name="$1" mine="$2" found other others="" seen=""
  found="$(type -aP "$name" 2>/dev/null || true)"
  [ -n "$found" ] || return 0
  while IFS= read -r other; do
    if [ -z "$other" ] || [ ! -e "$other" ]; then continue; fi
    if [ "$other" -ef "$mine" ]; then continue; fi
    # A PATH that lists one directory twice reports its copy twice, and naming
    # the same file twice reads as two stale installs.
    case "$seen" in *"|$other|"*) continue ;; esac
    seen="$seen|$other|"
    others="${others:+$others, }$other"
  done <<<"$found"
  printf '%s' "$others"
}

# Resolve the bundle's bin/ from this script's own location rather than the
# caller's working directory, so it works when double-clicked or run by path.
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

case "$(uname -s)" in
  Darwin) ;;
  *) die "this is the macOS setup script, but this machine is $(uname -s).
       On Windows run setup-windows.bat instead." ;;
esac

# arm64 only, deliberately: the bundle ships one macOS binary per tool. Say which
# machine this is and what to do, rather than failing later with the OS's
# "Bad CPU type in executable".
arch="$(uname -m)"
if [ "$arch" != "arm64" ]; then
  die "this Mac is $arch, but the bundle ships arm64 (Apple Silicon) binaries only.
       Contact Appian for a build for this architecture."
fi

# ---- Where the links go, decided once -----------------------------------------
target_dir=""
if [ -d "$PRIMARY_DIR" ] && [ -w "$PRIMARY_DIR" ]; then
  target_dir="$PRIMARY_DIR"
elif mkdir -p "$FALLBACK_DIR" 2>/dev/null && [ -w "$FALLBACK_DIR" ]; then
  target_dir="$FALLBACK_DIR"
fi

# What happened, per tool, so the summary can be specific and the exit status can
# mean something. A tool this script refused to touch is a failure of the run even
# when another tool installed fine — the alternative is a green message over a
# command the user cannot call.
#
# Every expansion of these is guarded by its own count: macOS ships bash 3.2, where
# "${arr[@]}" on an empty array under `set -u` is an unbound-variable error rather
# than nothing at all.
installed=()   # <command>:<path proven to run>, so the summary can name the file
missing=()     # not in this bundle
refused=()     # something in the way, named in a warning already printed
shadowed=()    # installed, but another copy earlier on PATH answers to the name

for entry in "${TOOLS[@]}"; do
  name="${entry%%:*}"
  file="${entry#*:}"
  binary="$here/$file"

  if [ ! -f "$binary" ]; then
    missing+=("$name")
    continue
  fi

  # ---- 1. Quarantine ----------------------------------------------------------
  # -d on an absent attribute is an error, so check before clearing. Both the
  # check and the clear tolerate a system without xattr rather than aborting.
  if command -v xattr >/dev/null 2>&1 &&
     xattr "$binary" 2>/dev/null | grep -q '^com.apple.quarantine$'; then
    if xattr -d com.apple.quarantine "$binary" 2>/dev/null; then
      say "[*] cleared the quarantine flag Gatekeeper set on $file"
    else
      warn "[!] could not clear the quarantine flag on $binary"
      warn "    run: xattr -d com.apple.quarantine '$binary'"
    fi
  fi

  chmod +x "$binary" 2>/dev/null || true

  # ---- 2. A name on PATH ------------------------------------------------------
  link=""
  if [ -z "$target_dir" ]; then
    warn "[!] no writable directory on PATH ($PRIMARY_DIR is not writable and"
    warn "    $FALLBACK_DIR could not be created), so '$name' was not linked."
    warn "    Either create it with sudo:"
    warn "      sudo mkdir -p $PRIMARY_DIR && sudo ln -sf '$binary' $PRIMARY_DIR/$name"
    warn "    or call the binary by its full path: $binary"
  else
    link="$target_dir/$name"
    # Refuse to replace anything that is not our own symlink. A real file named
    # `appian-dev`, or a link to a different install, belongs to someone else and
    # silently clobbering it is worse than stopping. Stopping is per tool, not per
    # run: one occupied name is no reason to leave the others uninstalled.
    if [ -L "$link" ]; then
      current="$(readlink "$link")"
      if [ "$current" = "$binary" ]; then
        say "[*] $link already points here"
      else
        case "$current" in
          *"/$file") ln -sf "$binary" "$link"
                     say "[*] repointed $link (was $current)" ;;
          *) warn "[!] $link already exists and points to $current, which is not a"
             warn "    $name binary from a bundle. Remove it yourself if you want it"
             warn "    replaced; $name was left alone."
             refused+=("$name")
             continue ;;
        esac
      fi
    elif [ -e "$link" ]; then
      warn "[!] $link already exists and is not a symlink. Remove it yourself if"
      warn "    you want it replaced; $name was left alone."
      refused+=("$name")
      continue
    else
      ln -s "$binary" "$link"
      say "[*] linked $link -> $binary"
    fi
  fi

  # ---- 3. Prove it actually runs -----------------------------------------------
  # The point of the whole script. A cleared flag and a symlink are both easy to
  # verify and prove nothing: a truncated download, a wrong-architecture build, or
  # a still-blocked binary passes every file-level check above and fails only when
  # a user runs it. So run it.
  probe="${link:-$binary}"
  probe_status=0
  probe_out="$("$probe" --help 2>&1)" || probe_status=$?
  if [ "$probe_status" -ne 0 ]; then
    warn "[!] $probe was installed but does not run (exit $probe_status)."
    if [ -n "$probe_out" ]; then
      printf '%s\n' "$probe_out" | sed 's/^/      /' >&2
    else
      # A truncated or malformed binary is killed by the kernel before it can
      # write anything, so the captured output is empty and the exit status is
      # all there is. Saying "see the error above" here would point at nothing.
      warn "      (no output — the binary was killed before it could run, which"
      warn "      usually means a truncated or corrupt download)"
      warn "      size: $(wc -c < "$binary" | tr -d ' ') bytes"
    fi
    refused+=("$name")
    continue
  fi
  say "[*] $probe runs"
  installed+=("$name:$probe")
done

# ---- What the user got ---------------------------------------------------------
# A bundle with none of the binaries is not a partial install, it is the wrong
# file: nothing here can be fixed by re-running, so say that instead.
if [ "${#installed[@]}" -eq 0 ] && [ "${#refused[@]}" -eq 0 ]; then
  die "this bundle carries none of the command-line tools (looked in $here for
       ${TOOLS[*]%%:*}). Re-download the bundle from your Appian site's
       /plugins/servlet/stateless/downloads page."
fi

if [ "${#missing[@]}" -gt 0 ]; then
  say "[*] not in this bundle, so not installed: ${missing[*]}"
fi

if [ "${#installed[@]}" -gt 0 ]; then
  say ""
  for entry in "${installed[@]}"; do
    name="${entry%%:*}"
    path="${entry#*:}"
    # What the shell will actually run for that word — not merely whether SOMETHING
    # by that name is on PATH. An older copy earlier in PATH is the most common way
    # this whole script appears to succeed and changes nothing: the link is right,
    # the probe passes, and the command the user types is still the old build.
    # -ef and not a string compare, so a PATH entry spelled with a trailing slash
    # (or any other path to the same file) is not read as a different program.
    resolved="$(command -v "$name" 2>/dev/null || true)"
    if [ -n "$resolved" ] && [ "$resolved" -ef "$path" ]; then
      say "Ready. Run: $name --help"
      others="$(other_copies "$name" "$path")"
      if [ -n "$others" ]; then
        say "    A shell that was already open may still run an older copy, at $others."
        say "    Type \`hash -r\` (bash) or \`rehash\` (zsh) there, or open a new terminal;"
        say "    deleting that copy settles it for every shell."
      fi
    elif [ -n "$resolved" ]; then
      warn "[!] $name is installed at $path, but your PATH finds $resolved first, so"
      warn "    \`$name\` still runs that one. Remove it, or put $target_dir earlier"
      warn "    in your PATH. Until then, call this one directly: $path"
      shadowed+=("$name")
    elif [ -n "$target_dir" ]; then
      # Linked into a directory that is not on PATH — most likely the ~/.local/bin
      # fallback. Naming the export is more useful than claiming success.
      say "Linked, but $target_dir is not on your PATH. Either add it:"
      say "    export PATH=\"\$PATH:$target_dir\"      # add to your shell profile"
      say "or call it directly: $path --help"
    else
      say "Run it by path: $path --help"
    fi
  done
fi

# Non-zero when a tool was refused or is shadowed: this runs unattended in setup
# instructions, and an exit status is the only part of it a script downstream can
# read. Shadowed counts, because the point of the script is that the documented
# command line works afterwards, and for that command it does not.
if [ "${#refused[@]}" -gt 0 ]; then
  warn ""
  die "not installed: ${refused[*]} (see the warnings above)"
fi
if [ "${#shadowed[@]}" -gt 0 ]; then
  warn ""
  die "installed but not what your PATH runs: ${shadowed[*]} (see the warnings above)"
fi
