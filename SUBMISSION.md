# Directory submission

Submit through https://claude.ai/directory/manage using **Plugin bundle**.
This plugin launches a local server; it is not a remote MCP connector listing.
Official instructions: https://claude.com/docs/plugins/submit.

## Source and listing

| Field | Value |
|---|---|
| Repository | `Mixar-AI/claude-mixar` |
| Plugin path | Leave empty (repository root) |
| Branch | `main` |
| Name / display name | `mixar` / Mixar |
| Company | Adeveda Enterprises Private Limited |
| Website | https://www.mixar.app |
| Support / review contact | support@mixar.app |
| Privacy policy | https://www.mixar.app/legal/privacy-policy |
| Documentation | This repository's README and `skills/mixar/references/setup.md` |
| Icon | The bundled Mixar icon declared in the manifest |

Connect a GitHub account with write access, and allow the Claude GitHub App
to read this repository if the portal requires it. The repository is public
as of 2026-11-12, so no visibility change is needed before publication.

Click **Validate**. Fix all blocking findings and validate again after each
push: validation applies to one commit. The launcher calls Mixar's installed
program, so the portal holds it for manual review. Local CLI validation is not
the portal/security scan.

## December 3 Verified request

Anthropic declined the Verified request for this plugin. The reviewer asked for six changes before a new request. The reviewer also said eligibility for plugins that start a desktop app’s own server awaits a rule from Anthropic.

| Review point | What to verify before requesting review again |
| --- | --- |
| AI generation | A compatible desktop and backend omit generation tools and reject AI jobs, including calls through scripts. Native modelling and rendering work. |
| Python and consent | The listing identifies in-app Python execution. The bundled skill asks for approval before scripts, file overwrites and credit spending. |
| Launcher selection | The plugin starts the Mixar-installed connector at its fixed per-user path. Windows uses the system copy of `findstr.exe`. |
| Playbook | The workflow ships in `skills/mixar/SKILL.md`. Check the live and cached catalogs, initialization, resources and prompts for runtime playbook delivery. |
| Interface instructions | Check both the skill and the server instructions for the reviewer’s requested removal. |
| Credit quotes | The README distinguishes a direct-tool quote from separately billed queue jobs. |

The case is closed. Anthropic directs the publisher to its Help and appeals page for the timing of another request.

## December 14: conditions for plugins that start a desktop app's server

Anthropic's directory contact described the rule that covers this plugin once the organization is Verified. The contact also advised resubmitting with AI-generated 3D models, textures and rigs off for Claude; all AI generation is already off on this connection (item 1 above).

| Condition | Where it is met |
| --- | --- |
| The app and server are the publisher's own | Mixar Desktop and its MCP server are Mixar's. |
| The plugin starts the server by a PATH command or a small readable launcher in the plugin folder, and neither downloads or installs anything | `scripts/mixar-mcp` and `scripts/mixar-mcp.cmd` only check the installed connector and start it. |
| The README lists the server's tools, what each does and which run code, and is kept current | README [Tools](README.md#tools) lists all 64 tools from the 4.5.10 tools/list. Update it with each Mixar release (below). |
| The description says the app has to be installed | The manifest description and the README start with "Requires the Mixar desktop app". |
| A tool that runs code Claude writes says so, and what it can reach, in the listing and in the tool | Manifest description and README; the tool's own description from backend https://github.com/Mixar-AI/mixar-backend/pull/2291, which ships with the next regular backend release. It must be live before Anthropic's manual review. |
| Permission prompts stay on and nothing approves a run for the user | The plugin ships no permission settings. The skill asks before every script and never suggests approving scripts in advance. |
| The code tool is marked destructive | `execute_bpy_script` has `destructiveHint: true`. |
| The privacy policy covers anything sent off the computer | https://www.mixar.app/legal/privacy-policy sections 2.2 and 9 cover MCP tool inputs, results and their retention. |

After pushing, select **Check for new commits**. The automatic check is expected to refuse the plugin until the organization is Verified, as it did on December 9. Then request Verified again when the portal allows it.

**With each Mixar release:** capture the Claude connection's tools/list, and update the README Tools table and the tool counts to match it.

## Data handling answers

Use these descriptions to answer the portal's exact questions; do not describe
the plugin as processing no personal data simply because the adapter stores none.

- **Personal data:** Mixar processes the tool inputs, relevant scene data and
  results under the user's signed-in account. Inputs may contain personal data.
  The adapter does not read Claude conversation history or Mixar login secrets.
- **Destinations:** the local launcher reaches Mixar over authenticated loopback.
  Mixar forwards scene tool calls to its own backend, `api.mixar.app`.
  This plugin excludes AI generation jobs.
- **Retention:** diagnostic tool-call records are retained for up to 30 days;
  isolated backup copies for up to 7 days from backup creation, subject to the
  privacy policy's lawful exceptions. Desktop usage analytics are retained for
  30 days and can be disabled in Mixar. Scene files and exports remain on the
  user's computer until the user removes them.
- **Children:** the service is intended for people who have reached the age of
  majority in their jurisdiction, as stated in the privacy policy.

## Review examples

1. "Check whether Mixar is connected and list my open scene tabs without changing the project."
2. "In a new scene tab, use scripts and simple materials to build a one-metre
   wooden shipping crate. Render a hero preview and correct visible problems.
   Do not use AI generation or paid materials."
3. "Export only the crate meshes as GLB for Godot to Downloads. Check the
   exported file and tell me whether verification passed."

Provide reviewers a dedicated standard Mixar account with sample data through
the portal's private reviewer channel when requested. Never put reviewer
credentials in this repository. Do not supply the shared QA account or dev-bypass
credentials.

## Release and portal status

Submit plugin 0.2.4 against the released Mixar Desktop 4.5.10. Before the manual review that follows a Verified request, check that production serves the script tool's new description from https://github.com/Mixar-AI/mixar-backend/pull/2291. Plugin 0.2.4 changes only the manifest description, the README and the skill; its launcher and connection are those of 0.2.3. Include the [revisions and connection checks](docs/qa/0.2.3/release-smoke.json), the [complete catalog](docs/qa/0.2.3/tools-list.json) and the [requests and responses](docs/qa/0.2.3/review-findings.json). The generation and scene replay is still the [0.2.2 run](docs/qa/0.2.2/scene-generation.json). Keep automatic publishing off pending Anthropic’s eligibility decision. [Verification](VERIFICATION.md)
