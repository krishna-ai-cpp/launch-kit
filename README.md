# Build a weekly tool shortlist

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=node.js&logoColor=white" alt="Node.js"> <img src="https://img.shields.io/badge/Supabase-3ECF8F?style=flat-square&logo=supabase&logoColor=white" alt="Supabase"></p>


Start in Ubuntu with `cd ~/dev/launch-kit`. Run `npm run research -- "offline speech recognition"` or substitute your own topic. Read `latest.json` before your next run replaces it. Use public topics only. The query goes to an external service. The script uses API Anything with the public Hacker News search connector and falls back to the public HN search API. It saves up to five HTTPS links. It does not open them or run their contents.

## Week 1 • Prove the idea

1. Pick one repeated job such as turning class notes into revision questions. Write down how long it takes by hand.
2. Run the search. Compare the best two tools with [Free for Dev](https://free-for.dev/) for quotas and [Skills Directory](https://skillsdirectory.com/) for relevant agent skills. Confirm cost, data retention and usage limits at the publisher. Review source and permissions before trying a skill. Avoid installing duplicates.
3. Test both on the same three public examples. Give each 0–2 points for correctness, minutes saved, privacy, ease of removal and cost. Reject any tool requiring unrelated credentials. Keep one scoring at least 8/10 with all three answers correct.
4. Write a five-line decision with the link, problem, test result, cost ceiling and date to recheck. Repeat weekly. Stop adding tools if none save time.

## Week 2 • Build a searchable collection

The local [Supabase project](https://supabase.com/docs/guides/local-development/cli/getting-started) has a draft SQL migration in supabase/migrations. No database was started. When ready for Docker downloads run `npx supabase start` here. Check migration status with `npx supabase migration list --local`. Verify with two test users that each can access only their own rows before storing real notes. Test anonymous access is denied. Stop with `npx supabase stop`. Keep service keys out of browsers. The shortlist stays in a local file until an authenticated importer is built.

## Week 3 • Decide whether hosting earns its keep

If only you use the shortlist, keep it local. If other people need a daily public digest while the laptop is off, deploy only the public digest app. Check [Oracle eligibility and capacity](https://www.oracle.com/cloud/free/) and review [Coolify](https://coolify.io/docs/) for deployment. Confirm the cost estimate, budget alerts, HTTPS, backups and a rollback test first. Do not copy personal sessions, model credentials or device control to the server. No cloud account or deployment has been created.

## Preview

Real output of `npm run research -- "offline speech recognition"` (saved to `latest.json`):

```json
[
  {
    "title": "Supabase (YC S20) \u2013 An open source Firebase alternative",
    "url": "https://supabase.io/"
  },
  {
    "title": "Supabase MCP can leak your entire SQL database",
    "url": "https://www.generalanalysis.com/blog/supabase-mcp-blog"
  },
  {
    "title": "Supabase Storage now supports the S3 protocol",
    "url": "https://supabase.com/blog/s3-compatible-storage"
  },
  {
    "title": "Migrating from Supabase",
    "url": "https://blog.val.town/blog/migrating-from-supabase"
  },
  {
    "title": "Supabase \u2013 Realtime: Multiplayer Edition",
    "url": "https://supabase.com/blog/supabase-realtime-multiplayer-general-availability"
  }
]
```

## 🚀 Setup & usage

```bash
npm install          # installs supabase + api-anything CLIs
npm run research -- "your topic"   # writes latest.json with up to 5 tools
npm test             # verify local tooling
```

Local Supabase (optional): `npx supabase start` — see `supabase/` and Week 2 in the guide above. Keep service keys out of browsers; never commit `.env`.
