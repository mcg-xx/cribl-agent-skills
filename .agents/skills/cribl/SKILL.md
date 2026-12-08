---
name: cribl
description: Select a Cribl Agent Skill when asked which skill fits, what the pack covers, or where to start on a cross-product Cribl workflow.
---

# Choose a Cribl skill

Identify the observable result the user wants. “Dataset” can refer to stored events in Lake or data addressed by a Search query. “Pipeline works” can mean an event passed Preview while the running Worker Group still has a different revision.

| If the user needs to… | Load |
| --- | --- |
| Parse, enrich, redact or reshape events and check expected output in Preview | [Build a Stream Pipeline](../building-cribl-pipelines/SKILL.md) |
| Connect a Source to a Destination, change Route order, or choose between Routes and QuickConnect | [Route Stream data](../routing-cribl-stream-data/SKILL.md) |
| Commit, deploy, verify or roll back a Stream Worker Group revision | [Deploy Stream changes](../deploying-cribl-stream-changes/SKILL.md) |
| Find where events stopped, backed up or disappeared on a running Stream path | [Triage Stream delivery](../triaging-cribl-stream-delivery/SKILL.md) |
| Identify archived objects, preview their events, or replay a bounded interval with a Stream Collector | [Replay Stream data](../replaying-cribl-stream-data/SKILL.md) |
| Diagnose collection or Fleet configuration on an Edge Node | [Diagnose Edge](../diagnosing-cribl-edge/SKILL.md) |
| Write or troubleshoot a Cribl Search query over a Dataset | [Query with Search](../querying-cribl-search/SKILL.md) |
| Connect an external store to Search and verify its Dataset against a known object | [Connect a Search Dataset](../connecting-cribl-search-datasets/SKILL.md) |
| Choose a Lake Dataset, change its retention, or check Stream-to-Lake ingestion | [Manage Lake Datasets](../managing-cribl-lake-datasets/SKILL.md) |
| Select an API server, authenticate or construct a scoped resource request | [Use the Cribl API](../using-cribl-api/SKILL.md) |

For a skill-selection question, name the skill and the clue that selected it. For a request to do the work, follow the applicable workflow. A deployment might be a later step in wiring a Destination, but a request for a design authorizes a design. When the task falls outside this catalog, use the relevant product and version in the [Cribl documentation](https://docs.cribl.io/).

## Worked handoff from Stream to Lake

“Preview passes, but this morning’s event is missing from Lake.” Start with delivery triage. Trace the event ID in the incident window through the running Worker Group. Check the revision on the Worker that handled the event, the effective Route or QuickConnect connection, and the Lake Destination output ID. If the last sighting is at the Source, inspect the next hop there.

Once the event is observed at the output, use the Lake workflow to resolve that output’s target Dataset in the same workspace. Check the Lake output logs for file closure, upload progress and errors on that Worker. Carry the Group, Worker revision, output ID, Dataset ID, event ID and time window into the investigation. Match the Search window to the event timestamp, which can differ from its send time. If the lookup is empty, use the Search workflow to inspect the job status, effective window, sampling and skipped objects. Report the last confirmed hop and the remaining gap. A completed lookup that finds the run-specific ID establishes receipt of that event.
