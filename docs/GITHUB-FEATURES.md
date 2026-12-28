# What GitHub offers organizations, and what is used here

The organization is on the Free plan. "Used" means it is in this repository or already set. "Owner" means it is a setting or a choice that only an organization owner makes; the value proposed is written out.

## Shared from this repository

| Feature | State |
|---|---|
| Public profile (`profile/README.md`) | used |
| Default contributing guide, security policy, support, code of conduct | used; a repository's own file wins |
| Default issue forms, `config.yml`, pull request template | used; a repository with its own issue templates gets none of the default ones. Blank issues are off for people without write access; the API still takes them |
| Form for private vulnerability reports | used |
| Starter workflows (`workflow-templates/`) | used: gates and base image pins |
| Reusable workflows | used, but kept in [apiary-build](https://github.com/Xore-Inc/apiary-build), not copied here |
| Default licence | not possible: GitHub does not share licences, each repository has its own |
| Funding button (`FUNDING.yml`) | owner: skip unless sponsoring is wanted |
| Forms for discussions | skipped while Discussions is off |

## Organization settings

| Feature | State and proposed value |
|---|---|
| Display name | set: `Xore Inc` |
| Description | owner: `APIARY, a self-hosted honeypot: decoy services, what visitors send them, and what it means.` |
| URL | owner: `https://github.com/Xore-Inc/APIARY` |
| Picture | owner: the APIARY mark, black A on yellow, as a PNG made from [apiary-mark.svg](https://github.com/Xore-Inc/apiary-dashboard/blob/main/public/brand/verbatim/apiary-mark.svg) |
| Location, email, social accounts | skipped: nothing to publish |
| Pinned repositories (six at most) | owner: `APIARY`, `apiary-dashboard`, `apiary-sensors`, `apiary-backend`, `apiary-analysis`, `apiary-sandbox` |
| Members-only profile (`.github-private`) | owner: skip while the organization is this small |
| Verified domain | owner: possible with a DNS record; only useful with a public website and address |
| Default labels for new repositories | owner: enter those of [labels.json](https://github.com/Xore-Inc/.github/blob/main/labels/labels.json); existing repositories are handled by `scripts/labels.py` |
| Issue types Task, Bug, Feature | used: the forms set Bug and Feature |
| Discussions | owner: off. Turn on only if someone will answer there |
| Projects | owner: skip; issues and labels are enough |
| Teams | skipped: too few people to need them |
| Private vulnerability reporting | used on every public repository |
| Secret scanning and push protection | used on this repository; free on public repositories |
| Dependabot | used for this repository's workflows |
| Repository rulesets | used: `main` changes only through a pull request |
| Organization-wide rulesets | skipped: needs the Team plan |

## Per repository (owner)

Proposed descriptions where one is missing, and topics. All repositories can carry `honeypot`, `cybersecurity` and `apiary`.

| Repository | Description | Further topics |
|---|---|---|
| `APIARY` | `Self-hosted honeypot platform: decoys, capture, analysis and a dashboard` | `threat-intelligence`, `docker-swarm`, `self-hosted` |
| `apiary-dashboard` | `Web interface of the APIARY honeypot platform` | `dashboard`, `react`, `typescript`, `tanstack` |
| `auth-backend` | `Sign-in page theme of the APIARY platform` | `keycloak`, `keycloak-theme` |
| `apiary-sensors` | has one | `deception`, `ics-security` |
| `apiary-backend` | has one | `rust`, `elasticsearch` |
| `apiary-analysis` | has one | `malware-analysis`, `ghidra`, `yara` |
| `apiary-sandbox` | has one | `sandbox`, `malware-analysis`, `kvm` |
| `apiary-build` | has one | `github-actions`, `docker` |

A social preview picture (PNG, JPG or GIF under 1 MB, best 1280 by 640) can be uploaded per repository.

## Whose own file can give way to the default

| Repository has its own | Say something of their own? |
|---|---|
| Security policy (every repository except this one) | yes for `APIARY`, `apiary-dashboard`, `apiary-sensors`, `apiary-analysis`, `apiary-sandbox`, `apiary-build`: keep. `apiary-backend` and `auth-backend` could use the default |
| Contributing guide (`APIARY`) | yes, merge and style rules: keep |
| Issue forms (no public repository) | keep none: a repository with its own forms loses the notice and its box |
| Pull request template (`APIARY`, `apiary-backend`, `apiary-sensors`, `apiary-analysis`, `apiary-build`) | they carry the merge checklist: keep |

All public repositories take the default issue forms. `apiary-dashboard`, `apiary-sandbox` and `auth-backend` take the default pull request template too.

## Sources

[Profile](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile), [default files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file), [issue forms](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms), [report form](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository), [starter workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/create-workflow-templates), [plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans), [organization rulesets](https://docs.github.com/en/organizations/managing-organization-settings/creating-rulesets-for-repositories-in-your-organization), [default labels](https://docs.github.com/en/organizations/managing-organization-settings/managing-default-labels-for-repositories-in-your-organization), [social preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview).
