---
name: querying-cribl-search
description: Write or troubleshoot Cribl Search KQL queries against a Dataset, including grouped counts, unexpected empty results, and incomplete search jobs.
---

# Query Cribl Search

Identify the Workspace, Dataset ID, time window and question to answer. Use field names and types from a representative event or the Dataset's Fields view. When working offline, label assumed fields and provide a query the operator can run. Cribl Search has its own KQL operators. Check their syntax for the deployment. [Build a log search](https://docs.cribl.io/search/build-a-search/) · [KQL reference](https://docs.cribl.io/search/language-reference/)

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

## Explain empty or partial results

1. Open **Details** for the relevant run. Record job ID, status, effective interval and sample rate. Separate a failed or canceled job from a completed job that returned zero rows. Check the latest run time when viewing history. [Search details](https://docs.cribl.io/search/search-details/)
2. On the same Dataset and interval, remove the predicate and inspect a few events. If these appear, test the predicate against the observed field path, casing and values. If the base query is empty, check Dataset access, timestamps and whether any objects were discovered, scanned or skipped. Use executor logs to investigate provider errors. [Results and warnings](https://docs.cribl.io/search/results/) · [Search logs and statistics](https://docs.cribl.io/search/search-details/)
3. Report the query, Dataset, effective time range and findings. Record any sampling, skipped objects or results-limit warnings that affect completeness. Identify observations from a completed job separately from a query only drafted or checked against sample events.
