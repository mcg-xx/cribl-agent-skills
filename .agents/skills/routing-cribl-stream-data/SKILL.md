---
name: routing-cribl-stream-data
description: Design Cribl Stream Source-to-Destination paths and explain known routing behavior such as QuickConnect bypass, filter order, Final settings, fallback, or duplicate delivery.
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

A second Route also introduces a dependency on archive health. If the archive blocks, the primary can stall. Check the archive Destination’s backpressure policy, available persistent queue capacity and behavior when full before promising uninterrupted primary delivery. Changing the drop policy requires an explicit decision about acceptable loss. [Backpressure with multiple Destinations](https://docs.cribl.io/stream/routes/#choose-between-quickconnect-routes-and-output-router)

| Test input before routing | Expected effect with healthy receivers |
| --- | --- |
| `http:app`, kind `audit` | One new archive copy. Existing primary delivery continues. |
| `http:app`, kind missing | Existing primary delivery only, assuming the prior primary Route matches. |
| Different Source, kind `audit` | Existing routing and copy counts preserved. |

## Validate and hand off

For a design request, return a position-aware delta and a routing table for representative inputs. Label the outcomes as predictions. Before an authorized live edit, record the scoped table order, filters, Final settings, Source connections and current revision so the path can be restored. Apply only the scoped change and read back its position and settings. In distributed deployments, verify the deployed revision on the intended Worker Group before measuring traffic.

For delivery verification, trace an approved event or bounded sample from **Before the Routes** to **Before the Destination** and correlate its ID with the intended receiver or receivers. Use a matching and a nonmatching event to check fan-out. A capture before the Destination establishes Cribl's outgoing event shape. Receiver records establish delivery. If an unintended receiver gets a copy, restore the affected Route/connection and order, deploy the correction when authorized, then check a new event. Previously delivered copies remain at their receivers. [Data samples](https://docs.cribl.io/stream/data-samples/)
