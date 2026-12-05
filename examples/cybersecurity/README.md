# Cybersecurity example

A secret scanner small enough to read, so you know exactly what it does and does not catch.

```bash
python3 secrets_scan.py .                      # scan the tree
python3 secrets_scan.py src --json             # machine-readable, for CI
python3 secrets_scan.py . --entropy 4.2        # stricter randomness threshold
```

Exit code 1 on a high-severity finding, so a pre-commit hook or pipeline step can block on it:

```yaml
- run: python3 examples/cybersecurity/secrets_scan.py .
```

## Design decisions worth copying

**Two detection methods, not one.** Pattern rules catch known shapes (AWS keys, GitHub and Slack tokens, private key blocks, JWTs, connection strings with passwords). The entropy check catches the rest: a quoted string of 20+ characters with high randomness and mixed case. Patterns alone miss custom formats; entropy alone drowns you in false positives.

**Output is redacted.** The scanner prints three characters and the length. A scanner that writes the secret to a log or a CI artifact has moved the leak rather than found it.

**Suppression costs one comment.** Add `secretscan:allow` to the line. That keeps a false positive from turning into a rewrite or a disabled rule.

**Skips are explicit.** Lock files, binaries, `node_modules`, `.git` and files over 1.5 MB are skipped by name, so nobody wonders why a directory went quiet.

## Limits you should know

- **It cannot find a secret that is only in git history.** A secret removed in a later commit is still leaked. Rotate first, then clean history.
- **A rotated key is still a finding.** Treat every hit as real until proven otherwise.
- **High entropy is not proof.** Base64 images, hashes and test fixtures trip it. That is why the entropy rule is `low` severity and only high-severity rules fail the build.
- **Not a replacement for a maintained scanner.** For a real repo use a tool with a rule feed (gitleaks, trufflehog). This one exists so you understand the trade-offs those tools make.
