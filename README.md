# Domailfix MCP server: email verifier and email finder for AI agents

[Domailfix on Glama](https://glama.ai/mcp/connectors/io.github.domailfix/domailfix-mcp) · [Website](https://domailfix.com/mcp-server) · [Docs](https://domailfix.com/docs)

Give Claude, Cursor, VS Code, n8n or your own AI agent the tools to **verify email addresses** and **find work emails**. No email is ever sent to the addresses you check.

- **Server URL:** `https://domailfix.achivix.com/mcp`
- **Transport:** Streamable HTTP (nothing to install or host)
- **Sign in:** with your Domailfix account (OAuth), or with an API key
- **Price:** 100 free credits every month. Unknown results, and emails that are not found, are free. [See pricing](https://domailfix.com/pricing)

This repository holds the setup guide and examples. The server itself is hosted by [Domailfix](https://domailfix.com).

## What you can ask

- "Is priya@example.com a real address?"
- "Check these 20 emails and tell me which ones would bounce."
- "Find Rahul Mehta's work email at example.com."
- "What email format does example.com use?"
- "Which companies on my target list have new buying signals this week?"

## Set it up

Get an API key first: [sign up free](https://domailfix.com/signup), then create a key on your [account page](https://domailfix.com/account). Claude does not need one, because you sign in instead.

### Claude

Add [Domailfix from Claude's directory](https://claude.ai/directory/domailfix) and sign in. [Step-by-step guide](https://domailfix.com/claude)

### Claude Code

```bash
claude mcp add --transport http domailfix https://domailfix.achivix.com/mcp \
  --header "Authorization: Bearer YOUR_DOMAILFIX_API_KEY"
```

### Cursor

Add this to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "domailfix": {
      "url": "https://domailfix.achivix.com/mcp",
      "headers": { "Authorization": "Bearer YOUR_DOMAILFIX_API_KEY" }
    }
  }
}
```

### VS Code (GitHub Copilot)

Add this to `.vscode/mcp.json`. VS Code asks for the key once and stores it safely:

```json
{
  "inputs": [
    { "type": "promptString", "id": "domailfix-key", "description": "Domailfix API key", "password": true }
  ],
  "servers": {
    "domailfix": {
      "type": "http",
      "url": "https://domailfix.achivix.com/mcp",
      "headers": { "Authorization": "Bearer ${input:domailfix-key}" }
    }
  }
}
```

### n8n

Attach an **MCP Client Tool** node to an **AI Agent** node:

- **Endpoint:** `https://domailfix.achivix.com/mcp`
- **Server transport:** HTTP Streamable
- **Authentication:** Bearer Auth, with your Domailfix API key

### Windsurf, Gemini and other apps

See the [setup guide](https://domailfix.com/mcp-server) and the [Gemini guide](https://domailfix.com/gemini).

### Your own agent

- [`examples/agent.py`](examples/agent.py): Python, with the official MCP SDK
- [`examples/verify.sh`](examples/verify.sh): one `curl` request

## Tools

| Tool | What it does | Credits |
|---|---|---|
| `verify_email` | Checks one address | 1, Unknown is free |
| `verify_emails` | Checks up to 25 addresses at once | 1 each, Unknown is free |
| `find_email` | Finds a person's work email from their name and company website | 2 when found, 1 when likely or risky, free when not found |
| `find_email_format` | Shows a company's email format, such as first.last | 0.5 when found |
| `search_domain` | Email formats, catch-all status and public team contacts of a company | 1 when something is found |
| `find_company_contacts` | Public team inboxes, phone numbers and social pages from a company's website | 1 when something is found |
| `lookup_company` | Industry, location, team size, hiring and technologies of a company | 1 when its website can be read |
| `verify_phone_numbers` | Checks up to 1,000 phone numbers | 1 per number |
| `start_bulk_verification`, `get_bulk_status`, `get_bulk_results` | Checks a long email list in the background | 1 each, Unknown is free |
| `set_ideal_customer`, `list_target_lists`, `get_target_list`, `get_buying_signals` | Your ideal customer, target accounts and their buying signals | Free |
| `create_gtm_table`, `run_gtm_table`, `get_gtm_table` | A table of leads that fills in by itself | The same as the tools it uses |

### What the results mean

| Status | Meaning |
|---|---|
| Deliverable | The mailbox exists. Safe to send. |
| Undeliverable | It cannot receive mail. Do not send. |
| Risky | It may work but cannot be confirmed, for example because the company accepts every address. |
| Unknown | No clear answer this time. Free. |

Every result also has a score from 0 to 100 and a reason. See our [latest accuracy test](https://domailfix.com/accuracy).

## Good to know

- **Business use only.** Domailfix finds the work email of a person you name. It does not list a company's staff.
- **Keep your API key private.** Never commit it to a repository.
- **Privacy:** [Privacy Policy](https://domailfix.com/privacy) and [Terms](https://domailfix.com/terms)

## Help

[Help desk](https://domailfix.com/help) · [API docs](https://domailfix.com/api) · support@domailfix.com

Domailfix is made in India by [Achivix](https://www.achivix.com). The examples in this repository are under the MIT licence.
