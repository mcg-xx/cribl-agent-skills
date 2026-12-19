---
name: deploying-cribl-outpost
description: Design and roll out Cribl Outpost for Edge Nodes or Stream Workers. Size sites and failover, plan firewall paths, configure a new listener and TLS, bootstrap Linux relays or switch pilot clients from a direct Leader connection.
---

# Design and deploy Cribl Outpost

Identify the Leader or Cloud Workspace, release on each tier, Enterprise plan or license, sites and expected Edge Nodes and Stream Workers. Record which clients are customer-managed, their current endpoints, Fleet or Worker Group, deployed revisions and the intended change. A design request ends with a topology, sizing assumptions, rollout gates and recovery plan.

## Choose a topology

An Outpost relays **control traffic**. Clients connect to its listener and the Outpost connects to the Leader. Event traffic still needs a path to each Destination. Draw these connections separately, including DNS, firewall direction, effective ports and TLS trust on each. Use the actual distributed settings for the deployment. [Outpost architecture](https://docs.cribl.io/stream/outpost/)

For a site design, large deployment or redundancy requirement, use the [sizing and failover example](references/topology.md). Check the remaining capacity if a relay becomes unavailable. Preserve a working management route during migration.

## Prepare a relay

1. Use a supported Linux host separate from a Stream Worker. Check package architecture, version, service identity, install path, and access to the selected package source. Establish scope for each host and Group. Preserve existing settings, revisions and client connection details securely before changes.
2. In **Outposts**, review `default_outpost` or create a dedicated Group. Check its target software version and every member affected by a shared change. In [Group settings](https://docs.cribl.io/stream/outpost-group-settings/), set **Distributed Settings → Listener Settings** and **TLS Settings** for incoming clients. Distinguish the bind address from the DNS name clients use. Check listener processes and certificate coverage. Before 4.16, listener TLS was configured per Outpost. Save, commit and deploy Group changes only as authorized.
3. Verify the upstream Leader host, distributed port, trusted CA and an active Leader credential. TLS is required to a Cribl.Cloud Leader. Check [provisioning tokens](https://docs.cribl.io/stream/securing-auth-token/) on 4.20 and later, including any inherited legacy token. From [4.21](https://docs.cribl.io/stream/release-notes/release-v4210/#product-level-restrictions-on-authentication-tokens), verify scope for each connecting Node type. An Outpost-only token cannot register an Edge Node or Worker. Outpost issues no client token of its own. Keep tokens, keys and generated commands private.
4. Use **Add/Update Outpost Node → Add** in the intended Group. Inspect the generated bootstrap settings before using the script on the authorized host. For a binary installation, follow the release’s [mode-outpost](https://docs.cribl.io/stream/cli-mode-outpost/) procedure with the complete Leader, auth, Group and TLS settings, then configure the service and verify startup. Check actual Group, running version, Leader connection and effective listener separately. [Stream setup](https://docs.cribl.io/stream/set-up-outpost/) · [Edge setup](https://docs.cribl.io/edge/set-up-outpost/)

## Pilot the client switch

- Point only the selected clients’ distributed Leader setting or `CRIBL_DIST_LEADER_URL` at the Outpost listener or its load-balancer endpoint with valid Leader authentication. Match [TLS and trust](https://docs.cribl.io/stream/securing-leader-node-tls/) on each client. Preserve their Worker Group or Fleet and event Destinations. For new collection settings or mapping, use [Edge Fleet deployment](../deploying-cribl-edge-fleets/SKILL.md).
- For each pilot verify the actual relay path, a fresh Leader check-in, expected assignment and adopted Config Version. An unchanged version alone cannot demonstrate that a future change will propagate. If an authorized revision is available, check adoption of that revision. Verify event receipt independently and compare an unchanged control.
- Pause expansion if any expected client is missing, assigned incorrectly, stale or losing delivery. Use [Outpost diagnosis](../diagnosing-cribl-outpost/SKILL.md) to localize control failures. Restore the pilot’s previous endpoint and trust settings within rollback scope, then verify both paths. Expand in bounded waves only after the agreed checks pass.
