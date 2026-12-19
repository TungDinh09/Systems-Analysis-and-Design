# C4 container diagram

C4 level 2: the separately running or storing parts of the system (not Docker containers as such), with technology and protocols.

## Rules

- Draw the system boundary around the containers. Outside it are the people and external systems from `c4-context`.
- Each container has a name, a technology, and a one-line responsibility.
- Each arrow states what is done and the protocol: `REST/HTTPS`, `SQL`, `event`.
- Include data stores and brokers.
- Do not list libraries or modules inside one process as containers: those are components (`c4-component`).
- **Balance with the context chart:** every relationship the system had there appears here, attached to a specific container.

**Limit:** 9 containers. Beyond that, group them by subsystem and draw one chart per group.

## Template

```mermaid
C4Container
    title Containers – Online store
    Person(customer, "Customer", "Buys products")
    System_Boundary(store, "Online store") {
        Container(web, "Web app", "React", "Shop front end")
        Container(api, "Order API", "Java, REST", "Handles orders")
        ContainerDb(db, "Database", "PostgreSQL", "Stores orders")
    }
    System_Ext(pay, "Payment provider", "Takes card payments")
    Rel(customer, web, "Uses", "HTTPS")
    Rel(web, api, "Calls", "REST/HTTPS")
    Rel(api, db, "Reads and writes", "SQL")
    Rel(api, pay, "Requests payment", "HTTPS")
```

## Checklist

- [ ] Every container has a technology.
- [ ] Every arrow has a protocol.
- [ ] Data stores and brokers are shown.
- [ ] Balanced with the context chart.
