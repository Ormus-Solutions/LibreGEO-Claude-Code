# Quick start

Five minutes from clone to first audit.

## 1. Install

Inside Claude Code:

```
/plugin marketplace add HermeticOrmus/LibreGEO-Claude-Code
/plugin install libre-geo@libre-geo
```

Or clone and install through the Claude Code CLI:

```bash
git clone https://github.com/HermeticOrmus/LibreGEO-Claude-Code.git ~/projects/LibreGEO-Claude-Code
cd ~/projects/LibreGEO-Claude-Code
./setup.sh
```

Either way you get the `libre-geo` plugin with all 12 skills. Restart Claude Code to load it. To pick up a newer version, run `claude plugin marketplace update libre-geo` and then `claude plugin update libre-geo@libre-geo` (or re-run `./setup.sh`).

### Install in Grok Build

```bash
grok plugin install HermeticOrmus/LibreGEO-Claude-Code --trust
```

The repo root is the plugin, so there is no marketplace step. From a clone, `./setup.sh --grok` installs it from your checkout, and `grok plugin update libre-geo` picks up a newer version. `geo-report-pdf` runs its script through `${CLAUDE_SKILL_DIR}`. Grok Build 1.0.44 lists that placeholder among its skill substitutions, and the installed copy keeps the script where the path points, but the PDF step has not been run in a live Grok session yet.

## 2. Run your first audit

In any Claude Code session:

```
/geo-audit https://your-site.com
```

The audit walks the site, scores it across six GEO categories, and writes a report. Expect 2-5 minutes for a 50-page site.

Output: a composite GEO score (0-100), per-category scores, a prioritized action plan.

## 3. Read the report

The audit writes one file. Look for it in the directory where Claude Code is running:

- `GEO-AUDIT-REPORT.md`: the report (human-readable)

The audit writes no PDF. The client report and the PDF come from their own skills, in section 5.

## 4. Drill into a specific axis

The audit calls each specialist skill underneath. Re-run any one of them directly:

```
/geo-citability https://your-site.com/blog/article-1
/geo-schema https://your-site.com
/geo-llmstxt https://your-site.com
/geo-crawlers https://your-site.com
/geo-content https://your-site.com/blog
/geo-technical https://your-site.com
/geo-brand-mentions "Your Brand Name"
```

Each one writes its own file:

| Skill | File |
|---|---|
| `/geo-citability` | `GEO-CITABILITY-SCORE.md` |
| `/geo-schema` | `GEO-SCHEMA-REPORT.md`, with generated JSON-LD |
| `/geo-llmstxt` | `llms.txt`, ready to deploy |
| `/geo-crawlers` | `GEO-CRAWLER-ACCESS.md` |
| `/geo-content` | `GEO-CONTENT-ANALYSIS.md` |
| `/geo-technical` | `GEO-TECHNICAL-AUDIT.md` |
| `/geo-brand-mentions` | `GEO-BRAND-MENTIONS.md` |

## 5. Generate a client-ready deliverable

After running `/geo-audit`, package it for delivery:

```
/geo-report https://your-site.com
/geo-report-pdf
```

`/geo-report` combines the results of the earlier runs into `GEO-CLIENT-REPORT.md`. `/geo-report-pdf` takes no path: it looks in the current directory for `GEO-CLIENT-REPORT.md`, `GEO-AUDIT-REPORT.md` or other `GEO-*.md` files, and writes a PDF whose name starts with `GEO-REPORT`. Given a URL, it runs the audit first.

The PDF includes score gauges, bar charts, platform readiness visualizations, and color-coded action tables.

## What "good" looks like

| Score | Read |
|---|---|
| 90-100 | Industry-leading. Cited frequently across AI assistants. |
| 75-89 | Strong. Acceptable for most categories. |
| 60-74 | Workable. Has clear gaps but no disqualifying flaws. |
| 40-59 | Visible weakness. Will be ignored by AI search for competitive queries. |
| 0-39 | Disqualifying. Page is functionally invisible to AI search. |

For context: the planned `demo/ormus-solutions-audit/` and `demo/public-benchmark-audit/` will show what scores in different bands look like in practice. They are not in this release.

## Iterating

Run the audit again after changes. The skills track score deltas between runs so you see whether the work moved the needle.

```
/geo-audit https://your-site.com --compare-with ./geo-audit-<previous-slug>-<ts>/
```

## When the audit reports "page invisible"

Two common causes:

1. **No SSR**: The page renders client-side and the AI crawler sees an empty shell. Fix at `/geo-technical`.
2. **No schema**: The page has no JSON-LD, so AI systems can't extract structured facts. Fix at `/geo-schema`.

The audit names both explicitly in the findings section.

## What's next

- [Beginner walkthrough](beginner/) — one full audit from start to finish, narrated
- [Intermediate](intermediate/) — fix the 5 highest-ROI findings, in order
- [Advanced](advanced/) — per-platform tuning, schema graphs at scale
