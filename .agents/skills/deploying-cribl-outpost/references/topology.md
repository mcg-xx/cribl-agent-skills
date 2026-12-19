# Outpost site design

Start with peak concurrent clients per site, the failures the design must tolerate and which sites can reach one another. Keep Edge and Stream counts separate. A site with no cross-site route needs enough local capacity during a failure.

## Connection inventory

For each row, record the initiating hosts, actual hostname and port, DNS resolution from those hosts, TLS server identity, trust source, firewall owner and evidence. Use endpoint names and credential references in place of secret-bearing URLs.

| Initiator | Destination | What to verify |
| --- | --- | --- |
| Edge Node or Stream Worker | Local Outpost listener or network load balancer | Client reaches a usable listener, trusts the presented certificate and registers through the relay. |
| Outpost | Leader’s distributed endpoint | Outpost authenticates and appears in the intended Group. Cloud requires TLS. |
| Edge Node or Worker sending events | Its configured data receiver | Separate connectivity, authentication and receipt of a recognizable event. |
| Installing or upgrading host | Selected package source | The approved version and architecture are reachable from the site or staged internally. |

For TLS termination at a load balancer, record each actual TLS endpoint and how the remaining connection is protected. With pass-through, each backend must present a certificate valid for the name clients use. [TLS roles](https://docs.cribl.io/stream/securing-leader-node-tls/) · [Outpost network considerations](https://docs.cribl.io/reference-architectures/arch-outpost/)

## Size for the failure case

Check the installed release’s [Edge sizing guidance](https://docs.cribl.io/edge/outpost/). As reference points, Cribl lists 2 vCPU, 4 GiB RAM and one listener process for up to 10,000 Edge Nodes, and 4 vCPU, 8 GiB and two listener processes for 10,000–25,000. It recommends multiple Outposts above 25,000 and caps a single Outpost at 28,000 Edge Nodes. Validate load and reconnect behavior on the intended hardware. These are Edge figures. For mixed traffic or Stream Workers, seek applicable measurements or guidance before claiming capacity.

For example, 15,000 Edge Nodes equally split across three isolated sites means 5,000 per site. With two relays in separate failure domains at each site, plan for **5,000 on one surviving relay** per site, even if each normally handles 2,500. That gives six relays for this failure model. Uneven distribution, site loss or growth changes the calculation.

Use a [network load balancer or round-robin DNS](https://docs.cribl.io/stream/outpost/) with a client-facing name. Confirm how failed backends are removed, how clients retry and how caching affects recovery. During an authorized failover exercise, measure reconnection time, actual distribution, process load, memory, fresh check-ins and configuration adoption. Recheck the restored relay before testing another failure. Continuing event delivery alone cannot prove management failover.
