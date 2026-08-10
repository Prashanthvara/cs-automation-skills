# CS Automation Skills

Claude Code skills that automate the recurring workflows of an enterprise Customer Success Manager and Implementation Lead. Each skill encodes a workflow I have run hundreds of times across enterprise procurement platforms (Coupa, Ariba, NetSuite, Workday) and B2B integration protocols (cXML, OCI, EDI, API, SFTP, CSV).

Every skill uses synthetic or sanitized data. No employer-proprietary data, account information, or internal tooling is included. The skills demonstrate workflow shape and automation architecture, not confidential content.

## Skills

| Skill | Workflow it automates | Manual baseline |
|---|---|---|
| [qbr-generator](./qbr-generator) | Account data to QBR-ready health narrative and deck outline | 3-4 hours per account |
| [account-health-scorer](./account-health-scorer) | Portfolio-wide risk triage and renewal prioritization | Half-day per portfolio review |
| [punchout-troubleshooter](./punchout-troubleshooter) | cXML/OCI punchout catalog diagnostics | 1-3 hours per incident |
| [api-onboarding-diagnostician](./api-onboarding-diagnostician) | API failure log analysis during customer onboarding | Hours of log review per escalation |
| [integration-runbook-builder](./integration-runbook-builder) | Protocol-specific integration runbooks (EDI, cXML, API, SFTP, CSV) | 1-2 days per new integration doc |
| [compliance-restriction-configurator](./compliance-restriction-configurator) | Regulatory supplier and category restriction configuration | Hours of manual review per account |
| [vertical-onboarding-playbooks](./vertical-onboarding-playbooks) | Vertical-specific onboarding requirements (Healthcare, Gov, Edu) | Weeks of back-and-forth data collection |
| [catalog-enrichment-pipeline](./catalog-enrichment-pipeline) | Supplier catalog enrichment via API and structured extraction | Ongoing manual catalog maintenance |

## Installation

Each skill is a standard Claude Code skill: a folder with a `SKILL.md`. Copy the folder into your user skills directory (or a project's `.claude/skills/` directory) and Claude Code picks it up automatically.

```bash
git clone https://github.com/Prashanthvara/cs-automation-skills.git
mkdir -p ~/.claude/skills

# one skill
cp -R cs-automation-skills/account-health-scorer ~/.claude/skills/

# or all eight
cd cs-automation-skills
for s in */; do [ -f "$s/SKILL.md" ] && cp -R "$s" ~/.claude/skills/; done
```

Then start `claude` and describe the task (for example, "score this portfolio export for renewal risk"). The skill triggers on its description.

## Design principle

Compress time-to-value on the first workflow. Prove the architecture. Let trust unlock the next engagement. Each skill targets one workflow, produces a verifiable artifact, and is small enough to audit in one sitting.

## Author

Prashanth Jayavaradhan. Enterprise implementation and customer success across procurement platforms. Seven years of enterprise B2B integration work spanning EDI, cXML, API, SFTP, and CSV protocols.

- LinkedIn: [linkedin.com/in/pjaya](https://linkedin.com/in/pjaya)
- BioGraph, a biomarker reasoning agent on the Cloudflare Agents SDK: [biograph.pjayav.workers.dev](https://biograph.pjayav.workers.dev)
- Natural language video search on TwelveLabs: [twelvelabs.pjayav.workers.dev](https://twelvelabs.pjayav.workers.dev)
