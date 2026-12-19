# C4 component diagram

C4 level 3: the components inside **one** container. Do not confuse it with a UML component (`component-diagram`).

## Rules

- One container per chart, named in the title.
- Each component has a name, a responsibility and, where useful, its technology.
- Components should match the real code structure (packages or modules). If they do not, the diagram or the code is wrong.
- Show the connections to other containers and to people that this container has on `c4-container`.
- Draw level 3 only for complex or important containers. A simple one needs no component chart.
- **Level 4 (code)** is a class diagram or ERD that should be generated from the code. Do not draw it by hand; say so if asked.

**Limit:** 9 components per container.

## Template

```mermaid
C4Component
    title Components – Order API
    Container(web, "Web app", "React", "Shop front end")
    Container_Boundary(api, "Order API") {
        Component(ctrl, "Order controller", "REST", "Accepts order requests")
        Component(pricing, "Pricing", "Module", "Calculates totals")
    }
    ContainerDb(db, "Database", "PostgreSQL", "Stores orders")
    Rel(web, ctrl, "Calls", "REST/HTTPS")
    Rel(ctrl, pricing, "Uses")
    Rel(ctrl, db, "Reads and writes", "SQL")
```

## Checklist

- [ ] The container deserves a level 3 chart.
- [ ] Components match the code structure.
- [ ] Every outside connection of the container is present.
