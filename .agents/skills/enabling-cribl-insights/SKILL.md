---
name: enabling-cribl-insights
description: Plan or enable Cribl Insights in a Cloud Workspace, check eligibility and team permissions, or review retention tier changes, downtime and cost. Use for Workspace setup and access questions.
---

# Enable Cribl Insights and grant access

Identify the Organization, target Workspaces, deployment model, release and requested action. For each Workspace, return its current state, proposed tier, access changes, operational impact and verification. A request to review eligibility or estimate cost ends with a plan.

## Choose a Workspace and retention tier

Check [availability](https://docs.cribl.io/insights/about/) and [enablement](https://docs.cribl.io/insights/enable/) for the target release. Insights supports Enterprise Cribl.Cloud with Cribl-managed or hybrid Worker Groups. A fully self-managed Leader uses native [Stream](https://docs.cribl.io/stream/monitoring/) or [Edge](https://docs.cribl.io/edge/monitoring/) monitoring.

In **Manage Workspaces**, inspect the entire Organization for enabled, provisioning and eligible Workspaces. Confirm the selected Workspace under **Workspace → Details → Insights**.

| Current situation | Decision |
| --- | --- |
| Main Workspace | Expect Insights with 48 hours of retention by default. Check for an existing upgrade. Main consumes no additional Workspace slot. |
| Additional Workspace | Up to two additional Workspaces can use free 48-hour retention across the Organization. Count those still provisioning. Check the 12-month restriction on switching free Workspaces. |
| Longer history or no free slot | Review the paid choices of 7 days, 1 month, 3 months and 1 year against the required lookback. Use the actual plan and contract for cost. Cribl documents that an upgraded retention policy is locked until the next contract negotiation. |

For example, if one additional Workspace uses free retention and another is still provisioning on that tier, a third cannot start free now. Report the paid option and the option to defer. Freeing a slot by upgrading another Workspace changes its billing. Keep other Workspaces intact.

## Scope access to the task

Enablement and access are independent. Check the effective Member and Team grants, including inherited permissions. Under the [Insights permissions model](https://docs.cribl.io/iam/permissions/#cribl-insights-permissions), product-level Read Only, Editor and Admin extend to all three areas. For narrower access, use Insights **User** with explicit sub-product grants in **Settings → Insights → Members and Teams**.

- Grant Read Only on the required areas among System Insights, Data Insights and Alerts. A responder who can view System may still lack Alerts.
- Alerts Editor can manage Monitors and create or edit mutes and templates. Alerts Admin is needed to manage Targets and Policies or delete mutes and templates. Check the actual operation before suggesting elevated access.

## Apply and verify within scope

1. Preserve current Workspace status, tier, permission assignments and any available revision. Establish scope for activation, cost commitments and access changes individually. Check Workspace Admin access for activation or upgrades.
2. On an existing additional Workspace, use **Enable Insights** and select the agreed tier. For a new Workspace, use the Insights step during creation. Initial activation takes about 15 minutes and includes Leader downtime. Arrange a maintenance window. An upgrade on an already enabled Workspace is near-immediate and requires no Leader restart.
3. Recheck status and tier in Manage Workspaces before retrying a pending operation. Verify access as the intended Member, including a view that should remain restricted. Check for recent observations in the enabled area. Distinguish provisioning, access and data availability. A longer tier alone cannot establish that older data is available.

For an empty historical chart or an alert investigation, pass the Workspace, accessible views, retention and time range to [Insights investigation](../investigating-cribl-insights/SKILL.md).
