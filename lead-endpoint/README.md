# Riva Strategies Lead Endpoint

Cloudflare Worker that accepts lead forms from rivastrategies.com, stores each lead in D1, and emails every lead only to `jordan@rivastrategies.com`.

This folder is source for the Worker. Do not deploy it until Jordan approves. GitHub Pages will also publish these files as static assets after merge. They contain no secrets.

## What Jordan Must Create

1. Cloudflare account access for the `rivastrategies.com` zone. [VERIFY] whether the zone already uses Cloudflare DNS.
2. Email Sending onboarded for `rivastrategies.com`, with SPF and DKIM records. [VERIFY] current Email Service status.
3. Verified destination address `jordan@rivastrategies.com`. Free-plan sending works only to verified destinations.
4. Sender address `leads@rivastrategies.com` on the onboarded domain.
5. D1 database named `riva-leads`.
6. After deploy, paste the Worker URL into `assets/lead-form.js` as `RIVA_LEAD_ENDPOINT`.

Do not send leads to `growth@` or `info@`. Those addresses are unverified for this endpoint.

## Exact Deploy Steps (Jordan Approval Required)

From this folder, after login:

```bash
cd lead-endpoint
npx wrangler login
npx wrangler d1 create riva-leads
```

Copy the returned `database_id` into `wrangler.toml`, replacing `REPLACE_WITH_D1_DATABASE_ID`.

```bash
npx wrangler d1 execute riva-leads --remote --file=./schema.sql
npx wrangler deploy
```

Then:

1. Confirm the Worker URL, for example `https://riva-lead-endpoint.<account>.workers.dev`.
2. Set `RIVA_LEAD_ENDPOINT` in `assets/lead-form.js` to that URL plus `/` is not required; the Worker accepts POST on `/`.
3. Open a PR for the endpoint URL change. Do not push that change straight to `main`.
4. Submit a test lead from `https://rivastrategies.com/contact/` and confirm the email arrives only at `jordan@rivastrategies.com`.

Optional custom domain such as `https://leads.rivastrategies.com` needs a Cloudflare Worker route and DNS. That is a separate approval. Do not change production DNS in this pass.

## Bindings And Secrets

| Binding / var | Purpose |
| --- | --- |
| `DB` | D1 database `riva-leads` |
| `LEAD_MAILER` | `send_email` binding locked to `jordan@rivastrategies.com` |
| `ALLOWED_ORIGINS` | `https://rivastrategies.com,https://rivastrategies.github.io` |
| `LEAD_TO` | `jordan@rivastrategies.com` |
| `LEAD_FROM` | `leads@rivastrategies.com` |
| `RATE_LIMIT_MAX` | 8 requests |
| `RATE_LIMIT_WINDOW_SEC` | 600 seconds |

No API tokens belong in this repo. Wrangler login stays on Jordan's machine.

## Request Contract

`POST` JSON:

- `form_id`: `growth_review`, `contact_review`, or `aio_signup`
- `page`
- `campaign_id`
- `plan_interest`
- `website_hp` honeypot
- `fields`: form values
- `utms`: `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`

Successful response: `{ "ok": true, "id": "<uuid>" }`

CORS allows only the production origin and the GitHub Pages preview origin `https://rivastrategies.github.io`.

## Local Check Without Deploying Production

```bash
npx wrangler d1 execute riva-leads --local --file=./schema.sql
npx wrangler dev
```

Local `send_email` is simulated unless the binding sets `remote = true`. Do not enable remote sending from this agent environment.
