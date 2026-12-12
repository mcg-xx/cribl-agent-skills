---
name: validating-cribl-guard
description: Evaluate Cribl Guard ruleset coverage, mitigation, false positives, missed matches or repeated scan costs across Stream Destinations. Use for Guard policy reviews and Protect placement.
---

# Validate Cribl Guard coverage

Confirm the release, Enterprise plan, Stream Editor permission (`stream_editor` role or higher), Workspace, Worker Group and intended policy per Destination. Leave eligibility open when unknown. For a known field rewrite without Guard use [Stream Pipelines](../building-cribl-pipelines/SKILL.md). An offline review can proceed with synthetic fixtures and a redacted configuration.

## Map what gets scanned

1. Trace each intended copy from Source through pre-processing, [Routes or QuickConnect](../routing-cribl-stream-data/SKILL.md), processing, post-processing and final serialization. Record Pipeline IDs, sharing, Function order, earlier Final settings and later producers that could restore originals. Report the scan count and billing risk together. A shared scan followed by a partner-only scan can bill the partner’s bytes twice, even if the second scan finds nothing.
2. Inspect **Protect** and any existing post-processing before suggesting changes. [Enabling protection](https://docs.cribl.io/guard/guard-configure/) creates a post-processing Pipeline with the Default ruleset. Commit and deployment activate the change. Prefer an appropriate existing stage after fields are populated. For a policy specific to one receiver, isolate its processing. Removing protection from a shared Pipeline can affect **every** attached Destination.
3. For each [Guard Function](https://docs.cribl.io/stream/guard-function/), check the JavaScript filter, fields present at scan time, **Apply to fields** and **Fields to ignore**. Record the intended ruleset ID and its **Enabled** switch. A listed but disabled ruleset cannot apply its mitigation. Then test the pattern, anchor terms and mitigation expression separately.

## Test coverage and output

Label the expected decision per field and Destination before checking Preview. For a synthetic policy that protects customer identifiers on a partner output while retaining the original in an authorized archive, start with these controls. Adapt the values to the rule under review.

| Input | Expected check |
| --- | --- |
| `customer_id=CUST-0042` and the same marker in `_raw` | Both partner representations mitigated, archive unchanged. |
| `CUST-0043` only in the serialized message | Required partner mitigation still occurs. |
| Benign inventory code `PART-0042` | Value preserved. A change is a false positive. |
| Missing field, excluded field or filter bypass | Record whether a scan ran. Report uncovered required values separately from clean negatives. |

In Preview enable **Show internal fields**. `__potential_sensitive` can mean the pattern matched but the anchor did not. `__detected` identifies matching rulesets when **Add matched rulesets** is enabled. `_sensitive` marks mitigated events by default. Inspect actual values and the final serialized bytes for each output. Do not copy sensitive diagnostics or original payloads into a report.

Report each fixture ID and Destination with three separate observations. For a design with no test results, fill in only the expectation and mark both checks unverified.

| Policy expectation | Preview evidence | Receiver evidence |
| --- | --- | --- |
| Partner must lose the marker in both fields. | Inspect both fields after the last Function. | Match the ID and check the actual partner payload for the marker after rollout. |
| The authorized archive must retain it. | Check the unchanged branch in Full Preview. | Match the same ID and the original value at the archive. |

Report matches, misses, false positives, clean negatives and untested paths separately. A missed required copy remains a gap even when another field was mitigated. Preview or a deployed revision alone leaves receiver coverage unverified. Avoid broad compliance claims.

## Account for cost and scope

Each Function scans and bills independently by volume, even with no detections. Check duplicated scanning across stages and copies using measured bytes at each stage. The preliminary scan before protection is free. With all rulesets disabled, Background Detection can still sample events through the Function. Those scanned bytes count toward Guard usage. Background Detection has no separate fee. [Billing](https://docs.cribl.io/guard/guard-configure/)

For a review, return findings, coverage gaps and the smallest proposed change. Leave enforcement untouched. Before an authorized edit preserve rulesets, Pipeline attachments, settings and revision. Review the shared diff and restore plan, then use the [Stream deployment workflow](../deploying-cribl-stream-changes/SKILL.md) within scope. Recheck protected and unaffected receivers with fresh synthetic IDs.
