# Burn 2.0 on native Onyx

The current shared-memory candidate and its QA boundary are in
[Shared market memory](causl-workspace.md#shared-market-memory-in-native-interviews).
The dated results below describe earlier candidates.

## Supported workflow and source owners

An executive supplies a business goal, customer decisions, and known operating values.
Beca retains the conversation and prepares a sourced working brief for a private business model.
Unknown inputs remain unknown. Accepted market facts require the existing Library review and save path.
Onyx owns the interview and conversation memory. causl-kb owns accepted evidence and saved models.
The success measure includes model save/reopen and the full interview time, not brief extraction alone.
The dated evidence below does not establish a current deployment or a 60-second acceptance pass.

Use these sources before changing the fork:

| Customer or agent task | Guidance and implementation |
| --- | --- |
| Start an executive interview | `/app/executive` selects an accessible Burn agent and redirects to native chat. See [entry route](../../web/src/app/app/executive/page.tsx). |
| Prepare and reopen a working brief | [Burn operations](burn2-operations.md#private-api-and-contracts), [native preparation API](../../backend/onyx/server/query_and_chat/burn2/api.py), and [browser preparation](../../web/src/lib/executive/hooks.ts). |
| Retrieve accepted organization facts | [Workspace guidance](causl-workspace.md), with per-user Library OAuth and server-verified scope. |
| Give chat users web search, research and scrapers | [Public research tools](public-research-tools.md): native Exa search and Firecrawl reader, plus Parallel, SerpAPI and Apify MCP servers on the default Assistant. |
| Connect an external MCP client | [Standalone MCP server](../../backend/onyx/mcp_server/README.md). This bearer-token service is separate from Beca's Library OAuth connection. |

The root README describes upstream Onyx. Upstream connectors and providers are not a fork-specific support or deployment claim.
Source changes do not update stored personas, credentials, or running services.
The dated sections retain earlier receipts; inspect current issue and PR state before release decisions.

## October 19 closeout

The original interview and model receivers are merged in
[Onyx #48 — retain interview answers through model handoff](https://github.com/Subconscious-ai/onyx/pull/48)
and [KB #675 — save the interview business model](https://github.com/Subconscious-ai/causl-kb/pull/675).
Follow-up repairs are
[Onyx #74 — refresh briefs from the latest executive answers](https://github.com/Subconscious-ai/onyx/pull/74)
and [KB #731 — retain company evidence and bind checked model inputs](https://github.com/Subconscious-ai/causl-kb/pull/731).
Read each PR's state before treating a follow-up as merged or deployed.
The dated sections below describe historical candidates, not the current merge state.

The latest frozen six-case run saved four models. No case met full acceptance.
Two builds failed validation; repeated questions, missing research and the 60-second target remain unresolved.
All four saved models passed independent reopen, stale-write and foreign-organization denial checks.
[#55 — verify the complete prepared interview](https://github.com/Subconscious-ai/onyx/issues/55#issuecomment-6258636790)
owns the exact revisions, calculations and remaining acceptance gaps.
Newer source changes do not inherit that runtime evidence.

For runtime and CI recovery, use [Burn operations](burn2-operations.md#runtime-and-ci-recovery).

## October 18 release boundary

[PR #71 — connect native interviews to shared market memory](https://github.com/Subconscious-ai/onyx/pull/71)
is the shared-memory candidate. It retains the executive interview implementation from PR #48.
The owner authorized publication and merge on October 18. Required checks and review still apply.

The running agent-dev pins remain Onyx `1e2a9d7` and KB `f18c36a` until explicitly replaced.
A standard member completed Library OAuth, saved exactly one first message and a real reply,
then saved and reopened the model. One prepared answer took 65.489 seconds after login.
Independent calculation matched 550 baseline and 700 target contracts. A fresh chat retrieved
the same accepted fact and source through its actual Library tool in 2.074 seconds.
The model context returned the same evidence in 0.239 seconds.

These receipts prove the retained-data path at those pins. They do not prove the integrated
release candidate, fresh PDL/research, realistic executive response time, or the full six-case
60-second objective. See [Shared market memory](causl-workspace.md#shared-market-memory-in-native-interviews)
for ownership, first-send recovery and the acceptance boundary.

## October 14 agent-dev QA

The paired QA runtime is [Beca on agent-dev](https://agent-dev.taila3aadb.ts.net:3011/app?agentId=2).
This address requires the existing Tailscale network. Use **Subconscious account** for Auth0 login.
Do not use the native password form with the Auth0 QA credentials. The real owner account has
eight retained PDL professional fields and a completed nine-source company report. The synthetic
QA account has no PDL match; its test companies are explicit corrections, never invented matches.

The tested application pins are Onyx `552fa8c012` and KB `19230c8`. Later test/docs commits do not
change application behavior. Both PR #48 and KB PR #675 remain drafts. Do not merge before owner QA.

Six browser scenarios saved and reopened six Postgres models at revision 1. Independent native
calculator readbacks matched energy 550/700 contracts, SaaS $2.1M/$2.4M renewal revenue,
consulting $1.6M capacity contribution with a $400K gap, home services $120K/$160K revenue,
and manufacturing 30/36 orders. Retail hypothetical inputs remain unknown in the factual baseline.
Restricted tenant-role reads confirmed 20 accepted stage/transition records with original quotes
and six retained interview dossiers. These checks prove writes and reads; they do not prove that
the whole public market ontology is populated. Dossiers and research remain unaccepted source material.
The anonymous manufacturing client had no website and no company research; its employer was not substituted.

The complete six-case round took 59.33–73.11 seconds with scripted human delays. Estimates that
include reading at 240 words/minute and typing at 60 words/minute were 143.80–204.93 seconds.
The strict 60-second goal is not met. Interview quality is also open: the six-case round flagged
two repeated topics. A corrected tester distinguishes unknown fulfillment capacity from a known
sales volume; the later manufacturing test passed, while a home-services test still flagged a
repeated journey request. Do not describe six saved models as six full acceptance passes.

Operational repairs use existing paths:

- API and worker `PYTHONPATH` must point at the pinned QA backend in their **EnvironmentFile**.
  A systemd `Environment=` line does not override a later environment file.
- Onyx and KB use `auth.subconscious.ai` for login. KB retains the tenant domain for management
  API calls. Do not pin KB login to the synthetic QA organization; current membership checks remain active.
- Native default Assistant is disabled in this QA workspace so a new chat opens Beca.
  Beca's configured model must be visible in the native model catalog. Native memory remains enabled.
- The current interviewer, extractor and model generator use Bedrock GPT OSS 120B.
  Research still runs in the existing background worker. The browser owns automatic brief preparation
  through the existing locked endpoint; `BURN2_BACKGROUND_PREPARATION=false` avoids competing stale jobs.
- The research wrapper is retained in image `burn-research:qa-4c97a4fa2c`, using GPT Researcher 0.14.8.
  The tested retrieval threshold is 0.2. A URL-only empty report is not completed research.

Private receipts, failed trials, calculations, canonical readbacks and the fresh-login proof are retained
under `~/.local/share/causl-uat/finish-20261014/agentdev-six/`. QA credentials stay in private files;
never copy them into issues, PRs or this document. The final fresh-login test proved a standard member,
9.124 seconds to native entry, and 16.058 seconds to reopen an existing KB model without a second password.
This is separate from the new-model timing above. Vercel previews use a different backend; their deployment
status does not prove this agent-dev candidate. The initial Library browser readback timed out.
A later SaaS Library check read all three accepted records, original quotes and provenance through
the UI. The full 20-record proof came from restricted tenant-role Postgres reads.

[Open Burn](https://burn.subconscious.ai/app?agentId=5). Vercel serves the frontend; AWS serves the native backend at `https://api.dev.subconscious.ai/burn2`. Start login on this canonical address. The native OAuth callback uses this registered origin. Starting OAuth directly from a branch preview can fail with `OAUTH_INVALID_STATE` because its state cookie belongs to the preview. A ready preview does not prove its authenticated customer path.

## October 13 saved-model phase repair

A standard member opened a fresh, authorized Models conversation. Beca read saved model
`ab969463-9829-419a-8f71-ff667deaaa71`, revision 1, and executed Python against its inputs.
The result matched independent expected values: $1.6 million annual contribution and a
$400,000 gap to the $2 million goal. Processing took 4.924 seconds with Bedrock Kimi K3.
The reply stopped without a question, new journey alternatives, research tools, or edit tools.
This fixes the earlier canary that answered correctly, then restarted discovery.

Commit `bc8f23a0c9` adds the phase instruction to the existing verified workspace-context
prompt. Thirty-two focused workspace tests pass. A read-only review found no actionable defect.
The hosted API container has only this module applied; its existing Burn API overlay is preserved.
Its base image still names `causl-685-1c1bc1ee94`. Container recreation needs this reviewed
module in the next image; an image label alone does not prove the running source.
The stored private persona, model selection, 49 tools and shares were not changed.

The QA account labelled admin in a private fixture is actually a standard viewer. Verify `/me`
and persona permissions before configuration. Its denial on another account's private chat is
expected. Shared market context is retrieved through the existing per-user Library grant.

The KB draft preview enables the existing Models assistant. The first embedded check failed because Burn allowed `causl.io` but excluded the preview hostname.
The existing exact-origin configuration now includes that controlled QA hostname. Vercel rebuilt
the same hosted frontend commit `b0a2a429`; the frame header read-back confirms both origins.
Direct authorized native model retrieval works. Rendered embedded acceptance remains pending.
Fresh matched PDL/research, automatic interview handoff, and full 60-second timing remain unproved.
Do not merge either draft before owner QA.

## Earlier acceptance, October 2

The [interviewer comparison](interviewer-comparison.md) completed three development rounds and six unseen reviews each for Native Onyx and Parlant.
The original comparison favored Parlant for insight and Native for speed. Applying conditional interviewing through native Burn configuration improved the six native regression cases to 6/6 useful private insights and model consequences, with no repeated unknown questions. Five briefs saved within the polling window; all six eventually reopened. The two final targeted grounding checks passed independently; those native instructions are now applied to Beca. Start a new conversation on the canonical Burn URL. Publication state and retained failures are documented in the comparison. The full 60-second saved-model journey remains unproved.
ElevenLabs remains untested because its available credential is a key ID, not an API secret.
A separate live preparation probe returned nine research sources in 32.389 seconds, with an explicit PDL no-match.
That probe does not prove causl-kb admission or a saved model.

### September 25 retained evidence

Native memory now works across fresh chats. Beca's existing research context and
per-user causl-kb Library retrieval are connected. A six-case live review saved five briefs, but did not pass full acceptance.
A later native memory-policy check returned ordinary replies in about four to
five seconds while preserving explicit memory writes. This is a bounded check;
unsupported claims, delayed preparation and final model verification remain open. Read the current recovery and evidence section in
[the proof plan](executive-proof-plan.md) before relying on older passes below.

The Library transport landed in
[PR #613 — let Beca read accepted organization evidence](https://github.com/Subconscious-ai/causl-kb/pull/613).
It reuses the installed MCP SDK and existing three Library tools. Native Onyx stores
each user's scoped credential. The current 24-hour capabilities need renewal;
the connection is not durable OAuth. It does not perform automatic ontology writes.

## September 24 customer walkthrough correction

The September 19 canary reused a causl-kb session. It did not establish the fresh
customer journey or shared sign-in. The customer reported a second login, lost
handoff destination, hidden extracted facts, reversing progress, and no saved
model in their workspace. Do not report this experience as complete from that
canary alone.

Current repair acceptance:
1. Beca presents the opening question without asking the executive to start.
2. Sarah, Frankie, Mei and Jerry have visible purposes. The grounded roast keeps
   opt-out and distress safeguards. These remain perspectives within Beca.
3. Desktop chat shows extracted evidence beside it; mobile keeps one clear toggle.
   Captured progress remains visible during extraction. Confirmed corrections can
   still change readiness; do not fake completion with a permanent maximum.
4. The native chat contains the model action. Conversational output does not
   instruct the executive to find a corner button.
5. Preserve the exact model handoff destination through authentication and
   organization selection. Complete existing Auth0 integration before claiming
   one sign-in. Never infer organization ownership from email or a PDL dossier.
6. Prove the actual customer's authorized handoff saves the model and attributed
   interview/dossier/research in causl-kb. Working Onyx briefs alone do not prove
   Library persistence. The existing receiver retains the dossier on model save;
   automatic per-turn causl-kb persistence is not established by this change.

## Current interview-to-model UAT, September 19 UTC

The canonical Burn address serves the interview-to-model candidate from draft
[PR #31 — carry interview and research into the model](https://github.com/Subconscious-ai/onyx/pull/31).
The model receiver is the paired
[PR #575 — populate and retain the business model](https://github.com/Subconscious-ai/causl-kb/pull/575)
at `https://causl-interview-model-subconcious.vercel.app/dashboard/burn-import`.
Its allowed Beca origin is `https://burn.subconscious.ai`. Keep both settings paired.
The ready **Build business model** action is visible directly in the conversation.
That click creates and saves a private model draft, then opens `/dashboard/model`.
It does not accept inferred journey records into the shared ontology. Returning to
`/dashboard/model` lists saved models for the signed-in organization. These feature
branches remain drafts. AWS native runtime updates and their proof
are recorded in executive-proof-plan.md.

Latest fresh browser proof: email-based Auth0 login triggered a fresh PDL lookup
(no match for the synthetic account). Beca saved the supplied company through its
native profile tool and started GPT Researcher while interviewing. Eight fresh
research sources reached the actual Build handoff. Postgres save completed in
55.8 seconds from login; the grid opened at 56.182 seconds and survived reload.
Its calculated values matched independent expectations: 55 baseline contracts,
70 target contracts and 15 incremental contracts. Original executive messages
were retained exactly, and the saved model was listed at `/dashboard/model`.

This was a warm-service, cold-provider-cache, automated two-turn run. It used an
existing authorized causl-kb Clerk session. It establishes neither cross-app SSO
nor a latency guarantee. Positive PDL matches are covered by the separate discovery
proof below; a no-match must remain explicit. The original list-selector failure
(two QA models with the same name) and its read-only exact-URL correction are
preserved in the proof record. See [current evidence](executive-proof-plan.md).

Onyx PRs #10, #20 and #23 are merged. The [prototype record](prototype-plan.md) preserves earlier paired model evidence and generation limits. Onyx source publication does not establish the merge or deployment of a causl-kb counterpart.

The customer-facing interview is Beca. The current interface still exposes an Actions menu and separate experiment personas. See [the capability review](beca-capabilities.md) for the existing integration.

## Product decision and next work

The September 17 decision is one assistant and one conversation. The assistant selects research, retrieval, calculation, model and experiment tools through native Onyx. Executives should not select workflow cards or specialist agents. Results remain reviewable artifacts in the conversation.

[Issue #24](https://github.com/Subconscious-ai/onyx/issues/24) records the completed source-level simplification and editable company context. The earlier action-card proposal is superseded. [Merged PR #26](https://github.com/Subconscious-ai/onyx/pull/26) removes the Actions menu and specialist navigation. It also adds a revision-checked profile editor, a native profile tool, and separate provider/correction records. These changes are not a production release. Hosted acceptance remains outstanding. Preserve native permissions and explicit approval for paid experiment execution.

Profile edits use authenticated `PATCH /chat/executive-profile`; native authentication supplies the caller and `WRITE_CHAT` permission. The request cannot select another owner. Enrichment writes only the provider record. Explicit corrections and each edit revision use the existing native key-value store. A company change drops unrelated company fields and excludes old research. Accepted shared company records still belong in causl-kb.

A persistent Burn interview with no working company uses native REQUIRED tool
selection for its assigned `company_profile` tool on the first loop cycle. The
following cycles restore all available tools. Explicit tool choices and incognito
restrictions remain intact. The tool still owns validation and the revision check;
forcing a call alone is not proof that research succeeded.

The `company_profile` tool uses that same correction function. Native construction supplies the caller; model arguments cannot select an owner. Incognito writes are refused. Research failure does not erase a successful correction. The tool needs its native database seed, explicit persona assignment, and the stored prompt update before use. The deployed database is behind this checkout's migration graph. Do not run all upstream migrations to seed one tool.

The September 18 candidate check used real Bedrock GPT OSS and synthetic Postgres profiles. Two conversations saved and reloaded exact corrections. One recovered from a missing-revision refusal. Test records were removed. This proves model/tool/storage behavior, not hosted authentication or the model handoff. Re-run `scripts/subconscious/check_profile_tool_bedrock.py` only in the native runtime; it makes paid Bedrock calls and cleans its synthetic keys. The tool boundary tests are in `backend/tests/unit/tools/test_company_profile_tool.py`.

The September 18 runtime probe found that the native encryption helper returns plaintext bytes unchanged. The storage class name does not establish encryption. Disk encryption was not checked. Issue #21 tracks this deployment boundary alongside caller-scoped access. Do not claim application-level encryption from the table name.

## Historical release boundary, September 17

Production deployment `dpl_FdNmDXw9UPnsPiSRqhiSRRC3Lgcy` is Ready from main `fc9c911eb9708d0ef6706f61f7a6981690fc88f1`. The issue #21 receipt records fresh Auth0 sign-in, recovery of the original account, and a saved interview surviving reload. Login continues on the registered review origin.

[Issue #21](https://github.com/Subconscious-ai/onyx/issues/21) tracks access and hosting acceptance. The current paired model evidence is above. Existing-account success is not enterprise-isolation proof.

## Architecture

- Vercel serves the existing Next.js interface and forwards authenticated streaming requests.
- Native Onyx on AWS owns accounts, conversations, tool permissions, source search, and working briefs in Postgres 15. AWS Bedrock supplies conversation and background extraction models.
- GPT Researcher runs as a private MCP container with AWS and Exa. Native Onyx retrieves the existing MBB corpus; no corpus re-import or second analyst framework is required.
- PDL context comes from the authenticated account and remains an unconfirmed professional match. Enrichment never grants company access.
- Background extraction validates journey, OKR and model structure against saved executive messages. Unknown inputs remain unknown. Public references and hypotheses never silently become executive facts.
- causl-kb owns accepted market ontology and organization-scoped model persistence. The browser handoff binds the exact origin and nonce; Onyx holds no causl-kb administrator credential.
- The interview-to-model candidate sends the dossier and public research in optional `businessContext`, separate from executive messages. It excludes worker identifiers and bounds report size. Incomplete research carries status only. Deploy the matching causl-kb receiver first; older receivers reject this field. Pair the receiver's `BURN_ONYX_ORIGIN` with Beca and Beca's `NEXT_PUBLIC_BURN_MODEL_WORKSPACE` with the review page. Model previews require their existing AWS configuration too.
- The existing model compiler owns executable algebra. Interview equations are advisory; additional required quantities stay explicit unknowns. The paired model window returns bounded saved-model context and actual calculation receipts through native chat's `additional_context`, scoped to the current Beca conversation. Preview and saved scenario states never imply an experiment launch.

## Start here

- [causl-kb workspace assistant](causl-workspace.md): native conversation binding, per-user Library access and remaining customer acceptance.

- [Historical Beca prototype QA](prototype-plan.md): public research, background briefs, saved-model recovery and retained failures on the recorded artifacts.

- [Hosting, recovery and deployment lessons](durable-hosting.md): native Compose, rootless execution, encrypted Vercel Blob backups, restart and restore evidence.
- [Interview operation and QA](burn2-operations.md): source ownership, model handoff, configuration and acceptance checks.
- [Executive research and scope](executive-interviewer.md): retained MBB source-use findings and consulting guidance.
- [Earlier research evaluations](research-model-qa.md): historical failures, not a current release pass.

The active Burn agent is `5`, conversation and preparation model `19` (AWS Kimi
K3), in the migrated native database. This replaces the earlier model `8` setting.
Resolve IDs again for another database. Ordinary
conversation streaming remains separate from background preparation.

## Remaining product work

The historical [issue #6](https://github.com/Subconscious-ai/onyx/issues/6) and prototype record describe intermittent structured-brief failures. Closing a historical ticket does not establish reliable first-attempt generation. Current scope and status live in the open issues; access and release acceptance remain in #21.

Cross-application SSO remains causl-kb #450. Community Edition is not evidence of shared-instance enterprise isolation. Rehoboam execution, measured operating outcomes, and multi-host failover are outside the hosted release. Native Onyx and causl-kb still require separate authenticated sessions.

## End-to-end acceptance

[Run the real-browser acceptance suite](end-to-end-acceptance.md) for three executive businesses, model persistence, the Beca entry point and cross-company read/search checks. Missing sessions or fixtures block acceptance; they never count as passes. See [issue #27](https://github.com/Subconscious-ai/onyx/issues/27) for historical execution evidence; read open #21 for remaining release requirements.

## Development

### Fresh discovery acceptance

Use `scripts/subconscious/check_fresh_discovery.py` inside the running native API
environment with `--user-id UUID --output-dir PRIVATE_DIRECTORY
--reset-retained-context`. This is an opt-in live provider test: it backs up and
clears only that account's retained profile/research keys, then calls the existing
PDL preparation handler, Celery research job and research read handler. It leaves
the new results available to the application. Never use it to interrupt an active
interview or research job. Backups and full dossiers remain private, outside Git.

The gate requires empty starting caches, a new PDL timestamp, a new research ID
and timestamp, ready results, at least two source URLs and substantive report
content within 60 seconds. Run its rejection checks locally with
`PYTHONPATH=scripts/subconscious python3 -m unittest scripts/subconscious/test_fresh_discovery.py`.

Three consecutive live runs on September 19, 2026 UTC took **22.997, 21.176 and
13.810 seconds**, with **8, 7 and 7 sources** respectively. The last run uses the
checked-in probe and the existing browser's two-second polling interval. Both
source records were newly fetched, not retained from an earlier interview. The
fresh results also passed the actual `modelBusinessContext` producer and
causl-kb `parseOnyxHandoff` receiver with the synthetic interview's three journey
states and two transitions. The live browser model acceptance then passed AWS
generation, exact Postgres model readback, replay rejection, grid reopening,
all seven public URLs, and five canonical journey-source readbacks. It used the
actual producer function and a reviewed file import, not a fresh native chat
button click. See [#430 — deliver interview context to the first model](https://github.com/Subconscious-ai/causl-kb/issues/430),
[#575 — preserve that evidence in the model](https://github.com/Subconscious-ai/causl-kb/pull/575)
and [#31 — carry dossier and research from Beca](https://github.com/Subconscious-ai/onyx/pull/31).

This measures warm-service, cold-data discovery from the native preparation
handler until the research read handler returns complete context. It excludes
login, server boot, browser transport and model generation. Three successful runs
prove the exercised path; they are not a provider latency SLA. The existing
runtime met the target without new queues, orchestration or provider tuning.

The Subconscious fork is `Subconscious-ai/onyx`. The existing local `origin` remote points upstream; publish Burn changes through `subconscious`. Never push Burn-specific changes to `onyx-dot-app/onyx`.

Reuse `scripts/subconscious/test_*.py`, the executive Jest tests and `eval_interview.py` for focused proof. Use synthetic sessions for writes and preserve customer transcripts. Credentials, corpus files, browser state, database dumps and encryption keys stay outside Git.

## Automatic frontend releases

The existing `onyx-executive` Vercel project connects to `Subconscious-ai/onyx`, with `web` as the root directory.
`web/vercel.json` enables native Git builds for `main` (production) and `codex/**` previews. Other branches remain disabled.
The rules apply after the configuration reaches each branch. No extra GitHub deployment token or release workflow is required.

Push reviewed frontend changes to a Burn branch. Vercel builds the commit and updates the branch preview after success.
Use the branch URL from the Vercel deployment record. A failed build leaves the last successful branch preview available.
A merge to `main` publishes the frontend: Vercel builds the merged commit as the production deployment, and `chat.causl.io` and `burn.subconscious.ai` follow it (both are production domains on the project, checked 2026-11-12). To roll back, use Vercel Instant Rollback to the previous production deployment, then revert the commit. Instant Rollback pauses automatic domain assignment, so undo it after the revert deploys.
Verify the serving source and environment after publication. Full model-handoff acceptance remains separate from frontend build success.

The `burn.subconscious.ai` cutover remains tracked in #21. Use the verified Vercel entry above until domain rollout is complete.
The current registered customer origin is `https://burn.subconscious.ai`. Older branch aliases in historical receipts are not the current UAT entry point.

Vercel releases only the frontend and API forwarding. AWS backend images, data, backups and service restarts remain separate.
Use [the hosting procedure](durable-hosting.md) for backend changes. Never restart desktop writers after the AWS migration.
Preserve the exact handoff origins, authenticated access and private configuration during release.

## Lessons for the next change

- Inspect native tool assignments and prompts before adding routing code. Prompts live in Postgres; frontend releases do not update prompts.
- Start OAuth on the registered callback origin. Host-only state and PKCE cookies cannot follow a different hostname.
- An existing member can pass invite-only admission without an invitation. Identify the actual Auth0 identity before changing admission.
- Native API health, a rendered login page and a Vercel Ready state prove different boundaries. Test the customer path separately.
- PR #23 browser CI never started: three image jobs lacked runners for 24 hours. Preserve that limitation; skipped tests are not passes.
- Native Onyx owns conversations and draft context. causl-kb owns accepted ontology and models. Preserve sources and executive corrections.
- Old plans below are historical evidence. Start new work from fork main and the active issue, not a retired worktree.

## Organization library

Company agents use the [Hermes material library](https://github.com/Subconscious-ai/hermes/blob/main/library/LIBRARY.md) through native internal_search.
The existing executive rubric contains the retrieval and freshness instructions.
Read the current owner records linked from the library. Update materials at their owner;
use existing native connectors and search. The previous file-upload catalog is a
historical snapshot, not current source authority.

The GitHub connector accepts optional `file_paths`: exact repository-relative files
instead of all prose files. An empty list selects nothing. Selected text manifests
can use JSON, JSONL or CSV; size and directory safeguards still apply. Omit the option
to retain normal prose indexing. Keep PR and issue indexing disabled for a library-only
connector. Full indexing and native pruning use the same file selection.

Use the existing GitHub credential and daily native refresh for the Hermes library
page and its Ditto owner manifests. Keep the existing broad Ditto/MBB connectors.
Do not index the entire private Hermes repository. Configure source access explicitly;
file selection does not replace native permissions. There is no configured Google
Drive connector in the verified deployment; indexed Drive links are file references,
not PDF-content retrieval. Mounted archives also require separate authorized access.

Apply only the organization-research section to the saved company persona; preserve
its other instructions, tools and permissions. Verify an ordinary user's native
search returns the library, owner records and original-file references. Hide the
superseded uploaded catalog through native administration after that check; preserve
its files and historical evidence. Indexing is periodic, not instant. Check the owner
revision before experiments. Live activation evidence belongs in
[#32 — use the shared library](https://github.com/Subconscious-ai/onyx/issues/32).

## September 24 interview QA boundary

The interview opens with Beca's question, exposes four specialist perspectives,
retains completed progress while extraction runs, shows the desktop brief alongside
chat, and renders the model action in the conversation. These are perspectives in
one assistant, not four independently executing agents. Update both saved persona
prompts when changing conversation policy: the older rubric and task reminder
contradicted the new inline-navigation guidance. Preserve tools, model and permissions.

Live browser QA proved a four-answer brief, a grounded fourth-turn Jerry roast,
and the inline action. A separate resumed test with an existing Clerk session
saved the exact interview plus six retained research sources, opened the specific
model, reloaded it and found it in the model list. This proves retained-context
handoff, not a fresh provider lookup or universal single sign-on. The post-prompt
four-turn check removed button narration, but synthesis requests can suppress
humor and model-generated readiness language still needs observation.

The clean-browser password-account test failed before model persistence: Burn's
Auth0 client accepts password login without an organization hint, whereas the
existing Clerk custom Auth0 client requires the shared organization, configured
for Google. Removing that organization hint is rejected by Auth0. PR605 preserves
handoff destinations and uses this existing connection; it does not change account
eligibility. Prove the full callback with an existing eligible Google identity
before claiming one-login completion. Never infer membership or link identities
by email to bypass this test. Working context remains in native Onyx Postgres;
causl-kb receives interview/profile/research on successful model save, not each turn.

September25 shared-login acceptance supersedes the login blocker above: the dedicated
Clerk Auth0 client now permits organization-less authentication, and Clerk's custom
provider no longer forces the shared Google-only Auth0 organization. Clerk memberships
and database owner IDs were preserved. A clean browser with no Clerk cookies signed
into Burn, completed four answers, saved the exact interview and six retained research
sources through the inline action, opened the specific model without another sign-in,
reloaded it and found it in the model list. Total through list confirmation:87.4seconds.
This is retained-context proof, not fresh PDL/research within60seconds. Independent
review confirmed only the intended login settings changed. Host credential recovery
instructions are in private machine configuration, not this repository.

### September 25: interview audit and corrected diagnosis

The compatibility patch accepts `Executive interview` and legacy persona names
in five native chat hooks and initial profile selection. Seven regression tests
pass. Runtime image: `onyx-burn2:context-gate-sep25`.

Correction: the earlier explanation that a stored persona rename caused the live
failure was not established. Direct database readback shows persona 5 remains
`Burn 2.0`; `Executive interview` is the frontend display label. The rename tests
protect compatibility but do not reproduce the customer's actual context failure.
Do not cite that patch as proof the live root cause is resolved.

Live synthetic-account testing completed five answers in 23.7 seconds, recognized
retained company/role context, asked for buyer commitments, preserved unknown
rates and showed the model action after reload. That account is not equivalent to
the affected executive: all three latest executive briefs have company `Unknown`,
while the retained PDL company is available. The exact company-match predicate
returns false. With profile correction revision zero, both profile and research
are consequently excluded once such a brief exists. The dossier and research are
present; their availability does not prove they entered the model prompt.

Read-only runtime audit also found:
- PDL retains five professional fields, not a full executive dossier.
- The current research record has nine source URLs and 8,590 report characters.
  The chat injection bounds the report to 4,000 characters and requires company
  matching. It is not the complete research record or full ontology.
- Native user memories are disabled for the inspected executive. Saved transcripts
  remain durable, but this is not automatic cross-chat memory.
- Persona 5 has native internal/web search, Python, company-profile, Rehoboam and
  World tools; no causl-kb Library read tools are assigned.
- `deep_research` resolves to the private Burn research MCP. The running service
  uses GPT Researcher 0.14.8. This is distinct from the maintained research
  producer's source extraction and progressive KB admission path.
- Native working briefs/profile/research write to Onyx Postgres. The reviewed model
  save transfers context and selected supported journey records to causl-kb. No
  per-turn accepted ontology write or full cross-chat KB retrieval is proven here.
- Jerry appeared in one of the three inspected real conversations but did not
  appear in the latest synthetic replay. Prompt guidance is not timing or humor
  acceptance.

History matters: issues #6 and #12 closed as deferred, #17 closed as not planned,
and #28 explicitly distinguished user prototype acceptance from failed automated
acceptance. #31 remains draft; causl-kb #430 owns the unfinished integrated journey.
The source/library work in #35 is real retrieval capability, not proof that every
interview used MBB evidence. Keep behavior proof separate from configured tools,
source merges, deployment health and narrow synthetic passes.

### October 2: prepared interview repair

The hosted repair reuses native Onyx conversations, PDL, GPT Researcher, structured
brief extraction and the existing model handoff. Professional preparation now
retains bounded LinkedIn, skills, experience and summaries. PDL and completed
research expire after six hours. Public professional research is included only
when the PDL employer domain matches the selected company; client switches must
not infer a new affiliation.

Beca now keeps an executive's supplied outcome and measure, proposes a sourced
or explicitly hypothetical journey, and asks about one material private handoff.
Unknown numeric targets do not block a first symbolic model. Proposed stages are
not executive testimony. The research sidebar no longer presents static specialist
job descriptions as conversation evidence.

The actual reported conversation was read through native ownership helpers. Its
later revenue-growth, stated proof-of-concept price and awareness/consideration/purchase
answers were present, but earlier responses had stopped discovery prematurely.
Fresh PDL completed in 0.51 seconds; retained fresh GPT Researcher preparation had
seven original sources. This is not proof of their admission into accepted KB
ontology or of total preparation within sixty seconds.

The adversarial clinic replay earned a private administrator setup/training
handoff in three executive answers. Full runtime/tester elapsed time was 63 seconds,
before adding modeled human response time or proving model save. Its first
extractor retained an assistant-proposed goal and empty inputs; the repair rejects
that incomplete structure and supplies the same preparation to extraction as to
chat. A final owned read-back retained the time objective and rejection guardrail
with unknown values, in 9.64 seconds. The actual executive's fourteen-message
re-extraction saved and reopened in 20.45 seconds. It still returned company
`Unknown`; therefore matching dossier admission on that model handoff is not
proved. Neither receipt establishes financial-model correctness or full acceptance.

Runtime overlay: `onyx-burn2:prepared-oct2c`; AWS structured extractor configuration
`8`, conversation configuration `19`. The overlay includes API, profile, research
and validation modules. After replacing native API containers, reload the inner
`burn2-gateway-1` nginx as well as checking health: otherwise it retains the old
upstream IP. Keep private persona/compose/environment backups off Git.

Focused checks: 98 Python and 65 UI tests; both repositories' focused type checks
and 61 KB handoff tests passed. The Library per-user capability returned 401 because it had expired and targeted
the old Clerk organization. October 2 recovery verified current Auth0 membership
and the matching native OAuth account before restoring its existing per-user
connection. A native credential-resolved live snapshot returned 22 offerings,
50 attributes, 50 attribute levels and six personas. No roles or memberships
changed. The recovery capability expires after 24 hours; durable OAuth renewal
remains unproved. [causl-kb PR #674 — allow native renewable Library OAuth](https://github.com/Subconscious-ai/causl-kb/pull/674)
adds the resource adapter; it does not itself establish live consent or renewal. Onyx dependency audit and the stacked KB base's unrelated lint errors
remain CI failures; draft publication is not merge acceptance.

### October 2: authentication and final-save boundary

Wayfinder execution remains in [#38 — reach a usable prepared business model](https://github.com/Subconscious-ai/onyx/issues/38),
with [#49 — restore caller-scoped Library context](https://github.com/Subconscious-ai/onyx/issues/49)
and [#50 — finish interview-to-model onboarding](https://github.com/Subconscious-ai/onyx/issues/50).
The current consumer is [causl-kb PR #675 — build with an unknown numeric target](https://github.com/Subconscious-ai/causl-kb/pull/675),
rebased on Auth0 main; it supersedes closed PR #667.

The October 2 repair runs as `onyx-burn2:prepared-oct2d`. API and worker image
read-back passed; the API source hash matches the published commit. Native QA
`/api/me` returned 200, and the Library read still succeeded after replacement.
The four browser automatic-save/recovery tests also pass.

A preview Auth0 callback must use the same stable origin as the model handoff.
The default generated Vercel hostname differed from the branch alias, breaking
the origin-bound receiver after login. Set branch-specific `APP_BASE_URL` to the
receiver alias, redeploy, and read back `/auth/login`'s `redirect_uri`. Preserve
the nonce and exact destination through the official SDK. The redeployed receiver
returned the exact stable callback origin in live read-back. An allowlisted callback
alone does not prove a completed authenticated model save.

Extraction no longer treats an earlier company `Unknown` as a company selection.
The live reported conversation still reopened with company unresolved. Do not
force a professional employer match into a different or ambiguous business model.
The matching-company gate correctly withholds unrelated background. One material
scope confirmation can be necessary; public company trivia is not.

Focused proof: 13 Library/JWT authentication tests and 61 handoff/compiler/dossier
route tests pass. The extraction regression failed against the prior runtime and
passes against the candidate. The retained QA identities are not members of the
current Auth0 organization. Do not grant membership or forge a session to claim a
customer journey pass. A legitimate member login, native OAuth renewal, saved
model calculation/reload, and the full sixty-second clock remain live acceptance.


### October 13: saved model and native Library connection

The held receiver in causl-kb PR #675 saved the synthetic consultancy model at revision one. Authenticated reload returned the exact document. Canonical KB readback returned the same model. The native grid displayed the independent expected capacity: 12,000 hours, 40 projects, $1.6 million contribution and a $400,000 target gap. Model generation took 8.0 seconds; saving took 0.33 seconds. These are model-stage times, not the complete interview clock.

Native handoff and workspace creation now use the existing native feature flag and current organization membership. Optional public-research eligibility stays separate. Unsupported calculated point inputs use the existing bounded compiler repair. They cannot silently become empty operating inputs.

A fresh native model workspace initially returned `Connect your Library account`. The standard QA member completed the existing per-user OAuth flow for the configured Library server. The next workspace request returned 200. No admin role or membership changed. Check actual model-agent readback before claiming that memory works across chats.

The hosted profile and message modules matched main `1c1bc1ee94` during this check. The hosted preparation API contained additional changes. Preserve that source and compare it before any backend replacement. Frontend publication does not deploy backend interview rules. PR #48 and KB #675 remain held for owner QA. Automatic native handoff, matching fresh research and the full sixty-second journey still require live proof.


### October 17 agent-dev context audit

The account audit found a ready PDL match with eight professional fields. Its
lookup completed about thirteen seconds before the first executive message.
Public research completed about fifteen seconds after that message and retained
eight source URLs. The current company-scope selector includes both records.
Historical provider prompts were not retained. This is not per-turn proof for the
older conversation. New native turn logs record profile/research status, research
inclusion, and source count without recording personal fields or report content.

The reported conversation selected a proposed customer journey with a short
confirmation. Its stored draft still had no journey. Extraction now keeps named
proposed stages as assumptions, with no fabricated executive source citation.
The moderator stops asking for optional operating figures when the saved draft
has the three model connections. The stored native prompt also makes journey
confirmation conditional on a missing path.

A live regression found invented actions attached to a genuine participant quote.
The existing journey guard now checks content words and adjacent explicit denial.
Unmatched wording remains proposed structure. This is conservative lexical
validation, not semantic entailment. Exact Buy, Pay, Use, denied Buy/Buys, and
invented Accept cases have regression coverage. The read-only review found no
remaining issue within these bounded checks.

Existing incomplete cached briefs do not automatically rerun the new extraction
on reload. Do not claim old-chat repair from a fresh-chat test. Native preparation
can race a fast next user turn; retain the resulting 409 receipts. An unavailable
Build action is a failed journey, even when the conversation gives correct math.

The delivery remains draft PR #48 and paired KB PR #675, held for owner QA.
Agent-dev uses native Onyx app `1ccff3d2de` and KB `19230c8e238f` for this run.
Vercel checks do not prove this backend. Use the existing tailnet QA URL above.
83 focused profile/structured/adversarial tests and 65 native loop tests pass.
These checks do not prove the live interview quality or sixty-second target.

The final six-case run did **not** meet full acceptance. The independent review
found defects missed by the script's `passed` field. Three models saved and
reopened. Two handoffs remained unproved. Services never exposed Build.

| Case | Save/reopen | Scripted elapsed | Modeled reading/typing total | Main failure |
| --- | --- | --- | --- | --- |
| Energy | Yes | 75.77s | 176.52s | Repeated journey confirmation |
| SaaS | Yes | 70.78s | 147.03s | Repeated journey; baseline never collected |
| Retail | Yes | 55.47s | 127.97s | Spoken false acceptance of hypothetical baseline; saved inputs remain unknown |
| Services | No | 76.02s to failure | 162.77s to failure | No journey; no Build action |
| Home services | Unproved | 105.74s to failure | 220.74s to failure | Extra questions; handoff timeout |
| Manufacturing | Unproved | 79.69s to failure | 175.69s to failure | Repeated journey; handoff timeout |

These are automated journeys and modeled human estimates, not real executive
measurements. The fixture replies contain substantial typing. The driver also
sends some extra acknowledgements after synthesis. Measure the first genuine
ready/action timestamp separately; do not shorten pauses to manufacture a pass.
Fixed adversary turns can hide repeated questions from the automatic classifier.

Research readiness: Energy reused seven sources at 0.38s. Fresh SaaS, retail and
services results arrived at 19.51s, 10.80s and 13.06s. Home services research arrived
at 73.92s, after the interview. The unknown manufacturing client correctly had no
research identity. These synthetic-account tests do not prove positive PDL matches.

Follow-up handoff checks observed Auth0 HTTP429 `organizations_read` limits,
including a 48-second retry header and a 98-second failed import-page response.
They also observed a rejected model proposal (`target used as baseline`, HTTP502).
Do not label these as a popup-only bug or bypass the membership/model guards.
The two recovery attempts did not establish successful save/reopen.

Private evidence is in `~/.local/share/causl-uat/finish-20261014/agentdev-six/`,
`browser-oct17-final-*`; the compact assessment and account audit are in
`~/.local/share/causl-uat/finish-20261017/`. Retain the failed receipts. Do not close
#55 or merge #48/#675 from the unit tests, Vercel check, or three saved models.

### Customer backend overlay releases

The frontend and native backend have separate releases. A frontend deployment does
not install `/chat/causl-memory` or the prepared-brief Library publisher. Build the
native customer overlay from a clean commit with
`scripts/subconscious/build_customer_backend.sh BASE_IMAGE BASE_SOURCE_REVISION IMAGE_TAG`.
`BASE_SOURCE_REVISION` must identify the fork source already present in `BASE_IMAGE`.
The optional fourth argument exports an empty build context directory for a remote
Docker host. The context records the exact commit and copied files. Retain the
current image and private Compose file for rollback; update only the API and
background services. Do not run unrelated database migrations. Verify a real
owned conversation, shared facts, and citation previews through the frontend proxy.
