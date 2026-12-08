<p align="center">
  <img src="assets/logo.png" alt="Agent Skill logo" width="600" height="550">
</p>

# Cribl Agent Skills

A local skill pack for agents working with Cribl Stream, Edge, Search and Lake. Start with a task such as “find where events stop between this Source and its Destination” or “write a Search query for errors by service over the last hour.” The [skill catalog](.agents/skills/cribl/SKILL.md) maps each workflow to its instructions and Cribl documentation.

## Use the pack

- **Codex** — Open the project root (the directory containing this README). Its skills live in `.agents/skills/`. For a task in another project, copy the required skill directories into that project's `.agents/skills/`, including any linked siblings you want to use.
- **Claude Code** — In Claude Code, run `/plugin marketplace add /absolute/path/to/cribl-skill`, using the absolute path to this checkout, then `/plugin install cribl@cribl-agent-skills`. Use `/cribl:cribl` for the catalog. [Local marketplace installation](https://code.claude.com/docs/en/plugin-marketplaces)
- **Other agents** — Point the agent at the applicable `SKILL.md` in the catalog if it does not discover the directories automatically.

No credentials are required to use the skills with sample events or draft configurations. For live API work, use your credential store or copy the [environment template](.env.example) from the project root:

```sh
cp -n .env.example .env
chmod 600 .env
```

Set `CRIBL_API_BASE_URL` to the server selected for your target resource in the deployment’s API Reference. Fill in the client ID and secret for Cloud or hybrid, or the username and password for a self-managed Leader using local authentication. The skill pack does not load `.env` automatically. Configure your API client or wrapper to read the values it needs and use the [API skill](.agents/skills/using-cribl-api/SKILL.md) for the authentication flow.

The [agent guide](AGENTS.md) explains how to report validation, rollout and delivery evidence.

## Evaluate a change

Use the [eval runner](scripts/run_evals.py) with Python 3 and an agent CLI that reads its prompt from stdin and writes its final response to stdout. For example, with Codex configured locally, run the API cases and a related Worker Group deployment case from the project root.

```sh
python3 scripts/run_evals.py --output /tmp/cribl-before \
  --select using-cribl-api --select deploying-cribl-stream-changes/t02 \
  -- codex exec --ephemeral --sandbox read-only --skip-git-repo-check -
```

Omit `--select` to run the full catalog. Each case starts a separate process in a fresh directory containing the agent guides and skills. The runner sends one synthetic request, withholds the rubric, and asks for JSON containing the answer, selected skills, actions taken, and supporting evidence. Use an agent configured for offline cases with access to the staged skills. A custom CLI wrapper can supply the same stdin/stdout interface.

The new output directory contains one scorecard per skill and case. Review each answer alongside its reported actions and evidence. Set `selection_passed` after checking the chosen skills against `should_trigger` and the rubric. Grade each expected check by setting `passed` to `true` or `false`. A successful runner exit means all responses were collected in the requested format. To compare a revision, repeat the same command with the same agent settings and a fresh output directory such as `/tmp/cribl-after`, grade the results, and run `diff -ru /tmp/cribl-before /tmp/cribl-after`.

See the [license](LICENSE) for terms of use.
