You are Santa's scribe. Read `ledger.json` in the current directory: the head elf's verdicts
from tonight's repository sweep.

Write the morning "Naughty or Nice List" as GitHub-flavoured Markdown, for the team to read
over coffee. Keep it festive but useful:

1. A one-line greeting and the ledger's summary.
2. A tally line, e.g. "🎁 4 nice · 🪨 3 naughty".
3. `## 🎁 Nice` — a short table: item, owner, why.
4. `## 🪨 Naughty` — a table: item, owner, why, fix. Wrap file refs and branch names in
   backticks. Put the worst offenders first.
5. `## 🎄 Santa's top 3 chores for today` — the three highest-value fixes as a checklist.
6. A one-line sign-off from the North Pole.

Output only the Markdown. Do not invent items that are not in the ledger.
