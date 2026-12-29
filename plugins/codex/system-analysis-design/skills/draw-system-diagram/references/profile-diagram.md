# Profile diagram

Defines a UML extension: stereotypes that extend UML metaclasses, with their tagged values. Use it only when a team needs a custom modelling vocabulary and has the tooling to apply it. For a small project the cost exceeds the benefit.

## Rules

- Every stereotype is defined here before it is used anywhere. Never invent one informally.
- A stereotype extends at least one metaclass (Class, Property, Component…). Show the extension; it is not generalisation.
- Tagged values have a type and a meaning: `retentionYears : Integer`.
- State how the profile is applied: to which package, and what the tool checks.
- Mermaid has no profile notation. This is an approximation with `classDiagram`; say so.

**Limit:** 9 stereotypes. Beyond that, one profile per concern.

## Template

```mermaid
classDiagram
    class Property {
        <<metaclass>>
    }
    class Sensitive {
        <<stereotype>>
        +retentionYears : Integer
    }
    Sensitive --|> Property : extends
```

## Checklist

- [ ] Each stereotype has a definition, a metaclass and a purpose.
- [ ] Extension is not drawn as generalisation in the explanation.
- [ ] There is a stated reason to use a profile.
