# Two Stream connector examples

These are synthetic contracts. Match the connector and fields to the target release before configuring them.

## TCP (Raw) with multiline messages

On a dedicated [TCP (Raw) Source](https://docs.cribl.io/stream/sources-tcp-raw/), set **Address** and **Port** for the approved listener. Configure server TLS with certificate and key references, and verify client certificates if required. Enable the connection header only for a client that sends the Cribl header. For this sender, bytes start with a timestamp.

```text
2026-03-04T10:00:01Z id=p7 exception
  at checkout()
  at submit()
2026-03-04T10:00:03Z id=p8 recovered
```

- Select a dedicated Source Ruleset. If this is the only format, use a `true` filter and [Regex](https://docs.cribl.io/stream/event-breaker-type-regex/) with `/\r?\n(?=\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z )/`. The match consumes the line break. The lookahead leaves the next UTC header intact. Verify that continuation lines cannot also start with this header.
- Set timestamp anchor `^` and manual format `%Y-%m-%dT%H:%M:%SZ` with UTC, or test Auto Timestamp with both headers. Expect two events on March 4 UTC. The first includes both stack frames at 10:00:01. The second begins with its timestamp at 10:00:03.
- For an open connection, test the last record without a following header. **Event Breaker buffer timeout** flushes buffered data as-is after inactivity. Choose milliseconds longer than the worst pause inside a record and within the delivery budget. A socket idle timeout is a different control. If no setting satisfies both constraints, change the sender’s framing.
- Exercise LF, CRLF, a split write, silence mid-record, an oversized record and a bad timestamp. Check `__isBroken` for size splits and `__timestampExtracted` for fallback. After a controlled send verify one complete receipt per ID, with the original event times.

## Raw HTTP/S to Webhook

For a sender posting two JSON objects per request, one per line, use a [Raw HTTP/S Source](https://docs.cribl.io/stream/sources-raw-http/) with TLS, a stored inbound token and the [JSON New Line Delimited](https://docs.cribl.io/stream/event-breaker-type-json-new-line-delimited/) breaker. Verify two events and extracted top-level fields. A JSON array or pretty-printed object needs a different framing decision. Check the timestamp in each event.

Leave **Capture request headers** off unless needed. Captured `__headers` can become outbound headers through the [Webhook Destination](https://docs.cribl.io/stream/destinations-webhook/) default **Dynamic headers field**. Remove the inbound field before egress. If per-event headers are needed, construct a separate allowlisted object and point the Destination at it. Verify the outgoing header names using synthetic traffic. Keep inbound credentials and host metadata out of the outbound request.

For a receiver accepting only JSON arrays, choose **JSON Array**, HTTPS POST to the approved URL, certificate validation, separate outbound authentication and the required content type. Set compression, byte and event limits and flush interval to the receiver’s contract. Inspect actual batches, including a partial final batch. Input request boundaries may change.

For retryable `429` responses, check for an explicit `429` entry in **Settings for failed HTTP requests**. Verify timeout handling, backoff, limits and queue-full behavior. A retry after an ambiguous acknowledgment can duplicate events. Reconcile IDs across batches and receiver records, including after any approved retry test.
