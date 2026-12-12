---
name: querying-cribl-search
description: Write, review or troubleshoot Cribl Search log KQL, including counts, byte totals, send forwarding, incomplete jobs and queries for Notebooks or Dashboards.
---

# Query Cribl Search

Identify the Workspace, Dataset ID, time window and question to answer. Use field names and types from a representative event or the Dataset's Fields view. When working offline, label assumed fields and provide a query the operator can run. Cribl Search has its own KQL operators. Check their syntax for the deployment. [Build a log search](https://docs.cribl.io/search/build-a-search/) · [KQL reference](https://docs.cribl.io/search/language-reference/)

## Inspect the query before running it

Read the complete query and any referenced saved logic before execution. [`send`](https://docs.cribl.io/search/send/) forwards results to Stream or another endpoint, even with `tee=true`. With no target it can still send to the default Group. For read-only analysis, leave the original untouched and use a separate query without forwarding. For example, replace a trailing `| send tee=true group=west` with `| summarize events=count()` when the request is to count the preceding rows. If removing a step would change the intended calculation, reconstruct the read-only question first. A string containing “send” is not an operator.

[`export`](https://docs.cribl.io/search/export/) writes to Lake, a Search Dataset, a metrics Dataset or a lookup. Omitting the destination keyword defaults to Lake. A preview or `tee=true` does not make the operation read-only. Exclude writes from any inspection query. Check the same behavior before [scheduling](../scheduling-cribl-searches/SKILL.md).

For intended forwarding, confirm the authorized data, absolute window, target and downstream fan-out. Check the [Stream receiver path](../triaging-cribl-stream-delivery/SKILL.md) and reconcile IDs before any retry. For [MCP](../using-cribl-api/references/mcp.md), distinguish a job ID and partial pages from a completed result.

## From a sample to a count

Suppose the Dataset is `service_logs` and the operator wants error counts by service over the last hour. Inspect a few events to check the timestamp, severity encoding and service field.

```kusto
dataset="service_logs" earliest=-1h latest=now
| limit 5
```

If `level` holds an upper-case severity string and `service` identifies the application, run the aggregation below with sampling disabled. The predicate is case-sensitive. If the event values use mixed case and all variants are intended, use `=~`. Keep the discovery limit out of the input to the aggregation so that every matching event in the window can contribute. [Time expressions](https://docs.cribl.io/search/cribl/) · [where](https://docs.cribl.io/search/where/) · [limit](https://docs.cribl.io/search/limit/) · [summarize](https://docs.cribl.io/search/summarize/)

```kusto
dataset="service_logs" earliest=-1h latest=now
| where level == "ERROR"
| summarize errors=count() by service
```

Each output row represents one service. With two matching events for `billing` and one for `api`, the expected counts are 2 and 1. For a reproducible incident report, capture the actual start and end times used by the job.

For “size,” distinguish event count, payload bytes and stored bytes. Clarify the unit or label the alternatives. With a verified numeric byte field, `| summarize payload_bytes=sum(body_bytes) by host` measures the recorded payload. Check missing values and units. Event count, character length and compressed storage have different meanings.

For a reusable investigation, pair the query, fixed interval, job evidence and open questions in a [Notebook](https://docs.cribl.io/search/notebooks/). For a [Dashboard](https://docs.cribl.io/search/creating-adding-to-dashboards/), define the panel query, input filters, time range and units, then compare one interval with the standalone query. Saving and sharing require their own scope.

## Explain empty or partial results

1. Open **Details** for the relevant run. Record job ID, status, effective interval and sample rate. Separate a failed or canceled job from a completed job that returned zero rows. Check the latest run time when viewing history. [Search details](https://docs.cribl.io/search/search-details/)
2. On the same Dataset and interval, remove the predicate and inspect a few events. If these appear, test the predicate against the observed field path, casing and values. If the base query is empty, check Dataset access, timestamps and whether any objects were discovered, scanned or skipped. Use executor logs to investigate provider errors. [Results and warnings](https://docs.cribl.io/search/results/) · [Search logs and statistics](https://docs.cribl.io/search/search-details/)
3. Report the query, Dataset, effective time range and findings. Record any sampling, skipped objects or results-limit warnings that affect completeness. Identify observations from a completed job separately from a query only drafted or checked against sample events.
