# Product Brief: Adzoria EnvOps

## Context

Adzoria needs a safe multi-environment workflow for Lovable Cloud even though the platform does not provide first-class development, staging, and production isolation. The meeting challenge asks Kamran to propose a realistic technical solution that covers environment management, data movement, PII anonymization, and code promotion.

## Product

Adzoria EnvOps is an operating model plus starter toolkit for teams building in Lovable Cloud. It turns a single-backend limitation into an explicit release workflow built around separate backend projects, GitHub branches, environment manifests, and anonymized data refreshes.

## Primary users

- **Builder:** creates Lovable app changes and validates them in development.
- **Reviewer:** validates staging behavior before release.
- **Data steward:** controls production data exports and confirms anonymization rules.
- **Release owner:** promotes code and configuration to production.

## Core jobs to be done

1. Create repeatable `dev`, `staging`, and `prod` environments without relying on native Lovable Cloud support.
2. Move representative data from production to lower environments for debugging.
3. Mask PII before data reaches development or staging.
4. Promote code through GitHub in a way that leaves an auditable trail.

## MVP scope

- Environment inventory file with per-environment backend identifiers, branch names, and data policy.
- Documented release workflow from feature branch to staging to production.
- Deterministic CSV anonymizer for seed data and lower-environment refreshes.
- Example schemas and sample data for a basic app with customer-style tables.

## Out of scope for MVP

- Direct Lovable Cloud API automation, because the workflow must remain useful even if API access is limited.
- Real production credential storage.
- Full database migration engine.

## Success metrics

- A contributor can explain where code and data live for each environment in under five minutes.
- Staging can be refreshed with anonymized production-like data without exposing first names, emails, phone numbers, or addresses.
- Every production release maps to a reviewed pull request and Git tag.
- Rollback instructions are clear enough for a part-time contributor to execute.
