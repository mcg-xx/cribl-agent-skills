---
name: building-cribl-pipelines
description: Build, debug or profile Cribl Stream Pipelines and ordered Functions. Use for parsing, enrichment, field redaction, event reduction, or unexpected Data Preview results.
---

# Build a Cribl Stream Pipeline

Start with one representative input and its expected serialized output. Identify the Worker Group, Pipeline ID, any Pack or Project scope, and where the Pipeline runs. A field used in a Route filter must already exist when Routes are evaluated. Put a Source-wide extraction in pre-processing, a branch-specific transformation in the Route's processing Pipeline, or a receiver-specific conversion in Destination post-processing. Check who else uses a shared Pipeline before editing it. [Pipelines](https://docs.cribl.io/stream/pipelines/)

## Author the transformation

1. For an existing Pipeline, start with its current ordered Functions and settings. For a live edit, resolve the authorized target and save the original configuration first. **Pipeline Settings → Manage as JSON → Export** provides a restorable copy of the definition. Record separate dependencies such as lookups and any attachment change.
2. Inspect the event at the chosen stage. A JSON string in `_raw` and an already parsed field need different treatment. Use Parser to extract structured data, Regex Extract for a few captures, and Eval for single-value assignments. If redacting, check every representation the Destination sends, including `_raw`. [Pipelines](https://docs.cribl.io/stream/pipelines/) · [Eval](https://docs.cribl.io/stream/eval-function/)
3. Give each Function its filter, settings, and position. Put field producers before consumers and handle missing or malformed inputs. A Function with **Final** enabled skips subsequent Functions for events it processes. Keep that setting off when later Functions must still run. [Pipelines](https://docs.cribl.io/stream/pipelines/)

### Redact for the right receivers

Name the attachment point in the answer. If only a partner must lose an email address while a restricted archive retains it, use the partner Destination’s post-processing Pipeline. Check for shared attachments before editing. For all copies, choose a shared stage before fan-out if routing can use the sanitized fields, or cover each affected branch. If the audience is unknown, explain both placements before changing anything.

Trace a synthetic address such as `case17@example.invalid` through the parsed field, `_raw`, nested fields and the actual serializer. Rebuild outgoing JSON from the sanitized fields after the last producer if the receiver reads `_raw`. Test malformed input for accidental pass-through. Compare both branches by ID in Full Preview and verify each receiver’s serialized copy after an authorized rollout.

### Worked example

Add a string field named `http_class` for integer HTTP status codes 100–599 while preserving the original status. Assume the Source has parsed the status into a numeric top-level field.

| Eval setting | Value |
| --- | --- |
| Filter | `Number.isInteger(__e.status) && __e.status >= 100 && __e.status <= 599` |
| Evaluate fields → Name | `http_class` |
| Evaluate fields → Value Expression | `Math.floor(__e.status / 100) + 'xx'` |
| Final | Off |

Use the following three synthetic events as already parsed Pipeline inputs. The expected OUT events have the same IDs and status values. Only event `a` gains `"http_class":"5xx"`. If the real Source supplies a string, determine whether the user also wants numeric strings normalized before changing the filter.

```jsonl
{"id":"a","status":503}
{"id":"b","status":"503"}
{"id":"c"}
```

## Verify the result

Run **Simple Preview** on the sample and compare IN and OUT by ID, field value and type, and event count. Track intentional drops or clones explicitly. For a failure, inspect the first Function where output diverges, its filter, earlier Final settings, and the Preview Log. Use **Full Preview** when interaction with routing or Destination post-processing matters, select the appropriate exit point, and record what the sample actually showed. [Data Preview](https://docs.cribl.io/stream/data-preview/) · [Data samples](https://docs.cribl.io/stream/data-samples/)

For reduction work, use **Simple Preview → Pipeline diagnostics → Pipeline Profile** on identical samples before and after the change. Compare event counts, full serialized event bytes and processing time by Function. Profile a chained Pipeline separately. Check required IDs and fields even when the byte target is met. Measure production throughput and billing separately. [Pipeline diagnostics](https://docs.cribl.io/stream/data-preview/)

Return the ordered Function settings or requested configuration file, sample, and expected versus observed output. Without a Cribl runtime, report the configuration as **drafted** and label sample outputs as expected. For an authorized rollout, record the deployed revision and independently confirm the result at the receiver. For an authorized revert, restore the saved definition and attachment in the affected scope and verify the restored revision with the same sample.
