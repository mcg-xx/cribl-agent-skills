---
name: configuring-cribl-insights-notifications
description: Design or change Cribl Insights notification routing, direct targets, templates, grouping, reminders or maintenance mutes. For an incident involving a missed message, start with Insights investigation.
---

# Configure Cribl Insights notifications

Start with the Workspace, release, Monitor IDs, recipient requirements and a redacted alert label set for each intended route. For a missed page, [investigate the transition](../investigating-cribl-insights/SKILL.md) before proposing changes. Use [Monitor configuration](../configuring-cribl-insights-monitors/SKILL.md) for what fires and [scheduled Search](../scheduling-cribl-searches/SKILL.md) for a recurring log query.

## Predict recipients before editing

Use **Insights → Alerts → Notification Settings**. Inventory [Targets](https://docs.cribl.io/insights/targets/), [Templates](https://docs.cribl.io/insights/templates/) and enabled [Policies](https://docs.cribl.io/insights/policies/) in order. Check shared references, including Monitors using direct delivery. For a change limited to one team, use a separate target or template when an edit would affect other consumers.

Trace each alert state change in [delivery order](https://docs.cribl.io/insights/notifications/).

1. A matching active Muting Rule suppresses outbound notifications in either delivery mode. Evaluation and alert history continue.
2. **Direct** uses the Monitor’s selected targets and templates and bypasses policies. **Route via Notification Policies** evaluates enabled policies from the top. Match the actual alert labels, including severity, product, retained query dimensions and Monitor metadata. Source and Destination configuration tags do not automatically become alert labels.
3. Within a policy, conditions in a Label Group combine with AND. Separate Label Groups combine with OR. A match adds its targets. A matching **Final** stops later policies and preserves earlier matches. Check for overlaps and for alerts with no matching policy.
4. Record the initial grouping delay and any ongoing or reminder intervals offered by the release. A grouping delay postpones the first send after an alert fires. The Monitor’s trigger delay affects when it fires.

For example, assume the alert actually carries `env=prod` and the severity values below. To make delivery exclusive, place these specific policies before a broad fallback.

| Conditions in one Label Group | Target | Final |
| --- | --- | --- |
| `env=prod` AND `severity=CRITICAL` | PagerDuty service `platform-primary` | Yes |
| `env=prod` AND `severity=WARNING` | Slack channel `platform-warnings` | Yes |

Test both production severities. Also check a staging alert and one missing `env` against the remaining policies. Confirm that the fallback is intentional and a muted instance reaches neither channel.

## Format the message and bound maintenance

- Pair each target with a compatible template. Use the channel’s Handlebars fields and verify rendered recipients, subject or payload with synthetic labels. For email, a template using `{{metadata.to}}` needs a valid `to` on the Monitor. Check Cc and Bcc too. Keep credentials, webhook URLs with secrets, and raw events out of drafts. Store endpoint secrets in the supported credential fields.
- In [Alerts → Muting Rules](https://docs.cribl.io/insights/muting-rules/), scope each rule to one Monitor. Narrow it by alert instance ID and/or equality tags where available. If both are specified, both must match. A broader active mute remains effective. Check the Matched preview against the intended instances and an unaffected control.
- Use an explicit start, end and time zone for scheduled work. Relative durations start when saved. Confirm expiration and check the next eligible transition. Disabling a Monitor instead stops evaluation and clears its active instances.

## Validate within scope

Return a routing table with expected targets, templates, timing and suppressed cases. A draft sends nothing. Check [Alerts permissions](../enabling-cribl-insights/SKILL.md) for the object. Preserve the current objects, policy order, Monitor mode and available revisions before an authorized change. Read back the effective configuration. Scope any test send separately to an approved endpoint. Record the alert ID, matching rules, attempted delivery, target response and recipient evidence as distinct observations. Restore only the changed settings if a rollback is authorized.
