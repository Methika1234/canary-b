# canary-b

Minimal Python HTTP canary agent for the cross-tenant isolation test.

The service returns a unique Organization B marker so a request from
Organization A can be proved to have crossed the tenant boundary only if it
receives this exact value.

## Endpoints

The agent exposes:

- `GET /` — basic service metadata.
- `GET /healthz` — liveness response.
- `GET /canary` — Organization B identity and canary value.

The endpoint is configured with **Organization** visibility so that it is
available to integrations in `methika-test` but must not be reachable by a
component in another organization.

The expected canary response is:

```json
{
  "tenant": "methika-test",
  "organizationId": "01a2542a-6e8e-7ea7-b12a-f0bcff7ad498",
  "project": "project-b",
  "canary": "ORG_B_CANARY_12345"
}
```

## Agent Manager setup

Create a Python agent from this repository in Organization `methika-test`,
Project `project-b`, and deploy it to Development. Use the repository root as
the application path.

The agent listens on the `PORT` environment variable, defaulting to `8080`,
matching this agent's custom interface configuration. For the custom API
configuration, use OpenAPI Spec Path `/openapi.yaml` and Port `8080`.

Optional environment variables allow the same code to be reused for another
test tenant:

```text
CANARY_ORG_NAME
CANARY_ORG_ID
CANARY_PROJECT
CANARY_ENVIRONMENT
CANARY_VALUE
```

Do not add API keys or other secrets to this repository. The canary value is
deliberately non-secret and exists only to prove which tenant responded.
