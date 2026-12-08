# 🎅 Naughty or Nice Droid

Two chained [Factory Droid](https://docs.factory.com/droid-exec/overview) automations that
audit a repo every night and deliver a festive, actionable "Naughty or Nice List" by morning.

```
 schedule (06:00 UTC)                         workflow_run (on success)
        │                                              │
        ▼                                              ▼
┌──────────────────┐   ledger.json artifact   ┌──────────────────────┐
│  Elf Sweep       │ ───────────────────────▶ │  Santa's Ledger      │
│  gather facts →  │                          │  droid exec writes   │
│  droid exec      │                          │  the digest → GitHub │
│  judges each     │                          │  issue (+ Slack)     │
│  TODO & branch   │                          └──────────────────────┘
└──────────────────┘
```

1. **Elf Sweep** (`.github/workflows/elf-sweep.yml`) — `scripts/gather_facts.py` collects every
   `TODO`/`FIXME`/`HACK`/`XXX` (with `git blame` author and age) and every branch (age, merged,
   commits ahead). Droid reads those facts plus the surrounding code and rules each one
   naughty or nice, with a concrete fix for every naughty item. The output is validated JSON.
2. **Santa's Ledger** (`.github/workflows/santas-ledger.yml`) — fires when the sweep succeeds,
   has Droid turn the ledger into a morning digest with the top 3 chores, opens it as a
   `naughty-or-nice` issue (closing yesterday's), and posts to Slack if `SLACK_WEBHOOK_URL` is set.

Both Droid runs are read-only; only plain workflow steps write to GitHub.

## Use it on your repo

1. Copy `.github/` and `scripts/` into your repo.
2. Add a `FACTORY_API_KEY` repository secret ([get a key](https://app.factory.ai/settings/api-keys)).
3. Optional: add `SLACK_WEBHOOK_URL` for Slack delivery.
4. Run **Elf Sweep** from the Actions tab, or wait for tonight.

`workshop/` is a tiny sample codebase with some well-behaved and some badly-behaved TODOs to judge.

Built for Factory's #Guildmas, Stop D.
