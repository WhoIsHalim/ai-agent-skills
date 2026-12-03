---
name: cybersecurity
description: Defensive security guidance for applications and systems: threat modeling, secure coding, dependency and secret hygiene, hardening, and incident response basics. Use when reviewing code or architecture for security, fixing vulnerabilities, or preparing for an incident. Defensive use on systems you own or are authorized to test.
---

# Cybersecurity (defensive)

Scope: protect systems you own or are explicitly authorized to assess. Do not provide help attacking systems without authorization.

## 1. Threat model first

Answer four questions: What are we protecting (data, accounts, money, availability)? Who might attack it and why? How could they (entry points, trust boundaries)? What do we do about it? Sketch a data-flow diagram, mark where trust changes, and apply STRIDE (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege) at each boundary. Record risks with likelihood, impact, and decision (fix, mitigate, accept).

## 2. Secure coding essentials

See `references/secure-coding.md` for detail and examples.
- Treat all external input as hostile. Validate on the server, encode for the output context.
- Parameterize queries. Never build SQL, shell commands, or HTML from raw input.
- Authenticate well and authorize every object access on the server.
- Use vetted crypto libraries with modern defaults. TLS everywhere. Hash passwords with argon2id, scrypt, or bcrypt.
- Fail closed. Errors give users little detail and logs enough detail.

## 3. Secrets and dependencies

- No secrets in source control. Scan history for them, and rotate any that leaked.
- Use a secret manager or environment injection. Scope credentials to least privilege and short life.
- Pin and update dependencies. Run software composition analysis. Remove what you do not use.
- Verify package names and sources to avoid typosquatting.

## 4. Hardening

- Least privilege for users, services, tokens, and cloud roles.
- Default deny network rules. Expose only what is needed.
- Keep systems patched. Turn off unused services and default accounts.
- Multi-factor authentication for admin and developer access.
- Security headers for web apps: Content-Security-Policy, Strict-Transport-Security, X-Content-Type-Options, frame protections, and cookies with Secure, HttpOnly, SameSite.
- Backups that are tested and kept offline or immutable.

## 5. Detect and respond

- Log authentication events, privilege changes, and access to sensitive data. Protect and retain logs. Alert on anomalies.
- Incident steps: identify, contain, eradicate, recover, review. Preserve evidence before wiping. Communicate through a planned channel. Write a blameless review and track the fixes.

## 6. Reporting findings

For each issue give: title, severity, affected component, how to reproduce (on authorized targets), impact, and a recommended fix. Rate severity with an agreed scheme such as CVSS and explain the reasoning. Report privately to the owner and allow time to fix.

## 7. Prompt injection and AI systems

When an application passes untrusted text to a language model with tools or private data, treat that text as untrusted input. Do not let it choose tools, send data out, or change permissions. Separate instructions from data, give the model least privilege, require user approval for consequential actions, and log tool calls.
