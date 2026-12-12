---
name: using-cribl-api
description: Construct or diagnose Cribl REST API requests, choose server context, authenticate, update a control-plane object, or troubleshoot Cribl MCP connection, permissions and tool visibility.
---

# Use the Cribl API or MCP server

For an MCP request, use the [Cribl MCP reference](references/mcp.md) to check the available tools, caller permissions and evidence each tool can return. For REST, choose the server below. Use the interface the user requested.

Identify the deployment (Cloud, hybrid, or self-managed), product, version, operation, and target resource. Under **Settings > Global > API Reference**, select the server for that resource. The default Leader server can successfully return a response while addressing the wrong scope. The server selector and endpoint schema in the target release determine the method, URL, body and response shape. [API contexts and base URLs](https://docs.cribl.io/cribl-as-code/api/)

For example, to read the commit history of a Stream Worker Group, select that Group's server and use `GET /version`. On a commercial Cloud workspace its resolved path is `/api/v1/m/{groupName}/version`. Append the endpoint once. A hybrid Group uses the Cloud Leader address. Search has its own server context, and organization management operations have a separate management plane. [Cribl API](https://docs.cribl.io/cribl-as-code/api/)

Use the documented flow for the deployment. Cloud and hybrid use an API Credential to obtain a bearer token. A self-managed Leader supports local authentication through `POST /auth/login`. Verify the credential's permissions for the requested resource. Keep credentials in the configured secret store or local `.env`; suppress headers, login responses and shell tracing in transcripts. [Authentication by deployment](https://docs.cribl.io/cribl-as-code/api-auth/)

## Updating an existing control-plane object

1. Confirm the authorized environment, Group or Fleet, and object ID. Read the object from that context and preserve its configuration securely. Separate the item from the response envelope using the endpoint schema.
2. Record the current revision when available. Build the **complete writable representation**. A control-plane PATCH can remove omitted fields. Preserve existing settings, compare the proposed change against the saved configuration, and check how that endpoint handles redacted secret fields before sending anything. Re-read if the target has changed since inspection. Management-plane PATCH endpoints support partial updates under their own schemas. [PATCH semantics](https://docs.cribl.io/cribl-as-code/api/)
3. After an authorized write, inspect the HTTP status and response body when available, then read the same object back. If a request times out and the scoped read shows the intended state with the other settings preserved, report the verified saved state and stop. If it differs, reconcile that difference before retrying. For an authorized Worker Group rollout, follow [Deploy Stream changes](../deploying-cribl-stream-changes/SKILL.md).
