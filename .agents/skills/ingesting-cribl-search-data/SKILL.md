---
name: ingesting-cribl-search-data
description: Ingest logs directly through a Cribl Search Source into a lakehouse engine. Plan Log Datasets, diagnose Datatype and Dataset rule order, unexpected main fallback, drops or shifted timestamps.
---

# Ingest logs into Cribl Search

Confirm where new records should land. For objects queried in place use [federation](../connecting-cribl-search-datasets/SKILL.md). For archive storage or Lake Direct Access use [Cribl Lake](../managing-cribl-lake-datasets/SKILL.md). The engine here belongs to Search. [Lakehouses in Lake are deprecated](https://docs.cribl.io/lake/lakehouse/).

## Plan the path

1. Confirm the Cloud Workspace, available features, permissions, existing engines, senders and Log Datasets. Size the [lakehouse engine](https://docs.cribl.io/search/engine-setup/) for total daily **raw uncompressed** input including other feeds, spikes and expected growth. For example, 90 GB/day plus 30% needs 117 GB/day. A Micro at 150 GB/day could fit if that limit applies here. Verify the current size table, latency and **Ready** status before relying on it.
2. Define the [Log Dataset](https://docs.cribl.io/search/create-search-datasets/) ID, engine, retention for the investigation window and earliest/latest expected timestamps. Check backfill ages and clock skew. Logs outside those bounds get `_time` reset to ingestion time with the original in `_original_time`. Test both time ranges when looking for them.
3. Pick a compatible Search Source. For [Raw HTTP](https://docs.cribl.io/search/source-raw-http/), record its unique ID, displayed FQDN and port, TLS requirements and stored token reference. Inspect a redacted Source sample for format, `__inputId`, time and any sender-supplied `dataset` field.
4. Check [Auto-Datatyping](https://docs.cribl.io/search/shape-data/) first. For uncategorized records, order custom Datatype rules from specific to broad. The first matching rule selects a v2 Datatype. Match on `__inputId` or `_raw` available before parsing. On a dedicated, single-format feed, `__inputId = "http_raw:orders"` could select the tested parser. Validate field names, types and time before using a parsed field in a Dataset rule.

## Predict each record’s destination

Evaluate enabled [Log Dataset rules](https://docs.cribl.io/search/organize-data/) top down after parsing. Use per-event KQL conditions. The first match wins. For parsed `service` strings, propose this order.

| Condition | Target |
| --- | --- |
| `__inputId = "http_raw:orders" and service = "payments"` | `payments` |
| `__inputId = "http_raw:orders"` | `orders_other` |

Reversing the rules sends payments to `orders_other`. An explicit **Drop** discards a match. It cannot reach a lower rule or fall back to `main`. Check authorization and the intended loss before proposing Drop. For a record found in `main`, read `_dataset_reason`.

| Reason | Next check |
| --- | --- |
| `no_rules_matched` | Check enabled conditions against actual parsed values and Source ID. |
| `invalid_dataset_matched (<datasetId>)` | Inspect the matched rule’s deleted or invalid target. |
| `invalid_dataset_provided` | Check the inbound `dataset` value and sender configuration. |

## Verify placement

[Live Data](https://docs.cribl.io/search/live-data/) samples the Source, Datatype and Dataset stages. Use it to find the first divergence. For proof of storage, run a separate [read-only query](../querying-cribl-search/SKILL.md) per candidate Dataset, including `main`, over a bounded interval covering the effective `_time`. For a verified marker field, start with

```kusto
dataset="payments"
| where test_id == "probe-82"
```

Use distinct IDs for specific, broad and unmatched inputs. Check completed job IDs, actual bounds, sampling off, errors, skipped data and limits. Compare matching rows, counts, reasons and timestamps. A missing sampled event alone cannot establish a drop.

For review, return proposed settings, current and predicted placements and evidence still needed. Before an authorized edit preserve the Source, ordered rules, Dataset settings and revision. Read back the delta and verify fresh records. Reordering rules affects new arrivals. Moving historical records, sending traffic and changing retention require their own scope.
