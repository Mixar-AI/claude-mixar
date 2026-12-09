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

Submit plugin 0.2.2 against the released Mixar Desktop 4.5.7 and backend 3.3.20 when the portal allows another request. Include the [release SHAs and connection checks](docs/qa/0.2.2/release-smoke.json), the [complete catalog](docs/qa/0.2.2/tools-list.json) and the [generation and scene replay](docs/qa/0.2.2/scene-generation.json). For a request to leave the project untouched, demonstrate connection status and tab listing. The connector still marks some deeper inspections and captures read-only even though they can add history or store references. Keep automatic publishing off pending Anthropic’s eligibility decision. [Verification](VERIFICATION.md)
