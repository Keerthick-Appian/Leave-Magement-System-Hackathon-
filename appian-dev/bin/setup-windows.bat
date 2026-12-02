@echo off
setlocal EnableDelayedExpansion
rem
rem One-time setup for this bundle's command-line tools on Windows. Safe to re-run.
rem
rem NOT YET RUN ON WINDOWS. Written against documented behavior; the macOS
rem counterpart was verified end to end, this one has not been. Anything marked
rem VERIFY below is the specific thing to watch on a first real run.
rem
rem The TOOLS list below is every tool the bundle can carry. Whichever .exe files
rem are actually here get installed; one that is absent is reported and skipped,
rem because a bundle that does not carry that tool legitimately does not ship its
rem .exe.
rem
rem Differences from setup-mac.sh, none of them cosmetic:
rem
rem   no quarantine   SmartScreen prompts interactively on first run ("Windows
rem                   protected your PC" -> More info -> Run anyway) and there is
rem                   no attribute to clear beforehand. Nothing to automate.
rem
rem   copy, not link  A symlink needs Developer Mode or an elevated shell on
rem                   Windows, so it fails for exactly the unprivileged user this
rem                   is meant to help. A copy always works. The cost is that
rem                   re-running after a bundle update must re-copy, which is why
rem                   this overwrites unconditionally.
rem
rem   one directory   Both tools are copied into a single directory so there is one
rem                   PATH entry to add rather than one per tool — see the setx
rem                   length limit below.
rem
rem   PATH must be
rem   edited         Windows has no equivalent of /usr/local/bin: no directory is
rem                  both already on PATH and writable by an unprivileged user.
rem                  So unlike macOS this genuinely does modify PATH, via setx on
rem                  the USER PATH (never the machine PATH, which needs admin).
rem
rem                  setx has a hard 1024-character limit and TRUNCATES beyond
rem                  it, which would corrupt the user's PATH. This reads the
rem                  current value from the registry, checks the resulting length
rem                  first, and refuses rather than risk it.
rem
rem                  A setx change reaches new processes only. The current window
rem                  keeps its old PATH; that is why the closing message says to
rem                  open a new terminal.

set "HERE=%~dp0"
set "TARGET_DIR=%LOCALAPPDATA%\Programs\appian-devmcp"
rem Where an earlier version of this script, when sail was the only tool it
rem installed, put sail.exe — and added to PATH. That entry comes BEFORE the one
rem added below, so a copy left there would win every `sail` lookup and a bundle
rem update would silently have no effect.
set "LEGACY_DIR=%LOCALAPPDATA%\Programs\sail"

set "INSTALLED="
set "MISSING="
set "FAILED="

if not exist "%TARGET_DIR%" (
    mkdir "%TARGET_DIR%" 2>nul
    if errorlevel 1 (
        echo error: could not create %TARGET_DIR%
        exit /b 1
    )
)

rem One entry per tool: <command>:<file the bundle ships>. The command is the name
rem documented command lines use; the file is platform-suffixed, which is why
rem nothing finds it by name until this runs.
for %%T in ("appian-dev:appian-dev-windows-amd64.exe" "sail:sail-windows-amd64.exe") do (
    for /f "tokens=1,2 delims=:" %%A in (%%T) do call :install "%%A" "%%B"
)

if not defined INSTALLED (
    if not defined FAILED (
        echo error: this bundle carries none of the command-line tools.
        echo        Looked in: %HERE%
        echo        Re-download the bundle from your Appian site's
        echo        /plugins/servlet/stateless/downloads page.
        exit /b 1
    )
)

if defined MISSING echo [*] not in this bundle, so not installed:!MISSING!

rem ---- The stale copy an earlier version of this script left ---------------------
if exist "%LEGACY_DIR%\sail.exe" (
    del /q "%LEGACY_DIR%\sail.exe" 2>nul
    if exist "%LEGACY_DIR%\sail.exe" (
        echo [!] %LEGACY_DIR%\sail.exe is from an earlier setup and is still on your
        echo     PATH ahead of the new copy, so `sail` will keep running the old one.
        echo     Close any running sail and delete it:
        echo         del "%LEGACY_DIR%\sail.exe"
    ) else (
        echo [*] removed %LEGACY_DIR%\sail.exe, left by an earlier setup
    )
)

rem ---- Put the install directory on the USER PATH --------------------------------
rem Read the persisted USER PATH from the registry rather than using %PATH%.
rem %PATH% is the merged machine+user+session value, and writing it back with
rem setx would copy machine entries into the user PATH permanently.
rem VERIFY: on a profile that has never had a user PATH, the key is absent and
rem this leaves USER_PATH empty, which the empty-case branch below handles.
set "USER_PATH="
for /f "tokens=2,*" %%A in ('reg query HKCU\Environment /v PATH 2^>nul ^| findstr /i "  PATH"') do set "USER_PATH=%%B"

echo !USER_PATH! | find /i "%TARGET_DIR%" >nul
if not errorlevel 1 (
    echo [*] already on your PATH
    goto :done
)

if not defined USER_PATH (
    set "NEW_PATH=%TARGET_DIR%"
) else (
    set "NEW_PATH=!USER_PATH!;%TARGET_DIR%"
)

rem The setx truncation guard. Refusing is the only safe failure here: a
rem truncated PATH breaks unrelated tools and the cause is not obvious later.
rem The decision comes from a substring test, not from :strlen — ~1023 is
rem non-empty exactly when the string is 1024 characters or longer, so it
rem states the limit directly and cannot be off by one. :strlen is only for
rem the number in the message.
set "LEN=0"
call :strlen NEW_PATH LEN
if "!NEW_PATH:~1023!" neq "" (
    echo [!] Your user PATH is !LEN! characters; adding this would exceed the
    echo     1024-character limit that setx truncates at, so PATH was NOT changed.
    echo     Add it yourself via System Properties ^> Environment Variables:
    echo         %TARGET_DIR%
    echo     Or call the tools directly out of that directory.
    goto :done
)

setx PATH "!NEW_PATH!" >nul
if errorlevel 1 (
    echo [!] could not update your PATH. Add this directory manually:
    echo         %TARGET_DIR%
) else (
    echo [*] added %TARGET_DIR% to your user PATH
)

:done
rem Non-zero when a tool could not be installed: this runs unattended in setup
rem instructions, and an exit status is the only part of it a script downstream can
rem read.
if defined FAILED (
    echo.
    echo error: not installed:!FAILED! ^(see the messages above^)
    exit /b 1
)

echo.
echo Ready. Open a NEW terminal ^(this one keeps its old PATH^), then run:
for %%N in (!INSTALLED!) do echo     %%N --help
exit /b 0

rem ---- Install one tool ---------------------------------------------------------
rem No setlocal: the caller reads INSTALLED/MISSING/FAILED back out of this, and
rem carrying a value out through endlocal costs more than it saves. %1 is the
rem command name, %2 the file in this directory.
:install
set "NAME=%~1"
set "FILE=%~2"
set "SOURCE=%HERE%%FILE%"
if not exist "%SOURCE%" (
    set "MISSING=!MISSING! %NAME%"
    goto :eof
)
rem /Y overwrites: re-running after a bundle update must replace the old copy,
rem and a stale .exe reporting success is the failure this avoids.
copy /Y "%SOURCE%" "%TARGET_DIR%\%NAME%.exe" >nul
if errorlevel 1 (
    echo [!] could not copy %FILE% to %TARGET_DIR%
    echo     If %NAME% is currently running, close it and re-run this script.
    set "FAILED=!FAILED! %NAME%"
    goto :eof
)
echo [*] installed %TARGET_DIR%\%NAME%.exe
rem Prove it actually runs. Same reasoning as the macOS script: a copied file and a
rem PATH entry are both trivially verifiable and prove nothing. A truncated
rem download or a wrong-architecture build passes every check above and fails only
rem for a user. Called by full path because this window's PATH predates the setx.
"%TARGET_DIR%\%NAME%.exe" --help >nul 2>&1
if errorlevel 1 (
    echo [!] %NAME% was installed but does not run. Output:
    "%TARGET_DIR%\%NAME%.exe" --help
    echo     If Windows blocked it, SmartScreen may need "More info" -^> "Run anyway"
    echo     on a first manual run.
    set "FAILED=!FAILED! %NAME%"
    goto :eof
)
echo [*] %NAME% runs
set "INSTALLED=!INSTALLED! %NAME%"
goto :eof

rem strlen via a doubling scan: cmd has no length operator, and the naive
rem character-by-character loop is slow enough to be noticeable on a long PATH.
rem The steps must start above the longest string this can be handed or the scan
rem saturates and silently reports their sum: 512-down-to-1 caps at 1023, so
rem every PATH at or over the limit would read as 1023. 8192 covers the 8191
rem character ceiling on the environment block.
:strlen
setlocal EnableDelayedExpansion
set "s=!%~1!#"
set "len=0"
for %%A in (8192 4096 2048 1024 512 256 128 64 32 16 8 4 2 1) do (
    if "!s:~%%A!" neq "" (
        set /a len+=%%A
        set "s=!s:~%%A!"
    )
)
endlocal & set "%~2=%len%"
goto :eof
