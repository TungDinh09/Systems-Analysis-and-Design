# Component diagram

Shows replaceable modules that hide their internals, the interfaces they provide and require, and the dependencies between them. It is logical; where things run belongs in `deployment-diagram`.

This is the UML meaning of "component". A C4 component is different; see `c4-component`.

## Rules

- Every component shows at least one provided or required interface. A component with none is not shown.
- Components depend on interfaces, never on another component's internals.
- No cyclic dependencies. If A needs B and B needs A, introduce an interface or merge them.
- Dependencies point from the less stable component toward the more stable one.
- Each component has one responsibility. A component that does everything breaks cohesion.
- Notation in Mermaid: a circle node is a provided interface, a plain line connects it to its provider, an arrow labelled "requires" connects the user. This approximates UML's ball and socket.

**Limit:** 9 components. Beyond that, one chart per layer or subsystem.

## Template

```mermaid
flowchart LR
    W["«component»<br/>Web store"]
    O["«component»<br/>Order service"]
    P["«component»<br/>Payment service"]
    IO(("IOrders"))
    IP(("IPayments"))
    O --- IO
    W -->|"requires"| IO
    P --- IP
    O -->|"requires"| IP
```

## Checklist

- [ ] Every connection goes through an interface.
- [ ] No cycles.
- [ ] No physical nodes mixed in.
