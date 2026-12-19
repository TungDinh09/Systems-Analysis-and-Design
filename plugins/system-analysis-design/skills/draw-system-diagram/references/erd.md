# Entity relationship diagram (ERD)

Shows what information the system keeps and how it is related. It shows no process and no time.

## Choose the level

| Level | Contains |
|---|---|
| Conceptual | Entities and relationships; no attributes, or only key ones |
| Logical | All attributes, primary and foreign keys, no many-to-many |
| Physical | Tables, data types, indexes for a specific database |

Default to conceptual for business discussion and logical for design. Do not mix levels.

## Rules

- Something is an entity if it has many instances, has attributes of its own, and **this** system must store it. Otherwise it is an attribute, or it is out of scope.
- Entity: singular noun. Relationship: a specific verb, not "has".
- Every entity has an identifier from the logical level on.
- State the minimum and the maximum at both ends. The symbol sits next to the entity being counted.
- Logical level: the foreign key goes on the "many" side, and a many-to-many relationship becomes an associative entity.
- Move multivalued attributes to their own entity. Do not store derived values without a reason.

Symbols, written on the left side / right side of the line:

- Exactly one: `||` / `||`
- Zero or one: `|o` / `o|`
- One or more: `}|` / `|{`
- Zero or more: `}o` / `o{`

**Limit:** 9 entities. Beyond that, draw an overview with entities and relationships only, grouped by subject area, then one child chart per area, such as Sales or Catalogue. If even the overview is unreadable, show the subject areas instead of the entities. An entity from another area appears without attributes and is listed as defined there.

## Template

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : "places"
    ORDER ||--|{ ORDER_LINE : "contains"
    PRODUCT ||--o{ ORDER_LINE : "is ordered in"
```

## Checklist

- [ ] Each relationship was read in both directions: "One customer places zero or more orders; one order is placed by exactly one customer."
- [ ] Each cardinality comes from a known business rule, or is listed as a question.
- [ ] Every DFD data store is covered by at least one entity.
