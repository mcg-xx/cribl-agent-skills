---
name: scheduling-cribl-searches
description: Schedule a recurring Cribl Search log query, design its conditional notifications or troubleshoot missed and noisy scheduled-search alerts. Use for cron, jitter, lookback, trigger and message settings.
---

# Schedule a log search and notification

Confirm the signal first. For one-off KQL use [querying Search](../querying-cribl-search/SKILL.md). For ingested metrics check [Search Monitors (Preview)](https://docs.cribl.io/search/monitors/). For Cribl platform health use [Insights](../investigating-cribl-insights/SKILL.md) where available or check native [Stream](https://docs.cribl.io/stream/notifications/) or [Edge notifications](https://docs.cribl.io/edge/notifications/).

## Draft the saved search

Identify the Workspace, owner, Dataset, fields and types, expected data delay, cadence, time zone and response deadline. Inspect the complete saved query and referenced logic. A schedule repeats side effects such as [send](https://docs.cribl.io/search/send/) or [export](https://docs.cribl.io/search/export/), even with `tee=true`. For notification-only work, build a separate read-only query and preserve the original.

For example, count failure events with a verified string `outcome` in the previous complete hour, allowing five minutes for arrival.

```kusto
dataset="payments" earliest=-65m latest=-5m
| where outcome == "failed"
| summarize failures=count()
```

- **Schedule** with cron `5 * * * *` in UTC. The 11:05 run targets 10:00 up to 11:00. A run delayed by jitter to 11:08 still uses the original scheduled time for relative modifiers. The schedule has its own time zone. Check daylight saving transitions for local schedules. Set jitter to zero if the notification deadline requires it. [Scheduled searches](https://docs.cribl.io/search/scheduled-searches/)
- **Coverage** depends on the effective query interval, scheduler settings, ingestion delay and job completeness. Disable sampling for exact counts. Test events on both adjacent window boundaries. For later arrivals, agree a larger delay or reconcile missed windows separately. If windows overlap, deduplicate alerts using stable incident keys or track previously handled IDs.

## Choose a trigger and payload

Under [Notifications](https://docs.cribl.io/search/notifications/), set **When → Where** to `failures > 0`. One matching result row suffices. **Count of Results > 0** would also fire on a single row containing `failures=0`. To use row count, append `| where failures > 0` to the query first. For a grouped result, test several groups and avoid assuming the first row is the one that triggered.

If the threshold is missing, clarify whether to notify on every run or only on exceptions. For a draft, state the assumed condition. Name the intended target and audience. Review shared targets before editing. Keep **Results Access** private unless sharing is intended. Leave **Include search results** off for a summary. For the single-row example, an approved message could use `Failures {{resultSet[0].failures}}` and `{{searchResultsUrl}}` when recipients have access. Exclude raw events, sensitive fields and tokens. Review message size and permissions separately from the trigger.

## Prove each stage

Test a complete zero, a positive match and a failed or partial job. Only the complete zero supports a negative finding. Investigate job failure or missing data separately. Define how someone will detect an unhealthy schedule even if no notification fires.

In History, check the scheduled run’s ID, nominal time, actual start, effective bounds, status, sampling, skips, warnings and results. Then evaluate the trigger on those rows. Look for an actual delivery attempt, target response and recipient evidence. A Search UI notification alone leaves external receipt unknown.

For a draft, stop at proposed settings and predicted behavior. Before authorized edits preserve the existing definition, revision, owner, enabled state and targets. **Run on schedule** unlocks notification configuration. Confirm scope before enabling it, sharing results, activating delivery or sending a test. Read back changes and check subsequent runs.
