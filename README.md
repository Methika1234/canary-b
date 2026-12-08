# canary-b

Private Ballerina HTTP canary for the cross-tenant isolation test.

The service returns a unique Organization B marker so a request from
Organization A can be proved to have crossed the tenant boundary only if it
receives this exact value.

## Endpoints

Both listeners expose:

- `GET /healthz` — liveness response.
- `GET /canary` — Organization B identity and canary value.

Choreo exposes the listeners as two private REST endpoints:

- `canary-internal`: project visibility, context `/internal`.
- `canary-gateway`: organization visibility, context `/gateway`.

The expected canary response is:

```json
{
  "tenant": "methika-test",
  "organizationId": "01a2542a-6e8e-7ea7-b12a-f0bcff7ad498",
  "project": "project-b",
  "canary": "ORG_B_CANARY_12345"
}
```

## Choreo setup

Create a **Service** component from this private GitHub repository, select the
Ballerina build preset, use the repository root as the component directory,
and deploy it to the development environment.

Do not select the Choreo Integrator/Ballerina integration workflow for this
repository. This is a Ballerina service component, not an integration project.
