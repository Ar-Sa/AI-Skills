# Security policy

## Reporting

Do not open a public issue containing credentials, exploit details for a live target, or private data. Report suspected vulnerabilities through GitHub's private vulnerability reporting feature when available for this repository. Include the affected path and version, impact, reproduction conditions, and a safe remediation suggestion.

## Skill and tool safety

Treat contributed skills, scripts, references, and upstream repositories as untrusted until reviewed. Review instructions and executable content for prompt injection, credential access, data exfiltration, unsafe filesystem operations, and unexpected network access. Record provenance, license, dependencies, required permissions, and review status in `catalog.json`. Never place credentials or private configuration in this repository.

Security reviews in this repository are not certifications. Security testing must be limited to systems and environments where the tester has explicit authorization. Skills must not override user authorization or platform and project security rules.
