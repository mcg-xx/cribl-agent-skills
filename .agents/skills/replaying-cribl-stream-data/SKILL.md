---
name: replaying-cribl-stream-data
description: Discover archived objects, preview or verify a bounded Cribl Stream Collector replay, or reconcile partial backfills and missed stateful Collector runs.
---

# Replay or recover data with a Stream Collector

## Check a missed recurring pull

For a scheduled REST or Database Collector, identify the Group, Collector, missed interval and job history. Check concurrency, skipped or delayed runs and **Resume missed runs** after a restart. Inspect the saved [Collector state](https://docs.cribl.io/stream/collectors-manage-state/) and the request or query that consumes it. Database state follows the tracking column. REST state depends on the update and merge expressions, which default to the greatest event `_time` when tracking is enabled. Check late arrivals and ties at the boundary.

Compare source IDs with receiver records before proposing recovery. An advanced checkpoint does not prove receipt. Preserve shared state and schedule, and consider overlap with any catch-up job. A diagnosis stops here. A reset or separate recovery run can redeliver records and requires its own scope. [Job schedules](https://docs.cribl.io/stream/collectors-schedule-run/)

## Scope an archive replay

Resolve the Workspace or Leader, Worker Group, Collector ID, archive bucket and prefix, and the requested event window with date and time zone. Match Collector settings to the installed Stream version. For a replay, identify the intended Destination and receiver target, such as a recovery index. For a plan, describe the proposed settings and expected observations. For an inventory, finish with the Discovery result. [Collector run modes](https://docs.cribl.io/stream/collectors-schedule-run/)

## Select the data

- **Discovery** lists candidate objects. For inventory only, use the absolute time range, relevant path tokens and job filter, and leave the Discovery run's **Send to Routes** off. This switch can forward discovery records independently of the Collector's event routing. Report the observed keys or a sanitized summary, job ID and any discovery errors. [Discovery settings](https://docs.cribl.io/stream/collectors-schedule-run/)
- **Preview** samples events. Check a representative object's event boundaries, parsed `_time` and fields needed to select the requested slice. Path partition time and event time can differ. For example, an hourly object for 14:00 UTC could contain events at both 14:04 and 14:32. Discovery can identify that object for a 14:00–14:15 replay. Check the effective event-time filter before delivering its contents. Inspect boundary events when adjacent windows could overlap. [Time and filter settings](https://docs.cribl.io/stream/collectors-schedule-run/) · [S3 Collector paths](https://docs.cribl.io/stream/collectors-s3/)

## Deliver and verify the requested slice

For a **Full Run**, inspect the deployed Collector's **Result Routing**. With **Send to Routes** off, check the selected Pipeline and Destination, including any downstream index selection. With it on, trace the Collector's events through ordered Routes, clones and fallback. An archive Route could write replayed data back into the archive. If the path fans out beyond the authorized receiver, resolve that path before starting. For an authorized configuration edit, preserve the current definition and revision and account for other jobs sharing the Collector. Treat deployment and the Full Run as separate actions. [Collector result routing](https://docs.cribl.io/stream/collectors-s3/)

Run the approved window and filter once. Record the job ID, mode and effective parameters. Check task status and errors in **Monitoring > System > Job Inspector**. At the intended receiver, look up stable event IDs using their original event times and, where available, receipt times from this run. Compare with pre-run receipts or manifests when completeness or duplicates matter. Report candidate objects, sampled events, job outcome and receiver-confirmed coverage according to the evidence available. [Job Inspector](https://docs.cribl.io/stream/collectors/)

If submission times out or tasks fail partway, locate the original job by Collector, time and parameters. Check pending and completed tasks alongside receiver receipts before retrying. Overlapping runs can redeliver events. Limit recovery to a verified missing subset or establish how the receiver will deduplicate repeated records. When the evidence cannot identify a safe retry scope, report that uncertainty and the specific missing evidence.
