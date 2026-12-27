# CarQ question server

A Cloudflare Worker that passes CarQ's questions to Claude and keeps the API key off the public page.

## Set it up

1. In the [Claude Console](https://platform.claude.com), add credit, set a monthly spend limit and create an API key.
2. In the [Cloudflare dashboard](https://dash.cloudflare.com), open **Workers & Pages**, choose **Create** and import this GitHub repository.
3. Name the Worker `petrol-car-finder` and set the root directory to `worker`. Keep the default deploy command, `npx wrangler deploy`.
4. After it deploys, open the Worker's **Settings**, then **Variables and Secrets**. Add a **Secret** named `ANTHROPIC_API_KEY` with the key as its value.
5. Open the Worker's address. It should show `{"ok":true,"key":true}`.
6. Put that address in `ASK` in `../src/template.html`, run `python3 build.py`, and commit.

Never put the key in a file here, in an issue or in a chat.

## Limits

Set in `wrangler.jsonc`:

- `PER_PERSON`: 40 calls a day for each visitor. One question uses two calls.
- `PER_DAY`: 600 calls a day for everyone.
- `ORIGIN`: the only website whose pages may use this server. Change it if the app moves.

These limits slow misuse but can't stop all of it, so keep the spend limit in the Claude Console.

## Privacy

Questions go to Anthropic to be answered. This server does not log or store them. It counts visitors with a code that changes daily and does not store their address.

## Test it on your computer

Put `ANTHROPIC_API_KEY=...` and `ORIGIN=http://localhost:8000` in `.dev.vars` (Git ignores this file), then run `npm install` and `npm run dev`.
