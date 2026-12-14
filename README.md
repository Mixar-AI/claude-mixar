# Mixar for Claude

Requires the Mixar desktop app (4.5.10 or later), installed and signed in. Connect Claude to the scene open in Mixar. Inspect objects, model with Python, edit shader nodes and armatures, render previews, and export assets for Unity, Unreal or Godot. Python scripts run inside Mixar with your account’s privileges. Claude asks before running a script, overwriting a file or spending Mixar credits.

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

## Tools

Mixar Desktop 4.5.10 lists these 64 tools on this connection (62 when interface control is off). The list comes from the running Mixar app and is updated here with each Mixar release; [docs/qa/0.2.3/tools-list.json](docs/qa/0.2.3/tools-list.json) is the full response, with each tool's schema and annotations.

- **Runs code:** only `execute_bpy_script` runs code that Claude writes. Every other tool runs Mixar's own built-in code.
- **Changes the project:** "No" tools are marked read-only and leave the project as it is. Image tools are not marked read-only because they can store an image reference, so Claude asks before using them on a request to leave the project untouched.
- **AI generation:** no tool on this connection starts AI generation. See below.

### Connection and account

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `mixar_status` | Check that Mixar is open, signed in and connected, and which scene tab this connection uses. | No | No |
| `mixar_ui_context` | Show whether Mixar's interface is ready, and choose which running Mixar app and scene tab this connection uses. | Only which app and tab this connection uses | No |
| `mixar_ui_observe` | Read the visible Mixar controls and regions. Listed only when **Let AI apps control Mixar’s interface** is on. | No | No |
| `mixar_ui_wait` | Wait for a visible control to appear or disappear. Listed only when interface control is on. | No | No |
| `mixar_ui_call_status` | Check the result of an earlier interface action without repeating it. | No | No |
| `mixar_call_status` | Check the result of an earlier tool call without repeating it or charging again. | No | No |
| `mixar_tool_catalog` | List the tools on this connection with a one-line summary and price. | No | No |
| `mixar_credit_balance` | Show the account's Mixar credit balance. | No | No |
| `mixar_tool_quote` | Show the credit price of a tool on this connection. | No | No |

### Scene tabs and projects

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `mixar_scenes` | List the open scene tabs. | No | No |
| `mixar_scene_new` | Open a new scene tab and work in it. | Yes: adds a tab | No |
| `mixar_scene_switch` | Switch this connection to another open scene tab and show it. | Only which tab is shown | No |
| `mixar_scene_close` | Close a scene tab. Its chat moves to History. | Yes | No |
| `mixar_projects` | List recent project files and whether the open file has unsaved changes. | No | No |
| `mixar_project_open` | Open a recent project in place of the open file. | Yes | No |

### Read the scene

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `scene_overview` | Summarise the open scene: objects, camera, units and sizes. | No | No |
| `scene_hierarchy` | List every object with its children and materials. | No | No |
| `roots` | List the top-level objects. | No | No |
| `children` | List one object's direct children. | No | No |
| `descendants` | List everything under one object. | No | No |
| `ancestors` | List an object's parent chain. | No | No |
| `describe_object` | Describe one object: type, collection, parent and children. | No | No |
| `get_object_details` | Show named objects' bounds, transforms, mesh statistics, materials, modifiers and other details. | No | No |
| `list_scene_meshes` | List mesh objects by their stable names. | No | No |
| `inspect_assembly` | Inspect a grouped asset as one assembly. | No | No |
| `measure_groups` | Measure collections: object count and bounding box in metres. | No | No |

### Check and look

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `inspect_geometry` | Measure contact, resting and clearance between objects. | No | No |
| `inspect_spatial_constraints` | Check support, mounting or clearance between existing objects. | No | No |
| `render_viewport` | Capture an image of the scene for checking. | Stores an image reference | No |
| `view_image` | Show stored captures, renders and Moodboard images again. | Stores an image reference | No |
| `inspect_uv_map` | Show a mesh's UV layout as an image. | Stores an image reference | No |
| `inspect_mesh_seams` | Show a mesh's UV seams as an image. | Stores an image reference | No |

### Build and edit

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `execute_bpy_script` | Run a Python script that Claude writes inside Mixar to build or change the scene. See [What the plugin runs, sends and fetches](#what-the-plugin-runs-sends-and-fetches) for what the script can reach. | Yes | **Yes: Python that Claude writes** |
| `move_groups` | Move whole collections together. | Yes | No |
| `place_camera` | Create, position and aim a camera, and make it the render camera. | Yes | No |

### Assets

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `search_asset_library` | Search the user's own 3D asset library by appearance. | No | No |
| `list_library_assets` | List the user's library assets. | No | No |
| `append_library_asset` | Add one library asset to the scene. | Yes | No |
| `list_terrain_assets` | List ready-made vegetation and rock assets. | No | No |
| `import_terrain_asset` | Add one vegetation or rock asset to the scene. | Yes | No |

### Paint materials

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `get_paint_channels` | List the channels (base colour, roughness and so on) of an object's paint material. | No | No |
| `get_paint_layer_stack` | List an object's paint layers, masks and visibility. | No | No |
| `set_paint_layer_parameters` | Change a paint layer's settings. | Yes | No |
| `set_layer_channel_override` | Set one channel of a paint layer to a fixed value. | Yes | No |
| `toggle_layer_visibility` | Show or hide a paint layer. | Yes | No |
| `remove_paint_layer` | Remove a paint layer. | Yes | No |

### Moodboard

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `list_moodboard_images` | List Moodboard images and videos. | No | No |
| `inspect_moodboard_image` | Open a Moodboard image to look at it. | Stores an image reference | No |
| `view_moodboard_video` | Watch a Moodboard video. | Stores an image reference | No |
| `crop_moodboard_image` | Crop part of a Moodboard image into a new image. | Yes | No |
| `arrange_moodboard_grid` | Arrange Moodboard images in a grid. | Yes | No |
| `export_moodboard_images` | Save Moodboard images to files on your computer. | Writes files | No |

### Render and export

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `render_scene_image` | Render a still image with Mixar's renderer. It appears in Moodboard. | Yes | No |
| `render_scene_video` | Render the scene's animation to an MP4 video. It appears in Moodboard. | Yes | No |
| `export_scene` | Export the scene to a file for Unreal, Unity, Godot, the web, AR or 3D printing. | Writes a file | No |
| `export_asset` | Export an asset package: mesh, textures and a manifest. | Writes files | No |

### Operation history

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `list_operations` | List recent recorded operations in the scene. | No | No |
| `get_operation` | Show one recorded operation, including its script when saved. | No | No |
| `operations_for_object` | List the operations that affected an object. | No | No |
| `operation_history_summary` | Summarise the agent and manual operations in the scene. | No | No |

### Saved preferences

| Tool | What it does | Changes the project | Runs code |
|------|--------------|---------------------|-----------|
| `list_rules` | List the user's saved preferences. | No | No |
| `add_rule` | Save a standing preference the user asks for. | Yes: saved preferences | No |
| `update_rule` | Change a saved preference. | Yes: saved preferences | No |
| `remove_rule` | Delete a saved preference. | Yes: saved preferences | No |

## What the plugin runs, sends and fetches

Read this before installing.

- **Runs a program from the installed Mixar app.** `scripts/mixar-mcp` is a short shell script that runs `~/.mixar/connector/mixar-mcp`, a launcher the Mixar desktop app writes for the current user. On Windows, `scripts/mixar-mcp.cmd` runs `%USERPROFILE%\.mixar\connector\mixar-mcp.cmd`. That launcher runs Mixar's bundled MCP server on Mixar's embedded Python. The plugin itself contains no compiled code, installs no packages and downloads nothing.
- **Runs Python that Claude writes, inside Mixar.** `execute_bpy_script` is the only tool that runs code Claude writes. It is marked destructive, and Claude asks before each script. Claude Code's permission prompts stay on: the plugin approves nothing for you. The script runs in the Mixar process with your user account's privileges. It can:
  - read and change the open scene;
  - read any file your account can read;
  - save and export files through Blender's operators (its own `open()` writes only to the temporary folder);
  - download from Amazon S3 and Cloudflare R2 addresses.

  It cannot start programs, use the shell, import `os`, `sys`, `subprocess` or `socket`, or open other network connections. These checks are Mixar's own; a loopback connection is not a security sandbox. The script, its printed output and its results go to Mixar's backend as described under Privacy Policy below.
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
| macOS | 0.2.2 connected to the public 4.5.7 release. 0.2.3 and 0.2.4 have not been run on a Mac host. See [verification](VERIFICATION.md) | `~/.mixar/connector/mixar-mcp` |
| Linux | 0.2.3 launcher verified against the 4.5.10 release in a QA sandbox. See [verification](VERIFICATION.md) | `~/.mixar/connector/mixar-mcp` (written when Mixar first runs) |
| Windows | Version 0.2.0 launcher verified in native cmd.exe. The November 12 end-to-end run used the earlier plugin | `%USERPROFILE%\.mixar\connector\mixar-mcp.cmd` |

Both platforms use the same `.mcp.json`. Claude Code 2.1.322 resolves the extensionless `scripts/mixar-mcp` command to its `.cmd` counterpart on Windows.

## License

The plugin's scripts, skill and documentation are under the MIT license (see `LICENSE`). The bundled Mixar icon is a Mixar brand asset under `licenses/LicenseRef-Mixar-Brand.txt`; the MIT license grants no rights to Mixar's names or logos. Mixar itself is a separate product under its own license. Mixar is made by Adeveda Enterprises Private Limited.
