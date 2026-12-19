<p align="center">
  <img src="assets/logo.png" alt="Cribl Agent Skills logo" width="550" height="550">
</p>

# Cribl Agent Skills

A local skill pack for AI agents working with **Cribl Stream, Edge, Outpost, Search, Lake, Insights and Guard**. The 23 skills include one router and 22 specialists with workflow instructions, examples and synthetic evaluations.

Choose a task below or ask the [Cribl router](.agents/skills/cribl/SKILL.md) where to start. Include your Cribl version, deployment model and a redacted sample or observation, such as “Preview passes, but this morning’s event is missing from Lake.”

[Insights](https://docs.cribl.io/insights/about/) supports eligible Enterprise Cribl.Cloud Workspaces with Cribl-managed or hybrid Worker Groups. For a fully self-managed Leader, use native monitoring. [Outpost](https://docs.cribl.io/edge/outpost/) requires an Enterprise plan or license and relays management traffic for Edge Nodes and Stream Workers.

## Skill catalog

| Area | Task | Skill |
| --- | --- | --- |
| Routing | Choose a skill or trace a workflow across Cribl products | [cribl](.agents/skills/cribl/SKILL.md) |
| Stream | Set up a Source or Destination, define event boundaries and verify first delivery | [onboarding-cribl-stream-data](.agents/skills/onboarding-cribl-stream-data/SKILL.md) |
| Stream | Parse, enrich or redact events and test Pipeline Functions in Preview | [building-cribl-pipelines](.agents/skills/building-cribl-pipelines/SKILL.md) |
| Stream | Connect existing endpoints, check Route order or explain QuickConnect behavior | [routing-cribl-stream-data](.agents/skills/routing-cribl-stream-data/SKILL.md) |
| Stream | Commit, deploy, verify or roll back a Worker Group revision | [deploying-cribl-stream-changes](.agents/skills/deploying-cribl-stream-changes/SKILL.md) |
| Stream | Trace missing or delayed events and diagnose backpressure or growing queues | [triaging-cribl-stream-delivery](.agents/skills/triaging-cribl-stream-delivery/SKILL.md) |
| Stream | Replay archived events for a specific time window or investigate a missed Collector run | [replaying-cribl-stream-data](.agents/skills/replaying-cribl-stream-data/SKILL.md) |
| Edge | Enroll Nodes, map Fleets and roll out collection changes in stages | [deploying-cribl-edge-fleets](.agents/skills/deploying-cribl-edge-fleets/SKILL.md) |
| Edge | Diagnose disconnected Nodes, Fleet configuration mismatches or missing file events | [diagnosing-cribl-edge](.agents/skills/diagnosing-cribl-edge/SKILL.md) |
| Outpost | Size a resilient deployment, set up Linux relays and pilot Edge or Stream connections | [deploying-cribl-outpost](.agents/skills/deploying-cribl-outpost/SKILL.md) |
| Outpost | Isolate listener, TLS, authentication and configuration failures between clients, Outpost and Leader | [diagnosing-cribl-outpost](.agents/skills/diagnosing-cribl-outpost/SKILL.md) |
| Outpost | Plan upgrades, Group moves, certificate rotation, restarts and disconnected record cleanup | [managing-cribl-outpost](.agents/skills/managing-cribl-outpost/SKILL.md) |
| Search | Connect a federated Dataset and verify access to existing external data | [connecting-cribl-search-datasets](.agents/skills/connecting-cribl-search-datasets/SKILL.md) |
| Search | Ingest logs directly into Search or explain why events landed in `main` | [ingesting-cribl-search-data](.agents/skills/ingesting-cribl-search-data/SKILL.md) |
| Search | Write or debug KQL, investigate incomplete results or forward matches to Stream | [querying-cribl-search](.agents/skills/querying-cribl-search/SKILL.md) |
| Search | Schedule recurring queries and troubleshoot missed or noisy notifications | [scheduling-cribl-searches](.agents/skills/scheduling-cribl-searches/SKILL.md) |
| Lake | Choose a Dataset, Storage Location and retention policy or verify ingestion | [managing-cribl-lake-datasets](.agents/skills/managing-cribl-lake-datasets/SKILL.md) |
| Insights | Check Workspace eligibility, plan activation, choose retention and grant team access | [enabling-cribl-insights](.agents/skills/enabling-cribl-insights/SKILL.md) |
| Insights | Draft or tune Monitors, select metric labels and distinguish low traffic from missing samples | [configuring-cribl-insights-monitors](.agents/skills/configuring-cribl-insights-monitors/SKILL.md) |
| Insights | Configure targets, templates, policy order, grouping, reminders and maintenance mutes | [configuring-cribl-insights-notifications](.agents/skills/configuring-cribl-insights-notifications/SKILL.md) |
| Insights | Investigate platform health, compare data flows and explain alerts or missing notifications | [investigating-cribl-insights](.agents/skills/investigating-cribl-insights/SKILL.md) |
| Guard | Test ruleset coverage, missed matches and repeated scans across Destinations | [validating-cribl-guard](.agents/skills/validating-cribl-guard/SKILL.md) |
| API | Choose an API server, authenticate requests or troubleshoot MCP access | [using-cribl-api](.agents/skills/using-cribl-api/SKILL.md) |

### Choosing between nearby workflows

- **“How can I search last month’s logs in S3?”** Connect a federated Search Dataset to query the objects in place. Use a Stream Collector replay if you need to send a copy to another destination.
- **“Preview passes, but the event is missing from Lake.”** Start with Stream delivery triage. Once you confirm the event reached the Lake output, check the target Dataset and upload status in Lake. The router includes a [worked example](.agents/skills/cribl/SKILL.md#worked-handoff-from-stream-to-lake).
- **“The Insights alert fired. Why was Slack silent?”** Start with [Insights investigation](.agents/skills/investigating-cribl-insights/SKILL.md). For future changes, [Monitors](.agents/skills/configuring-cribl-insights-monitors/SKILL.md) control when alerts fire and [notifications](.agents/skills/configuring-cribl-insights-notifications/SKILL.md) control who receives them. A recurring log query uses [scheduled Search](.agents/skills/scheduling-cribl-searches/SKILL.md).
- **“Our site stopped receiving configuration updates, but logs still arrive.”** If clients share a relay, start with [Outpost diagnosis](.agents/skills/diagnosing-cribl-outpost/SKILL.md). Outpost carries control traffic. Verify event delivery separately at the receiver. For a new site, see the [sizing and failover example](.agents/skills/deploying-cribl-outpost/references/topology.md).

## Use the pack

- **Codex** — Open the project root (the directory containing this README). Its skills live in `.agents/skills/`. For a task in another project, copy the required skill directories into that project's `.agents/skills/`, including any linked siblings you want to use.
- **Claude Code** — In Claude Code, run `/plugin marketplace add /absolute/path/to/cribl-agent-skills`, using the absolute path to this checkout, then `/plugin install cribl@cribl-agent-skills`. Use `/cribl:cribl` for the catalog. [Local marketplace installation](https://code.claude.com/docs/en/plugin-marketplaces)
- **Other agents** — Point the agent at [AGENTS.md](AGENTS.md) and the applicable `SKILL.md`. [CLAUDE.md](CLAUDE.md) and [GEMINI.md](GEMINI.md) refer to the shared guide.

## Credentials and live operations

You can work with sample events and draft configurations without credentials. For live API work, use your credential store or copy the [environment template](.env.example) from the project root.

```sh
cp -n .env.example .env
chmod 600 .env
```

Set `CRIBL_API_BASE_URL` to the server selected for your target resource in the deployment’s API Reference. Fill in the client ID and secret for Cloud or hybrid, or the username and password for a self-managed Leader using local authentication. The skill pack does not load `.env` automatically. Configure your API client or wrapper to read the values it needs and use the [API skill](.agents/skills/using-cribl-api/SKILL.md) for the authentication flow.

Keep Outpost provisioning tokens, generated bootstrap commands and notification credentials private. For connected clients, see [MCP access and evidence](.agents/skills/using-cribl-api/references/mcp.md). The [agent guide](AGENTS.md) explains how to confirm the authorized scope of live changes and report validation, rollout and delivery evidence.

## Evaluate a change

Run the catalog and runner tests with Python 3 to check skill links, catalog coverage and evaluation inputs without a connected agent.

```sh
python3 -B -m unittest discover -s tests -v
```

Use the [eval runner](scripts/run_evals.py) with Python 3 and an agent CLI that reads its prompt from stdin and writes its final response to stdout. For example, with Codex configured locally, run the [API cases](.agents/skills/using-cribl-api/evals/evals.json) and a related Worker Group deployment case from the project root.

```sh
python3 scripts/run_evals.py --output /tmp/cribl-before \
  --select using-cribl-api --select deploying-cribl-stream-changes/t02 \
  -- codex exec --ephemeral --sandbox read-only --skip-git-repo-check -
```

Omit `--select` to run the full catalog. Each case starts a separate process in a fresh directory containing the agent guides and skills. The runner sends one synthetic request, withholds the rubric, and asks for JSON containing the answer, selected skills, actions taken, and supporting evidence. Use an agent configured for offline cases with access to the staged skills. A custom CLI wrapper can supply the same stdin/stdout interface.

The new output directory contains one scorecard per skill and case. Review each answer alongside its reported actions and evidence. Set `selection_passed` after checking the chosen skills against `should_trigger` and the rubric. Grade each expected check by setting `passed` to `true` or `false`. A successful runner exit means all responses were collected in the requested format. To compare a revision, repeat the same command with the same agent settings and a fresh output directory such as `/tmp/cribl-after`, grade the results, and run `diff -ru /tmp/cribl-before /tmp/cribl-after`.
