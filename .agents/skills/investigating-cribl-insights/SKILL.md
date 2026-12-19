---
name: investigating-cribl-insights
description: Investigate Cribl Insights dashboards, compare Stream Data Insights maps, localize throughput, freshness or field-count changes and explain alert transitions or missing notifications. Use Stream delivery triage for an individual event trace.
---

# Investigate with Cribl Insights

Work from supplied observations or an authorized view of the affected Workspace. Identify the product, release, entity, incident window and time zone. Check [Insights availability](https://docs.cribl.io/insights/about/) and [Workspace retention and access](../enabling-cribl-insights/SKILL.md) before interpreting an empty view. For a fully self-managed Leader use native Monitoring. Keep investigation read-only.

## Locate a change in Stream flow

1. In Data Insights, select the Worker Group and filter the map to the affected Destination. Follow its connected Sources, Routes or QuickConnect connections and Pipelines, including pre- and post-processing. Use **Compare** with an earlier, representative window of equal length. Match filters, units and time buckets. A missing series leaves traffic unknown. An observed zero is a measurement.
2. Compare Source events in with events along the path and Destination events out. Locate the first card and time bucket that depart from baseline. Account for intentional filtering and branching. If aggregation removes Source attribution, even a Source-filtered Destination card can show the combined output. Compression and formatting can change bytes across the output boundary. Freshness measures event age. Where enabled, Shape shows field counts and can flag a change worth checking against a redacted sample.
3. Check an eligible Source or Destination’s persistent queue (PQ) sidecar for growth and headroom. Align the PQ chart’s own time range with the map. In **System Insights → Stream**, correlate the interval with processing errors and output retries in Logs, then queue pressure and Worker CPU load in Infrastructure. Compare load average with core count when that is the chart’s unit. Use the order of changes to decide which log, Worker or receiver to inspect next. [Data Insights](https://docs.cribl.io/insights/data/) · [System Insights](https://docs.cribl.io/insights/system/)

Report the earliest observed change, the leading explanation and the evidence that could confirm or overturn it. If an output retry leads the slowdown, check its error or response code against the receiver log for that Destination and interval. Queue growth supports buffering. Establish loss from scoped drops or reconciliation, and delivery from an event observed at the receiver. To trace a particular event or establish recovery, carry the Workspace, Worker Group, path IDs, timestamps and last confirmed hop into [Stream delivery triage](../triaging-cribl-stream-delivery/SKILL.md).

## Check the effect of a change

Compare the same path before and after the affected Workers adopted the revision. Separate mixed revisions, traffic mix changes and expected reductions. A saved change or successful Preview leaves the rollout time unknown. Use [Stream deployment verification](../deploying-cribl-stream-changes/SKILL.md) for per-Worker adoption.

For example, if maximum Shape rises from 12 to 20 after a Pipeline while input Shape stays flat, inspect representative redacted events on both sides. A higher maximum alone cannot identify eight new fields on every event. Equal counts can also hide renames or type changes. Compare event timestamps and the first rise in maximum Freshness upstream. Old timestamps or replay can raise event age even with fast processing. Use an unaffected path as a control.

## Read product health

Start at the System Insights overview and drill into the affected product. For Stream, check whether a busy Worker or Group accounts for the change. For Edge, compare Fleet throughput and drops, then correlate Node logs. For Lake, distinguish Dataset storage growth from read volume. For Search, compare jobs finished, queue time, duration and errors. Keep product health measurements scoped to the question. A particular Edge Node’s collection settings belong in [Edge diagnosis](../diagnosing-cribl-edge/SKILL.md), and a Dataset lookup belongs in [Cribl Search](../querying-cribl-search/SKILL.md). [System dashboards](https://docs.cribl.io/insights/system/)

## Explain an alert or missing notification

- **A Monitor fired or cleared.** In Active Alerts, identify the instance ID, entity labels, severity, state and time of the transition. Compare the instance chart with the Monitor’s query, threshold, evaluation window and trigger or clear delay. For a resolved instance, check evaluation history and whether the Monitor was disabled. Use the underlying metrics and, for delivery incidents, receiver evidence to assess recovery. [Active Alerts](https://docs.cribl.io/insights/activity/) · [Monitor lifecycle](https://docs.cribl.io/insights/monitors/#disable-a-monitor)
- **A notification is missing.** Reconstruct the settings in effect at the transition. Match each [Muting Rule](https://docs.cribl.io/insights/muting-rules/) by time, Monitor and any instance ID and label criteria, including rules that have since expired. Any match suppresses outbound notifications while evaluation and history continue. Otherwise a direct target bypasses policies. For policy delivery, trace the instance labels through enabled [policies](https://docs.cribl.io/insights/policies/) in order until a matching Final or the end. Check grouping delay, target and rendered template. Distinguish alert transition, delivery attempt, target response and receipt. If only today’s settings are available, state which part of the past route remains uncertain.

Close the incident review with the affected scope, timeline, last confirmed observation, competing explanations and the next discriminating check. Separate restored alert state, recovered service and any unverified backlog. For requested changes, hand the affected series to [Monitor configuration](../configuring-cribl-insights-monitors/SKILL.md) or the alert labels and route to [notification configuration](../configuring-cribl-insights-notifications/SKILL.md).
