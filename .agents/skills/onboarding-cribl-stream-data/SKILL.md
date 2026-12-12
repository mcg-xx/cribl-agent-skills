---
name: onboarding-cribl-stream-data
description: Commission a new Cribl Stream Source, Destination or feed. Choose connector settings, event boundaries, timestamps, authentication and receiver format, then verify the first delivery.
---

# Commission a Stream feed

Start with the endpoint that is new or changing. Get the Stream release, deployment model, environment, Worker Group, relevant Pack or Project, a redacted wire sample and the receiver’s expected record. For existing endpoints with a copy-count or order question, use [routing](../routing-cribl-stream-data/SKILL.md). For an incident on an established path, use [delivery triage](../triaging-cribl-stream-delivery/SKILL.md).

## Draft the connection

1. **Sender and Source.** Identify who initiates the connection. For a listener, record the Source ID, protocol, bind address, allowed port, advertised host or load balancer, TLS trust and client authentication. Confirm the deployment exposes that port and the sender can reach the intended Workers. For a pull, check target, access, schedule, starting position and [Collector state](../replaying-cribl-stream-data/SKILL.md). Use credential references only. [Source types](https://docs.cribl.io/stream/sources/)
2. **Wire format.** Establish encoding, compression, record boundaries, largest record and maximum pause within a record. Check **Event Breaker Support** for this Source. Prefer a supported Source Ruleset for streamed records. Put specific rules first as the first matching rule applies to the stream. If the connector supplies complete events, preserve their boundaries. Consider an Event Breaker Function on `_raw` for intact payloads containing multiple records. It cannot join fragments already sent as separate events. [Event Breakers](https://docs.cribl.io/stream/event-breakers/)
3. **Event time and fields.** Specify timestamp location, format, precision, zone and expected `_time`. Check a missing or malformed time and any fallback to arrival time. Record which fields exist before routing and what the [Pipeline](../building-cribl-pipelines/SKILL.md) must still extract or serialize.
4. **Receiver and Destination.** Record the target and output ID, transport, TLS and authentication, allowed fields and headers, framing, compression, batch limits and success response. Define which failures retry, potential duplicates, queue space and behavior on exhaustion. Check whether a shared output would change other feeds. [Destination configuration](https://docs.cribl.io/stream/managing-destinations/)

Use the [TCP multiline and HTTP examples](references/connectors.md) for concrete settings. Connect the endpoints using the [routing workflow](../routing-cribl-stream-data/SKILL.md) and list expected copies per receiver, including any default path.

## Establish the first receipt

For a design, give the settings and predicted results. Before authorized edits preserve the scoped definitions, references and revision. Read back saved settings. For distributed Stream, handle [commit, deployment and Worker adoption](../deploying-cribl-stream-changes/SKILL.md) separately. Keep test traffic within its authorized scope.

Trace unique synthetic IDs from the sender through Source events, routing and the outgoing serialized payload. Compare complete records, timestamps, field types and copy counts at each receiver. Include a control on an unchanged path and check for unintended recipients. A listening port, HTTP success, Preview and an outbound capture each leave receiver storage open. If a timeout obscures receipt, check existing IDs before resending. Report the last confirmed hop, the first discrepancy and how to restore the previous connection without disturbing other traffic.
