---
name: deploying-cribl-stream-changes
description: Commit, deploy, verify or roll back Cribl Stream configuration for a distributed Worker Group. Use when a saved change needs promotion or Workers appear to be running another revision.
---

# Deploy a Cribl Stream Worker Group change

Resolve the Workspace or self-hosted Leader, environment, exact Worker Group ID and requested action. A request to review or commit a change ends before deployment. The group procedure assumes distributed Stream. Single-instance installations have a different commit workflow. [Cribl deployment modes and API workflows](https://docs.cribl.io/cribl-as-code/commit-deploy/)

## Before the commit

- Identify who manages the configuration. For read-only [GitOps](https://docs.cribl.io/stream/gitops/) production, review the owning branch and promotion process. Cribl.Cloud does not support Stream’s built-in GitOps mode. If a team uses an external Git workflow, identify the tool applying its changes. For [Terraform](https://docs.cribl.io/cribl-as-code/), review the plan in the owning project. Keep direct edits out of managed resources.
- For a [Stream Pack](https://docs.cribl.io/stream/packs/), check the target Group, Pack ID, installed version, local changes and external references. Compare the effective candidate with the deployed Pack. Check what the export mode includes and how the target supplies secrets. A [Search Pack](https://docs.cribl.io/search/packs/) containing saved searches and Dashboards belongs to Search and has no Stream Worker Group deployment.
- Record the group's currently deployed revision, expected Worker Nodes and their config versions. Save the pre-change resource or identify its known-good revision in group history. Include any existing uncommitted edits in a protected local copy before overwriting them.
- Read the pending diff **and** changes already committed since the deployed revision. A group deployment can put both sets into service. Resolve unrelated work in that delta before deploying.
- For a selective commit, list the changed object’s references and check each against the target revision. A parser that uses a new lookup needs the lookup file and any required definition in the same reviewed change. Exclude dependencies already present and unrelated files. If a required file also contains unrelated edits or a dependency is outside the authorized scope, resolve that before committing. A successful Preview against a working copy can rely on uncommitted files.
- For a data-path change, preview representative sanitized events and record the expected output, including an event that should follow the old path. Define what you can observe at the receiver after rollout. [Data Preview](https://docs.cribl.io/stream/data-preview/)

## Commit and deploy

In the selected group, use **Commit Only** to version the reviewed changes. For an authorized rollout, use the group's **Deploy** for the approved commit, or **Commit & Deploy** after reviewing the diff. The global version-control action can include the Leader and other groups. [Commit and deploy scopes](https://docs.cribl.io/stream/commit-deploy/)

For an API-driven distributed deployment, check the operation against the target release. Relative to its authenticated Leader or Workspace API root (`/api/v1`):

1. Send `POST /version/commit` with `group`, a descriptive `message` and the selected `files` from the diff. Read the resulting `items[0].commit` and confirm the files. If the desired revision is already committed, identify it in history and skip creating a commit.
2. Deploy that exact revision with `PATCH /products/stream/groups/{groupId}/deploy`. Set the JSON `version` to the commit string. Check the returned group `id` and `configVersion`. If a request times out, reconcile group history and deployment state before retrying.
3. Cribl documents a separate Leader commit to persist the group's deployment metadata. Inspect the remaining diff and commit the relevant files within the authorized scope. Report any pending Leader change separately. [Cribl as Code commit and deploy](https://docs.cribl.io/cribl-as-code/commit-deploy/)

## Verify or recover

Worker Nodes pull configuration at check-in. Refresh the group's **Workers** view and compare **Config Version** with the approved revision for each expected node. Name any missing or stale nodes and check their connection and deployment logs. A node can disappear from the list when it stops heartbeating. [Worker status](https://docs.cribl.io/stream/deploy-distributed/) · [Configuration rollout](https://docs.cribl.io/stream/deploying-configurations/)

Verify the intended runtime effect. For example, for a new Route, find an identifiable matching event at the intended receiver and an unaffected event at its usual receiver in the same post-deploy window. Report commit, group deployment, Worker adoption and observed data behavior separately, including evidence still unavailable.

For an authorized rollback, select the known-good **target** revision in the affected group's history and inspect the full **Revert to** diff. Account for intervening changes and the restart described by Cribl. If a whole-group revert would discard unrelated changes, restore only the intended resource in a new reviewed change. Check the resulting group state, deploy the restored revision if pending, and repeat the Worker and receiver checks. [Revert a group configuration](https://docs.cribl.io/stream/commit-deploy/)
