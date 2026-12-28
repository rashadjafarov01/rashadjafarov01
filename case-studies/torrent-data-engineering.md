# Torrent — data engineering case study

**Aim:** strengthen data processing and reliability in the existing BDU student appeal system without redesigning its interface.

[Repository](https://github.com/rashadjafarov01/Torrent-project) · [Merged implementation](https://github.com/rashadjafarov01/Torrent-project/pull/1) · [Upstream project](https://github.com/bankkapitalaz/torrent)

## Architecture

```mermaid
flowchart LR
    A[Existing appeal JSON records] --> B[Validation and cleaning]
    B --> C[Transactional ETL]
    C --> D[Private PostgreSQL schema]
    D --> E[History and lifecycle analytics]
    D --> F[Audit and integrity checks]
    G[Existing frontend and Supabase Storage] -. unchanged live path .-> A
```

This diagram describes a staged relational migration, not the current live deployment. Existing Storage remains the active application path until the authorized cutover is tested.

## Engineering decisions

| Problem | Implemented approach |
| --- | --- |
| Separate JSON documents | Private relational schema and foreign keys; explicit import from authorized exports |
| Lost updates and code collisions | Atomic object creation; staged PostgreSQL transaction and optimistic version checks |
| Unreliable response metrics | History-event timestamps, unknown values kept unknown, medians and SLA measures |
| Repeated chatbot queries | Bounded SQLite duplicate index using keyed fingerprints |
| Inconsistent knowledge content | Quality audit and controlled synchronization |
| Sensitive data in browser cache | Memory-only admin cache and safer export handling |

## Verification

- 43 JavaScript tests, including the actual Supabase SDK against a synthetic mock.
- 7 Python data tests.
- Complete knowledge dataset builds successfully.
- FastAPI health, knowledge retrieval, duplicate detection and mocked email replies checked locally.
- Regression found and fixed: missing objects returned through the SDK's nested HTTP response.

[Implementation and test details](https://github.com/rashadjafarov01/Torrent-project/blob/main/docs/DATA_ENGINEERING.md)

## Limits and next step

No real student records were used in tests. Live Supabase, full browser E2E and database migration execution were not verified. The next step is an isolated staging test, authenticated server adapter and reconciled cutover. This is an AI-assisted extension, not a claim of original ownership of the underlying project or independent production operation.
