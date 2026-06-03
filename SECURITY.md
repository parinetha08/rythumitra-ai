# Security Policy

## Supported Versions

The `main` branch is the currently supported development version.

## Reporting a Vulnerability

Please do not disclose security issues publicly before maintainers have had time to investigate. Report suspected vulnerabilities to the project maintainers through a private issue or trusted team communication channel.

Include:

- A clear description of the issue.
- Steps to reproduce the behavior.
- Potential impact.
- Any affected files, endpoints, or configuration values.

## Secrets

Never commit API keys, tokens, passwords, or local `.env` files. Use `.env.example` to document required variables without exposing values.
