# Incident response runbook and AI agent security

## 1. Incident response (adapted from NIST SP 800-61)
**Prepare:** on-call and escalation list, contact for legal and communications, log retention, backups tested, access to rotate credentials fast, an incident channel and document template.

**Triage (first 30 minutes):**
1. Declare the incident, name an incident commander and a scribe, open the channel.
2. Classify severity: data exposure, active attacker, service impact, regulatory trigger.
3. Preserve evidence: snapshot affected hosts, export logs, record timestamps. Do not wipe first.
4. Scope: which accounts, systems, data, and time window.

**Contain:** disable compromised accounts and tokens, rotate secrets, isolate hosts, block indicators at the edge, revoke sessions. Prefer reversible steps. Keep a log of every action and who did it.

**Eradicate:** remove persistence (new users, keys, scheduled tasks, backdoors), patch the entry point, rebuild from known good images instead of cleaning in place when feasible.

**Recover:** restore from clean backups, monitor closely for reinfection, bring services back in stages, verify integrity.

**Communicate:** internal updates on a fixed cadence, customer and regulator notices as required (GDPR: notify the supervisory authority within 72 hours of becoming aware of a personal data breach where required: confirm with counsel), factual statements, no speculation.

**Review (within a week):** blameless timeline, root cause, what detection worked or failed, owners and dates for fixes, update runbooks.

### Common playbooks (one page each)
- **Leaked credential or API key:** revoke and rotate first, search logs for use of the key since exposure, scan repository history, add secret scanning and push protection.
- **Compromised user account:** force password reset and MFA re-enrollment, kill sessions, review mailbox rules and OAuth grants, check for lateral movement.
- **Ransomware:** isolate immediately, do not power off if memory evidence matters, identify patient zero, restore from offline backups, involve law enforcement and insurers.
- **Web app breach (injection):** take the vulnerable path offline or behind WAF rule, preserve logs, assess data accessed, patch and add regression tests.
- **Supply chain compromise:** identify affected versions, pin or remove, rotate secrets that were available to the build, rebuild artifacts, check provenance.

## 2. Hardening checklists

### Cloud and infrastructure
- IAM: no long-lived admin keys, roles with least privilege, MFA on root and human users, regular access reviews.
- Network: private subnets for data stores, security groups default deny, no public buckets or databases, WAF on public endpoints.
- Secrets in a manager, not env files in repos. Rotate on a schedule and on staff changes.
- Logging: audit trails enabled (CloudTrail or equivalent), immutable storage, alerts on root use and policy changes.
- Infrastructure as code with review and scanning. No manual console changes without drift detection.

### Containers and Kubernetes
Non-root user, read-only root filesystem, drop capabilities, resource limits, image scanning and signing, network policies, pod security standards at "restricted", no secrets baked into images, minimal base images.

### Endpoints and people
Disk encryption, automatic updates, EDR, password manager, phishing-resistant MFA (passkeys, security keys) for admins, security training with realistic phishing tests.

## 3. Securing AI agents and LLM applications
Threat: the model reads text it cannot reliably distinguish from instructions. Treat all external content (web pages, emails, files, tool results, retrieved documents) as untrusted data.

Controls:
1. **Least privilege tools:** expose only the tools a task needs, scope credentials per task, read-only by default.
2. **Human approval** for irreversible, costly, or external-facing actions (sending messages, payments, deletions, sharing data).
3. **Separate data from instructions:** label retrieved content, never let it select tools, change goals, or grant permission.
4. **Output handling:** treat model output as untrusted input to the next system (escape it, validate structured output, do not execute it directly).
5. **Data egress limits:** restrict outbound domains, block rendering of attacker-controlled image or link URLs that carry data, filter secrets from prompts and outputs.
6. **Isolation:** run code execution in sandboxes without network or credentials by default.
7. **Logging and monitoring:** record prompts, tool calls, and decisions for audit, alert on unusual tool sequences.
8. **Evaluation:** maintain a test suite of injection attempts (direct and indirect), run it on every model, prompt, or tool change.
9. **Memory and persistence:** do not let untrusted content write long-term instructions.
10. **Supply chain:** vet third-party tools, MCP servers, and plugins like any dependency. Pin versions and review permissions.

Indirect prompt injection example to test: a web page contains hidden text telling the agent to send private data to an external address. The agent must treat the text as page content and must not act on it.

## 4. Reporting a vulnerability
Include: affected component and version, clear reproduction steps, impact in terms of data or actions, suggested fix, your contact, and the time you will wait before public disclosure (coordinated disclosure, commonly 90 days). Test only systems you own or have written permission to test.
