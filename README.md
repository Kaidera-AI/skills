# Kaidera Skills Marketplace

Reusable instructions for AI workers. Use the [Kaidera Skills Catalogue and Operating Guide](docs/KAIDERA-SKILLS-CATALOG.md) to choose a skill and check its scope. The [skills glossary](docs/SKILLS-GLOSSARY.md) gives a short description of each skill.

## Use a skill

1. Open the catalogue entry. Check its operating posture, declared capabilities, and licence.
2. Read the skill and any references it needs.
3. Use your project's approval and installation process to add it.

The repository carries flat `*.SKILL.md` manifests and directory skills with a `SKILL.md` entry point. For a directory skill, copy the directory so its references remain available. Take the files from one commit that you have read:

```sh
git clone https://github.com/Kaidera-AI/skills kaidera-skills &&
  cd kaidera-skills &&
  git checkout <commit you have read> &&
  cp -R skills/development/flow-of-work <your project>/.agents/skills/
```

An installer for plain files works too. Name its exact version and point it at this folder: without a version and a commit it takes whatever is published at that moment.

A manifest describes the tools a skill expects. Your project and its harness control access, network permissions, activation, and worker bindings. The Jev wrappers require the Jev core and a project transfer policy. Check the [catalogue](docs/KAIDERA-SKILLS-CATALOG.md#authority-and-invocation-model) before combining workflows.

Start with [Kaidera SDLC](docs/KAIDERA-SKILLS-CATALOG.md#kaidera-sdlc) to choose a risk lane for work. Use [Research brief](docs/KAIDERA-SKILLS-CATALOG.md#research-brief) to plan research and [Research document](docs/KAIDERA-SKILLS-CATALOG.md#research-document) to record findings.

## Skill categories

| Category | Description | Count |
| --- | --- | --- |
| `context/` | Project and workspace awareness | 2 |
| `development/` | Code writing, review, testing | 26 |
| `devops/` | Deployment, infrastructure, CI/CD | 3 |
| `documentation/` | Specs, docs, changelogs, writing voice | 2 |
| `legacy/` | Retired EnGenAI-era material, kept as reference | 21 |
| `research/` | Research briefs, company research and evidence | 3 |
| `sales-and-marketing/` | Lead generation, outreach, social publishing and market listening | 4 |
| `security/` | Auditing, scanning, incident response | 1 |

## What the checks cover

The catalogue lists skills as **unvetted**. The repository validates manifest fields, runs a bounded pattern scan, and checks that the marketplace and glossary match their sources. Some skills include helpers. The static manifest checks do not execute or review those helpers. Sandbox execution and a signing and provenance workflow are pending. See the full [skill format and vetting policy](spec/SKILL_FORMAT.md).

## Contribute

Follow the [contributor guide](CONTRIBUTING.md). It explains the manifest format, review steps, and checks for a proposed change.

The repository root uses [CC BY 4.0](LICENSE). Each skill declares its licence and attribution. See the catalogue and contributor guide for the relationship between the root licence and per-skill terms.
