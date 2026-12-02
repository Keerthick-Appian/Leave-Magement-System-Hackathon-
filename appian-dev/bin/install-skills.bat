@echo off
setlocal enabledelayedexpansion
rem install-skills.bat - install the bundled Appian skill corpus into your AI client(s) on Windows.
rem Mirrors install-skills.sh: detects %USERPROFILE%\.kiro, .claude, .codex and installs
rem into <client>\skills\appian. On update, replaces a pristine copy wholesale; if you have
rem edited the installed copy it stages the new version to <client>\skills\appian.incoming
rem and leaves yours alone. Pass --force to replace regardless.
rem
rem Note: this batch handles the common easy-mode paths. For manifest-based edit detection
rem it defers to a conservative rule — if a prior install exists and --force was not passed,
rem it stages to appian.incoming rather than risk overwriting edits.

set "SCRIPT_DIR=%~dp0"
set "SKILLS_SRC=%SCRIPT_DIR%..\skills\appian"
set "FORCE=0"
set "ONLY_CLIENT="
set "EXPLICIT_DIR="

:parse
if "%~1"=="" goto afterparse
if /I "%~1"=="--force" ( set "FORCE=1" & shift & goto parse )
if /I "%~1"=="--skills-client" ( set "ONLY_CLIENT=%~2" & shift & shift & goto parse )
if /I "%~1"=="--skills-dir" ( set "EXPLICIT_DIR=%~2" & shift & shift & goto parse )
if /I "%~1"=="-h" goto usage
if /I "%~1"=="--help" goto usage
echo unknown argument: %~1 & exit /b 1
:afterparse

if not exist "%SKILLS_SRC%\" (
  echo error: skill corpus not found at %SKILLS_SRC% ^(is this the extracted bundle?^)
  exit /b 1
)

if defined EXPLICIT_DIR (
  call :install "custom" "%EXPLICIT_DIR%"
  goto done
)

if defined ONLY_CLIENT (
  call :client_dir "%ONLY_CLIENT%" TARGET
  call :install "%ONLY_CLIENT%" "!TARGET!"
  goto done
)

set "ANY=0"
for %%C in (kiro claude codex) do (
  call :client_dir "%%C" TARGET
  if exist "!TARGET!\" ( set "ANY=1" & call :install "%%C" "!TARGET!" )
)
if "%ANY%"=="0" (
  echo No AI client detected ^(looked for %USERPROFILE%\.kiro, .claude, .codex^).
  echo Re-run with --skills-dir PATH or --skills-client kiro^|claude^|codex.
  exit /b 1
)
goto done

:client_dir
if /I "%~1"=="kiro"   set "%~2=%USERPROFILE%\.kiro"
if /I "%~1"=="claude" set "%~2=%USERPROFILE%\.claude"
if /I "%~1"=="codex"  set "%~2=%USERPROFILE%\.codex"
exit /b 0

:install
set "LABEL=%~1"
set "SKILLS_PARENT=%~2\skills"
set "DEST=%~2\skills\appian"
echo * %LABEL% (%DEST%)

rem Symlink/junction guard: if the destination or its skills\ parent is a reparse
rem point (symlink or junction), it points somewhere the user chose deliberately
rem (often a git repo or dotfiles checkout). Writing through it would clobber that
rem target, so skip. dir /AL lists only reparse points in a directory.
set "IS_LINK="
for /f "delims=" %%L in ('dir /AL /B "%~2\skills" 2^>nul ^| findstr /X /I "appian"') do set "IS_LINK=1"
for /f "delims=" %%L in ('dir /AL /B "%~2" 2^>nul ^| findstr /X /I "skills"') do set "IS_LINK=1"
if defined IS_LINK (
  echo     Skipped - %DEST% ^(or its skills folder^) is a symlink/junction.
  echo     Not writing through it. Update that location directly, or remove the
  echo     link and re-run to install a managed copy here.
  exit /b 0
)

if not exist "%DEST%\" (
  xcopy /E /I /Q /Y "%SKILLS_SRC%" "%DEST%" >nul
  echo     installed ^(new^).
  exit /b 0
)

rem Empty destination has nothing to preserve — install into it.
set "HAS_FILES="
for /f "delims=" %%F in ('dir /A:-D-H-S /B /S "%DEST%" 2^>nul') do set "HAS_FILES=1"
if not defined HAS_FILES (
  xcopy /E /I /Q /Y "%SKILLS_SRC%" "%DEST%" >nul
  echo     installed ^(nothing to preserve at destination^).
  exit /b 0
)

if "%FORCE%"=="1" (
  rmdir /S /Q "%DEST%"
  xcopy /E /I /Q /Y "%SKILLS_SRC%" "%DEST%" >nul
  echo     replaced ^(--force^).
  exit /b 0
)

rem Stage the new version alongside for the user to handle.
set "INCOMING=%~2\skills\appian.incoming"
if exist "%INCOMING%\" rmdir /S /Q "%INCOMING%"
xcopy /E /I /Q /Y "%SKILLS_SRC%" "%INCOMING%" >nul

if not exist "%DEST%\.bundle-manifest" (
  rem No manifest: not installed by this bundle system, so we can't tell whether
  rem the user edited it. Expected on the FIRST install of the bundled flow.
  echo     Existing skills found, but no install manifest - can't tell if you've
  echo     edited them, so not overwriting.
  echo     The new version is staged at %INCOMING%
  echo     Run with --force for a clean copy, or update your local copy yourself.
  exit /b 0
)

rem Manifest present: compare each installed file against ITS OWN manifest (not
rem the incoming bundle) so a genuine upstream update is NOT mistaken for a user
rem edit. Mirrors _is_pristine in install-skills.sh.
call :is_pristine "%DEST%"
if %ERRORLEVEL%==0 (
  rem Unmodified — smooth overwrite (majority path). Clean up the incoming copy.
  if exist "%INCOMING%\" rmdir /S /Q "%INCOMING%"
  rmdir /S /Q "%DEST%"
  xcopy /E /I /Q /Y "%SKILLS_SRC%" "%DEST%" >nul
  echo     updated ^(no local edits detected^).
  exit /b 0
)
echo     LOCAL EDITS DETECTED - not overwriting.
echo     The new version is staged at %INCOMING%
echo     Merge it in as you see fit, or re-run with --force to replace your copy.
exit /b 0

rem is_pristine DEST -> exit 0 if every manifest file matches on disk AND no
rem extra non-manifest files exist; exit 1 otherwise (edited/added/removed).
:is_pristine
setlocal enabledelayedexpansion
set "PDEST=%~1"
set "MF=%PDEST%\.bundle-manifest"
if not exist "%MF%" endlocal & exit /b 1
rem Check each manifest entry: file present and SHA-256 matches. tokens=1* puts
rem the hash in %%A and the REST of the line (the rel path, which may contain
rem spaces) in %%B — matching how install-skills.sh reads the remainder.
for /f "usebackq tokens=1*" %%A in ("%MF%") do (
  set "HASH=%%A"
  set "REL=%%B"
  if /I not "!HASH:~0,8!"=="version=" if not "!REL!"=="" (
    set "FP=%PDEST%\!REL:/=\!"
    if not exist "!FP!" endlocal & exit /b 1
    set "GOT="
    for /f "skip=1 tokens=* delims=" %%H in ('certutil -hashfile "!FP!" SHA256 2^>nul') do if not defined GOT set "GOT=%%H"
    set "GOT=!GOT: =!"
    if /I not "!GOT!"=="!HASH!" endlocal & exit /b 1
  )
)
rem Detect user-ADDED files: any file on disk not in the manifest (excluding the
rem manifest itself) means the tree is not pristine.
for /f "delims=" %%F in ('dir /A:-D-H-S /B /S "%PDEST%" 2^>nul') do (
  set "FULL=%%F"
  set "R=!FULL:%PDEST%\=!"
  if /I not "!R!"==".bundle-manifest" (
    findstr /C:"  !R:\=/!" "%MF%" >nul 2>&1 || ( endlocal & exit /b 1 )
  )
)
endlocal & exit /b 0

:usage
echo install-skills.bat [--skills-client kiro^|claude^|codex] [--skills-dir PATH] [--force]
exit /b 0

:done
echo.
echo Done.
endlocal
