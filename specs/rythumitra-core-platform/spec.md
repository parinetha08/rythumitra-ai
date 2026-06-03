# RythuMitra Core Platform Specification

## Goal

Provide a farmer support platform with crop recommendations, weather insights, market prices, government schemes, nearby services, and chatbot assistance.

## User Stories

- As a farmer, I can navigate between service modules from one Streamlit app.
- As a farmer, I can get crop, weather, market, and scheme information without needing to understand the underlying data sources.
- As a maintainer, I can run quality, security, and test checks before merging changes.

## Acceptance Criteria

- [ ] The Streamlit app exposes the main service modules.
- [ ] Missing API keys are handled with clear setup guidance.
- [ ] Local secrets are documented in `.env.example` and not committed.
- [ ] CI includes lint, format, type-check, coverage, test, and security checks.
- [ ] User, contributor, security, and agent documentation exists.

## Quality Requirements

- No committed secrets.
- Tests can run with coverage reporting.
- Spec-driven development files exist for future feature planning.
