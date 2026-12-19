---
name: configuring-cribl-insights-monitors
description: Draft, create or tune a Cribl Insights Monitor for a platform or data-flow metric. Choose default or custom, scope series, set thresholds and delays, and distinguish low rates from missing samples.
---

# Configure a Cribl Insights Monitor

Identify the Workspace, release, monitored entity, condition, expected healthy behavior and desired time to alert and recover. Confirm [Insights access](../enabling-cribl-insights/SKILL.md). A recurring log count belongs to [scheduled Search](../scheduling-cribl-searches/SKILL.md) and an ingested application metric to [Search Monitors](https://docs.cribl.io/search/monitors/). For a specific alert transition or missing message, start with [Insights investigation](../investigating-cribl-insights/SKILL.md).

## Build a reviewable query

Use **Insights → Alerts → Monitors** and return settings for the release’s [visual builder](https://docs.cribl.io/insights/monitors/). If a default Monitor’s fixed query fits, tune its rules, delays, metadata or delivery. To change metric, filters, grouping, unit or window, create a custom Monitor or clone the default where supported. Account for the original Monitor if both could page.

1. Choose the product and check the [metric type and unit](https://docs.cribl.io/insights/metrics-reference/) against an observed series. A counter, a rate and a gauge answer different questions. For events/s use a verified rate. Changing a display unit cannot convert a count into a rate.
2. Select metric labels actually offered by the builder. Query filters use `=` or `!=`. For a metric shared by System and Data Insights, explicitly add `namespace` and choose `data-insights` for the data map or leave the filter’s value empty for System. Omitting the filter entirely can count both. Verify prefilled filters when starting from a map card.
3. Choose the operator, lookback and Group By dimensions. Each group can alert independently. Compare the resulting series and units with the baseline for the same window and entity. Use rule tags from the query dimensions. Monitor metadata can supply routing labels, but cannot create missing metric dimensions.
4. Give each severity a comparison and a threshold. Check included and excluded tags across all rules. Different keys combine with AND, values for the same key with OR. A rule excluded for a series leaves other rules eligible. Specify trigger and clear delays and any consecutive evaluation requirement (**Times Triggered**). Distinguish the rolling window, sample frequency and time the condition must persist.
5. Identify the existing direct target or policy mode and relevant metadata. For changes to shared routing, use [Insights notifications](../configuring-cribl-insights-notifications/SKILL.md).

## Distinguish a missing series from zero traffic

For example, to detect silence from one Stream Source that reports every minute even while idle, draft a custom Monitor with the following settings.

| Setting | Proposal |
| --- | --- |
| Metric and filters | Regular heartbeat `total_in_events`, scoped to the intended input, Worker Group and namespace using available labels. Verify the number of matching series. |
| Operator and window | `absent_over_time` over `10m`, with Group By unset. The operator evaluates each matching series separately. |
| Rule | Greater than `0`. Any sample, including zero, returns `0`. A known series with no samples in the window returns `1`. |
| Timing | For detection at the first qualifying evaluation, use no extra trigger delay where supported. State the clear delay for recovery. The sample interval is not a Monitor setting. |

Check [missing-series limitations](https://docs.cribl.io/insights/monitors/#detect-silent-or-missing-sources). A sparse errors metric makes a poor heartbeat. Previously seen, retired series can page immediately, and series outside retention can stop updating. The absence preview is instantaneous. For low volume while samples continue, use a measured threshold appropriate to that series instead.

For a **queue** example, `pq_buffered_events` is a gauge in events. A rolling minimum above 500 tests sustained occupancy above 500 across reported samples. A constant backlog of 600 would pass that test without growing. If the goal is growth, verify that the release can express a change over time or report that limitation.

## Verify the behavior

For a draft, show expected outcomes for a healthy value, breach, missing sample window and recovery, plus an entity outside the filter. Before edits preserve the Monitor, enabled state, delivery settings and available revision. Confirm Alerts edit rights and scope for saving, enabling or inducing a test alert separately. After an authorized change, read back settings and check evaluation history by instance, including trigger and clear timing. Report notification attempts and receiver confirmation separately. Restore temporary test changes within scope.
