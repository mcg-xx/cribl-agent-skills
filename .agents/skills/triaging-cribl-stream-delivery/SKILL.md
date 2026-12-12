---
name: triaging-cribl-stream-delivery
description: Trace missing, delayed, dropped or misrouted events and backpressure through an operating Cribl Stream data path. Use when a Source sees an event that disappears before its expected Pipeline or receiver, output is blocked, or a persistent queue is growing.
---

# Trace a Cribl Stream delivery problem

Pin down the incident window with time zone, last known-good delivery, expected path, Workspace or Leader, Worker Group and deployed revision. Choose an existing event identifier or a sanitized signature that can survive the Pipeline. Use an authorized synthetic event only when a live test is in scope. Keep raw production captures and credentials out of the report.

In **Monitoring > Data**, select the same group, Workers, object IDs and time window for each comparison. Check local chart time-range overrides. Follow the configured path, including any QuickConnect connection, pre-processing, post-processing or Pack. Record the last point where the event was observed and the first place evidence is missing. Event count changes can follow intentional filtering, cloning or aggregation. [Monitor health and metrics](https://docs.cribl.io/stream/monitoring/)

| What the evidence shows | Next check |
| --- | --- |
| Source input is quiet | Check the sender's attempts, the deployed Source's enabled state, binding and Source logs. Scope a short capture to the affected Source and Worker. For TCP, UDP or HTTP framing issues, capture before the event breaker if supported. Check for downstream blocking when a previously active Source stalls. [Sources](https://docs.cribl.io/stream/sources/) |
| Source sees the event, expected Route or Pipeline does not | Inspect the deployed routing path and order, first matching Final Route, and any QuickConnect bypass. Use the event's fields **at routing time** to test the predicate. If the Pipeline sees it, compare preview input and output and inspect the first Function that drops or changes it. [Route data](https://docs.cribl.io/stream/routes/) · [Data Preview](https://docs.cribl.io/stream/data-preview/) |
| Destination receives events but downstream is late | Filter Destination logs and health by output ID, Worker and incident window. Correlate a retry, rejection, TLS error or throttling response with receiver logs. Check Destination post-processing and the receiver's index, partition or bucket and time filter. [Manage Destinations](https://docs.cribl.io/stream/managing-destinations/) |
| Backpressure or a growing queue | Open **Monitoring > System > Queues (Destinations)**. Compare `pq.queue_size`, `pq.in_events`, `pq.out_events` and `pq.dropped_events` for the same output. Read queue-full behavior. A blocked output can stall upstream traffic, and UDP senders cannot honor a pause. Preserve queued data while diagnosing the receiver. [Queue behavior](https://docs.cribl.io/stream/persistent-queues-destinations/) · [Internal metrics](https://docs.cribl.io/stream/internal-metrics/) |

For example, a steady Destination event rate, rising queue bytes and repeated HTTP 429 responses support a diagnosis of receiver throttling with buffered events. Check drops and receiver-side receipt separately. Rising queue size alone cannot establish loss. Destination-side counts may include events entering the queue. [Persistent queue monitoring](https://docs.cribl.io/stream/persistent-queues-destinations/)

For capacity questions, compare peak input, queue growth, processing time and output retries by Worker. Estimate [queue headroom](../routing-cribl-stream-data/SKILL.md) and check whether drain throughput can exceed new traffic after recovery. If retries precede CPU pressure, check the receiver before scaling. For sustained Worker saturation, distinguish the Cribl-managed sizing calculator from customer-managed Worker processes and resources. [Sizing and scaling](https://docs.cribl.io/stream/scaling/)

Verify recovery with a later window. Show whether receiver errors ended, the queue drained and the receiver observed the expected event ID and fields. Distinguish current flow from backlog recovery and any confirmed drops. If receiver evidence is unavailable, state the last confirmed hop, the unknown, and the precise receiver-side lookup needed. A diagnosis request authorizes investigation. Scope any proposed reconfiguration, replay or queue operation separately.
