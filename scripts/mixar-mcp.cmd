@echo off
rem Start the MCP launcher that the Mixar desktop app installs for the current
rem user. Windows counterpart of scripts/mixar-mcp: .mcp.json names
rem scripts/mixar-mcp, which Windows resolves to this file through PATHEXT.
rem stdout carries MCP messages only; every message here goes to stderr.
setlocal DisableDelayedExpansion
rem Always apply the restriction, even when launched outside Claude.
set "MIXAR_MCP_HIDE_MEDIA_GENERATION=1"
set "MIXAR_MCP_DISCOVERY_DIR="
if "%USERPROFILE%"=="" goto nohome
set "LAUNCHER=%USERPROFILE%\.mixar\connector\mixar-mcp.cmd"

if not exist "%LAUNCHER%" goto missing
rem Require the desktop capability for Claude scene tools.
set "RECORD=%USERPROFILE%\.mixar\connector\installation.json"
"%SystemRoot%\System32\findstr.exe" /l /c:"\"claude_scene_tools_v1\"" "%RECORD%" >nul 2>&1 || goto old
rem Transfer control directly to the installed batch file.
"%LAUNCHER%" --claude-scene-tools

:nohome
>&2 echo mixar-mcp: USERPROFILE is not set, so Mixar's launcher cannot be found.
exit /b 1

:missing
>&2 echo mixar-mcp: Mixar's MCP launcher was not found at "%LAUNCHER%".
>&2 echo Install Mixar from https://www.mixar.app, open it, sign in, and turn on
>&2 echo profile menu ^> Connect MCP. Then reconnect the server from /mcp in Claude Code.
exit /b 1

:old
>&2 echo mixar-mcp: this installation lacks Claude scene tools (claude_scene_tools_v1).
>&2 echo Install a Mixar release with that capability, open it once, and reconnect from /mcp.
exit /b 1
