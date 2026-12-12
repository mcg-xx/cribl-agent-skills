---
name: routing-cribl-stream-data
description: Connect existing Cribl Stream Sources and Destinations, design fan-out, or explain QuickConnect bypass, Route order, Final settings, fallback and duplicate delivery.
---

# Route Cribl Stream events

Identify the Worker Group and any Project or Pack scope. Obtain the Source mode, Pipeline and Destination IDs, current ordered Routes including disabled rows, and configured Default Destination. For each representative input, write down every intended receiver and the expected copy count. This distinguishes mirroring from moving a subset.

## Choose the connection

- **QuickConnect** sends each Source's stream down its configured parallel connections. It bypasses the Data Routes table. For a QuickConnect Source with a new conditional-delivery requirement, account for every existing connection before moving the Source to Data Routes. [Basic concepts](https://docs.cribl.io/stream/basic-concepts/)
- **Data Routes** evaluate enabled filters top to bottom. A Final match consumes the event for routing. A non-final match sends a clone to its assigned Pipeline and Destination, then continues evaluating the original event. A lower Route cannot depend on a field added only to that clone. A filter that needs an extracted field can use Source pre-processing to create it first. [Routes](https://docs.cribl.io/stream/routes/) · [Pipelines](https://docs.cribl.io/stream/pipelines/)
- When the receiver depends on a field created **by** the processing Pipeline, consider an Output Router Destination with ordered rules. The Route's Destination expression is evaluated at Route construction time. [Routes](https://docs.cribl.io/stream/routes/)

## Worked example

A Data Routes Source emits application logs. An existing final Route already delivers them to the primary receiver. Add an archive copy for that Source's audit events. Inspect a **Before the Routes** sample to obtain its actual `__inputId` and confirm `kind` is available. The ID and object names below are illustrative.

| Position | Filter | Pipeline | Destination | Final |
| --- | --- | --- | --- | --- |
| Immediately before the first matching final Route | `__inputId === 'http:app' && __e.kind === 'audit'` | `passthru` | `archive` | Off |
| Existing primary Route | Keep existing filter | Keep existing Pipeline | `primary` | On |

Check earlier non-final Routes for other intended copies and earlier Final matches for overlap. Preserve later Routes and fallback behavior. If an event reaches the end of the table, the configured Default Destination can receive it too. Inspect its actual target when investigating duplicates. [Routes](https://docs.cribl.io/stream/routes/)

| Test input before routing | Expected effect with healthy receivers |
| --- | --- |
| `http:app`, kind `audit` | One new archive copy. Existing primary delivery continues. |
| `http:app`, kind missing | Existing primary delivery only, assuming the prior primary Route matches. |
| Different Source, kind `audit` | Existing routing and copy counts preserved. |

### What happens if the archive stops accepting data?

Include a failure case in every fan-out design, even a one-Route change. Record the archive’s backpressure mode, remaining usable queue space and the action **when full**. With blocking, the primary can stall too. With dropping, the archive can lose records. If a setting is unknown, identify it explicitly and leave continuity unverified. Keep the existing loss policy unless a change is authorized. [Backpressure with multiple Destinations](https://docs.cribl.io/stream/routes/#choose-between-quickconnect-routes-and-output-router)

For a growing queue, estimate time to full as remaining usable bytes divided by net growth in bytes/s. Use the same queue, Worker or shared storage scope and representative outage conditions. For example, 4 GiB remaining at 2 MiB/s buys about 34 minutes if that rate holds. Compare with the required outage duration. A flat queue during normal traffic cannot predict an outage. [Queue limits and storage](https://docs.cribl.io/stream/persistent-queues-destinations/)

Check the effective limits for this deployment. Cribl-managed Workers can expose fewer queue controls than customer-managed Workers.

## Validate and hand off

For a design request, show where to place each change, predict copies per input and include the remaining queue capacity and full-queue policy for added receivers. Before an authorized live edit, record the scoped table order, filters, Final settings, Source connections and current revision so the path can be restored. Apply only the scoped change and read back its position and settings. In distributed deployments, verify the deployed revision on the intended Worker Group before measuring traffic.

For delivery verification, trace an approved event or bounded sample from **Before the Routes** to **Before the Destination** and correlate its ID with the intended receiver or receivers. Use a matching and a nonmatching event to check fan-out. A capture before the Destination establishes Cribl's outgoing event shape. Receiver records establish delivery. If an unintended receiver gets a copy, identify the connection or Route order to restore. Apply and deploy the correction only within scope, then check a new event. Previously delivered copies remain at their receivers. [Data samples](https://docs.cribl.io/stream/data-samples/)
