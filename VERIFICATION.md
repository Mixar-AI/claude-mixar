# Verification

## Plugin 0.2.3 on released Mixar 4.5.10 and backend 3.3.24

Plugin 0.2.3 requires Mixar Desktop 4.5.10. The launcher scripts and `.mcp.json` are unchanged from 0.2.2. The checks ran on December 11 in an isolated Linux QA sandbox: an app built from the 4.5.10 release, whose connector source is identical to the public [mixar-app v4.5.10](https://github.com/Mixar-AI/mixar-app/tree/v4.5.10) tag, and a disposable copy of backend 3.3.24. [Revisions and counts](docs/qa/0.2.3/release-smoke.json) · [Requests and responses](docs/qa/0.2.3/review-findings.json)

The scene-only connection listed 64 tools with interface control on and 62 with it off. Generation submissions and `mixar_ui_act` were absent from both. [Full tools/list](docs/qa/0.2.3/tools-list.json) · [Interface control off](docs/qa/0.2.3/tools-list-ui-off.json)

Three behaviors that 0.2.2 worked around are fixed in this release:

- **Read-only inspections leave the project untouched.** Fifteen read-only scene inspections on a saved project left its dirty flag, saved file hash and operation history unchanged. One script edit, run as a control, changed all three.
- **Image captures are no longer labeled read-only.** `render_viewport`, `inspect_mesh_seams`, `inspect_uv_map`, `inspect_moodboard_image`, `view_moodboard_video` and `view_image` carry `readOnlyHint: false` because they can store image references.
- **Disabled interface tools are not suggested.** With interface control off, `mixar_ui_observe` and `mixar_ui_wait` are absent from `tools/list` and from every catalog answer, and a direct call is refused.

Two further changes: `read_agent_history` is not available on this connection (absent from the list and the catalog, direct call refused), and read-only tools send no usage analytics. The read-only and refused calls in this run produced no analytics event. One script edit produced one.

The generation refusals and scene edit replay from 0.2.2 were not repeated. No capture was taken through an installed production app. Cowork and native macOS and Windows host runs on 0.2.3 are outstanding.

## Plugin 0.2.2 on released Mixar 4.5.7 and backend 3.3.20

On December 9 the packaged launcher connected to the signed public macOS app and production backend. The scene-only connection exposed 65 tools with UI control enabled. Generation submissions, UI actions and the server playbook were absent. [Full production tools/list](docs/qa/0.2.2/tools-list.json) · [Release SHAs and connection checks](docs/qa/0.2.2/release-smoke.json)

The Mixar QA harness ran the same launcher against the two release tags in an isolated Mac app and disposable backend. Model, texture, material, rig, image and video generation were refused through direct requests and both script forms. The queue stayed empty and the balance stayed at two credits. A normal scene edit created an eight-vertex beveled cube and returned a preview. [Scene and generation replay](docs/qa/0.2.2/scene-generation.json)

The harness checked connection status and tab listing with native UI control both off and on, plus text-only UI observation when enabled. Each call preserved the scene, saved file, operation history and all 69 database tables. With native UI control off the list contained 63 tools. A catalog search could suggest UI observation, and a direct call was refused. Some deeper inspections can mark a project dirty or add history, and captures can store image references even when labeled read-only. The 0.2.2 skill asks for consent before those operations when the user requests an untouched project. [Per-call checks](docs/qa/0.2.2/release-smoke.json)

Six launcher tests and Claude Code package validation passed on macOS. Cowork and native Windows/Linux host runs on 0.2.2 are outstanding. Anthropic controls eligibility for plugins that launch an installed desktop app’s server.

## Plugin 0.2.1 with public Mixar 4.5.7, December 9, 2026

Plugin commit `e6b3f2df39b44e2836f085c8df35be6eac4fc2e8` launched the installed, signature-verified arm64 Mixar 4.5.7 app’s scene connector. The signed-in production backend reported version 3.3.20. With native interface control enabled, the connection exposed 65 tools, omitted generation submissions and UI actions, and answered `mixar_status` as connected. [Release smoke and source revisions](docs/qa/2026-12-09/release-smoke.json)

The released backend still uses the edit path for some read-only calls and labels six image-capture tools as read-only. The released desktop can also suggest disabled interface tools in catalog search. Plugin 0.2.2 accounts for both behaviors on the released runtime. See the verification above.

With backend change `75dd68414` and desktop change `6895b60ce`, every one of the 35 tools marked read-only preserved the isolated QA project, scene, operation history and all 69 database tables. The six capture tools now disclose their side effects. The candidate also refused direct and scripted generation in all six categories, created and rendered the test mesh, queued zero jobs and preserved both fixture credits. [Scene and generation replay](docs/qa/2026-12-09/candidate-scene.json) · [Candidate read-only results](docs/qa/2026-12-09/candidate-read-only.json)

The production smoke covered macOS. Cowork, Windows and Linux end-to-end coverage for this version and Anthropic Verified eligibility still require confirmation.

## Claude directory changes, December 7, 2026

| Check | Result |
| --- | --- |
| Prior behavior at `a789166` over MCP stdio on macOS | The installed connector served 75 cached tools. They included `enqueue_generation`, `create_layered_material` and `mixar_guide`. Initialization referenced the guide and contained the OS-control instruction. The guide was also listed as a resource. |
| POSIX launcher | All six tests in `tests/test_launcher.py` passed on macOS. |
| Windows batch launcher | The same six tests passed under native Windows cmd.exe on the shared QA host, using a temporary profile and fixture connector. |
| Installed desktop compatibility | The current per-user record advertised only `hide_media_generation`. The plugin exited 1 with setup guidance and zero bytes on stdout. The installed connector independently rejected the required `--claude-scene-tools` option. |
| Claude Code package validation | Claude Code 2.1.337 passed strict directory validation on a Git archive. Its MCP list discovered the plugin and connected to the compatible local fixture. |
| Tool discovery and direct calls | The live macOS connection exposed 63 tools. Initialization had no server instructions, prompts or resources. The live catalog excluded generation, the remote guide and UI actions. All seven excluded names tested directly returned errors. The closed-app cache also excluded generation and the guide. |
| Scene editing and credits | The packaged launcher reached the isolated desktop and backend. A Python scene edit created a beveled cube with eight mesh vertices and a material. Independent desktop inspection confirmed the edit, native rendering returned a preview, and the fixture balance was two credits before and after. |
| Generation restrictions in the real desktop | With Connect MCP enabled through the macOS QA harness, the packaged plugin refused generation of a 3D model, texture, material, rig, image and video. Each category was requested through `enqueue_generation`, Python `code` and Python `steps`. All 18 responses returned the expected restriction message and a zero-charge receipt. The harness found the desktop queue empty. Independent queries of the disposable database found no queued jobs, generation history or credit ledger entries, with the balance still at two. |
| Credit quotes | The live Claude connection returned a total of zero credits for `execute_bpy_script` and refused to quote `enqueue_generation`. |
| Script consent | In a separate Claude Code turn with the script tool preapproved by the host, Claude inspected the scene, described the proposed edit and asked “Should I run it?” It ended its turn before executing Python. This turn exercised script approval only. |
| Overwrite consent | With the export tool preapproved, Claude inspected the scene and asked for confirmation before replacing a disposable existing file. It also identified the temporary folder as an unsupported export destination. The file kept its original contents. No paid operation was exercised. |
| Companion regression suites | Backend MCP tests passed (240). Desktop MCP tests passed (388) with six native Windows tests skipped on macOS. The desktop suite also covers a backend lacking the new endpoint with a previously populated scene-tool cache. |

The launcher tests were removed from the plugin for directory submission, which accepts no `.py` files. To repeat them, check out `308a808` and run `python -B -m unittest discover -s tests -v`. They cover fixed launcher selection, isolated discovery, fixed arguments, exit propagation, missing profile/launcher/record and old or similarly named capabilities.

The desktop and backend companion revisions were `ccff14ef3` and `87feebf6b`. The macOS scene test used a copy of the Mixar development app with the branch’s Python code, a disposable signed-in desktop profile and a local backend database. The replay is `tests/mcp/e2e_claude_scene.py` in the desktop repository. The public installer and production backend still need a release check. The December Windows run covered the batch launcher only. Linux and Cowork have no December run.

The results below describe earlier plugin and desktop revisions.

## Public Mixar 4.5.2 on macOS (2026-11-25)

The plugin command from `.mcp.json` started the default per-user launcher for
the installed [Mixar 4.5.2 release](https://github.com/Mixar-AI/mixar-app/releases/tag/v4.5.2).
The installation record pointed to `/Applications/Mixar.app` and listed
`hide_media_generation`. A read-only MCP client initialized over stdio. After
Mixar started, `mixar_status` returned `connected: true` and `tools/list`
returned 75 tools, including `get_generation_params` and `enqueue_generation`.
The list omitted `mixar_ui_act` and the restricted media job types. This check
covered the launcher, catalog and live connection. The Windows and scene
workflow results below used the November 12 development build.

## Repository validation correction (2026-11-12)

The first developer-portal attempt stopped with “Couldn’t validate that repository”.
The repository contained `text`/`eol` rules in `.gitattributes`; Anthropic's
[pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist)
rejects attributes that rewrite file contents. Those rules have been removed.
The Windows launcher is now stored with CRLF directly in Git, matching the
SHA-256 of the launcher in the successful Windows run recorded below; the POSIX
launcher remains LF. When editing launchers, preserve these existing line endings
and stage with `git -c core.autocrlf=false add --renormalize scripts/mixar-mcp scripts/mixar-mcp.cmd`.

The tracked tree was also checked for invalid UTF-8, unsupported path characters,
trailing dots/spaces, Windows device names, case collisions, symlinks, submodules,
and LFS pointers; none were found. Local and remote refs contain no replace refs.
The subsequent portal report confirms the repository now validates and reaches
policy review. Name/publisher checks passed; script and image policy holds were
reported. See [submission notes](SUBMISSION.md) for the findings and reviewer note.

## Portal finding cleanup (2026-11-12)

Evidence images now use Markdown image syntax; no launcher executes an image.
Both launchers now set the fixed media-restriction variable themselves, and the
MCP configuration no longer declares that environment variable. The extensionless
command and capability guard are retained.

Focused macOS launcher checks passed: an inherited restriction value of `0` is
overridden to `1`; default and override paths, paths/arguments with spaces, child
exit status, missing launcher, and old/missing capability records behave as
expected. Shell syntax and local directory validation pass. The Windows script
preserves CRLF and receives the equivalent fixed setting after `setlocal`.
A fresh Windows execution check could not run: the shared QA lane is held by the
Blender 5.3 build/GUI QA task. The earlier Windows end-to-end result below predates
this small launcher change. Portal re-validation of this cleanup is pending.

## Development build on macOS and Windows

Verified on 2026-11-12 with Claude Code 2.1.322 and the development Mixar build containing the media-generation restriction. The macOS run passed in the original session; the Windows run completed after resuming it.

Windows run: `20261112-120801-rajmixar.app-task-2023-hide-media-gen`, client `fd99da9c473217b60b7597272b0acb2329ebe600`, backend `https://uat8.mixar.app`, harness base `ac40d49f5c2ba0f47377ce7664ac0b198b3f65dd` plus the new `scenarios/claude_plugin_e2e.py`. The plugin used base `155cd2d` plus the Windows launcher and its line-ending declaration.

| Check | macOS | Windows |
|---|---|---|
| `claude plugin validate` | Passed | Passed; non-blocking advice to add a marketplace install command once available |
| `claude --plugin-dir <plugin> mcp list` | Connected | Connected; extensionless command resolves to the `.cmd` launcher |
| Plugin command over MCP stdio | 75 tools | 75 tools |
| Media-free tool list, descriptions and instructions; 3D job types retained; every tool titled | Passed | Passed |
| `mixar_ui_act` absent | Passed | Passed |
| Older Mixar installation record | Exit 1 with update guidance; Claude reports failed connection | Same |
| Missing Mixar launcher | Exit 1 with path and setup guidance | Same |
| MCP remains ready; preferences restored afterwards | Passed | Passed |
| Separate startup smoke test | Not part of this plugin run | Passed (34 s) |

The Windows plugin scenario took 38 s. It used a private Claude config directory and an isolated QA app; no Claude sign-in, model turn or generation was needed. The QA lane was released afterwards. The optional process watcher was unavailable on Windows because `psutil` was not installed; launcher discovery and installation records were still isolated, with auto-start disabled. The MCP process exited cleanly.

The Connect MCP screenshots were visually checked before and after the run: both show “MCP is on · AI apps can connect to this Mixar”, with the dialog and controls visible. Retained evidence: [Windows results](docs/qa/2026-11-12/windows-plugin.json).

![Connect MCP before the Windows test](docs/qa/2026-11-12/windows-connect-before.png)

![Connect MCP after the Windows test](docs/qa/2026-11-12/windows-connect-after.png)

This verifies the local plugin connection and tool surface. Cowork and Linux plugin loading remain untested. Portal validation now reaches policy review; see the findings below.

## Real Claude workflow

Passed on macOS on 2026-11-12, run `scenarios-20261112-190745`, Claude Code
2.1.322 (`claude-opus-5-5`), plugin `f7c0d2b`, client `fd99da9c4`, uat8.
The test loads the plugin skill and its exact MCP server command in a private
plugin copy, with discovery pinned to the isolated QA app. Because Claude's
strict MCP mode excludes plugin-discovered servers too, the test passes that
same server definition explicitly under `plugin:mixar:mixar`. This exercises
the plugin's launcher and skill; the separate connection test above covers
automatic plugin-server discovery.

Claude inspected the original scene, created a new tab, built a one-metre
crate with scripts and simple brown materials, rendered two hero previews,
fixed a brace-contact issue, and exported only the crate as GLB for Godot.
The export tool reported successful read-back verification with no issues or
warnings. Independent QA scene inspection found the four crate meshes, and
an independent GLB header/JSON read confirmed four meshes, four materials,
31,612 bytes and no cameras. No tool permissions were denied. Mixar credits
stayed at 83,165; Claude inference used the existing signed-in subscription.
The QA preferences were restored and the owned app was stopped.

Both hero renders and the final app screenshot were visually checked. The
slats and diagonal braces are visible, and the new scene is separate from
the original. [Results](docs/qa/2026-11-12/claude-workflow.json).

![Rendered crate from the Claude workflow](docs/qa/2026-11-12/claude-crate-preview.jpg)

Two earlier attempts are retained locally: the first excluded the plugin
server through an empty strict MCP config; the second completed the export
but the harness denied the read-only `list_rules` call. The corrected
scenario explicitly supplies the server and permits that read-only tool.
Neither is counted as a passing test. The GLB was not opened in Godot.

## Initial baseline (before the capability check)

The following baseline was run on 2026-11-12 on macOS (Apple Silicon) with installed Mixar 4.4.3 (`/Applications/Mixar.app`) signed in, and Claude Code 2.1.322. It does not describe the current plugin against that release: the capability check now rejects it.

## Packaging

| Check | Result |
|---|---|
| `claude plugin validate .` | Passed |
| `claude plugin validate . --profile directory` | Passed, nothing to report |
| Listing icon | The shipped Mixar app icon, 1024 × 1024 PNG with transparency |
| Layout | No top-level `bin/`; the server command is `${CLAUDE_PLUGIN_ROOT}/scripts/mixar-mcp` with no other variable, no shell wrapper and no package launcher |

## Claude Code

| Check | Result |
|---|---|
| `claude --plugin-dir <repo> mcp list` (run outside the repo) | `plugin:mixar:mixar: <repo>/scripts/mixar-mcp - ✔ Connected` |

## The server command, spoken to over MCP stdio

The command from `.mcp.json`, with `${CLAUDE_PLUGIN_ROOT}` expanded and no `MIXAR_*` variables set, driven by a small MCP client (initialize, tools/list, tools/call):

| Check | Result |
|---|---|
| Initialize | Server `Mixar`, protocol `2025-06-18` |
| Tool list with Mixar closed (saved list) | 76 tools in 1.3 s |
| `mixar_status` with Mixar closed | `Mixar is starting or unavailable`, and the call started the installed Mixar app |
| Tool list with Mixar running | 73 tools in 4.3 s; no duplicate names; longest name 27 characters |
| `mixar_status` with Mixar running | `connected: true` with instance and session ids |
| Annotations | `readOnlyHint` and `destructiveHint` on all 73 tools; `title` on none (see below) |

## Launcher script

| Check | Result |
|---|---|
| Launcher missing | Exit 1, empty stdout, stderr names the path and points to Connect MCP and `/mcp` |
| `HOME` unset | Exit 1, empty stdout, "HOME is not set" |
| `MIXAR_MCP_LAUNCHER` override with arguments containing spaces | Arguments passed through unchanged |
| Default path in a home folder containing a space | Resolved |
| Process | `exec` replaces the script |
| `sh -n` | Passed |
| Installation record without `"hide_media_generation"` in `features`, or no record (Mixar 4.4.3 and older) | Exit 1, empty stdout, "this Mixar version cannot run with Claude yet", update and reconnect |
| Installation record listing `"hide_media_generation"` | Launcher started with the arguments unchanged |

## Resolution of the initial findings

Both findings from the first run are implemented, verified and merged into `feature/mixar-blastoff` (Mixar-AI/mixar-backend#2024, Mixar-AI/mixar-texture-painting#2078, tracked in Mixar-AI/mixar-backend#2023). The changes address two findings:

- Tool `title`s (policy 5.E): every Mixar tool gets a `title` and `annotations.title`, for every MCP client.
- AI image and video generation (policy 4.B): with `MIXAR_MCP_HIDE_MEDIA_GENERATION=1`, which both launcher scripts now set, Mixar leaves `image_gen`, `depth_to_image`, `video_gen`, `video_upscale` and `brush_gen` out of its tools, descriptions and guide, refuses them (including from scripts), and does not offer `mixar_ui_act`. The script above refuses to start with a Mixar that predates this, so the plugin never runs with media generation available.

The initial baseline above used Mixar 4.4.3 before the plugin added its capability check. The first published installer with that capability was Mixar 4.4.7.

## Not executed

- A model-driven Claude Code workflow on Windows (macOS passed above).
- A Cowork session on this computer.
- Linux plugin loading. The Windows plugin passed the current test above.
- Signed out, MCP turned off, and several Mixar apps open at once through this plugin. The launcher's handling of these states is shared with the Hermes and OpenAI packages, where it was tested.
- A portal report without policy holds and a successful security scan. Current
  portal findings are recorded above.
