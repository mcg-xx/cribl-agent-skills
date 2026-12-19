---
name: cribl
description: Answer “which Cribl skill or guide should I use?” even for a single product. Explain the Cribl catalog, resolve ambiguous goals and coordinate work across products. Use a specialist directly when asked to perform a known task.
---

# Choose a Cribl skill

Use this catalog for skill recommendations. Name the matching workflow and the clue that selected it. When asked to do the work, follow the applicable specialist. For unrelated requests, select no Cribl skill.

Identify the observable result the user wants. For “make these logs available in Cribl,” establish where the data should live, who should receive a copy and whether this is historical or ongoing. A bucket name alone leaves all three open.

| If the user needs to… | Load |
| --- | --- |
| Commission a Stream Source or Destination, frame events or verify a feed’s first receipt | [Onboard Stream data](../onboarding-cribl-stream-data/SKILL.md) |
| Parse, enrich, redact known fields or profile event reduction in Preview | [Build a Stream Pipeline](../building-cribl-pipelines/SKILL.md) |
| Connect existing endpoints, change Route order or choose between Routes and QuickConnect | [Route Stream data](../routing-cribl-stream-data/SKILL.md) |
| Test Guard rulesets, mitigation coverage and repeat scanning at each Destination | [Validate Guard](../validating-cribl-guard/SKILL.md) |
| Commit, deploy, verify or roll back a Stream Worker Group revision | [Deploy Stream changes](../deploying-cribl-stream-changes/SKILL.md) |
| Find where events stopped, backed up or disappeared on a running Stream path | [Triage Stream delivery](../triaging-cribl-stream-delivery/SKILL.md) |
| Identify archived objects, replay a bounded interval, or reconcile a missed Stream Collector run | [Replay Stream data](../replaying-cribl-stream-data/SKILL.md) |
| Enroll Edge Nodes, choose Fleet mappings or stage collection across hosts | [Roll out Edge Fleets](../deploying-cribl-edge-fleets/SKILL.md) |
| Diagnose collection or Fleet configuration on an Edge Node | [Diagnose Edge](../diagnosing-cribl-edge/SKILL.md) |
| Size a site, deploy a Cribl Outpost or switch Edge Nodes or Stream Workers to a relay | [Design and deploy Outpost](../deploying-cribl-outpost/SKILL.md) |
| Localize a failed check-in, listener or configuration update through an Outpost | [Diagnose Outpost](../diagnosing-cribl-outpost/SKILL.md) |
| Move, restart or upgrade existing Outposts, rotate a listener certificate or clean up stale records | [Maintain Outpost](../managing-cribl-outpost/SKILL.md) |
| Query an external store in place and verify its Dataset against a known object | [Connect a federated Search Dataset](../connecting-cribl-search-datasets/SKILL.md) |
| Store incoming logs through a Search Source, Datatype and Log Dataset rules | [Ingest directly into Search](../ingesting-cribl-search-data/SKILL.md) |
| Write or troubleshoot KQL, including forwarding or exporting results | [Query with Search](../querying-cribl-search/SKILL.md) |
| Run a recurring log search and notify a target on matching results | [Schedule Search alerts](../scheduling-cribl-searches/SKILL.md) |
| Choose a Lake Dataset or Storage Location, change retention, or check Stream or Direct Access ingestion | [Manage Lake Datasets](../managing-cribl-lake-datasets/SKILL.md) |
| Enable Cribl Insights, review Workspace retention or scope team access | [Enable Insights](../enabling-cribl-insights/SKILL.md) |
| Create or tune an Insights Monitor, scope a metric or detect a missing series | [Configure Insights Monitors](../configuring-cribl-insights-monitors/SKILL.md) |
| Set Insights targets, templates, policies, grouping or maintenance mutes | [Configure Insights notifications](../configuring-cribl-insights-notifications/SKILL.md) |
| Explain a dashboard, data-flow change, alert transition or missing Insights notification | [Investigate with Cribl Insights](../investigating-cribl-insights/SKILL.md) |
| Select an API server, authenticate, scope a resource request or diagnose Cribl MCP access | [Use the Cribl API or MCP](../using-cribl-api/SKILL.md) |

A deployment might be a later step in wiring a Destination, but a request for a design authorizes a design. For uncovered Cribl tasks, consult the relevant product and version in the [Cribl documentation](https://docs.cribl.io/).

For tasks using a connected Cribl MCP server, keep the product workflow and use the [MCP tool guide](../using-cribl-api/references/mcp.md) for available operations and evidence. A missing tool can reflect permissions. A draft can be prepared offline.

For platform administration, check [identity and access management](https://docs.cribl.io/iam/) for the applicable permissions or roles model and [FinOps Center](https://docs.cribl.io/billing-licensing/finops-center/) for Organization or Workspace credit usage. For a Pack, identify the product first. A [Search Pack](https://docs.cribl.io/search/packs/) can contain saved searches, Dashboards and their dependencies. A Stream Pack follows the owning Worker Group’s promotion process.

## Choose the data path

For existing S3 objects, use federation to search them where they sit. To deliver a historical slice to a recovery index, plan a bounded Collector replay. To archive incoming events under a retention policy, start with Lake. To parse arriving logs into Search Log Datasets, start with direct Search ingestion. To forward selected query results to Stream, check the query’s `send` target, the receiving Source and downstream copies. Keep a request for analysis read-only.

For alerts, identify what is being evaluated. A scheduled log query, an ingested metric in [Search Monitors](https://docs.cribl.io/search/monitors/) and a platform-health signal in Insights have different triggers and histories. For “why was Slack silent?” start with the actual transition. For “send future warnings to Slack” choose notification configuration. A request to change the firing threshold belongs to Monitor configuration.

For Outpost, distinguish client management from event delivery. If a site loses check-ins while events still arrive, examine both control connections through the relay. If one connected Edge host stops reading a file, check that host. For a missing event on a running Stream path, trace it to the receiver even when the Workers use Outpost.

## Worked handoff from Stream to Lake

“Preview passes, but this morning’s event is missing from Lake.” Start with delivery triage. Trace the event ID in the incident window through the running Worker Group. Check the revision on the Worker that handled the event, the effective Route or QuickConnect connection, and the Lake Destination output ID. If the last sighting is at the Source, inspect the next hop there.

Once the event is observed at the output, use the Lake workflow to resolve that output’s target Dataset in the same workspace. Check the Lake output logs for file closure, upload progress and errors on that Worker. Carry the Group, Worker revision, output ID, Dataset ID, event ID and time window into the investigation. Match the Search window to the event timestamp, which can differ from its send time. If the lookup is empty, use the Search workflow to inspect the job status, effective window, sampling and skipped objects. Report the last confirmed hop and the remaining gap. A completed lookup that finds the run-specific ID establishes receipt of that event.
