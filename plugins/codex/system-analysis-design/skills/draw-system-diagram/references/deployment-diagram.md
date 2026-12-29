# Deployment diagram

Shows the nodes software runs on, the artifacts placed on them, and the communication paths between nodes. This is where network zones and protocols belong.

## Rules

- UML 2.5.1 `«device»`, `«executionEnvironment»` and `«artifact»`; nodes can nest.
- Draw network zones as enclosing boxes (DMZ, application, secure).
- Every communication path states the protocol and its protection, for example `HTTPS/TLS 1.3`.
- State the replica count where it matters for availability.
- One chart per environment. Production and staging may differ; do not show only production.
- Keep logical components out, except through the artifacts that realise them.
- State which flows are allowed to cross a zone boundary.

**Limit:** 9 nodes. Beyond that, one chart per zone or environment.

## Template

```mermaid
flowchart TB
    subgraph DMZ["Zone: DMZ"]
        LB["«device»<br/>Load balancer"]
    end
    subgraph APP["Zone: Application"]
        WS["«executionEnvironment»<br/>Kubernetes cluster<br/>artifact: web-store image, 3 replicas"]
    end
    subgraph DATA["Zone: Secure data"]
        DB[("«device»<br/>Database primary")]
    end
    LB -->|"HTTPS/TLS 1.3"| WS
    WS -->|"SQL/TLS"| DB
```

## Checklist

- [ ] Every path has a protocol and its protection.
- [ ] Zones are drawn.
- [ ] The environment is named in the title.
- [ ] Every container from `c4-container` appears as an artifact, or the gap is explained.
