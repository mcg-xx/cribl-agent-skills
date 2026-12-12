---
name: diagnosing-cribl-edge
description: Diagnose a disconnected Cribl Edge Node, a Fleet configuration mismatch, or missing file events on an Edge host. Use for node-level connectivity and collection issues.
---

# Diagnose Cribl Edge

Start with the affected Fleet or Subfleet, Edge Node ID or hostname, Edge version and OS, Source and expected Destination, and time the symptom began. Use the same time interval when comparing a healthy peer. For a mapped Node, its actual Fleet determines which configuration bundle it receives. Check which rule matched its reported facts and whether a local override masks an inherited change. [Edge Nodes](https://docs.cribl.io/edge/edge-nodes/) · [Fleet inheritance](https://docs.cribl.io/edge/fleet-inheritance/)

| Observation | Next check |
| --- | --- |
| The Node shows disconnected | Read its last heartbeat in **Edge Nodes**. On the affected host, check the Edge process and its logs for connection, name resolution, TLS or authentication errors against the configured Leader. Check downstream receipts during that interval separately. A temporary Leader disconnection can leave event forwarding active. [Manage Edge Nodes](https://docs.cribl.io/edge/managing-edge-nodes/) · [Leader disconnection](https://docs.cribl.io/edge/edge-nodes/) |
| The Node is connected but lacks a recent change | Compare its assigned Fleet and Config Version with the intended Fleet's deployed version. Check mapping facts and rules for a misplaced host. A saved or committed parent change may still be awaiting deployment to the Subfleet. [Fleet configuration](https://docs.cribl.io/edge/fleets-configuration/) |
| Only some hosts stopped collecting | Inspect Source and Destination status for the affected Node. Use Node Info or, when available, Teleport for its metrics and internal logs. Fleet-wide totals can hide a single quiet host. [Monitor health and metrics](https://docs.cribl.io/edge/monitoring/) |

## Example: a connected Linux Node sends no application logs

For a file such as `/var/log/payments/api.log`, inspect the deployed File Monitor Source on that Node.

1. In **Manual** mode, compare the absolute Search path, Max depth and ordered filename allowlist with the actual path. With a search path of `/var/log` and depth `0`, this file is below the scan depth. A narrowly scoped configuration for this example uses `/var/log/payments`, depth `0` and allowlist entry `/var/log/payments/api.log`. Check the Edge service user's directory traversal and file read permissions. In Linux **Auto** mode, determine whether a process has the file open for writing. [File discovery and filtering](https://docs.cribl.io/edge/sources-file-monitor/)
2. Inspect file age settings, timestamps and an actual append. With **Collect from end** enabled, the initial scan of an existing file can skip its historical lines. Turning the toggle off later does not rewind its saved position. Trace the next naturally appended line, or append a unique test line to an authorized test file. [File Monitor settings and testing](https://docs.cribl.io/edge/sources-file-monitor/)
3. Compare Source activity with Destination status and confirm receipt of that event at the intended receiver. If Source activity rises while the event is missing downstream, trace its route and processing. If the receiver is unavailable, state the last point with evidence. [Node-level monitoring](https://docs.cribl.io/edge/monitoring/)

Return the affected scope, time, first failing step, supporting observation and smallest corrective action. For an authorized configuration fix, confirm the target Fleet and production status, preserve the current revision, then verify the deployed version on the affected Node and trace a fresh event. A successful deployment and a verified delivery are separate outcomes. [Fleet deployment](https://docs.cribl.io/edge/fleets-configuration/)
