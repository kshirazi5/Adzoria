# Technical Proposal: Multi-Environment Workflow for Lovable Cloud

## Phase 1 foundation

Create three logically isolated Lovable Cloud projects or backend targets:

| Environment | Git branch | Data source | Purpose |
| --- | --- | --- | --- |
| Development | `feature/*` or `dev` | synthetic or anonymized seed data | fast experimentation |
| Staging | `staging` | anonymized production snapshot | release validation |
| Production | `main` | live customer data | customer-facing app |

A basic app should include multiple relational tables so the workflow exercises realistic data movement. Example tables:

- `customers`: `id`, `first_name`, `last_name`, `email`, `phone`, `address_line_1`, `city`, `state`, `postal_code`.
- `orders`: `id`, `customer_id`, `order_status`, `total_amount`, `created_at`.
- `support_tickets`: `id`, `customer_id`, `subject`, `priority`, `created_at`.

## Environment management approach

1. Maintain an `envops.yml` manifest with one entry per environment.
2. Each manifest entry records the Git branch, backend/project identifier, allowed data class, and promotion source.
3. Lovable project settings should be copied from production into staging and development, but credentials and webhooks must be environment-specific.
4. Secrets should be stored outside GitHub source control and injected manually or through the deployment provider.

## Data movement process

1. Export a production snapshot under release-owner supervision.
2. Run the anonymization step locally or in a controlled CI job.
3. Validate row counts, referential integrity, and required fields after masking.
4. Import the masked data into staging or development.
5. Record the refresh date, source release tag, anonymization salt identifier, and operator.

## PII anonymization strategy

PII must be transformed before lower-environment import:

- Names become deterministic pseudonyms so repeated exports map consistently.
- Email domains become safe reserved domains such as `example.invalid`.
- Phone numbers become non-routable `555` style values.
- Street addresses become synthetic addresses while city, state, and postal code may be generalized depending on debugging needs.
- Free-text fields should be reviewed separately because they may contain accidental PII.

The included anonymizer is deterministic when supplied the same salt, which makes bugs reproducible while preventing direct exposure of production values.

## Code promotion workflow

1. Create a `feature/<ticket>` branch for each change.
2. Point local Lovable work at the development backend.
3. Open a pull request into `staging` and run smoke checks against the staging backend.
4. Refresh staging with anonymized data when the change depends on realistic records.
5. Merge `staging` into `main` after approval.
6. Tag the production release with `release/YYYY-MM-DD-n`.
7. Update the environment manifest if backend identifiers, schema assumptions, or data policies changed.

## Risk controls

- Never import raw production data into development or staging.
- Keep production secrets separate from lower-environment secrets.
- Require reviewer approval for merges into `main`.
- Keep a rollback note for each release tag.
- Run a PII scan on exported lower-environment data samples before sharing them.
