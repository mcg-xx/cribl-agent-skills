# Cribl Agent Skills

For a known task, load the matching skill in `.agents/skills/`. Use the [Cribl router](.agents/skills/cribl/SKILL.md) when the task crosses products or the choice is unclear.

- Use the user's installed version and deployment model when consulting Cribl documentation. For API work, select the appropriate server in the deployment's API Reference.
- For a live configuration write, establish the authorized target, environment, object and scope. Preserve the current configuration and revision before overwriting it. Treat commit, deployment, replay and deletion as distinct actions when interpreting the request.
- Keep secrets in a local `.env` or the deployment's credential store. Use synthetic or redacted events for examples. Keep credentials, raw captures and exports outside the skill pack.
- Report the strongest evidence available. A draft, a passing Preview, saved configuration, a deployed revision and an event observed at the receiver answer different questions. For Search, distinguish a query you wrote from a completed job whose results you inspected.
- Keep skill descriptions specific enough to select from a catalog. When changing a skill, exercise its positive prompts and a neighboring task in `evals/evals.json`. Check decision-making and evidence as well as file structure.
