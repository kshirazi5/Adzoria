# Adzoria EnvOps

Adzoria EnvOps is a lightweight product and reference implementation for managing isolated Lovable Cloud-style environments when the platform exposes only one native backend. It packages the June 24 technical challenge into a practical workflow for development, staging, and production, with data movement, PII anonymization, and GitHub-based code promotion.

## Product promise

Give builders a repeatable way to:

- Treat `dev`, `staging`, and `prod` as separate runtime targets.
- Promote code through GitHub branches before production release.
- Copy production-like data into lower environments without exposing PII.
- Document operational checks so non-full-time contributors can execute the workflow safely.

## Repository contents

- [`docs/product-brief.md`](docs/product-brief.md): product definition, users, scope, and success metrics.
- [`docs/technical-proposal.md`](docs/technical-proposal.md): architecture and workflow proposal for Lovable Cloud multi-environment operations.
- [`src/adzoria_envops/anonymizer.py`](src/adzoria_envops/anonymizer.py): deterministic CSV anonymization utility for lower-environment data refreshes.
- [`src/adzoria_envops/env_plan.py`](src/adzoria_envops/env_plan.py): environment inventory and promotion-plan generator.
- [`examples/sample_customers.csv`](examples/sample_customers.csv): sample source data.
- [`examples/envops.yml`](examples/envops.yml): sample environment configuration.

## Quick start

```bash
python -m adzoria_envops.anonymizer examples/sample_customers.csv /tmp/customers.dev.csv --salt demo-salt
python -m adzoria_envops.env_plan examples/envops.yml
```

## Intended workflow

1. Build and test Lovable changes against a development backend.
2. Open a pull request from `feature/*` into `staging`.
3. Refresh staging with anonymized production data for realistic testing.
4. Approve and merge `staging` into `main` for production release.
5. Tag the release and record the environment manifest.
