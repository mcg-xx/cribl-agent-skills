---
name: investigating-cribl-insights
description: Interpret Cribl Insights System dashboards, the Stream Data flow map and Active Alerts. Use for an Insights health review, a throughput or freshness change on the map, a missing Insights notification, or a proposed Insights Monitor.
---

# Investigate with Cribl Insights

Work from the supplied observations or an authorized view of the affected Workspace. Identify the product, release, entity, incident window and time zone. Insights supports Cribl-managed and hybrid Worker Groups in eligible Enterprise Cribl.Cloud Workspaces. Check enablement, read access to the relevant Insights area and the Workspace’s retention before interpreting an empty view. For a self-managed Leader on premises, use the product’s native Monitoring workflow. [Availability](https://docs.cribl.io/insights/about/) · [Workspace enablement and retention](https://docs.cribl.io/insights/enable/) · [Insights permissions](https://docs.cribl.io/iam/permissions/#cribl-insights-permissions)

## Locate a change in Stream flow

1. In Data Insights, select the Worker Group and filter the map to the affected Destination. Follow its connected Sources, Routes or QuickConnect connections and Pipelines, including pre- and post-processing. Use **Compare** with an earlier, representative window of equal length. Match filters, units and time buckets. A missing series leaves traffic unknown. An observed zero is a measurement.
2. Compare Source events in with events along the path and Destination events out. Locate the first card and time bucket that depart from baseline. Account for intentional filtering and branching. If aggregation removes Source attribution, even a Source-filtered Destination card can show the combined output. Compression and formatting can change bytes across the output boundary. Freshness measures event age. Where enabled, Shape shows field counts and can flag a change worth checking against a redacted sample.
3. Check an eligible Source or Destination’s persistent queue (PQ) sidecar for growth and headroom. Align the PQ chart’s own time range with the map. In **System Insights → Stream**, correlate the interval with processing errors and output retries in Logs, then queue pressure and Worker CPU load in Infrastructure. Compare load average with core count when that is the chart’s unit. Use the order of changes to decide which log, Worker or receiver to inspect next. [Data Insights](https://docs.cribl.io/insights/data/) · [System Insights](https://docs.cribl.io/insights/system/)

Report the earliest observed change, the leading explanation and the evidence that could confirm or overturn it. If an output retry leads the slowdown, check its error or response code against the receiver log for that Destination and interval. Queue growth supports buffering. Establish loss from scoped drops or reconciliation, and delivery from an event observed at the receiver. To trace a particular event or establish recovery, carry the Workspace, Worker Group, path IDs, timestamps and last confirmed hop into [Stream delivery triage](../triaging-cribl-stream-delivery/SKILL.md).

## Read product health

Start at the System Insights overview and drill into the affected product. For Stream, check whether a busy Worker or Group accounts for the change. For Edge, compare Fleet throughput and drops, then correlate Node logs. For Lake, distinguish Dataset storage growth from read volume. For Search, compare jobs finished, queue time, duration and errors. Keep product health measurements scoped to the question. A particular Edge Node’s collection settings belong in [Edge diagnosis](../diagnosing-cribl-edge/SKILL.md), and a Dataset lookup belongs in [Cribl Search](../querying-cribl-search/SKILL.md). [System dashboards](https://docs.cribl.io/insights/system/)

## Interpret an alert or draft a Monitor

- **A Monitor fired or cleared.** In Active Alerts, identify the instance ID, entity labels, severity, state and time of the transition. Compare the instance chart with the Monitor’s query, threshold, evaluation window and trigger or clear delay. For a resolved instance, check evaluation history and whether the Monitor was disabled. Use the underlying metrics and, for delivery incidents, receiver evidence to assess recovery. [Active Alerts](https://docs.cribl.io/insights/activity/) · [Monitor lifecycle](https://docs.cribl.io/insights/monitors/#disable-a-monitor)
- **A notification is missing.** Find any Muting Rule in effect at the transition, including a rule that has since expired. Match its Monitor and any instance ID and label criteria. A match suppresses outbound notifications while evaluation and history continue. Otherwise follow the Monitor’s delivery mode. For policy routing, match the alert labels to policies and inspect timing, target and template. For a direct target, inspect the assigned target and template. Distinguish an alert transition, a delivery attempt and receipt at the target. [Muting Rules](https://docs.cribl.io/insights/muting-rules/) · [Notification Settings](https://docs.cribl.io/insights/notifications/)

### Draft a Monitor

Use a default Monitor if its fixed query fits. For a custom Monitor, specify the visual builder settings offered in the target release. Identify the product, metric and unit, filters using the metric’s labels, aggregation, grouping where supported, evaluation window, severity threshold, trigger/clear delays and notification mode. [Monitors](https://docs.cribl.io/insights/monitors/) · [Metrics reference](https://docs.cribl.io/insights/metrics-reference/)

- **Low volume.** Derive a threshold from representative traffic in the same units as the evaluated series. An events/s threshold requires a rate.
- **Missing samples.** Use `absent_over_time` on a regular heartbeat such as `total_in_events`, with filters for the intended Source and Group, a window and a rule greater than zero. This operator evaluates per series and has no Group By. An emitting series at zero counts as present. The Source’s sample cadence helps size the lookback. Omit “evaluation cadence” from draft settings because the documented Monitor builder has no such field. Use the evaluation window and trigger/clear delays to explain when the alert becomes eligible. [Detect silent or missing Sources](https://docs.cribl.io/insights/monitors/#detect-silent-or-missing-sources)

For an evaluation or design request, return the proposed settings and the expected behavior with synthetic or redacted evidence. Identify any missing evidence explicitly. Saving or enabling a Monitor, changing a mute or retention tier, and sending a test notification each require scope for that action.
