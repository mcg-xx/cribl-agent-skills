---
name: managing-cribl-outpost
description: Plan or perform maintenance on existing Cribl Outposts, including Group moves, software target versions, upgrades, restarts, listener certificate rotation and disconnected record cleanup.
---

# Maintain Cribl Outposts

For a new relay or a first client cutover, use [Outpost deployment](../deploying-cribl-outpost/SKILL.md). For an active connectivity failure, begin with [Outpost diagnosis](../diagnosing-cribl-outpost/SKILL.md).

## Bound the change

Identify the Leader or Workspace, environment, release, Group, expected relay IDs and downstream clients. Check permissions for the action. Record current and target software versions, Group membership, listener and TLS settings, environment overrides, deployed revisions and pending edits. Preserve the affected configuration and a recovery path outside the relay being changed. Keep keys, tokens and sensitive exports private.

Compare actual and expected connections before maintenance. Check remaining capacity and the load balancer or DNS behavior during disruption. With a single path, plan for a management interruption. A maintenance plan authorizes no change. Separate Group configuration, commit, deployment, move, software update, restart and deletion when scoping live work.

## Choose the operation

### Upgrade a Group

- Check source and target release notes and [Stream](https://docs.cribl.io/stream/upgrading/) or [Edge](https://docs.cribl.io/edge/upgrading/) compatibility. For an Edge rollout the order is Leader, Outpost, Edge Nodes, then the required Leader commit and deployment. Respect Cloud ownership and keep client upgrades within their own scope.
- Under **Outposts → Target Software Version**, the documented [Group upgrade](https://docs.cribl.io/stream/upgrade-outpost/) offers **None** or the current Leader version. Selecting a version applies to the whole Group on each member’s next connection, including members offline now. The target stays pinned when the Leader later changes. The Add/Update script also uses the Group target.
- For a one-relay pilot in a Group of four, a Group target would include all four. Use a separate pilot Group with equivalent settings and a reviewed target, or defer until the change can be isolated. Validate that Group first. Check each running version after reconnection. **None** disables automatic upgrades and cannot undo a completed upgrade.

### Move an Outpost

Compare the source and destination [Group settings](https://docs.cribl.io/stream/outpost-group-settings/), including listener, trust, target version and disconnected record retention. **Move To** can briefly disconnect the relay and trigger the destination Group’s upgrade on move. Resolve that consequence before proceeding with a move-only request.

[Move restrictions](https://docs.cribl.io/edge/manage-outpost/) apply to legacy Outposts in `default_outpost`. Upgrade pre-4.16 relays to at least 4.16 before moving. Distributed `DIST_` environment overrides can block the UI move. Reconcile them with the deployment owner without exposing their values or stripping them blindly.

### Change the listener or rotate certificates

Determine which connection changes. Upstream TLS uses local Outpost client settings and the Leader’s server certificate. Downstream TLS uses the Outpost Group’s **Distributed Settings → TLS Settings** and trust on each Worker or Edge Node. Before 4.16 check individual Outpost settings. A partial `mode-outpost` invocation can reset other settings. [TLS configuration](https://docs.cribl.io/stream/securing-leader-node-tls/)

For a new issuing CA, stage trust for the new chain alongside the old where supported. Verify names, expiry and key pairing securely. Roll out to an isolated Group or redundant path first. Review the saved Group diff before any authorized commit and deployment. Enabling TLS on a plaintext listener disconnects unprepared clients. Verify fresh handshakes through each backend and reconnection before retiring prior trust.

### Restart or clean up

[Restart Connected](https://docs.cribl.io/edge/manage-outpost/) acts on selected connected relays. Stagger restarts and verify recovery between them. **Delete Disconnected** removes tracked entries for selected disconnected relays. It does not uninstall a host. Check IDs and status again before any authorized deletion. Changing Group retention affects other records too.

## Verify or recover

Reconcile every expected relay and client against the baseline. Report saved target, actual version, Group, listener, fresh check-in and adopted client configuration separately. Confirm event receipt independently. Hold further waves on unexpected upgrades, connection failures or stale revisions. Restore only affected settings within scope or move traffic back to a known-good path. Recheck the old Group’s target before moving back. For binary recovery, use a supported procedure for the specific release. A Group move or configuration revert cannot guarantee a downgrade.
