# Work with the Cribl MCP server

Check the connected client’s tool list and schemas for this identity, Workspace or Leader and release. Cribl documents an embedded Leader endpoint at `/api/v1/mcp` for Cloud and hybrid deployments and for on-premises releases from 4.19.0. The standalone Docker server has separate connection settings. Keep tokens out of prompts and reports. [Server setup and tool catalog](https://docs.cribl.io/cribl-ai/cribl-mcp-server/)

## Missing access or missing data?

- For a failed connection, check the selected endpoint, deployment, server enablement, certificate trust, token validity and Leader MCP Access. Successful authentication alone does not grant product access.
- For a connected session missing a tool, compare the client’s list with the server’s **Try it out** view for the same identity. Check product and resource permissions and refresh stale discovery. Read access can expose Pipeline reads while hiding writes. A visible write tool still requires permission on the particular Group and authorization for the change.
- A missing tool leaves the resource state unknown. Use an authorized scoped UI or REST read if available, or explain what evidence is missing. Do not enable a server, change grants or switch identities to complete a read-only review.

## Choose evidence for the task

| Question | Tool examples and limits |
| --- | --- |
| Which configuration is saved? | Resolve the Group with `cribl_listWorkerGroups`. Scope `cribl_getSources`, `cribl_getDestinations` or `cribl_getPipelineConfig` by `groupName`, adding `packId` for a Pack Pipeline. Verify deployed Worker revisions and receiver events separately. |
| How healthy is Cribl? | Use `cribl_getSystemMetrics` and `cribl_getAlerts` for available platform signals. `cribl_queryMetrics` and `cribl_getMonitors` concern ingested metrics. An alert list by itself cannot confirm an Insights notification receipt. |
| Did a query find all matches? | Use `cribl_getSearchContext` for visible Datasets and saved queries. Inspect the exact KQL, including any [forwarding](https://docs.cribl.io/search/send/), before an authorized `cribl_runSearchQuery`. Check inline results or follow the returned job ID with `cribl_getSearchJobResults`. A running job can show preview rows. Inspect final status and all relevant pages, time bounds, sampling, limits and skipped objects before reporting a total. Use job Details for missing diagnostics. |

`cribl_setPipelineConfig` changes the Pipeline. Notebook add, edit and remove tools also write. For an authorized update preserve the scoped definition and revision, review the delta, then read back the result. Reconcile a timeout before retrying. Keep commit, deployment, deletion and forwarding separate from inspection.
