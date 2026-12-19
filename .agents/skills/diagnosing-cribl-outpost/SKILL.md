---
name: diagnosing-cribl-outpost
description: Diagnose failed control connections through Cribl Outpost. Isolate a Node-to-Outpost or Outpost-to-Leader failure, check listener and certificate errors, or explain a site-wide loss of check-ins or configuration updates.
---

# Diagnose an Outpost connection

Locate the first failed step using existing evidence before suggesting changes. Identify the Leader or Workspace, Outpost Group and relay, releases, client IDs, affected sites, last good check-in, time zone and recent changes. Compare a healthy peer behind the same relay and a client using another relay when possible. Keep tokens, raw logs, exported inventories and diagnostic bundles outside the skill pack.

## Establish the scope

In **Outposts**, compare the expected inventory with the Group and List views. Check last contact, actual version, [Logs and System Activity](https://docs.cribl.io/edge/manage-outpost/) for the same interval. A disconnected record can age out of the list. Use local service logs if the Leader cannot reach the relay. Compare load, memory and disk with the onset of symptoms.

| Symptom | First checks |
| --- | --- |
| Outpost appears healthy but clients cannot connect | Check the listener bind address, port and reachability from an affected client. Without an [Enterprise plan or license](https://docs.cribl.io/stream/outpost/) on the Leader, an Outpost can close the listener while still showing healthy. Look for a fresh check-in from a previously failing client through that listener to establish reconnection. |
| All clients behind one relay lose contact | Compare relay process status, last upstream registration, effective Leader endpoint, DNS and network path with a working relay. Check TLS and auth errors on both ends. If using a load balancer, correlate affected connections with individual backends. |
| Only some clients fail | Compare effective client settings, including environment overrides, endpoint resolution, actual backend and trust stores. An intermittent problem after rotation can be one stale backend. |
| Clients check in but have old settings | Compare the expected deployed revision, actual assignment, Config Version and bundle download or apply errors. Check whether a direct peer received the same deployment. Verify [Worker Group deployment](../deploying-cribl-stream-changes/SKILL.md) or [Fleet inheritance](../diagnosing-cribl-edge/SKILL.md) before blaming the relay. |

## Separate the two control connections

1. **Client → Outpost.** Check the client’s effective distributed endpoint against the [Group listener](https://docs.cribl.io/stream/outpost-group-settings/). Distinguish name resolution, connection refusal or timeout, TLS negotiation and an application rejection. A socket connection alone leaves authentication unverified.
2. **Outpost → Leader.** The relay is now the TLS client. Check the Leader address and distributed port from this host. Verify TLS for a Cloud Leader. For each [TLS leg](https://docs.cribl.io/stream/securing-leader-node-tls/), compare the presented chain, server name, validity dates and client CA trust. Preserve certificate verification.
3. **Registration.** Check [Leader token status, scope and usage](https://docs.cribl.io/stream/securing-auth-token/) for each affected client and relay using redacted IDs and registration logs. Correlate failures with restarts, scope edits or revocation. From 4.21 a token may be active yet exclude a Node type. An existing session can outlive a scope reduction and fail on reconnect. Check the service’s effective credential source. The relay has no independent client token. Avoid rotating a shared credential to test a hypothesis.

For example, if Edge Nodes and Stream Workers behind one Outpost stop checking in while their receivers still see events, investigate the shared control path. Outpost relays configuration and orchestration. Forwarding can continue on a previously adopted revision. For one local file collector use [Edge diagnosis](../diagnosing-cribl-edge/SKILL.md). For a specific missing Stream event use [delivery triage](../triaging-cribl-stream-delivery/SKILL.md).

Report the first failing connection or step, evidence, remaining alternatives and the smallest next check. Keep remediation, restarts and bundle creation or sharing separate from diagnosis. After an authorized repair verify fresh check-ins through the intended backend and adoption of the expected revision on affected clients. Confirm receiver behavior independently. Hand planned Group changes to [Outpost maintenance](../managing-cribl-outpost/SKILL.md).
