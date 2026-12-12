---
name: deploying-cribl-edge-fleets
description: Enroll Cribl Edge Nodes, design Fleet and Subfleet mappings, or stage and roll back a collection change across hosts. Use for pilot cohorts, inheritance conflicts and rollout decisions.
---

# Roll out Edge collection by Fleet

For one existing Node with missing files, a lost heartbeat or a stale version, start with [Edge diagnosis](../diagnosing-cribl-edge/SKILL.md). For a rollout, return the proposed cohort, mapping, effective settings, gates for expanding and a scoped rollback.

## Isolate the change

- Identify the Workspace or Leader, environment, release, OS and architecture, host inventory, existing Fleet tree, active mapping Ruleset, required logs and receiver. Record Node IDs and facts, actual assignments, deployed versions, parent and child configuration, overrides and pending edits. Preserve these and the relevant revisions before changing anything.
- Review [Fleet inheritance](https://docs.cribl.io/edge/fleet-inheritance/) before choosing the owner. A child edit to a Source or Destination overrides the **whole object**, even for future parent changes to other fields. Routes inherit as a single table. Inspect the effective child diff for missing parent updates and duplicate collectors. A child can disable an inherited Source but cannot delete it.
- Keep a pilot change in a dedicated Fleet or isolated Subfleet. A parent edit can reach siblings. Check inherited outputs, Routes, credentials and any downstream dependencies first. A **Revert to Parent Configuration** removes local changes. Preserve intentional differences and review the resulting object before choosing it.

## Map and enroll a pilot

For example, stage Windows collection on three named hosts out of 100. Reserve a tag for just those hosts. In the active [mapping Ruleset](https://docs.cribl.io/edge/mapping-edge-nodes/), test a filter such as the following against actual Node facts.

```js
platform === "win32" && Array.isArray(cribl.tags) && cribl.tags.includes("win-pilot")
```

Put the specific match before a broad Windows rule. The first matching rule takes priority over the Node’s reported `cribl.group`. With no match, the reported Fleet applies, then `default_fleet` if none was supplied. Preview the proposed assignments before activation. Check a pilot, an untagged Windows Node and a Linux Node with the tag. Preserve nonpilot assignments. Changing the active Ruleset can remap existing hosts independently of a Fleet deployment.

For [new Nodes](https://docs.cribl.io/edge/edge-nodes-add-update/), use the deployment’s generated installation instructions for the target platform. Keep bootstrap tokens and generated commands containing secrets private. Check Leader connectivity, TLS trust, registration and actual Fleet assignment before widening enrollment.

For a [Windows Event Logs Source](https://docs.cribl.io/edge/collect-windows-event-logs-and-metrics/), set a unique Input ID and use the channel’s **Full Name** from Event Viewer properties. Verify the service identity can read it. Review filters, starting position, enabled state and the path to the intended receiver. Check that the Linux control keeps its existing inputs and delivery.

## Decide whether to expand

1. Review the saved effective diff and scope. A parent commit makes changes available for inheritance. Inspect **Deploy Subfleets** and the affected descendants before [deployment](https://docs.cribl.io/edge/fleets-configuration/). Keep a pilot deployment confined to the intended cohort.
2. Record each expected Node’s actual assignment, heartbeat, adopted Config Version and Source activity. Separately match a fresh event per pilot at the receiver by host, channel, record ID and time. Check for duplicate copies, resource or error changes and continued control traffic over an agreed window.
3. Pause on wrong assignments, missing Nodes, stale versions, collection errors, missing receipts or changed controls. Use the first failing check to direct diagnosis. Expand in bounded waves only after the pilot passes, repeating the checks per wave.
4. For rollback, restore only the changed mapping, tag or Fleet objects from the saved state, preserving later unrelated edits. Preview reassignment before activation. Commit and deploy any configuration correction in scope, then verify assignments, versions, restored traffic and controls. Prior deliveries remain at receivers.
