# Public research tools in Onyx chat

Issue: [Subconscious-ai/onyx#155](https://github.com/Subconscious-ai/onyx/issues/155).
Configured on 2026-12-03 on production Onyx (`chat.subconscious.ai`, Onyx backend v5.1.2).

## Outcome

Every user of the default Assistant can search the web, read pages, get cited research,
query Google, and run selected scrapers from chat. Subconscious pays for usage.
Tools that send email as Subconscious (lemlist, Customer.io, Hunter, Apollo) are excluded.

## What is connected

Native Onyx tools are used where Onyx has them, so answers keep Onyx citations.
MCP covers the rest. Each vendor has its own key named `onyx`, separate from internal
and Oxygen keys, so one key can be revoked without breaking anything else.

| Capability | Onyx surface | Vendor and endpoint | Auth |
|---|---|---|---|
| Web search | Native Web Search provider, active | Exa | Admin key |
| Read a page | Native Open URL provider, active | Firecrawl `https://api.firecrawl.dev/v2/scrape` (base URL is required) | Admin key |
| Cited research | MCP server "Parallel Research", tool `web_research` | `https://mcp.parallel.ai/mcp?tools=web_research` (app "Onyx") | Admin token, shared |
| Google results | MCP server "Google Search (SerpAPI)", tool `search` | `https://mcp.serpapi.com/mcp` | Admin token, shared (SerpAPI allows one key) |
| Scrapers | MCP server "Apify Scrapers": Google Maps places, Amazon, TikTok, Instagram, YouTube, plus `get-actor-run` and `get-dataset-items` | `https://mcp.apify.com/?tools=<actors>` | Admin token, shared, no expiry |
| Slides | Pending Gamma approval | Gamma `https://mcp.gamma.app/mcp` | Per-user OAuth, so each user's decks stay in their own Gamma account. Access requested 2026-12-03. On 2026-12-03 `https://auth.gamma.app/oauth/register` still returned `invalid_redirect_uri` for `https://chat.subconscious.ai/mcp/oauth/callback`. When registration succeeds, add the server with `auth_type` OAUTH, `auth_performer` PER_USER, and attach it to the default Assistant. |

The MCP servers are public and attached to the default Assistant through
`PATCH /api/admin/default-assistant/tools`. Unused server tools are disabled with
`PATCH /api/admin/tool/status` (SerpAPI `extract`, `search_table`, `search_dashboard`;
Apify `abort-actor-run`, `get-key-value-store-record`). The Executive Interview agent is unchanged.

## Admin access (production)

- Production `chat.subconscious.ai` runs the stock `onyxdotapp/onyx-backend` image (v5.1.2 on 2026-12-03) with a causl3.0 web image. Changes in this fork do not reach it until that deployment changes.
- Admin rights come from membership in the seeded **Admin** user group, not the `role` column. On 2026-12-03 the only admin was a staging bot account; `avi@subconscious.ai` was added through Onyx's own `recompute_user_permissions__no_commit`.
- Admin API keys need the Onyx Business plan (HTTP 402). For scripted admin work, mint a personal token from an admin session (`POST /api/user/pats` with `expiration_days: 1`) and revoke it when done.
- Shell access to the host goes only through agent-dev with EC2 Instance Connect. Host details stay in private machine notes.

## Rules for changes

- Prefer a native Onyx provider over an MCP tool that does the same job. Duplicate tools lower tool choice accuracy.
- Restrict each MCP server with its `tools` URL parameter and attach only the needed tool IDs.
- Never connect a tool that sends messages as Subconscious to a customer agent.
- An active Firecrawl content provider without `base_url` fails every chat on the agent. Test a chat after any provider change.
- Apify stores run results in the Subconscious account. That account allows anonymous storage access by ID. The owner chose on 2026-12-03 to leave this setting unchanged; revisit before customers send sensitive data.

## Verification (2026-12-03)

A real `POST /api/chat/send-chat-message` on persona 0 called each tool and returned results:
Exa (9 citations), Firecrawl (subconscious.ai summary), Parallel (Oatly 2025 revenue with SEC source),
SerpAPI (Google Shopping prices), Apify Google Maps (3 places with ratings). An unforced question
about TikTok chose the TikTok scraper and web search without a forced tool.
