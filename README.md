# Mixar for Claude

Connect Claude to the scene open in the Mixar desktop app. Inspect objects, model with Python, edit shader nodes and armatures, render previews, and export assets for Unity, Unreal or Godot. Python scripts run inside Mixar with your account’s privileges. Claude asks before running a script, overwriting a file or spending Mixar credits.

The plugin has two parts:

- `.mcp.json` starts the MCP server that the Mixar desktop app installs for the signed-in user, through `scripts/mixar-mcp` (`scripts/mixar-mcp.cmd` on Windows).
- `skills/mixar` teaches Claude the Mixar workflow: check that Mixar is ready, read the scene, build in small steps, verify each change with a render, and deliver.

## Requirements

- Mixar Desktop 4.5.10 or later on macOS or Windows (Linux is expected to work but is not yet verified), with a Mixar account signed in and **Connect MCP** turned on. Both are done once in Mixar's interface.
- Claude running on the same computer as Mixar: Claude Code (terminal, IDE extensions or the desktop app's Code tab), or a Cowork session that runs on your computer. Chat on claude.ai, in the desktop app and on mobile does not start local MCP servers, so it cannot use this plugin.
- An internet connection: Mixar's tools run through Mixar's backend under your account.

You do not need a Mixar API key, a token or a separate Python or Node.js installation. The launcher runs on the Python that ships inside Mixar.

Mixar Desktop 4.5.7 and later include the scene-only connector. The plugin checks for `claude_scene_tools_v1` in the installed connector record and requests that mode at startup. If the capability is missing, update Mixar, open it once and reconnect Claude. See the [verification results](VERIFICATION.md).

## Set up

1. Install Mixar from https://www.mixar.app, open it and sign in.
2. In Mixar, open the profile menu > **Connect MCP** and check that the status line reads "MCP is on".
3. Add this plugin in Claude, then start a new Claude Code session (or run `/mcp` and reconnect the `mixar` server).
4. Ask Claude: "Is Mixar ready? Check the connection without changing my scene."

To try a local copy of this repository in Claude Code, run `claude --plugin-dir /path/to/claude-mixar`.

If you added Mixar to Claude Code by hand before, remove that entry (`claude mcp remove mixar`) so each Mixar tool is listed once. [Setup and troubleshooting](skills/mixar/references/setup.md) covers the failure messages and what to do about each.

## Example prompts

- "Check whether Mixar is connected and list my open scene tabs without changing the project."
- "In a new scene tab, model a one-metre low-poly wooden crate with scripts, check its size and show me a preview."
- "Export the crate for Godot as a GLB to my Downloads folder and tell me whether the export verification passed."
- "Inspect the crate’s UV map and tell me which faces need attention."

## What Claude can do with it

| Area | Tools |
|------|-------|
| Readiness | `mixar_status`, `mixar_ui_context` |
| Read the scene | `scene_overview`, `scene_hierarchy`, `get_object_details`, `inspect_geometry` |
| Build | `execute_bpy_script`, `move_groups`, `place_camera` |
| Assets and materials | `search_asset_library`, `list_terrain_assets`, `get_paint_layer_stack`, `set_paint_layer_parameters` |
| Verify | `render_viewport`, `view_image`, `inspect_uv_map`, `inspect_mesh_seams` |
| Deliver | `export_scene` (`unreal`, `unity`, `godot`, `web`, `ar` and `print` presets), `export_asset`, `render_scene_image`, `render_scene_video` |
| Scene tabs and projects | `mixar_scene_new`, `mixar_scenes`, `mixar_scene_switch`, `mixar_scene_close`, `mixar_projects`, `mixar_project_open` |
| Account | `mixar_credit_balance`, `mixar_tool_quote` |

The live tool list comes from the running Mixar app and can change between Mixar releases. On 4.5.10, tools marked read-only leave the project as it is. Image captures are not marked read-only because they can store references, so the plugin asks before using them on a request to leave the project untouched.

## What the plugin runs, sends and fetches

Read this before installing.

- **Runs a program from the installed Mixar app.** `scripts/mixar-mcp` is a short shell script that runs `~/.mixar/connector/mixar-mcp`, a launcher the Mixar desktop app writes for the current user. On Windows, `scripts/mixar-mcp.cmd` runs `%USERPROFILE%\.mixar\connector\mixar-mcp.cmd`. That launcher runs Mixar's bundled MCP server on Mixar's embedded Python. The plugin itself contains no compiled code, installs no packages and downloads nothing.
- **Runs Python inside Mixar.** `execute_bpy_script` and other scene tools run Python in the Mixar process with your user account's privileges. Mixar blocks some modules in these scripts, but a loopback connection is not a security sandbox.
- **Can start Mixar.** A tool call made while Mixar is closed may open the installed Mixar app, and Mixar stays open after Claude exits. Listing tools never starts Mixar.
- **Talks to Mixar over loopback, and Mixar talks to its backend.** The launcher connects to the desktop app on `127.0.0.1` with a per-launch token. The desktop app forwards tool calls to Mixar's backend (`api.mixar.app`) under your signed-in account.
- **AI generation is disabled for Claude.** The required mode excludes AI jobs for models, textures, materials, rigs, images and video, including jobs requested by scene scripts. Existing assets, procedural scene edits and native still or animation renders are supported.
- **Credit quotes.** `mixar_tool_quote` reports the price of a tool available to Claude. The Claude connection rejects both `enqueue_generation` and requests to quote it. In Mixar connections that offer the queue, the quote returns `generation_billing: existing_job_queue` with no total. Mixar prices the job separately from its model and parameters.
- **Reads outside the plugin folder.** The launcher reads `~/.mixar/` (its settings, the saved tool list and the discovery records of running Mixar apps). It never reads your Mixar login: the desktop app attaches its own sign-in to each call.
- **Sends no analytics of its own.** The plugin collects nothing. Mixar's own usage analytics are described below.
- **Does not update itself.** New plugin versions arrive through the Claude plugin directory. Mixar updates through its own updater, outside this plugin.

## Privacy Policy

This plugin is an adapter: it stores no data and sends nothing itself. Everything it starts is part of the Mixar desktop app, which is covered by the [Mixar Privacy Policy](https://www.mixar.app/legal/privacy-policy). In summary:

- **Data collected.** When Claude calls a Mixar tool, Mixar receives the tool's inputs (including any prompts and scripts Claude writes), the scene data the tool needs, and its results. Mixar receives only the tool calls Claude makes, not your Claude conversation.
- **Use and storage.** Mixar's backend runs each tool call under your account and keeps a diagnostic record of it (inputs, prompts within them, results and technical context) for troubleshooting and service improvement. Mixar does not currently use your content or usage data to train or fine-tune AI models.
- **Sharing with third parties.** Claude’s scene tools exclude AI asset generation. For Mixar’s wider use of service providers, see its Privacy Policy.
- **Retention.** Mixar deletes diagnostic records of MCP tool calls within 30 days of collection, and their backup copies within 7 days of the backup's creation. Desktop usage analytics are kept for 30 days.
- **Usage analytics.** Mixar's desktop usage analytics are on by default and can be turned off under **Edit > Preferences > System > Privacy > Share Usage Data**. Turning them off does not stop the diagnostic records above.
- **Contact.** Privacy questions and deletion requests: support@mixar.app.

## Support

- Setup and troubleshooting: [skills/mixar/references/setup.md](skills/mixar/references/setup.md)
- Help, bug reports and security concerns: support@mixar.app or https://www.mixar.app/contact
- Source and issues: https://github.com/Mixar-AI/claude-mixar

## Platforms

| Platform | Status | Launcher the plugin starts |
|----------|--------|----------------------------|
| macOS | 0.2.2 connected to the public 4.5.7 release. 0.2.3 has not been run on a Mac host. See [verification](VERIFICATION.md) | `~/.mixar/connector/mixar-mcp` |
| Linux | 0.2.3 launcher verified against the 4.5.10 release in a QA sandbox. See [verification](VERIFICATION.md) | `~/.mixar/connector/mixar-mcp` (written when Mixar first runs) |
| Windows | Version 0.2.0 launcher verified in native cmd.exe. The November 12 end-to-end run used the earlier plugin | `%USERPROFILE%\.mixar\connector\mixar-mcp.cmd` |

Both platforms use the same `.mcp.json`. Claude Code 2.1.322 resolves the extensionless `scripts/mixar-mcp` command to its `.cmd` counterpart on Windows.

## License

The plugin's scripts, skill and documentation are under the MIT license (see `LICENSE`). The bundled Mixar icon is a Mixar brand asset under `licenses/LicenseRef-Mixar-Brand.txt`; the MIT license grants no rights to Mixar's names or logos. Mixar itself is a separate product under its own license. Mixar is made by Adeveda Enterprises Private Limited.
