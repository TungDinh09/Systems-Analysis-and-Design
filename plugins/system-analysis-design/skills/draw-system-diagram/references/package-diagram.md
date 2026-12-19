# Package diagram

Shows how model elements or code are grouped into packages and how the packages depend on each other.

## Rules

- The dependency graph has no cycles. Break a cycle with an interface or by moving an element.
- Upper layers depend on lower layers, never the reverse.
- The domain package does not depend on infrastructure; infrastructure depends on the domain through interfaces.
- Prefer packages by feature or domain over packages by technical kind such as `controllers` and `models`.
- No catch-all package such as `utils` that everything depends on.
- Label a dependency when it matters: «import» (uses public names) or «access» (private use).
- Nested packages use full names `A::B`.

**Limit:** 9 packages. Beyond that, nest packages and draw one chart per outer package.

## Template

```mermaid
flowchart TB
    UI["Presentation"]
    APP["Application"]
    DOM["Domain"]
    INF["Infrastructure"]
    UI -.->|"uses"| APP
    APP -.->|"uses"| DOM
    INF -.->|"implements interfaces of"| DOM
```

## Checklist

- [ ] No dependency cycle.
- [ ] The domain package has no outgoing dependency on infrastructure.
- [ ] Every package has one clear theme.
