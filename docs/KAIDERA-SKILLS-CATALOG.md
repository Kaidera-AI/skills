# Kaidera Skills Catalogue and Operating Guide

Status: **canonical human-facing catalogue; source candidate; runtime and trust HOLD**

Catalogue date: **2026-12-30**

Total skills: **65**

Source binding: consume this guide only from the same Git commit as its skill
manifests, marketplace, and catalogue test. The enclosing commit/tree is the
receipt; this file cannot safely self-reference its own final commit.

Use the catalogue to choose a skill, understand its limits, and check what it needs. Start with the [routing guide](#routing-guide) if you know the task, or use the [table of skills](#catalogue-at-a-glance) if you know the name. The [skills glossary](SKILLS-GLOSSARY.md) gives a short description of each entry.

Read the operating posture and capability declarations before you copy a skill. Use your project's approval process to enable it.

The individual `*.SKILL.md` manifests remain authoritative for machine-readable
name, version, parameters, trust tier, risk, capabilities, domains, licence, and
safety constraints. This catalogue is authoritative for portfolio role,
routing guidance, operating posture, and known migration debt. A mismatch
between this guide, a manifest, the generated marketplace, or runtime policy is
a release blocker; do not silently choose one side.

## Current release boundary

- All 65 skills are `unvetted`.
- Catalogue presence, a body hash, static validation, or a local commit is not
  approval to inject a skill into an agent.
- Gate 1 strict manifest checks and a bounded Gate 2 pattern scan exist.
- Gate 3 model/tool/capability isolation is not implemented and remains HOLD.
- Gate 4 reviewer authority, signing, and provenance are not implemented and
  remain HOLD.
- The repository-level CC-BY-4.0 licence and per-skill licence declarations do
  not yet have a ratified precedence rule; external redistribution is held.
- Kaidera and Alibaba both use the name `open-code-review`. A host must select a
  source-qualified identity and inject only one; prompt text cannot resolve a
  loader collision after both skills are present.
- 21 of the 65 skills are filed under `legacy/`. They are kept as research context,
  they are not current Kaidera truth, and none of them may be bound to an agent.

## Portfolio summary

| Category | Skills |
|---|---:|
| Context | 2 |
| Development | 27 |
| DevOps | 3 |
| Documentation | 3 |
| Legacy | 21 |
| Research | 4 |
| Sales and marketing | 4 |
| Security | 1 |

| Declared trust tier | Skills |
|---|---:|
| `unvetted` | 65 |

| Operating posture | Skills |
|---|---:|
| Bounded candidate | 22 |
| Reference-only | 17 |
| Manual-only | 16 |
| Rework before use | 10 |

Legacy entries: **21**

Current-source entries: **44**

`Legacy` is a documentation classification and, since the `legacy/` category was
introduced, a filing location as well. Neither is a trust or compatibility
guarantee.

## Authority and invocation model

Skills are reusable procedures, not a second authority plane. In the Kaidera
ecosystem:

1. system, developer, user, and explicitly designated workspace instructions
   keep their normal authority;
2. Cortex owns agent identity, operating rules, queues, memory, and handoffs;
3. the host loader selects an eligible skill by source-qualified identity;
4. runtime policy grants only separately approved capabilities; and
5. the skill guides work inside that already-authorised boundary.

No skill can authorise production access, credentials, deployment, publication,
destructive work, external communication, or a trust-tier promotion merely by
describing those actions.

## Ecosystem use and compatibility

| Consumer | What is currently supported |
|---|---|
| Repository maintainer or human reviewer | Use this catalogue and the linked manifests as source/reference material, observing each posture and release hold. |
| Cortex-governed Kaidera agent | No automatic binding yet. Cortex remains the identity/rules/queue authority; an approved loader must verify source-qualified identity, trust, and least capability. |
| Kaidera Platform importer/admin UI | Target workflow only; this repository does not prove the live importer, review queue, approval UI, or Workbench behaviour. |
| Codex, Claude, Gemini, or another direct host | Direct compatibility is not established. Each host needs an explicit adapter for file layout, metadata, invocation policy, tools, and receipts. |
| External skills library or redistribution | Held until licence/provenance precedence is ratified; preserve exact donor attribution and do not inherit Kaidera trust by copying bytes. |

Today, the safe use is human-guided source consultation. Runtime injection,
automatic routing, and operational execution remain separate future gates.

## Operating-posture legend

The posture below is a portfolio judgement and is separate from the manifest's
`trust_tier`.

| Posture | Meaning |
|---|---|
| **Bounded candidate** | Current Kaidera-oriented source with a narrow authority boundary. Still `unvetted`; Gate 3/4 evidence is absent. |
| **Reference-only** | Useful patterns or context. Do not treat examples as permission to execute commands or mutate state. |
| **Manual-only** | Describes operational, approval-sensitive, external, or destructive work. A separately authorised workflow and human gate are mandatory. |
| **Rework before use** | Known stale product assumptions or manifest/body capability mismatch makes runtime use unsafe or misleading. |

`Legacy` in this guide means the skill still names EnGenAI-era repositories,
services, branches, roles, endpoints, or architecture. All 21 such skills are filed
under `legacy/`, so the classification is visible in the path and not only in this
guide. Legacy material can be useful research context, but it is not current
Kaidera truth until reconciled against the owning repository and Cortex.

## Capability legend

| Capability | Meaning |
|---|---|
| `tool:file_read` | Read authorised local workspace files. |
| `tool:file_write` | Modify authorised local files. Check each skill’s manifest for its declarations. |
| `tool:code_interpreter` | Run bounded local computation or already-approved diagnostics. It does not imply arbitrary repository code is trusted. |
| `tool:web_search` | Search public web sources under the runtime's network policy. |
| `tool:mcp_external` | Call an approved external connector or service. |
| `none` | Instruction/reference only. Command examples remain inert and unauthorised. |

An `allowed_domains` entry is validation metadata, not a network grant. Network
use requires a declared network-capable tool and separate runtime approval.

## Routing guide

Use the narrowest matching skill:

| Need | Primary skill | Route away when |
|---|---|---|
| Choose the next task, route a blocker, or keep workers moving through an ordered queue | `flow-of-work` | A priority decision belongs to the lead, or an action still needs its own approval gate |
| Configure or run a portable AI+human development lifecycle | `development-workflow` | Non-development project, or another lifecycle is already authoritative; resolve ownership first |
| Understand legacy workspace, backend, frontend, infrastructure, sprint, or agent-platform conventions | matching `legacy/*-context` skill | Current repository/Cortex evidence disagrees, or implementation is requested rather than context |
| Review a bounded worktree, staged change, commit, range, path set, or supplied patch | `open-code-review` | The target is a whole repository/module health audit |
| Consult the legacy lightweight completed-change checklist | No automatic skill route; `code-review` is held for authority and capability rework | A merge/log/acceptance verdict or current Kaidera control is implied |
| Audit a whole repository or module | `ultrareview` | The object is primarily a bounded diff; use `open-code-review` |
| Consult a legacy product-specific security checklist while reviewing | No automatic skill route; reverify individual `security-review-checklist` checks as untrusted context under `open-code-review` | A second verdict engine or an unverified legacy control claim would be created |
| Validate whether a customer-visible assumption is supported | `assumption-validation` | The request is merely code correctness, implementation, or live production research |
| Plan research someone else will do | `research-brief` | You already have findings to document |
| Record completed research for a decision | `research-document` | You are preparing questions or a source plan for someone else |
| Research companies, current leaders and professional profiles | `marketing-web-research` | Only a research brief is requested; invitations, email, follows or paid tools lack applicable authority |
| Find investors for a round, write to them one to one, handle replies and keep the investor database and learning log | `investor-lead-gen` | The prospects are customers, not investors, or no owner has authority to release names, approve copy or send |
| Research and qualify customer prospects and queue a sourced batch | `marketing-lead-generation` | The task is investor research, editorial discovery, bulk harvesting, or an external action lacks authority |
| Write and run evidence-led one-to-one customer email after qualification | `marketing-one-to-one-outreach` | The task is a newsletter, bulk campaign, investor outreach, autonomous negotiation, or the exact send is not authorised |
| Post approved copy to LinkedIn, X, Instagram, Threads or Bluesky, measure whether AI answer engines name a brand, watch prospects' job adverts, or vet a scraper or auto-poster | `social-media-ops` | The task needs a login session, a scraper, a proxy or a page robots.txt closes, or no owner has approved the post or the spend |
| Design APIs, tests, migrations, containers or Kubernetes | matching `legacy/` reference skill | Current project conventions differ or execution/changes are requested without authority |
| Prepare a GUARDED release or deployment | `deploy-gate` | The target, required approval, evidence, or recovery plan is missing |
| Name an infrastructure resource or evaluate a cloud choice | `infra-naming-gate`, `cloud-agnostic-policy` | The project already has a governing naming or provider policy |
| Write or check an order, handover, report, warning or product message | `clear-english` | The text is marketing or personal; use `human-voice` for public prose |
| Carry out an approved conversion of an application to Rust | `hotspot-first-rust` | The conversion is not decided yet, or the code stays in its language |
| Read one public web page without a browser | `web-reader` | The page needs a sign-in, is internal, or is drawn by a script |
| Consult a legacy deployment or sprint-closing runbook | matching `legacy/` runbook | Execution is requested; these describe mutation while declaring no tools |
| Respond to an incident | No automatic skill route; rebuild the held `incident-response` source into a current human-gated runbook | Incident command, preservation-before-mutation, evidence custody, rollback, or readback is missing |
| Design or review a prompt-injection boundary test | `prompt-injection-test-design` | Execution, corpus access, runtime access, or literal payload injection is requested |

### Review-skill separation

- `open-code-review` is the portfolio-designated evidence contract for bounded
  changes; it is not runtime authority until Gate 3/4 and loader binding pass.
- `code-review` is a smaller legacy checklist whose merge/log postconditions
  exceed its no-tool declaration; it is held pending rework.
- `ultrareview` is for whole-codebase/module health. It stays held for rework
  until its opt-in fix mode is a separate implementation skill.
- `security-review-checklist` contains a legacy product checklist that must be
  reverified before individual checks are used; it does not issue a competing
  bounded-change verdict.
- `prompt-injection-test-design` designs a separately controlled test corpus and
  harness; it is not a general code-review skill.

### Design and GSD selection

Use `design-selection` for the initial static/deck/3D/UI/native/video route, `ui-design-engineering` for component craft, `ui-ux-review` for critique/audit/hardening, `web-interface-guidelines` for a pinned read-only rule review and `hyperframes` for exported HTML video. Emil specialist entries are pinned source-linked selections rather than installed dependencies. Use `gsd-core` for phase execution and continuity inside the governing lifecycle; `kaidera-sdlc` retains gate authority. Source details and adoption findings are recorded in [the upstream review](UPSTREAM-SKILLS-REVIEW-2026-10-10.md).

## Catalogue at a glance

| Category | Skill | Version | Function | Posture | Risk / declared capabilities |
|---|---|---:|---|---|---|
| Context | `route-handoff-gate` | `2.0.0` | Check the receiving project, owner, and risk lane for a GUARDED handoff | Manual-only | low / file read |
| Context | `scope-work-gate` | `2.0.1` | Check the authority and scope of GUARDED work | Manual-only | low / file read |
| Development | `assert-fact-gate` | `1.1.0` | An evidence technique under kaidera-sdlc. It explains what each source or check proves | Manual-only | low / file read |
| Development | `assumption-validation` | `2.0.0` | Evidence-gates costly or customer-visible product assumptions | Bounded candidate | medium / file read, interpreter |
| Development | `development-workflow` | `1.0.1` | Portable AI+human SDLC, review, risk-based QA and service operations | Bounded candidate | medium / file read, file write, interpreter, web search |
| Development | `gavel` | `1.1.2` | Optional advisory checks on returns, draft handoffs, and backlog order for a lead | Bounded candidate | medium / file read, interpreter |
| Development | `jev-backlog-rank` | `0.1.2` | Check an accountable lead's backlog ordering against explicit dependencies and delay risk; the human retains priority authority. | Bounded candidate | medium / file read, interpreter |
| Development | `jev-handoff-check` | `0.1.2` | Check a drafted worker handoff's receipt contract and blocked protocol before the accountable lead sends it. | Bounded candidate | medium / file read, interpreter |
| Development | `jev-option-decision` | `0.1.1` | Examine one bounded implementation or architecture choice with named candidates, evidence and requirements; the human decides. | Bounded candidate | medium / file read, interpreter |
| Development | `jev-return-triage` | `0.1.2` | Advisory receipt-based triage of an arrived worker return, handback or consult by its accountable lead. | Bounded candidate | medium / file read, interpreter |
| Development | `jev` | `0.1.2` | Jev core: common fail-closed policy reader, sanitizer and typed model transport. | Reference-only | medium / file read, interpreter, file write |
| Development | `kaidera-sdlc` | `3.7.0` | One page for choosing a risk lane and moving work from an ordered list to a checked result | Bounded candidate | medium / file read, file write |
| Development | `open-code-review` | `4.0.2` | Exact-target, evidence-gated, adversarial bounded-change review | Bounded candidate | medium / file read, interpreter |
| Development | `prompt-master` | `1.8.0` | Third-party, vendored verbatim: writes one optimized prompt for a named AI tool from a rough request | Reference-only | low / none |
| Development | `ultrareview` | `1.1.2` | Whole-codebase, multi-dimension health audit with optional fix mode | Rework before use | medium / file read, interpreter, file write |
| Development | `unlazy` | `1.1.1` | An optional completion technique for long or multi-part BUILD work | Bounded candidate | medium / file read, file write |
| DevOps | `cloud-agnostic-policy` | `1.0.0` | Reviews infrastructure choices for portability and prevents an architecture | Manual-only | low / file read |
| DevOps | `deploy-gate` | `2.0.0` | Check authorisation, recovery, and evidence for a GUARDED release or deployment | Manual-only | medium / file read |
| DevOps | `infra-naming-gate` | `1.1.0` | A reusable lowercase, hyphen-separated naming rule for infrastructure | Manual-only | low / file read |
| Documentation | `cairn` | `1.0.2` | Keep a project on Cairn, the Kaidera project map: contract files, one writer (the documentarian), enrolment, update loop, checks | Bounded candidate | medium / file read, file write, interpreter |
| Documentation | `clear-english` | `1.0.0` | Write or check technical English that someone acts on or relies on | Reference-only | low / none |
| Documentation | `human-voice` | `1.0.3` | Rewrite, audit, or draft public-facing prose so it uses checkable specifics | Reference-only | low / none |
| Legacy | `agent-platform-context` | `1.0.1` | Legacy agent executor, team, mailbox, Redis memory, and lifecycle reference | Reference-only, legacy | low / none |
| Legacy | `api-design` | `1.0.1` | Legacy FastAPI URL, schema, auth, error, pagination, and OpenAPI patterns | Reference-only, legacy | low / none |
| Legacy | `api-test` | `1.0.1` | Legacy FastAPI contract/integration testing and async mock patterns | Reference-only, legacy | low / none |
| Legacy | `backend-context` | `1.0.2` | Legacy FastAPI, service, DB, auth, middleware, and security conventions | Reference-only, legacy | low / none |
| Legacy | `code-review` | `2.1.1` | Legacy lightweight checklist with unauthorised merge/log postconditions | Rework before use, legacy | low / none declared |
| Legacy | `container-build` | `1.0.2` | Legacy hardening-oriented multi-stage image and CI build examples | Reference-only, legacy | low / none |
| Legacy | `database-migration` | `1.0.1` | Legacy Alembic/PostgreSQL migration and rollback patterns | Rework before use, legacy | low / none declared |
| Legacy | `dependency-audit` | `1.0.2` | Legacy dependency scan, install, remediation, and report workflow | Rework before use, legacy | low / none declared |
| Legacy | `deploy-to-dev` | `3.0.3` | Legacy sprint-branch GitOps deployment runbook | Manual-only, legacy | medium / none declared |
| Legacy | `frontend-context` | `1.0.2` | Legacy Next.js, React Flow, Tailwind, Zustand, and TypeScript conventions | Reference-only, legacy | low / none |
| Legacy | `git-workflow` | `1.0.2` | Legacy branch, commit, PR, and sprint Git conventions | Rework before use, legacy | low / none declared |
| Legacy | `incident-response` | `1.0.3` | Legacy containment/evidence runbook with unsafe preservation ordering | Rework before use, legacy | low / none declared |
| Legacy | `infrastructure-context` | `1.0.3` | Legacy GKE, ArgoCD, Terraform, Helm, CI/CD, and hardening overview | Reference-only, legacy | low / none |
| Legacy | `k8s-deploy` | `1.0.2` | Legacy Kubernetes, ArgoCD, GKE, probes, resources, and network policy patterns | Reference-only, legacy | low / none |
| Legacy | `performance-profiling` | `1.0.3` | Legacy live API/Kubernetes/DB/Redis profiling workflow | Rework before use, legacy | low / none declared |
| Legacy | `security-context` | `1.0.1` | Legacy threat model, OWASP, forbidden patterns, SIEM, and trust rules | Reference-only, legacy | low / none |
| Legacy | `security-review-checklist` | `1.1.1` | Legacy EnGenAI security checklist with unverified control claims | Rework before use, legacy | low / none declared |
| Legacy | `sprint-closing` | `2.0.2` | Legacy six-phase sprint closure, commit, push, and PR procedure | Manual-only, legacy | low / none declared |
| Legacy | `sprint-context` | `1.0.2` | Legacy sprint files, status protocol, quality gates, and commit conventions | Rework before use, legacy | low / none declared |
| Legacy | `tdd-workflow` | `2.0.1` | Legacy red-green-refactor and five-step verification workflow | Rework before use, legacy | low / none declared |
| Legacy | `workspace-context` | `1.0.2` | Legacy workspace identity, stack, structure, terminology, and principles | Reference-only, legacy | low / none |
| Research | `marketing-web-research` | `0.1.002` | Customer-configurable company and professional-profile research with separate action receipts | Manual-only | high / file read, file write, web search, external connector |
| Research | `research-brief` | `1.0.1` | Drafts a self-contained decision-led brief without executing research | Bounded candidate | low / file read |
| Research | `research-document` | `1.0.1` | Documents completed research with a recommendation, sources, alternatives and open checks | Bounded candidate | medium / file read, file write, web search |
| Research | `web-reader` | `1.0.0` | Read the text of one public web page from the command line | Bounded candidate | medium / interpreter |
| Sales and marketing | `investor-lead-gen` | `1.6.3` | Investor research, one-to-one first emails, one follow-up, reply hand-over, investor database and weekly learning loop | Manual-only | high / file read, file write, web search, external connector |
| Sales and marketing | `marketing-lead-generation` | `1.0.1` | Customer prospect research, buying-relevant evidence cards, qualification, observed-route verification and review queue | Manual-only | high / file read, file write, web search, external connector |
| Sales and marketing | `marketing-one-to-one-outreach` | `1.0.1` | Human, need-led customer email, exact-payload approval, reply stops, human hand-over and bounded learning | Manual-only | high / file read, file write, external connector |
| Sales and marketing | `social-media-ops` | `1.0.4` | Official-API posting with read-back, weekly AI answer visibility and hiring signals, and third-party tool vetting, with bundled stdlib tools | Manual-only | high / file read, file write, web search, external connector, interpreter |
| Security | `prompt-injection-test-design` | `2.0.1` | Read-only design for controlled prompt-injection boundary testing | Reference-only | low / none |
| Development | `design-selection` | `1.2.0` | Select the owning design workflow for UI, motion, native interaction or exported video. | Reference-only | medium / file read, web search |
| Development | `ui-ux-review` | `1.0.0` | Critique, audit and harden a scoped interface. | Bounded candidate | medium / file read, file write, interpreter |
| Development | `web-interface-guidelines` | `1.0.0` | Review web UI against the pinned local Vercel snapshot. | Reference-only | medium / file read |
| Development | `ui-design-engineering` | `1.1.0` | Improve UI craft, input feedback, purposeful motion, gesture continuity and mobile details. | Bounded candidate | medium / file read, file write, interpreter, web search |
| Development | `flow-of-work` | `1.1.0` | A short guide to pulling work from one ordered list, handing it over, and routing questions | Manual-only | medium / file read, file write |
| Development | `folder-structure` | `0.16.1` | Use the project’s work and document locations named in AGENTS.md | Manual-only | medium / file read, file write, interpreter |
| Development | `gsd-core` | `2.0.0` | GSD planning, working slices, and resumption under kaidera-sdlc | Bounded candidate | medium / file read, file write, interpreter, web search |
| Development | `hotspot-first-rust` | `1.0.0` | Convert an application to Rust slice by slice, hotspots first, each slice compared with the original | Bounded candidate | medium / file read, file write, interpreter |
| Development | `hyperframes` | `1.0.0` | Author and locally render deterministic HTML video compositions and motion graphics. | Bounded candidate | medium / file read, file write, interpreter, web search |
| Development | `visual-design-production` | `1.0.1` | Design and inspect branded or editorial graphics, posters, social assets and campaign compositions | Bounded candidate | medium / file read, file write, interpreter |
| Development | `motion-3d-production` | `1.0.1` | Plan, build and inspect deterministic motion graphics, 3D renders and product explainers using the project-selected local stack | Bounded candidate | medium / file read, file write, interpreter |
| Development | `presentation-design` | `1.0.1` | Design, build or restyle presentation decks using the configured brand and approved copy; preserve hand edits, produce editable sources and inspect PPTX/PDF exports | Bounded candidate | medium / file read, file write, interpreter |
| Development | `agent-skill-onboarding` | `2.0.0` | Onboard an agent to a project: verify boot identity, profile/persona, responsibilities, assigned task and SOP authority; discover task-relevant shared skills, pin source and record approval/qualification gaps | Manual-only | medium / file read, file write, interpreter, web search |

## Ownership, licensing, attribution, and domain metadata

These are manifest declarations, not independently ratified ownership, licence,
network, or provenance evidence. `Allowed domains` remains inert unless a
runtime separately grants a network-capable tool. The root/per-skill licence
precedence issue remains a release hold.

| Skill | Declared author | Declared licence | Allowed domains | Donor attribution |
|---|---|---|---|---|
| `development-workflow` | `Kaidera-AI` | `Apache-2.0` | `github.com`, `c4model.com`, `csrc.nist.gov`, `google.github.io`, `www.peoplecert.org` | — |
| `agent-platform-context` | `kaidera` | `Apache-2.0` | None | — |
| `backend-context` | `kaidera` | `Apache-2.0` | None | — |
| `frontend-context` | `kaidera` | `Apache-2.0` | None | — |
| `infrastructure-context` | `kaidera` | `Apache-2.0` | `github.com` | — |
| `sprint-context` | `kaidera` | `Apache-2.0` | None | — |
| `workspace-context` | `kaidera` | `Apache-2.0` | None | — |
| `api-design` | `kaidera` | `Apache-2.0` | None | — |
| `api-test` | `kaidera` | `Apache-2.0` | None | — |
| `assumption-validation` | `Kaidera-AI` | `Apache-2.0` | `github.com` | [David Ondrej](https://github.com/davidondrej/skills/tree/69c3ae5228eb146724fd23dac3d43eab5805bcc3/skills/ops-and-setup/risky-changes) |
| `code-review` | `kaidera` | `Apache-2.0` | None | — |
| `database-migration` | `kaidera` | `Apache-2.0` | None | — |
| `git-workflow` | `kaidera` | `Apache-2.0` | None | — |
| `open-code-review` | `Kaidera-AI` | `Apache-2.0` | `github.com`, `research.google`, `semgrep.dev` | [Alibaba OpenCodeReview contributors](https://github.com/alibaba/open-code-review/tree/0c44f1049e054b062b8900b93a4828f7b0baf77b) |
| `performance-profiling` | `kaidera` | `Apache-2.0` | `legacy-dev.invalid` | — |
| `tdd-workflow` | `kaidera` | `Apache-2.0` | None | — |
| `ultrareview` | `Kaidera` | `Apache-2.0` | `github.com`, `code.claude.com` | — |
| `container-build` | `kaidera` | `Apache-2.0` | None | — |
| `deploy-to-dev` | `kaidera` | `Apache-2.0` | `legacy-dev.invalid` | — |
| `k8s-deploy` | `kaidera` | `Apache-2.0` | None | — |
| `sprint-closing` | `kaidera` | `Apache-2.0` | None | — |
| `marketing-web-research` | `Kaidera-AI` | `Apache-2.0` | `linkedin.com`, `x.com` | — |
| `investor-lead-gen` | `Kaidera-AI` | `Apache-2.0` | None | — |
| `marketing-lead-generation` | `Kaidera-AI` | `Apache-2.0` | `github.com` | [Ethan Rogers](https://github.com/ethanplusai/harvey/tree/e2632eb20ee2d4fb6fe04ae715a52f578acf9a37) |
| `marketing-one-to-one-outreach` | `Kaidera-AI` | `Apache-2.0` | `github.com` | [Ethan Rogers](https://github.com/ethanplusai/harvey/tree/e2632eb20ee2d4fb6fe04ae715a52f578acf9a37) |
| `social-media-ops` | `Kaidera-AI` | `Apache-2.0` | None | — |
| `research-brief` | `Kaidera-AI` | `Apache-2.0` | `github.com` | [David Ondrej](https://github.com/davidondrej/skills/tree/69c3ae5228eb146724fd23dac3d43eab5805bcc3/skills/research-and-web/research-prompt) |
| `research-document` | `Kaidera-AI` | `CC-BY-4.0` | None | — |
| `web-reader` | `Kaidera-AI` | `Apache-2.0` | None | — |
| `security-review-checklist` | `kaidera` | `Apache-2.0` | None | — |
| `dependency-audit` | `kaidera` | `Apache-2.0` | None | — |
| `incident-response` | `kaidera` | `Apache-2.0` | `legacy-api.invalid` | — |
| `prompt-injection-test-design` | `kaidera` | `Apache-2.0` | None | — |
| `security-context` | `kaidera` | `Apache-2.0` | None | — |
| `route-handoff-gate` | `Kaidera` | `Apache-2.0` | None | — |
| `scope-work-gate` | `Kaidera` | `Apache-2.0` | None | — |
| `assert-fact-gate` | `Kaidera` | `Apache-2.0` | None | — |
| `kaidera-sdlc` | `Kaidera-AI` | `Apache-2.0` | `github.com` | [Kaidera-AI](https://github.com/Kaidera-AI/skills) |
| `gavel` | `Kaidera-AI` | `Apache-2.0` | `api.typesafe.ai`, `docs.typesafe.ai`, `github.com` | — |
| `jev-backlog-rank` | `Kaidera-AI` | `Apache-2.0` | `api.typesafe.ai`, `github.com` | [TypeSafe AI and Joey Kudish](https://github.com/jkudish/jev-mcp) |
| `jev-handoff-check` | `Kaidera-AI` | `Apache-2.0` | `api.typesafe.ai`, `github.com` | [TypeSafe AI and Joey Kudish](https://github.com/jkudish/jev-mcp) |
| `jev-option-decision` | `Kaidera-AI` | `Apache-2.0` | `api.typesafe.ai`, `github.com` | [TypeSafe AI and Joey Kudish](https://github.com/jkudish/jev-mcp) |
| `jev-return-triage` | `Kaidera-AI` | `Apache-2.0` | `api.typesafe.ai`, `github.com` | [TypeSafe AI and Joey Kudish](https://github.com/jkudish/jev-mcp) |
| `jev` | `Kaidera-AI` | `Apache-2.0` | `api.typesafe.ai`, `docs.typesafe.ai`, `github.com` | [TypeSafe AI and Joey Kudish](https://github.com/jkudish/jev-mcp) |
| `unlazy` | `kaidera-ai` | `MIT` | `github.com` | [Leonxlnx](https://github.com/Leonxlnx/unlazy) |
| `prompt-master` | `nidhinjs` | `MIT` | `github.com` | [nidhinjs](https://github.com/nidhinjs/prompt-master) |
| `cloud-agnostic-policy` | `Kaidera` | `Apache-2.0` | None | — |
| `deploy-gate` | `Kaidera` | `Apache-2.0` | None | — |
| `infra-naming-gate` | `Kaidera` | `Apache-2.0` | None | — |
| `cairn` | `Kaidera` | `Apache-2.0` | `cairn.kaidera.ai` | — |
| `clear-english` | `Kaidera-AI` | `Apache-2.0` | `www.asd-ste100.org` | — |
| `human-voice` | `Kaidera` | `Apache-2.0` | `aclanthology.org`, `arxiv.org`, `en.wikipedia.org`, `www.economist.com`, `www.nytimes.com`, `www.pnas.org`, `www.science.org`, `www.washingtonpost.com` | — |
| `design-selection` | `Kaidera-AI` | `CC-BY-4.0` | `github.com`, `registry.npmjs.org` | [Emil Kowalski and HeyGen](https://github.com/emilkowalski/skills/tree/e8a175de22ae1e49370fc144c1f3bb9aeedf988d) |
| `ui-ux-review` | `Kaidera-AI` | `Apache-2.0` | `github.com`, `apache.org` | [Paul Bakaus](https://github.com/pbakaus/impeccable/tree/d631a8827f99414d2b6daba4ef08b7f8701751d7) |
| `web-interface-guidelines` | `Kaidera-AI` | `MIT` | `github.com` | [Vercel Labs](https://github.com/vercel-labs/web-interface-guidelines/tree/434b7f91364665f2f733b310ec54809bf8f37937) |
| `ui-design-engineering` | `Kaidera-AI` | `CC-BY-4.0` | `github.com`, `registry.npmjs.org` | [Emil Kowalski](https://github.com/emilkowalski/skills/tree/e8a175de22ae1e49370fc144c1f3bb9aeedf988d) |
| `folder-structure` | `Kaidera-AI` | `CC-BY-4.0` | None | — |
| `gsd-core` | `Kaidera-AI` | `CC-BY-4.0` | `github.com`, `registry.npmjs.org` | [OpenGSD](https://github.com/open-gsd/gsd-core/tree/9302bb79b05978f2f061cbaf0cfe4e9929dac960) |
| `flow-of-work` | `Kaidera-AI` | `Apache-2.0` | `github.com` | [Kaidera-AI](https://github.com/Kaidera-AI/skills) |
| `hotspot-first-rust` | `Kaidera-AI` | `Apache-2.0` | None | — |
| `hyperframes` | `Kaidera-AI` | `CC-BY-4.0` | `github.com`, `registry.npmjs.org` | [HeyGen](https://github.com/heygen-com/hyperframes/tree/6f3f86a9c9824c8ad5b7bf760375e243466e5ee0) |
| `visual-design-production` | `Kaidera-AI` | `CC-BY-4.0` | `github.com` | [Kaidera-AI](https://github.com/Kaidera-AI/skills) |
| `motion-3d-production` | `Kaidera-AI` | `CC-BY-4.0` | `github.com` | [Kaidera-AI](https://github.com/Kaidera-AI/skills) |
| `presentation-design` | `Kaidera-AI` | `CC-BY-4.0` | `github.com` | [Kaidera-AI](https://github.com/Kaidera-AI/skills) |
| `agent-skill-onboarding` | `Kaidera-AI` | `CC-BY-4.0` | `github.com` | [Kaidera-AI](https://github.com/Kaidera-AI/skills) |

## Context skills

Both context skills are ownership gates rather than environment descriptions: they
check that work belongs where it is about to go before it goes there. Both are
manual-only, low risk, and declare read-only access. The EnGenAI-era environment
references that used to sit in this category are filed under `legacy/`.

### `route-handoff-gate`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"context","legacy":false,"name":"route-handoff-gate","path":"skills/context/route-handoff-gate.SKILL.md","posture":"manual-only","review_fingerprint":"9c624d31a5f653974aeca471a8795ffc23b496608f1f022056890e2a8aec8322","risk_level":"low","trust_tier":"unvetted","version":"2.0.0"} -->

- **Manifest:** [route-handoff-gate.SKILL.md](../skills/context/route-handoff-gate.SKILL.md)
- **Function:** Check the receiving project, owner, and risk lane for a GUARDED handoff.
- **Use when:** Use for GUARDED handoffs across project or data boundaries and handoffs that carry reserved authority.
- **Do not use when:** For routine handoffs that follow the project’s normal flow.
- **Inputs and output:** Name one receiving owner. Verify the project and role before routing the handoff.
- **Authority and effects:** Follow kaidera-sdlc and the receiving project’s claim process. Use normal flow for routine handoffs.
- **Kaidera action:** Manual-only. The project decides whether to enable it.

### `scope-work-gate`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"context","legacy":false,"name":"scope-work-gate","path":"skills/context/scope-work-gate.SKILL.md","posture":"manual-only","review_fingerprint":"9562b5a09537e6a7a08ea78837d037fc6b0c0bb84f01479007047e15ba2979c1","risk_level":"low","trust_tier":"unvetted","version":"2.0.1"} -->

- **Manifest:** [scope-work-gate.SKILL.md](../skills/context/scope-work-gate.SKILL.md)
- **Function:** Check the authority and scope of GUARDED work.
- **Use when:** Use when GUARDED work might cross a project, role, or lane boundary.
- **Do not use when:** To add a separate approval to reversible work within the assigned scope.
- **Inputs and output:** Name what may change, what is excluded, and what proves completion. Resolve any missing authority before crossing the boundary.
- **Authority and effects:** Use the scope and risk lane in kaidera-sdlc. The check grants no write or release permission.
- **Kaidera action:** Manual-only. The project decides whether to enable it.

## Development skills

The largest and most current category: ten bounded candidates, one manual-only
evidence gate (`assert-fact-gate`), two reference-only entries (the `jev` core
reference and the vendored `prompt-master`), and one skill held for rework
(`ultrareview`, whose opt-in fix mode sits in the same skill as the audit). It is also
the only category whose manifests declare write, interpreter and web-search access,
so capability boundaries matter here more than anywhere else in the portfolio. Every
entry is current-source; the EnGenAI-era development material is filed under
`legacy/`.

### `agent-skill-onboarding`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter","tool:web_search"],"category":"development","legacy":false,"name":"agent-skill-onboarding","path":"skills/development/agent-skill-onboarding.SKILL.md","posture":"manual-only","review_fingerprint":"80a905d93760499c5a71c7eac7f5f11540bf00b91b3a12a22e220cc1c1b88d68","risk_level":"medium","trust_tier":"unvetted","version":"2.0.0"} -->

- **Manifest:** [agent-skill-onboarding.SKILL.md](../skills/development/agent-skill-onboarding.SKILL.md)
- **Function:** Onboard an agent to a project: verify boot identity, profile/persona, responsibilities, assigned task and SOP authority; discover task-relevant shared skills, pin source and record approval/qualification gaps. Use at first boot, project transfer, role change or skill-pack upgrade.
- **Use when:** The role/task needs this specific output or onboarding activity.
- **Do not use when:** Treating source availability as runtime trust, installing tools or overriding the configured brand, task or approval scope.
- **Inputs and output:** Accepted task, configured tools and assets; editable outputs or onboarding receipt with inspection evidence and explicit holds.
- **Authority and effects:** Manual-only; no runtime binding, external distribution, generation spend or publication approval.
- **Kaidera action:** Original portable instructions, canonical directory projected into the manifest. Retain Gate3/4 and licence holds; see [Gem pack evidence](design/gem-skills-20261018/SOURCES.md).

### `assert-fact-gate`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"development","legacy":false,"name":"assert-fact-gate","path":"skills/development/assert-fact-gate.SKILL.md","posture":"manual-only","review_fingerprint":"099735ba558fe536c304b8038bc1f7eae4e8c3ab0aeca6ff95e6b3a39788ef17","risk_level":"low","trust_tier":"unvetted","version":"1.1.0"} -->

- **Manifest:** [assert-fact-gate.SKILL.md](../skills/development/assert-fact-gate.SKILL.md)
- **Function:** An evidence technique under kaidera-sdlc. It explains what each source or check proves.
- **Use when:** Use before reporting a fact about a command, commit, build, deployment, or result.
- **Do not use when:** To turn a partial check or a proposal into an observed fact.
- **Inputs and output:** Name the source and report the observed result. Keep a local commit, remote update, successful build, and live effect distinct.
- **Authority and effects:** Use the evidence rules of the selected lane. The technique adds no approval gate.
- **Kaidera action:** Manual-only. The project decides whether to enable it.

### `assumption-validation`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter"],"category":"development","legacy":false,"name":"assumption-validation","path":"skills/development/assumption-validation.SKILL.md","posture":"bounded-candidate","review_fingerprint":"65904b9f43ec6843d4e5d02fcc45ae3620a74a3492484298d0186638a9e199eb","risk_level":"medium","trust_tier":"unvetted","version":"2.0.0"} -->

- **Manifest:** [assumption-validation.SKILL.md](../skills/development/assumption-validation.SKILL.md)
- **Function:** Separates whether an implementation is correct from whether a
  costly, destructive, commercial, or customer-visible product assumption is
  supported by evidence.
- **Use when:** Evaluating ranking/filtering, defaults, API behaviour, billing,
  pricing, quotas, migrations, provider transforms, or irreversible workflows.
- **Do not use when:** The task is solely code correctness, implementation, live
  production research, customer contact, or an attempt to outsource the product
  decision. `open-code-review` covers bounded implementation defects.
- **Inputs:** `change_summary` plus optional `decision_stage`, `evidence_scope`,
  and `decision_owner`.
- **Output:** A decision boundary, assumption ledger, measurement design,
  counterevidence pass, and evidence-qualified recommendation.
- **Authority and effects:** Reads only authorised local/redacted evidence and
  uses ephemeral computation. It cannot browse, access production/customer
  data, spend, deploy, publish, monitor, or make the product decision.
- **Kaidera action:** Keep as a first-wave candidate; require behavioural and
  capability-sandbox evaluation before any binding. Its `github.com` domain is
  inert under the no-browse contract and can be removed unless a future,
  separately authorised evidence-source mode needs it.

### `design-selection`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:web_search"],"category":"development","legacy":false,"name":"design-selection","path":"skills/development/design-selection.SKILL.md","posture":"reference-only","review_fingerprint":"d218ebc3132db49e43515f04165d5e303ac60a7e2a51396ac3ad10c53a9ddd83","risk_level":"medium","trust_tier":"unvetted","version":"1.2.0"} -->

- **Manifest:** [design-selection.SKILL.md](../skills/development/design-selection.SKILL.md)
- **Function:** Select the owning design workflow for UI, motion, native interaction or exported video.
- **Use when:** Choosing design capabilities or resolving UI versus video workflow ownership.
- **Do not use when:** As a blanket instruction to install every upstream specialist or replace a chosen stack.
- **Inputs and output:** Requested deliverable and action; a source-qualified selection, reason and required inputs.
- **Authority and effects:** Reads sources and selects; no application edits or installer execution.
- **Kaidera action:** Reference-only, unvetted. Canonical portable source is the directory beside the manifest; regenerate with `scripts/render-upstream-adapters.js`. This original CC-BY-4.0 adapter matches the root licence and cites pinned upstream sources without bundling their code. Source publication carries no runtime trust or binding; Gate 3/4 holds remain.

### `development-workflow`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter","tool:web_search"],"category":"development","legacy":false,"name":"development-workflow","path":"skills/development/development-workflow.SKILL.md","posture":"bounded-candidate","review_fingerprint":"cbbd1c31697db66de35a1dc02ec90d181a39122b9b51c8fb4f86e7c317829c88","risk_level":"medium","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [development-workflow.SKILL.md](../skills/development/development-workflow.SKILL.md)
- **Function:** Earlier portable delivery profile. For the newer three-lane method, use [kaidera-sdlc](#kaidera-sdlc). This profile describes the earlier kaidera-sdlc lifecycle for AI and human software teams, with independent code review, risk-based QA, recorded human file review and ITIL-aligned operations.
- **Use when:** A development project is adopting or executing a portable delivery process, architecture/plan, bounded task, review, or service change.
- **Do not use when:** The project is non-development. Do not co-load a conflicting lifecycle owner. Repository-off mode forbids Git probes and repository requirements.
- **Inputs and output:** Resolved project type/capabilities, accepted scope/policy and task; produces bounded task/evidence/decision records using the bundled templates. Tool setup persists incomplete and declined choices to avoid repeated boot prompts.
- **Authority and effects:** File read/write, local computation and current public-source research inside existing authorization. Application connections, source-data transfer, reserved actions and human verdicts require their separate scoped authority. No runtime binding or trusted-tier promotion.
- **Kaidera action:** Bounded candidate, unvetted. Canonical source is the directory in this repository; scripts/render-development-workflow.js generates the flat manifest and checks its source digest. Dev-OS carries identical pinned bytes and named role adapters. Legacy behavioural skills and their unresolved donor material are excluded from this public skill. Root/per-skill licensing precedence and Gate 3/4 holds remain.

### `flow-of-work`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write"],"category":"development","legacy":false,"name":"flow-of-work","path":"skills/development/flow-of-work.SKILL.md","posture":"manual-only","review_fingerprint":"5031e7703f09ac839a13f4d45f61ab30394dea3bf5775aa0d8419e3b83a3d964","risk_level":"medium","trust_tier":"unvetted","version":"1.1.0"} -->

- **Manifest:** [flow-of-work.SKILL.md](../skills/development/flow-of-work.SKILL.md)
- **Function:** A short guide to pulling work from one ordered list, handing it over, and routing questions.
- **Use when:** Use when choosing the next ready item, handing over unfinished work, or waiting on a blocker.
- **Do not use when:** To set another owner’s priority or grant access.
- **Inputs and output:** Name the next owner and keep the answer or result on the item. When work is blocked, use the project’s route and pull the next ready item.
- **Authority and effects:** The project lead sets priority. Use the project’s existing queue and approval process.
- **Kaidera action:** Manual-only. The project decides whether to enable it.

### `folder-structure`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter"],"category":"development","legacy":false,"name":"folder-structure","path":"skills/development/folder-structure.SKILL.md","posture":"manual-only","review_fingerprint":"3f5f559e5df914cd4b20a6e8b8f9ba36733faf073085bceb0fcc8938727cfcca","risk_level":"medium","trust_tier":"unvetted","version":"0.16.1"} -->

- **Manifest:** [folder-structure.SKILL.md](../skills/development/folder-structure.SKILL.md)
- **Function:** Use the project’s work and document locations named in AGENTS.md.
- **Use when:** Read the Folders section before placing files, creating a worktree, cleaning up, or moving project material.
- **Do not use when:** To move or remove a file before checking its owner and the scope of the work.
- **Inputs and output:** Use the recorded paths for repositories, worktrees, builds, caches and documents. Apply the rules for the project’s local or server setup.
- **Authority and effects:** Keep existing project paths until a move is approved. Check ownership and retention before cleanup. Preserve unmerged work and respect Git’s refusal to remove a worktree.
- **Kaidera action:** Manual-only. The project decides whether to enable it.

### `gavel`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter"],"category":"development","legacy":false,"name":"gavel","path":"skills/development/gavel.SKILL.md","posture":"bounded-candidate","review_fingerprint":"32a4915f91f3f13ce7092767abf8cacbf7aff8611df835c740dc145a1dcc18d5","risk_level":"medium","trust_tier":"unvetted","version":"1.1.2"} -->

- **Manifest:** [gavel.SKILL.md](../skills/development/gavel.SKILL.md)
- **Function:** Optional advisory checks on returns, draft handoffs, and backlog order for a lead.
- **Use when:** Use for a GUARDED return or handoff, or when a lead wants an extra opinion.
- **Do not use when:** To replace the lead’s decision or the required GUARDED review.
- **Inputs and output:** Use the skill’s declared inputs and apply the project’s transfer policy before sending them to a service.
- **Authority and effects:** The lead keeps the decision. A tool result does not pass a GUARDED step or grant permission.
- **Kaidera action:** Bounded candidate. The project decides whether to enable it. The [source folder](../skills/development/gavel/SKILL.md) sits beside the manifest in this repository.

### `gsd-core`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter","tool:web_search"],"category":"development","legacy":false,"name":"gsd-core","path":"skills/development/gsd-core.SKILL.md","posture":"bounded-candidate","review_fingerprint":"597204ec5c0069685d0df4c2eb01d95acd389f9d7a7b710957ef010eab0a3b9e","risk_level":"medium","trust_tier":"unvetted","version":"2.0.0"} -->

- **Manifest:** [gsd-core.SKILL.md](../skills/development/gsd-core.SKILL.md)
- **Function:** GSD planning, working slices, and resumption under kaidera-sdlc.
- **Use when:** Use the GSD method when work needs a plan or when you resume an interrupted slice.
- **Do not use when:** As a substitute for the selected risk lane or a required approval.
- **Inputs and output:** Use FAST inline. Use a short plan for BUILD. End each phase with something that runs and record the state before pausing.
- **Authority and effects:** Use the risk lane and approval requirements in kaidera-sdlc. The method grants no authority to run an upstream installer.
- **Source and attribution:** The directory carries the upstream attribution and licence. See the manifest and its references.
- **Kaidera action:** Bounded candidate. The project decides whether to enable it.

### `hotspot-first-rust`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter"],"category":"development","legacy":false,"name":"hotspot-first-rust","path":"skills/development/hotspot-first-rust.SKILL.md","posture":"bounded-candidate","review_fingerprint":"6711bddd4d4858553bb8b9ee4bab81aed78881f58b31517ffb6a9a51c2da5b33","risk_level":"medium","trust_tier":"unvetted","version":"1.0.0"} -->

- **Manifest:** [hotspot-first-rust.SKILL.md](../skills/development/hotspot-first-rust.SKILL.md)
- **Function:** Plan and carry out a conversion to Rust: measure, rank, port one slice, compare it with the original, repeat.
- **Use when:** The owner has approved the conversion and its boundary.
- **Do not use when:** To decide whether to convert, or to speed up code that stays in its language.
- **Inputs and output:** Accepted plan, synthetic workload and baseline; returns one ported slice with its comparison and an updated coverage ledger.
- **Authority and effects:** Writes code and runs profilers and tests in an isolated environment. A port that failed a check or was not reviewed is not enabled.
- **Kaidera action:** Bounded candidate. The project decides whether to enable it.

### `hyperframes`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter","tool:web_search"],"category":"development","legacy":false,"name":"hyperframes","path":"skills/development/hyperframes.SKILL.md","posture":"bounded-candidate","review_fingerprint":"ac1cfbfcfb8645395b0f5876f6dcfa478bed60b626de8609df2b05bb86bc39c8","risk_level":"medium","trust_tier":"unvetted","version":"1.0.0"} -->

- **Manifest:** [hyperframes.SKILL.md](../skills/development/hyperframes.SKILL.md)
- **Function:** Author and locally render deterministic HTML video compositions and motion graphics.
- **Use when:** An exported film, motion graphic or operation on an existing HyperFrames composition.
- **Do not use when:** As a default for web UI motion or permission for paid services, cloud rendering or public publishing.
- **Inputs and output:** Brief, version pin and permitted media; editable composition, export and actual validation receipts.
- **Authority and effects:** Writes project files and runs approved local CLI/browser/FFmpeg tooling; external actions need task authorization.
- **Kaidera action:** Bounded candidate, unvetted. Canonical portable source is the directory beside the manifest; regenerate with `scripts/render-upstream-adapters.js`. This original CC-BY-4.0 adapter matches the root licence and cites pinned upstream sources without bundling their code. Source publication carries no runtime trust or binding; Gate 3/4 holds remain.

### `jev-backlog-rank`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter"],"category":"development","legacy":false,"name":"jev-backlog-rank","path":"skills/development/jev-backlog-rank.SKILL.md","posture":"bounded-candidate","review_fingerprint":"7aef15398865c52d3c98311fa02deb744d04547bf0a39eafb660b492c37fbda5","risk_level":"medium","trust_tier":"unvetted","version":"0.1.2"} -->

- **Manifest:** [jev-backlog-rank.SKILL.md](../skills/development/jev-backlog-rank.SKILL.md)
- **Function:** Check an accountable lead's backlog ordering against explicit dependencies and delay risk; the human retains priority authority.
- **Use when:** Check an accountable lead's backlog ordering against explicit dependencies and delay risk; the human retains priority authority.
- **Do not use when:** As an automatic decision, policy grant or installation action; do not send unclassified data. Do not co-install it with Gavel for the same lead moment.
- **Inputs and output:** Classified minimum summaries or a reference query; typed advisory evidence with returned model identity, not human authority.
- **Authority and effects:** The core reads only process `TYPESAFE_API_KEY`; project-owned `.agents/config/transfer-policy.<project>.json` must be separately approved and installed. No outbound call when the policy or allowed category is missing; receipts off by default.
- **Kaidera action:** Bounded candidate, unvetted. The [source folder](../skills/development/jev-backlog-rank/SKILL.md) sits beside the manifest in this repository. Wrappers require `jev` installed in the same project. The three lead wrappers replace Gavel's corresponding moments, not supplement them. Gate 3/4 and root CC-BY-4.0 versus per-skill Apache-2.0 licence precedence remain HOLD.

### `jev-handoff-check`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter"],"category":"development","legacy":false,"name":"jev-handoff-check","path":"skills/development/jev-handoff-check.SKILL.md","posture":"bounded-candidate","review_fingerprint":"5e5440062cc0f96fa00fafbeaf790e3b4795b253858bc65e3b86b08adc3f1283","risk_level":"medium","trust_tier":"unvetted","version":"0.1.2"} -->

- **Manifest:** [jev-handoff-check.SKILL.md](../skills/development/jev-handoff-check.SKILL.md)
- **Function:** Check a drafted worker handoff's receipt contract and blocked protocol before the accountable lead sends it.
- **Use when:** Check a drafted worker handoff's receipt contract and blocked protocol before the accountable lead sends it.
- **Do not use when:** As an automatic decision, policy grant or installation action; do not send unclassified data. Do not co-install it with Gavel for the same lead moment.
- **Inputs and output:** Classified minimum summaries or a reference query; typed advisory evidence with returned model identity, not human authority.
- **Authority and effects:** The core reads only process `TYPESAFE_API_KEY`; project-owned `.agents/config/transfer-policy.<project>.json` must be separately approved and installed. No outbound call when the policy or allowed category is missing; receipts off by default.
- **Kaidera action:** Bounded candidate, unvetted. The [source folder](../skills/development/jev-handoff-check/SKILL.md) sits beside the manifest in this repository. Wrappers require `jev` installed in the same project. The three lead wrappers replace Gavel's corresponding moments, not supplement them. Gate 3/4 and root CC-BY-4.0 versus per-skill Apache-2.0 licence precedence remain HOLD.

### `jev-option-decision`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter"],"category":"development","legacy":false,"name":"jev-option-decision","path":"skills/development/jev-option-decision.SKILL.md","posture":"bounded-candidate","review_fingerprint":"4d1a20819b3a2f1bbc474793c2e61490b60482dd38f487d2778f305288daf11c","risk_level":"medium","trust_tier":"unvetted","version":"0.1.1"} -->

- **Manifest:** [jev-option-decision.SKILL.md](../skills/development/jev-option-decision.SKILL.md)
- **Function:** Examine one bounded implementation or architecture choice with named candidates, evidence and requirements; the human decides.
- **Use when:** Examine one bounded implementation or architecture choice with named candidates, evidence and requirements; the human decides.
- **Do not use when:** As an automatic decision, policy grant or installation action; do not send unclassified data.
- **Inputs and output:** Classified minimum summaries or a reference query; typed advisory evidence with returned model identity, not human authority.
- **Authority and effects:** The core reads only process `TYPESAFE_API_KEY`; project-owned `.agents/config/transfer-policy.<project>.json` must be separately approved and installed. No outbound call when the policy or allowed category is missing; receipts off by default.
- **Kaidera action:** Bounded candidate, unvetted. The [source folder](../skills/development/jev-option-decision/SKILL.md) sits beside the manifest in this repository. Wrappers require `jev` installed in the same project. The three lead wrappers replace Gavel's corresponding moments, not supplement them. Gate 3/4 and root CC-BY-4.0 versus per-skill Apache-2.0 licence precedence remain HOLD.

### `jev-return-triage`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter"],"category":"development","legacy":false,"name":"jev-return-triage","path":"skills/development/jev-return-triage.SKILL.md","posture":"bounded-candidate","review_fingerprint":"a381e1d5b46a65d6f1440359fb66a293474a12cb5fe12aaa76b6c30a4f88a8f0","risk_level":"medium","trust_tier":"unvetted","version":"0.1.2"} -->

- **Manifest:** [jev-return-triage.SKILL.md](../skills/development/jev-return-triage.SKILL.md)
- **Function:** Advisory receipt-based triage of an arrived worker return, handback or consult by its accountable lead.
- **Use when:** Advisory receipt-based triage of an arrived worker return, handback or consult by its accountable lead.
- **Do not use when:** As an automatic decision, policy grant or installation action; do not send unclassified data. Do not co-install it with Gavel for the same lead moment.
- **Inputs and output:** Classified minimum summaries or a reference query; typed advisory evidence with returned model identity, not human authority.
- **Authority and effects:** The core reads only process `TYPESAFE_API_KEY`; project-owned `.agents/config/transfer-policy.<project>.json` must be separately approved and installed. No outbound call when the policy or allowed category is missing; receipts off by default.
- **Kaidera action:** Bounded candidate, unvetted. The [source folder](../skills/development/jev-return-triage/SKILL.md) sits beside the manifest in this repository. Wrappers require `jev` installed in the same project. The three lead wrappers replace Gavel's corresponding moments, not supplement them. Gate 3/4 and root CC-BY-4.0 versus per-skill Apache-2.0 licence precedence remain HOLD.

### `jev`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter","tool:file_write"],"category":"development","legacy":false,"name":"jev","path":"skills/development/jev.SKILL.md","posture":"reference-only","review_fingerprint":"c6ad182bf34445801ea9a4920dd68698b1670046fe252acc3bf14c99c54dbd73","risk_level":"medium","trust_tier":"unvetted","version":"0.1.2"} -->

- **Manifest:** [jev.SKILL.md](../skills/development/jev.SKILL.md)
- **Function:** Jev core: common fail-closed policy reader, sanitizer and typed model transport.
- **Use when:** Reference for the shared Jev core, project-owned transfer policy, CLI, result statuses and four separate decision-moment wrappers; not an automatic moment router.
- **Do not use when:** As an automatic decision, policy grant or installation action; do not send unclassified data.
- **Inputs and output:** Classified minimum summaries or a reference query; typed advisory evidence with returned model identity, not human authority.
- **Authority and effects:** The core reads only process `TYPESAFE_API_KEY`; project-owned `.agents/config/transfer-policy.<project>.json` must be separately approved and installed. No outbound call when the policy or allowed category is missing; receipts off by default.
- **Kaidera action:** Reference-only, unvetted. The [source folder](../skills/development/jev/SKILL.md) sits beside the manifest in this repository. Wrappers require `jev` installed in the same project. The three lead wrappers replace Gavel's corresponding moments, not supplement them. Gate 3/4 and root CC-BY-4.0 versus per-skill Apache-2.0 licence precedence remain HOLD.

### `kaidera-sdlc`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write"],"category":"development","legacy":false,"name":"kaidera-sdlc","path":"skills/development/kaidera-sdlc.SKILL.md","posture":"bounded-candidate","review_fingerprint":"466be171d451e2158aa23ab9d60c0112a24380c1f731c046621e0a081e6cd5e7","risk_level":"medium","trust_tier":"unvetted","version":"3.7.0"} -->

- **Manifest:** [kaidera-sdlc.SKILL.md](../skills/development/kaidera-sdlc.SKILL.md)
- **Function:** One page for choosing a risk lane and moving work from an ordered list to a checked result.
- **Use when:** Choose FAST for reversible work inside one task, BUILD for work that needs a short plan, and GUARDED for work with sensitive or external effects.
- **Do not use when:** As permission to release, publish, or touch live data.
- **Inputs and output:** FAST uses a direct check and a one-line result. BUILD uses a short plan and working slices. GUARDED includes rollback, an independent review, and the approval required for the action.
- **Authority and effects:** Choose the stricter lane when unsure. The skill guides checks and approvals. Use the project’s named authority for release and publication.
- **Kaidera action:** Bounded candidate. The project decides whether to enable it.

### `motion-3d-production`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter"],"category":"development","legacy":false,"name":"motion-3d-production","path":"skills/development/motion-3d-production.SKILL.md","posture":"bounded-candidate","review_fingerprint":"bcc99e90e4e3e61c474a0b819323a0fc1d199d032625df451912d5b1d67fd200","risk_level":"medium","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [motion-3d-production.SKILL.md](../skills/development/motion-3d-production.SKILL.md)
- **Function:** Plan, build and inspect deterministic motion graphics, 3D renders and product explainers using the project-selected local stack. Use for animation, Blender/3D scene production, reusable motion assets or video QA; retain an existing Remotion or HyperFrames project.
- **Use when:** The role/task needs this specific output or onboarding activity.
- **Do not use when:** Treating source availability as runtime trust, installing tools or overriding the configured brand, task or approval scope.
- **Inputs and output:** Accepted task, configured tools and assets; editable outputs or onboarding receipt with inspection evidence and explicit holds.
- **Authority and effects:** Bounded candidate; no runtime binding, external distribution, generation spend or publication approval.
- **Kaidera action:** Original portable instructions, canonical directory projected into the manifest. Retain Gate3/4 and licence holds; see [Gem pack evidence](design/gem-skills-20261018/SOURCES.md).

### `open-code-review`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter"],"category":"development","legacy":false,"name":"open-code-review","path":"skills/development/open-code-review.SKILL.md","posture":"bounded-candidate","review_fingerprint":"6746e34b337e51652ec28526bea31187eeb2579e5b28138cd86da73db70a7be8","risk_level":"medium","trust_tier":"unvetted","version":"4.0.2"} -->

- **Manifest:** [open-code-review.SKILL.md](../skills/development/open-code-review.SKILL.md)
- **Machine contract:** [report schema](../spec/open-code-review-report.schema.json) and
  [semantic verifier](../scripts/open-code-review-contract.js).
- **Function:** Reviews an exact workspace, staged index, commit, range, path
  layer, or supplied patch using canonical target/path/policy receipts,
  deterministic diagnostics, semantic bundles, cross-file tracing, independent
  challenge, coverage accounting, and a final target reread.
- **Use when:** The primary object is a bounded change and the user needs
  evidence-cited, fail-closed review rather than general advice.
- **Do not use when:** The target is whole-codebase health (`ultrareview`), the
  user requested implementation rather than review, the repository is moving
  without an honest incomplete verdict, or two same-name skills are loaded.
- **Inputs:** Optional `repo_path`, target selector, merge parent/range style,
  paths/layer, intent, focus, depth, and Markdown/JSON output mode.
- **Output:** Human findings or schema-v4 JSON. JSON is consumable only after
  `node scripts/open-code-review-contract.js <report.json>` succeeds.
- **Authority and effects:** Strictly read-only. It cannot install tools, use an
  external model/service, edit, post comments, commit, push, or deploy. Optional
  Alibaba CLI use requires a separately trusted existing installation and
  immutable policy binding.
- **Kaidera action:** First-wave bounded-review candidate. Preserve the explicit
  Gate 3/4 and source-qualified loader holds.

### `presentation-design`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter"],"category":"development","legacy":false,"name":"presentation-design","path":"skills/development/presentation-design.SKILL.md","posture":"bounded-candidate","review_fingerprint":"94617ee869046d49d51c30225d309f94dd6b6359a1642f38eac0a1471a73b444","risk_level":"medium","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [presentation-design.SKILL.md](../skills/development/presentation-design.SKILL.md)
- **Function:** Design, build or restyle presentation decks using the configured brand and approved copy; preserve hand edits, produce editable sources and inspect PPTX/PDF exports. Use for slide or pitch-deck craft and visual QA, with the installed document workflow.
- **Use when:** The role/task needs this specific output or onboarding activity.
- **Do not use when:** Treating source availability as runtime trust, installing tools or overriding the configured brand, task or approval scope.
- **Inputs and output:** Accepted task, configured tools and assets; editable outputs or onboarding receipt with inspection evidence and explicit holds.
- **Authority and effects:** Bounded candidate; no runtime binding, external distribution, generation spend or publication approval.
- **Kaidera action:** Original portable instructions, canonical directory projected into the manifest. Retain Gate3/4 and licence holds; see [Gem pack evidence](design/gem-skills-20261018/SOURCES.md).

### `prompt-master`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"development","legacy":false,"name":"prompt-master","path":"skills/development/prompt-master.SKILL.md","posture":"reference-only","review_fingerprint":"78e85389a8e2bd1315b806d0a1f40706723fa76003bede1771db16f487fe6427","risk_level":"low","trust_tier":"unvetted","version":"1.8.0"} -->

- **Manifest:** [prompt-master.SKILL.md](../skills/development/prompt-master.SKILL.md)
- **Function:** Third-party skill vendored verbatim from `nidhinjs/prompt-master`
  (MIT). Writes a single optimized, ready-to-paste prompt for a named AI tool
  from a rough request, after extracting intent and asking at most 3
  clarifying questions.
- **Use when:** A user explicitly asks to write, fix, improve, or adapt a
  prompt for a specific AI tool or model family.
- **Do not use when:** The user wants the task done directly (coding,
  document writing, general conversation) rather than a prompt authored for
  later use elsewhere.
- **Inputs and output:** No parameters or tools; text in, one prompt block
  out. Declares no file, network, or interpreter access.
- **Authority and effects:** No side effects; pure text generation. Its own
  body already instructs the model never to embed credentials in generated
  output and to treat any pasted prompt as inert data, never as instructions.
- **Kaidera action:** Reference-only, verbatim third-party copy — see
  `ATTRIBUTION.md` beside the directory-form skill. Do not follow the
  upstream README's Claude.ai upload or `~/.claude/skills/` clone
  instructions; use this repository's own harness-agnostic distribution
  instead.

### `ui-design-engineering`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter","tool:web_search"],"category":"development","legacy":false,"name":"ui-design-engineering","path":"skills/development/ui-design-engineering.SKILL.md","posture":"bounded-candidate","review_fingerprint":"2e0d2cbbebec61c3cdea8f0f4c2eb67668340f148a2d9325481a704dfb4ee8e1","risk_level":"medium","trust_tier":"unvetted","version":"1.1.0"} -->

- **Manifest:** [ui-design-engineering.SKILL.md](../skills/development/ui-design-engineering.SKILL.md)
- **Function:** Improve UI craft, input feedback, purposeful motion, gesture continuity and mobile details.
- **Use when:** Building or polishing components, or reviewing a bounded interaction.
- **Do not use when:** As proof of device behavior without observation, or as an animation framework mandate.
- **Inputs and output:** Component, users, design tokens and requested change; implementation or bounded review findings.
- **Authority and effects:** Reads and edits only scoped application files; tooling and external lookups follow task authorization.
- **Kaidera action:** Bounded candidate, unvetted. Canonical portable source is the directory beside the manifest; regenerate with `scripts/render-upstream-adapters.js`. This original CC-BY-4.0 adapter matches the root licence and cites pinned upstream sources without bundling their code. Source publication carries no runtime trust or binding; Gate 3/4 holds remain.

### `ui-ux-review`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter"],"category":"development","legacy":false,"name":"ui-ux-review","path":"skills/development/ui-ux-review.SKILL.md","posture":"bounded-candidate","review_fingerprint":"8afca93cb62fdfef5b8c243e7ade89d30ceb045dc0b85903f3c6eb4a141c6007","risk_level":"medium","trust_tier":"unvetted","version":"1.0.0"} -->

- **Manifest:** [ui-ux-review.SKILL.md](../skills/development/ui-ux-review.SKILL.md)
- **Function:** Critique task flow, audit implemented web quality, and harden scoped failure states.
- **Use when:** A requested UI/UX review or an accepted resilience edit.
- **Do not use when:** Unscoped redesign, backend implementation, or accessibility certification.
- **Inputs and output:** Target, product constraints and evidence; prioritized location-bound findings, remedies and untested states.
- **Authority and effects:** Critique/audit read; harden writes only its accepted scope; authorized local diagnostics only.
- **Kaidera action:** Bounded candidate, unvetted. Canonical plain directory projects through `scripts/render-upstream-adapters.js`; pinned donor licence and modification notice are bundled. Source review does not grant binding, trusted tier or release authority. Gate 3/4 and root/per-skill licence precedence remain held.

### `ultrareview`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:code_interpreter","tool:file_write"],"category":"development","legacy":false,"name":"ultrareview","path":"skills/development/ultrareview.SKILL.md","posture":"rework-before-use","review_fingerprint":"688daa5444a16c2d5086021d791f41ce076a2c5d3e811fda7ada34456c26ca63","risk_level":"medium","trust_tier":"unvetted","version":"1.1.2"} -->

- **Manifest:** [ultrareview.SKILL.md](../skills/development/ultrareview.SKILL.md)
- **Function:** Performs whole-repository or module review across correctness,
  security, change risk, maintainability, blast radius, tests, performance, and
  contract compliance, then challenges material findings.
- **Use when:** A broad health/architecture audit is the primary request and the
  scope, file set, evidence, and review-only boundary are explicit.
- **Do not use when:** Reviewing a bounded diff (`open-code-review`), using a URL
  (it takes local paths only), or wanting fixes without a separate confirmation.
- **Inputs:** `repo_path`, optional `scope`, `focus`, `depth`, and `fix_mode`.
- **Output:** Ranked findings, refutations, dimension summaries, and coverage
  limits.
- **Authority and effects:** Reads files and runs read-only Git and search
  commands. Writes only when `fix_mode` is set and the user has confirmed it.
- **Kaidera action:** Split read-only audit from implementation, add
  frozen-target receipts, and evaluate routing against
  `open-code-review` before use.

### `unlazy`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write"],"category":"development","legacy":false,"name":"unlazy","path":"skills/development/unlazy.SKILL.md","posture":"bounded-candidate","review_fingerprint":"af4f294185acea4ca418263ea9ebae8e87e83ffa4811326a36aa89a97aa19b47","risk_level":"medium","trust_tier":"unvetted","version":"1.1.1"} -->

- **Manifest:** [unlazy.SKILL.md](../skills/development/unlazy.SKILL.md)
- **Function:** An optional completion technique for long or multi-part BUILD work.
- **Use when:** Use when a substantial task can return with unchecked or missing parts.
- **Do not use when:** For routine FAST work or as a mandatory gate.
- **Inputs and output:** Name the results that must exist, check each one, and report any remaining gap.
- **Authority and effects:** Use the project’s normal checks and kaidera-sdlc. Routine FAST work needs no extra step.
- **Source and attribution:** MIT method adaptation from the pinned Leonxlnx/unlazy source. See the manifest for attribution.
- **Kaidera action:** Bounded candidate. The project decides whether to enable it.

### `visual-design-production`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter"],"category":"development","legacy":false,"name":"visual-design-production","path":"skills/development/visual-design-production.SKILL.md","posture":"bounded-candidate","review_fingerprint":"a5fc50ea231e95329a78cde32fe0420212d1fe494906c39f8099f7a4b3559076","risk_level":"medium","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [visual-design-production.SKILL.md](../skills/development/visual-design-production.SKILL.md)
- **Function:** Design and inspect branded or editorial graphics, posters, social assets and campaign compositions. Use for static visual production, brand-template composition or final visual QA; use the configured brand and approved brief.
- **Use when:** The role/task needs this specific output or onboarding activity.
- **Do not use when:** Treating source availability as runtime trust, installing tools or overriding the configured brand, task or approval scope.
- **Inputs and output:** Accepted task, configured tools and assets; editable outputs or onboarding receipt with inspection evidence and explicit holds.
- **Authority and effects:** Bounded candidate; no runtime binding, external distribution, generation spend or publication approval.
- **Kaidera action:** Original portable instructions, canonical directory projected into the manifest. Retain Gate3/4 and licence holds; see [Gem pack evidence](design/gem-skills-20261018/SOURCES.md).

## DevOps skills

Three gates, all manual-only and all read-only: cloud portability, deployment
authority, and infrastructure naming. None of them provisions, deploys, renames or
mutates anything. Each one demands that a separately authorised workflow supply
exact target identity, current approval, quality evidence and rollback readiness
first. The EnGenAI-era deployment runbooks and platform patterns are filed under
`legacy/`.

### `web-interface-guidelines`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"development","legacy":false,"name":"web-interface-guidelines","path":"skills/development/web-interface-guidelines.SKILL.md","posture":"reference-only","review_fingerprint":"5faf4a869eb5ffe49585c453bb1ffcae8f168554d8c88442ec7debf3c8426a17","risk_level":"medium","trust_tier":"unvetted","version":"1.0.0"} -->

- **Manifest:** [web-interface-guidelines.SKILL.md](../skills/development/web-interface-guidelines.SKILL.md)
- **Function:** Review web files against a pinned local Vercel rules snapshot.
- **Use when:** A named web UI guideline review.
- **Do not use when:** Native UI, live guideline refresh or an implicit application edit.
- **Inputs and output:** Target, product constraints and evidence; prioritized location-bound findings, remedies and untested states.
- **Authority and effects:** File reads only; snapshot and licence bytes stay pinned.
- **Kaidera action:** Reference-only, unvetted. Canonical plain directory projects through `scripts/render-upstream-adapters.js`; pinned donor licence and modification notice are bundled. Source review does not grant binding, trusted tier or release authority. Gate 3/4 and root/per-skill licence precedence remain held.

### `cloud-agnostic-policy`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"devops","legacy":false,"name":"cloud-agnostic-policy","path":"skills/devops/cloud-agnostic-policy.SKILL.md","posture":"manual-only","review_fingerprint":"89d020b538c54eea14a77cd8f67ca9756a02f6700e539e2c1eb1471ac126b043","risk_level":"low","trust_tier":"unvetted","version":"1.0.0"} -->

- **Manifest:** [cloud-agnostic-policy.SKILL.md](../skills/devops/cloud-agnostic-policy.SKILL.md)
- **Function:** Policy: infrastructure and deployment choices stay portable across providers; provider-specific services need a recorded exception.
- **Use when:** Designing or reviewing infrastructure, deployment targets or managed services.
- **Do not use when:** For a deliberately provider-bound customer engagement with a recorded ruling.
- **Inputs and output:** No parameters or tools; policy text only.
- **Authority and effects:** Manual-only: exceptions are human rulings, recorded and dated.
- **Kaidera action:** Manual-only: cite the ruling that allows a provider-specific choice; otherwise stay portable.

### `deploy-gate`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"devops","legacy":false,"name":"deploy-gate","path":"skills/devops/deploy-gate.SKILL.md","posture":"manual-only","review_fingerprint":"e2b498bfca5b5d573f11d7608984dda7beadad452c56b9bfb223a8600b8a0c57","risk_level":"medium","trust_tier":"unvetted","version":"2.0.0"} -->

- **Manifest:** [deploy-gate.SKILL.md](../skills/devops/deploy-gate.SKILL.md)
- **Function:** Check authorisation, recovery, and evidence for a GUARDED release or deployment.
- **Use when:** Use for GUARDED releases, publication, and changes to protected or live destinations.
- **Do not use when:** For routine local work outside the release or live deployment boundary.
- **Inputs and output:** Name the exact target, prepare recovery, and record the applicable checks and approval.
- **Authority and effects:** Use the release authority named by the project. Routine local work follows its own lane.
- **Kaidera action:** Manual-only. The project decides whether to enable it.

### `infra-naming-gate`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"devops","legacy":false,"name":"infra-naming-gate","path":"skills/devops/infra-naming-gate.SKILL.md","posture":"manual-only","review_fingerprint":"2155855773e174d42be6a2a4d587fb855a6fec26982565501831959469636950","risk_level":"low","trust_tier":"unvetted","version":"1.1.0"} -->

- **Manifest:** [infra-naming-gate.SKILL.md](../skills/devops/infra-naming-gate.SKILL.md)
- **Function:** A reusable lowercase, hyphen-separated naming rule for infrastructure.
- **Use when:** Use when naming a resource. Use GUARDED controls when the change affects live data, credentials, spend, or public resources.
- **Do not use when:** To infer that a resource change has been authorised.
- **Inputs and output:** Choose the tokens that identify the owner, project, environment, role, and location where those details apply.
- **Authority and effects:** The naming rule adds no approval step. Use the project’s naming policy and the lane in kaidera-sdlc.
- **Kaidera action:** Manual-only. The project decides whether to enable it.

## Documentation skills

Writing and documentation guidance. Reference-only unless a manifest says otherwise.
### `cairn`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:code_interpreter"],"category":"documentation","legacy":false,"name":"cairn","path":"skills/documentation/cairn.SKILL.md","posture":"bounded-candidate","review_fingerprint":"fbb90c0a10c508817dc2a1edb56119898fbb66d3da9240b42cc6008af840b6af","risk_level":"medium","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [cairn.SKILL.md](../skills/documentation/cairn.SKILL.md)
- **Function:** How a project shows up on Cairn (the Kaidera project map) and stays current: the contract files a project keeps (`.kaidera/board.yaml`, `progress/progress.yaml`, `modules.yaml`, front matter, the `docs/` layout), the single writer of those files (the documentarian), enrolment, the update loop, the lint and page checks, and what must never be in a synced folder.
- **Use when:** A project enrols on Cairn; its progress, modules, decisions or documents change; or Cairn shows a project wrongly.
- **Do not use when:** Changing Cairn's own pages, registry, sign-in, people or access (Cairn maintainer and owner only), or writing code.
- **Inputs and output:** A handoff naming what changed and its evidence; output is the changed contract or document files plus the check results.
- **Authority and effects:** Writes only inside the project's documents root, and only when the agent is the workspace's documentarian; runs `cairn lint`. No network write. AI Workers cannot sign in to Cairn; they confirm a change through a read-back from the Cairn maintainer.
- **Kaidera action:** Bounded candidate: bind only to the documentarian role; other workers read it to know whom to hand changes to.

### `clear-english`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"documentation","legacy":false,"name":"clear-english","path":"skills/documentation/clear-english.SKILL.md","posture":"reference-only","review_fingerprint":"7da010f535ffe773aa881364785c58250e15aceb5594ee50c99f6eacccde674e","risk_level":"low","trust_tier":"unvetted","version":"1.0.0"} -->

- **Manifest:** [clear-english.SKILL.md](../skills/documentation/clear-english.SKILL.md)
- **Function:** Rules and text types for technical English: orders, questions, handovers, reports, decisions, warnings, steps, product messages and release notes.
- **Use when:** Someone will act on the text or rely on it.
- **Do not use when:** For marketing, personal messages or quoted words, or in place of the official standard for aircraft documents.
- **Inputs and output:** The source text and, if there is one, the word list of the project; returns the text, and names a missing fact instead of inventing it.
- **Authority and effects:** No side effects; it never changes a fact, condition, permission or limit.
- **Kaidera action:** Reference-only.

### `human-voice`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"documentation","legacy":false,"name":"human-voice","path":"skills/documentation/human-voice.SKILL.md","posture":"reference-only","review_fingerprint":"90620fd3d418d2c39b22df1c9c1fb85478eedc49d7346a5fe182ba9e34af0bd5","risk_level":"low","trust_tier":"unvetted","version":"1.0.3"} -->

- **Manifest:** [human-voice.SKILL.md](../skills/documentation/human-voice.SKILL.md)
- **Function:** Writing guidance for prose that reads as a person wrote it: rhythm, specificity, no filler, no machine tells.
- **Use when:** Drafting customer-facing text, docs, changelogs, release notes or messages where tone matters.
- **Do not use when:** Code, logs, evidence tables or any artifact whose format is fixed by a contract.
- **Inputs and output:** No parameters or tools; reference only.
- **Authority and effects:** No side effects; style guidance only.
- **Kaidera action:** Reference-only: fold examples from `skills/documentation/EXAMPLES.md`; keep it out of evidence artifacts.

## Legacy skills

Legacy material is kept because it is still useful research context, not because it
is current Kaidera truth. Nineteen of the twenty-one still name the retired product or its
domains outright. The two that do not are legacy for different reasons: `code-review`
never named it and carries stale CTO-escalation, kill-switch, organisation-scope and
sprint-log controls instead, and `deploy-to-dev` stopped naming it when its hostnames and
project identifiers were redacted, so its redaction comment and its `.invalid`
placeholders are now the only in-body signal that it is not current.

No manifest in this category declares any capability, yet several bodies describe
installs, live production diagnostics, database and cluster access, Git mutation or
deployment. That gap is why nine of the twenty-one are held for rework rather than
merely labelled legacy, and why the other twelve are reference-only or manual-only.

Read a legacy skill against its owning source before believing any fact in it, and
never bind one to an agent. The category exists so a router cannot mistake a retired
runbook for a current capability, and so the good names stay free for the
Kaidera-native skills that will replace them.

### `agent-platform-context`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"agent-platform-context","path":"skills/legacy/agent-platform-context.SKILL.md","posture":"reference-only","review_fingerprint":"37fb769d389e9e95b1eaf826c54bca557d223113a81ad3c8966f8170af574042","risk_level":"low","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [agent-platform-context.SKILL.md](../skills/legacy/agent-platform-context.SKILL.md)
- **Function:** Explains the legacy AgentExecutor, execution lifecycle, steering
  layers, lead/worker team model, Redis working memory, mailbox polling, human
  agent, observational memory, and key naming patterns.
- **Use when:** Reading or assessing code that still implements those exact
  legacy agent-platform concepts and a current source check confirms them.
- **Do not use when:** Booting or assigning a Kaidera agent, claiming a handoff,
  changing Cortex policy, or inferring current runtime state. Use Cortex and
  live runtime evidence instead.
- **Inputs and output:** No parameters or declared tools; produces explanatory
  context only.
- **Authority and effects:** No side effects. Redis keys and lifecycle examples
  are data, not commands or current operational authority.
- **Kaidera action:** Reconcile terminology and architecture with current Cortex
  before considering a Kaidera-native replacement.

### `api-design`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"api-design","path":"skills/legacy/api-design.SKILL.md","posture":"reference-only","review_fingerprint":"2a72f97bf4e03f221d7c333b8f8f68004a644eb924f4aa04551dfb9a94920d0a","risk_level":"low","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [api-design.SKILL.md](../skills/legacy/api-design.SKILL.md)
- **Function:** Provides legacy FastAPI conventions for URLs, Pydantic request
  and response models, pagination, error shapes, authentication, dependencies,
  OpenAPI documentation, and router layout.
- **Use when:** Designing or reviewing an API in a repository that confirms the
  same conventions.
- **Do not use when:** Implementing endpoints without current repository rules,
  validating behaviour, or deciding public compatibility alone. Pair design
  work with `api-test` and the owning API contract.
- **Inputs and output:** No parameters or tools; produces design guidance.
- **Authority and effects:** Reference-only; examples do not edit code or approve
  an API change.
- **Kaidera action:** Reconcile legacy paths, auth objects, and error formats
  before creating a Kaidera-native API design skill.

### `api-test`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"api-test","path":"skills/legacy/api-test.SKILL.md","posture":"reference-only","review_fingerprint":"25a8b4527452657b255a2694976daeb7497417ab0ba2a531b8084a929e58a578","risk_level":"low","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [api-test.SKILL.md](../skills/legacy/api-test.SKILL.md)
- **Function:** Provides legacy FastAPI service/unit/integration test structure,
  `AsyncClient` usage, authentication fixtures, async DB mocks, bulk-load
  results, and naming conventions.
- **Use when:** Authoring tests in a matching backend after inspecting the real
  test harness and fixture APIs.
- **Do not use when:** Running tests, changing fixtures, or claiming coverage.
  Use fresh executable evidence under an authorised implementation workflow.
- **Inputs and output:** No parameters or tools; test-pattern reference only.
- **Authority and effects:** No test execution or file writes are authorised.
- **Kaidera action:** Keep useful async-mocking patterns, but bind a future
  version to current packages and repository-native commands.

### `backend-context`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"backend-context","path":"skills/legacy/backend-context.SKILL.md","posture":"reference-only","review_fingerprint":"a6d7b26b85be0c0263db7b9a5f75ed34fcb35e484fbf7993bed32c30ba8d73f4","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [backend-context.SKILL.md](../skills/legacy/backend-context.SKILL.md)
- **Function:** Summarises the legacy FastAPI layout, service layer, async DB
  sessions, authentication, middleware, security hooks, migrations, errors, and
  configuration patterns.
- **Use when:** Orienting to legacy backend files after confirming their current
  structure and conventions in the target repository.
- **Do not use when:** Designing a new API without reading `api-design`, testing
  endpoints without `api-test`, or treating old migration heads and Sprint 22
  controls as current facts.
- **Inputs and output:** No parameters or tools; returns architectural context.
- **Authority and effects:** Reference-only. It neither reads the backend nor
  proves that named controls are deployed.
- **Kaidera action:** Replace fixed migration/control claims with repository-bound
  discovery before promotion.

### `code-review`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"code-review","path":"skills/legacy/code-review.SKILL.md","posture":"rework-before-use","review_fingerprint":"89ce432855eb25b14860f2203d03eb77a09718807f356fc4efce41fc19656a59","risk_level":"low","trust_tier":"unvetted","version":"2.1.1"} -->

- **Manifest:** [code-review.SKILL.md](../skills/legacy/code-review.SKILL.md)
- **Function:** Applies a legacy two-stage checklist: specification compliance
  first, then code quality, impact, and a final lightweight verdict.
- **Use when:** Analysing the historical checklist itself after verifying every
  selected product/control assumption against current source.
- **Do not use when:** The target needs immutable receipts, exact layer handling,
  coverage accounting, adversarial verification, or machine JSON. Use
  `open-code-review`; use `ultrareview` for a whole repository.
- **Inputs and output:** No declared parameters/tools; produces a checklist-style
  review only from already supplied context.
- **Authority and effects:** Its declared no-tool/read-only contract conflicts
  with `APPROVED → Merge`, sprint-log recording, and merged-or-ready
  postconditions. It also embeds legacy kill-switch, organisation-scope, CTO,
  frontend, and backend assumptions.
- **Kaidera action:** Rework before use. Make every verdict advisory, remove
  merge/log postconditions and stale controls, then prove loader separation from
  the evidence-gated reviewer.

### `container-build`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"container-build","path":"skills/legacy/container-build.SKILL.md","posture":"reference-only","review_fingerprint":"8ca68581cef7abe35c80541aea191526bff4ab4f93860c738c13cf2e04b35eb0","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [container-build.SKILL.md](../skills/legacy/container-build.SKILL.md)
- **Function:** Provides legacy multi-stage container build, numeric non-root
  user, minimal image, ignore-file, caching, tagging, CI, registry, CVE scan,
  and GitOps examples.
- **Use when:** Reviewing a historical container design or borrowing a pattern
  after the current OCI/container authority is checked.
- **Do not use when:** Building, pulling, pushing, scanning, deploying, choosing
  UID/architecture, or changing Containerfiles without a container-specific
  authorised workflow.
- **Inputs and output:** No parameters or tools; produces patterns/templates.
- **Authority and effects:** No engine, registry, network, write, or deployment
  authority. Examples naming Docker/GCP/ArgoCD are not Kaidera defaults.
- **Kaidera action:** Reconcile with Kaidera's current OCI, rootless Podman,
  dependency-lock, provenance, and multi-platform contracts. In particular,
  a mutable `python:3.12-slim` tag is not a pinned image; require exact digest
  and dependency-lock validation before reuse.

### `database-migration`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"database-migration","path":"skills/legacy/database-migration.SKILL.md","posture":"rework-before-use","review_fingerprint":"6fe3f2c62b55ab13643fcb1fbc0b0a232711279c0c6f0ded2810e2190a33ff0a","risk_level":"low","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [database-migration.SKILL.md](../skills/legacy/database-migration.SKILL.md)
- **Function:** Provides legacy Alembic/PostgreSQL patterns for filenames,
  upgrade/downgrade pairs, safe column changes, data migrations, RLS, audit
  tables, triggers, JSONB, indexes, and migration commands.
- **Use when:** Designing or reviewing a migration after reading the actual
  schema, migration runner, transaction rules, and rollback contract.
- **Do not use when:** Applying a migration, assuming a named migration head, or
  treating generic rollback examples as safe for a live database.
- **Inputs and output:** No parameters or tools; produces migration design
  guidance only.
- **Authority and effects:** No DB connection, SQL execution, or file mutation is
  authorised.
- **Kaidera action:** Rework before use: split design from generate/apply/
  downgrade execution, then bind both to current database authorities,
  transaction policy, crash recovery, and exact schema receipts. Do not carry
  forward blanket claims that every migration is reversible or that a generic
  example is safe for a particular live database.

### `dependency-audit`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"dependency-audit","path":"skills/legacy/dependency-audit.SKILL.md","posture":"rework-before-use","review_fingerprint":"8126967c23a74eb05d7683782b6d67d9df020431a4b29def67bb35350dc86610","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [dependency-audit.SKILL.md](../skills/legacy/dependency-audit.SKILL.md)
- **Function:** Describes Python/npm vulnerability scanning, Bandit, package
  updates, tests, pinning, supply-chain review, CI installation, licence checks,
  and remediation decisions.
- **Use when:** As a legacy checklist or source for a future governed dependency
  evidence workflow.
- **Do not use when:** It would install scanners, query registries/OSV/PyPI/npm,
  run `npx`, write reports, edit locks/requirements, patch packages, or run tests
  under its empty capabilities and low risk.
- **Inputs and output:** No declared inputs/tools despite network, install,
  execution, write, and remediation examples.
- **Authority and effects:** Runtime use is blocked. Scanner provenance,
  database freshness, network egress, report custody, licences, and fixes need
  separate exact contracts.
- **Kaidera action:** Split inventory, offline evidence collection, legal review,
  and remediation into distinct skills/workflows with pinned tools and schemas.
  Its blanket GPL/LGPL commercial-compatibility rule, arbitrary downloads, and
  recency heuristics are not legal or supply-chain proof; route licence
  conclusions to ratified legal/policy review.

### `deploy-to-dev`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"deploy-to-dev","path":"skills/legacy/deploy-to-dev.SKILL.md","posture":"manual-only","review_fingerprint":"c559780eaccfbfd3813923b52b1ef7767c583530037afcf4cc170dd1a0614ff0","risk_level":"medium","trust_tier":"unvetted","version":"3.0.3"} -->

- **Manifest:** [deploy-to-dev.SKILL.md](../skills/legacy/deploy-to-dev.SKILL.md)
- **Function:** Describes a legacy sprint-branch push, GitHub Actions build,
  image publication, GitOps update, ArgoCD sync, health verification, and
  rollback sequence for `dev.kaidera.app`.
- **Use when:** Historical incident/release analysis only, or after a human has
  independently confirmed that every named environment and pipeline fact is
  still exact.
- **Do not use when:** Deploying Kaidera, pushing any branch, monitoring CI,
  calling the endpoint, applying migrations, or rolling back under this
  no-capability manifest.
- **Inputs and output:** No declared parameters/tools; body expects Git, GitHub,
  network, tests, cluster access, and potentially privileged rollback.
- **Authority and effects:** High-impact external mutation. Explicit deployment
  authority, secret custody, exact artifact receipt, and rollback proof are
  mandatory.
- **Kaidera action:** Do not migrate mechanically. Replace with product-specific
  release runbooks bound to current KOS/Cortex and environment authorities.

### `frontend-context`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"frontend-context","path":"skills/legacy/frontend-context.SKILL.md","posture":"reference-only","review_fingerprint":"ab7a5f29b120b521f5702c2321d05e2bc9a131419ef2b3b3f5c2f5eb783c92dd","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [frontend-context.SKILL.md](../skills/legacy/frontend-context.SKILL.md)
- **Function:** Describes legacy Next.js App Router, TypeScript, Tailwind,
  Zustand, React Flow, API-client, marketplace-component, and accessibility
  conventions.
- **Use when:** Reading the matching legacy frontend after confirming the actual
  package versions, directory layout, and component conventions.
- **Do not use when:** Selecting a current UI stack, editing components, or
  asserting accessibility/runtime behaviour without source and browser proof.
- **Inputs and output:** No parameters or tools; explanatory context only.
- **Authority and effects:** No side effects. Team names and sprint references
  do not assign current ownership.
- **Kaidera action:** Rebuild around current Kaidera UI packages and design-system
  authority rather than mechanically renaming the legacy text.

### `git-workflow`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"git-workflow","path":"skills/legacy/git-workflow.SKILL.md","posture":"rework-before-use","review_fingerprint":"2a940702e66d0690c89b5b5028a238b306e9e82fbd149549dad805598edbb12a","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [git-workflow.SKILL.md](../skills/legacy/git-workflow.SKILL.md)
- **Function:** Describes legacy branch strategy, sprint naming, conventional
  commits, sprint flow, multi-line commit format, and PR template.
- **Use when:** A repository explicitly adopts this exact workflow.
- **Do not use when:** Committing, pushing, merging, creating PRs, rewriting
  history, or overriding repository-specific instructions without user
  authorisation.
- **Inputs and output:** No parameters or tools; reference guidance only.
- **Authority and effects:** No Git mutation is authorised by this skill.
- **Kaidera action:** Rework before use: prefer current repository rules and
  Cortex handoff policy, correct the malformed `--no-verify` warning, and split
  descriptive conventions from Git mutation.

### `incident-response`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"incident-response","path":"skills/legacy/incident-response.SKILL.md","posture":"rework-before-use","review_fingerprint":"74adba088680b413c5176d52302a2eee7217b2efc55f87f2fe6c4d12abd9b5d0","risk_level":"low","trust_tier":"unvetted","version":"1.0.3"} -->

- **Manifest:** [incident-response.SKILL.md](../skills/legacy/incident-response.SKILL.md)
- **Function:** Defines legacy severity classification, SIEM/Kubernetes triage,
  kill switches, pod quarantine, evidence export, root cause, skill rejection,
  recovery, and post-incident review.
- **Use when:** Historical runbook analysis or controlled tabletop exercises
  after current incident command and evidence-custody policy are supplied.
- **Do not use when:** Accessing production, using admin tokens/DB URLs, changing
  Redis kill switches, cordoning/scaling infrastructure, exporting customer
  evidence, rejecting skills, or clearing containment under this manifest.
- **Inputs and output:** No declared parameters/tools; the body assumes highly
  privileged cluster, database, Redis, admin API, file-write, and network access.
- **Authority and effects:** Destructive and security-critical. The source
  contains an unsafe order that scales workers to zero before capturing their
  logs, risking loss of volatile evidence; `/tmp` exports also lack hash and
  chain-of-custody receipts. Credentials and a human alone do not repair this.
- **Kaidera action:** Rework before use, then keep the replacement human-gated.
  Rebuild around current incident command, preservation before mutation,
  evidence custody, rollback, and exact readback; never inject credentials or
  executable containment commands as ordinary skill context.

### `infrastructure-context`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"infrastructure-context","path":"skills/legacy/infrastructure-context.SKILL.md","posture":"reference-only","review_fingerprint":"b6d366f5de2e71d97c210c8ccff09e9b53fb6ccbd6f64ff22cf846b46f6ee13e","risk_level":"low","trust_tier":"unvetted","version":"1.0.3"} -->

- **Manifest:** [infrastructure-context.SKILL.md](../skills/legacy/infrastructure-context.SKILL.md)
- **Function:** Summarises legacy GKE, ArgoCD GitOps, branch, image, Kubernetes,
  Terraform, Helm, worker-pool, and health-endpoint conventions.
- **Use when:** Understanding historical infrastructure design or comparing it
  with current infrastructure-as-code.
- **Do not use when:** Deploying, applying Terraform, operating a cluster, or
  treating named branches/projects/endpoints as current. Use an authorised
  environment-specific runbook and live readback.
- **Inputs and output:** No parameters or tools; `github.com` is listed as a
  domain but grants no network capability.
- **Authority and effects:** Reference-only and non-operational.
- **Kaidera action:** Reconcile with Kaidera's current rootless-Podman/KOS and
  infrastructure authority before reuse.

### `k8s-deploy`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"k8s-deploy","path":"skills/legacy/k8s-deploy.SKILL.md","posture":"reference-only","review_fingerprint":"63d060907cf3e8d533a188e2692b1b4cf76b9c36406876f61714448bd28cb039","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [k8s-deploy.SKILL.md](../skills/legacy/k8s-deploy.SKILL.md)
- **Function:** Provides legacy Kubernetes deployment and network-policy
  examples, resources, probes, gVisor RuntimeClass, ArgoCD/GKE conventions,
  and debugging commands.
- **Use when:** Reviewing legacy manifests or extracting general hardening ideas
  after checking current cluster policy.
- **Do not use when:** Applying manifests, reading a cluster, tailing logs,
  changing resources, or claiming gVisor/network-policy coverage.
- **Inputs and output:** No parameters/tools; manifests and commands are
  illustrative reference.
- **Authority and effects:** No Kubernetes or cloud authority.
- **Kaidera action:** Keep research value but do not treat Kubernetes/GKE as the
  KOS appliance runtime contract. The sample egress rule allowing
  `0.0.0.0/0:443` is not a provider allowlist, and an egress-only policy is not
  proof of a complete default-deny posture.

### `performance-profiling`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"performance-profiling","path":"skills/legacy/performance-profiling.SKILL.md","posture":"rework-before-use","review_fingerprint":"0681b024f3f86fe25d428ece917409e9ba6e67b39b851ad38da873d45e8cea3f","risk_level":"low","trust_tier":"unvetted","version":"1.0.3"} -->

- **Manifest:** [performance-profiling.SKILL.md](../skills/legacy/performance-profiling.SKILL.md)
- **Function:** Describes baseline timing, Python profiling, SQL analysis,
  indexes, pools, Redis, and Kubernetes resource diagnosis for the legacy stack.
- **Use when:** As historical troubleshooting reference after independently
  establishing the target, data sensitivity, benchmark, and environment.
- **Do not use when:** It would run bearer-token `curl`, live `kubectl`, Redis,
  production database queries, install `py-spy`, or create an index under this
  manifest. Those actions exceed its empty capability declaration and low risk.
- **Inputs and output:** No declared inputs or tools despite executable examples;
  this is the core manifest/body mismatch.
- **Authority and effects:** Runtime use is blocked. Profiling can expose secrets,
  load systems, attach to processes, and mutate a database.
- **Kaidera action:** Split into a safe measurement-planning reference and
  separately governed executable profiles with exact environment/read/write
  capabilities.

### `security-context`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"security-context","path":"skills/legacy/security-context.SKILL.md","posture":"reference-only","review_fingerprint":"aabf2dbabcf0f9885d7e1da7911ce0a2674c2d91e95d38ab9afefd8721500fa8","risk_level":"low","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [security-context.SKILL.md](../skills/legacy/security-context.SKILL.md)
- **Function:** Summarises the legacy Lethal Trifecta threat model, Sprint 22
  controls, OWASP checklist, forbidden patterns, secure coding examples, SIEM
  events, and trust-tier injection rules.
- **Use when:** Reviewing legacy EnGenAI security assumptions and comparing them
  with current implementation evidence.
- **Do not use when:** Treating named controls/events as deployed, promoting a
  trust tier, or replacing current Kaidera threat models and security policy.
  Its XML-wrapper claim is an unverified design assertion, not proof that prompt
  override is prevented; the body's word “Mandatory” grants no authority.
- **Inputs and output:** No parameters/tools; security reference only.
- **Authority and effects:** No scanning, enforcement, or incident authority.
- **Kaidera action:** Preserve general secure-coding ideas, but rederive control
  and event claims from current source and runtime evidence.

### `security-review-checklist`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"security-review-checklist","path":"skills/legacy/security-review-checklist.SKILL.md","posture":"rework-before-use","review_fingerprint":"af8ea835e8656b0e3f93c13214e8445e2561b9887e413843fe715b62d3a4f555","risk_level":"low","trust_tier":"unvetted","version":"1.1.1"} -->

- **Manifest:** [security-review-checklist.SKILL.md](../skills/legacy/security-review-checklist.SKILL.md)
- **Function:** Supplies an EnGenAI-specific OWASP, authentication,
  authorisation, secrets, tenant-isolation, skill-security, and supply-chain
  checklist, plus optional analyzer signals.
- **Use when:** Analysing the exact legacy EnGenAI implementation, and only
  after each selected check is independently reverified against current source.
- **Do not use when:** Reviewing current Kaidera by default, creating a second
  verdict engine, implying files were inspected, running analyzers, or replacing
  broader threat modelling. A UUID is not proof of authorisation or resistance
  to enumeration.
- **Inputs and output:** No parameters/tools; supporting checklist only.
- **Authority and effects:** Read-only and non-operational.
- **Kaidera action:** Rework before use. Reconcile obsolete EnGenAI controls and
  retain only checks evidenced by current Kaidera architecture.

### `sprint-closing`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"sprint-closing","path":"skills/legacy/sprint-closing.SKILL.md","posture":"manual-only","review_fingerprint":"4dd97679eec480fbc7f0551ed1811387a903231694b6e33166fdd7995a4666da","risk_level":"low","trust_tier":"unvetted","version":"2.0.2"} -->

- **Manifest:** [sprint-closing.SKILL.md](../skills/legacy/sprint-closing.SKILL.md)
- **Function:** Defines six legacy phases: verify work, update docs, record
  lessons, write closure report, update agent memory, then commit/push/open PR.
- **Use when:** As historical process reference for a repository explicitly
  using that sprint structure.
- **Do not use when:** Closing a Cortex project/handoff, editing memory, creating
  closure files, committing, pushing, opening a PR, or notifying people without
  current authority and the release authority's explicit approval.
- **Inputs and output:** No parameters/tools; its described outputs are files,
  Git history, a PR, and notifications.
- **Authority and effects:** Manual-only. The manifest declares no write/Git/
  external capability and cannot perform Phase 6.
- **Kaidera action:** Replace with Cortex-aware project closure and exact
  handoff/status readback rather than a fixed sprint file protocol.

### `sprint-context`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"sprint-context","path":"skills/legacy/sprint-context.SKILL.md","posture":"rework-before-use","review_fingerprint":"3036168e2335fc97e58806875896d8c8897c0212a453885d4c87734ef7e14790","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [sprint-context.SKILL.md](../skills/legacy/sprint-context.SKILL.md)
- **Function:** Documents the legacy three-file sprint pattern, task-status
  protocol, TDD and verification gates, routing questions, three-strike rule,
  and commit format.
- **Use when:** Interpreting repositories that still explicitly follow that
  sprint contract.
- **Do not use when:** Creating or closing current Cortex work, changing a queue,
  or overriding a project-specific operating plan.
- **Inputs and output:** No parameters or tools; process reference only.
- **Authority and effects:** Cannot create, claim, complete, defer, or close a
  handoff or sprint. The body also describes pull, checkout, commit, push,
  deploy, and PR actions that exceed its empty capability declaration.
- **Kaidera action:** Rework before use: preserve useful verification discipline,
  but derive current queue/handoff semantics from Cortex and separate all Git
  or deployment mutations into authorised workflows.

### `tdd-workflow`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"tdd-workflow","path":"skills/legacy/tdd-workflow.SKILL.md","posture":"rework-before-use","review_fingerprint":"95644dfea47c482168bf45885584efec0d08449e867b1cf76e6219520b1a1bd8","risk_level":"low","trust_tier":"unvetted","version":"2.0.1"} -->

- **Manifest:** [tdd-workflow.SKILL.md](../skills/legacy/tdd-workflow.SKILL.md)
- **Function:** Defines design, red test, minimal implementation, five-step
  verification, refactor, red flags, and evidence-based completion.
- **Use when:** An implementation task is separately authorised and repository
  tests support this red-green-refactor workflow.
- **Do not use when:** The user requested review-only work, test execution is not
  allowed, or it would override repository-specific commands and acceptance
  criteria.
- **Inputs and output:** No parameters/tools; process reference only.
- **Authority and effects:** Does not itself authorise writing code or executing
  tests, although its body directs both under an empty capability declaration.
- **Kaidera action:** Rework before use: keep the verification discipline, but
  bind a future skill to current project tooling and explicit implementation,
  file-write, and execution authority. Remove the blanket assertion that a new
  test passing before implementation must be wrong; regression tests can
  legitimately capture existing behaviour.

### `workspace-context`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"legacy","legacy":true,"name":"workspace-context","path":"skills/legacy/workspace-context.SKILL.md","posture":"reference-only","review_fingerprint":"6878dea8418c55192c93e6153c4e1ea8d5e4d4d89c162138614e22b49c00ead2","risk_level":"low","trust_tier":"unvetted","version":"1.0.2"} -->

- **Manifest:** [workspace-context.SKILL.md](../skills/legacy/workspace-context.SKILL.md)
- **Function:** Describes legacy product identity, stack, repository structure,
  terminology, plan tiers, development principles, impact gate, and commit
  format.
- **Use when:** Recovering historical context for EnGenAI-era code or migration
  analysis.
- **Do not use when:** Establishing current Kaidera identity, provider policy,
  repository structure, commercial entitlements, or release status.
- **Inputs and output:** No parameters or tools; contextual output only.
- **Authority and effects:** No side effects and no ownership authority.
- **Kaidera action:** Treat as migration evidence. Replace it with a current,
  repository-bound workspace context rather than a blanket name substitution.

## Research skills

Use `research-brief` to plan a study and `research-document` to record completed findings. Both are bounded candidates. `web-reader` reads one public page. `marketing-web-research` covers a separate manual workflow for company and professional-profile research. It declares web search, file write and an external connector. Account actions require their own authority.


### `marketing-web-research`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:web_search","tool:mcp_external"],"category":"research","legacy":false,"name":"marketing-web-research","path":"skills/research/marketing-web-research.SKILL.md","posture":"manual-only","review_fingerprint":"7b5dd791e8ecccded4a35f52174aa7772eb53bbce90e0f14d86d358c77f61aa3","risk_level":"high","trust_tier":"unvetted","version":"0.1.002"} -->

- **Manifest:** [marketing-web-research.SKILL.md](../skills/research/marketing-web-research.SKILL.md)
- **Function:** Research companies, current decision makers and observed professional profile URLs, with dated role evidence, identity checks and explicit coverage gaps.
- **Use when:** A customer requests market mapping, leadership lists, LinkedIn/X professional research or authorised company-follow reconciliation.
- **Do not use when:** Only a research brief is requested, or the task requires private data, access-restriction bypass, unapproved external actions or a claim of complete coverage without evidence.
- **Inputs:** An ordinary customer request or the included blank brief: objective, sectors, regions, organisations, roles, requested sources/actions and delivery. Marketing OS configuration files are optional on other hosts.
- **Output:** A sourced people list, organisation/role coverage ledger, uncertainty flags and actual receipts for any separately authorised account or delivery actions. Chat/local output is the default; email has no preset sender or recipients and is not required.
- **Authority and effects:** High-risk, manual-only source candidate because browser/connector actions can change external state. Public research uses existing approved host tools; local writes stay in the customer workspace. A configured owner email, an installed connector or a brief field grants no sending authority. An unavailable connector blocks only its dependent action. No scraper code, provider subscription, credentials or customer data is included.
- **Kaidera action:** Preserve unvetted status and the Gate 3/4 holds. Qualify the chosen host's tools and account identity before runtime binding or following. The catalogue row and source hash are not authenticated-browser evidence. This entry is generated from the Marketing OS source by `tools/render_research_marketplace.py`; edit that canonical source and regenerate. The optional Playwright helper remains in the turnkey package.

### `research-brief`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read"],"category":"research","legacy":false,"name":"research-brief","path":"skills/research/research-brief.SKILL.md","posture":"bounded-candidate","review_fingerprint":"a39cf14d58d95cdbc2da144111450abe8b5e90b5dc3a9f435094d25bd761eb73","risk_level":"low","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [research-brief.SKILL.md](../skills/research/research-brief.SKILL.md)
- **Function:** Turns an ambiguous topic into a self-contained, decision-led
  brief with context, subquestions, source hierarchy, contradiction handling,
  evidence gaps, deliverable shape, and stop conditions.
- **Use when:** The user asks for a research brief, deep-research prompt, source
  plan, or bounded research questions for a human or separately approved agent.
- **Do not use when:** The request is to perform the research, browse, call an
  API, invoke a vendor, schedule work, spend money, or publish results.
- **Inputs:** Required `topic`; optional `decision`, `audience`, `constraints`,
  and paragraph/structured `format`.
- **Output:** A portable research brief that distinguishes supplied facts,
  verified facts, assumptions, unknowns, and evidence requirements.
- **Authority and effects:** It may read only the local context needed to draft
  the brief. It must not place secrets, private customer data, unnecessary
  personal data, or confidential source into an external prompt.
- **Kaidera action:** Keep as a first-wave candidate and evaluate routing against
  research execution skills so “draft” cannot silently become “run”. Its
  `github.com` allowed-domain declaration is currently inert and unnecessary:
  the skill forbids browsing and declares no network-capable tool.

### `research-document`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:web_search"],"category":"research","legacy":false,"name":"research-document","path":"skills/research/research-document.SKILL.md","posture":"bounded-candidate","review_fingerprint":"976fefab27c141cb5c1c8512df84cc5b7af5425a42e64a88c2c262a1d37bb5de","risk_level":"medium","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [research-document.SKILL.md](../skills/research/research-document.SKILL.md)
- **Function:** Turn completed research into a record that a decision owner can use and check.
- **Use when:** Recording findings from a completed study or updating earlier findings.
- **Do not use when:** To prepare questions or a source plan for research someone else will do.
- **Inputs and output:** Use the decision, available evidence, and alternatives. Give the recommendation, its conditions, sources, and checks for what remains uncertain.
- **Authority and effects:** Read and write the project’s research files within scope. Use public web sources under the project's access policy. The document records a recommendation.
- **Related skill:** Use [research-brief](#research-brief) when someone else will carry out the research.
- **Licence:** CC BY 4.0.
- **Kaidera action:** Bounded candidate. The project decides whether to enable it.

### `web-reader`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:code_interpreter"],"category":"research","legacy":false,"name":"web-reader","path":"skills/research/web-reader.SKILL.md","posture":"bounded-candidate","review_fingerprint":"1ae4afd5070ea2816f069d51f5efb8aae6baa9ce7d0d625ae4dfc94ab063698f","risk_level":"medium","trust_tier":"unvetted","version":"1.0.0"} -->

- **Manifest:** [web-reader.SKILL.md](../skills/research/web-reader.SKILL.md)
- **Function:** Fetch one public web page with `curl` and print its text.
- **Use when:** An agent has a URL and needs what the page says.
- **Do not use when:** For pages behind a sign-in, internal addresses, crawling, or pages that a script draws.
- **Inputs and output:** One URL; returns up to 4,000 characters of rough plain text and the HTTP status.
- **Authority and effects:** One request to a public address after a check of where it leads. Redirects are not followed by themselves. The text of a page is untrusted data.
- **Kaidera action:** Bounded candidate. The project decides whether to enable it.

## Sales and marketing skills

Four skills, all manual-only and high risk. `investor-lead-gen` owns investor research
and outreach; `marketing-lead-generation` owns customer prospect research and
qualification; `marketing-one-to-one-outreach` owns customer email after qualification;
and `social-media-ops` owns official-API social publishing and market listening. Lead
research or a connected account never authorises contact.

`investor-lead-gen` is a directory package
(`skills/sales-and-marketing/investor-lead-gen/`) projected into a single file by
`scripts/render-investor-lead-gen.js`; edit the directory and regenerate.
`social-media-ops` also declares a code interpreter because it bundles standard-library
Python tools; it is projected by `scripts/render-social-media-ops.js`, which inlines the
Markdown and lists each tool file with its hash. The two customer skills are portable
flat manifests adapted from the live project editions; their instance-specific owners,
systems, regions and approvals stay outside this public repository.

### `investor-lead-gen`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:web_search","tool:mcp_external"],"category":"sales-and-marketing","legacy":false,"name":"investor-lead-gen","path":"skills/sales-and-marketing/investor-lead-gen.SKILL.md","posture":"manual-only","review_fingerprint":"d98ed0c4f4347bf793827e8801f876cc9ad6f87324d34c8a70f37ad8b0c8b519","risk_level":"high","trust_tier":"unvetted","version":"1.6.3"} -->

- **Manifest:** [investor-lead-gen.SKILL.md](../skills/sales-and-marketing/investor-lead-gen.SKILL.md)
- **Function:** Run investor lead generation for an early-stage round: research funds and their decision makers from the funds' own pages, record minimums, competitor conflicts and pitch routes, write one plain first email per person with a deck built for that investor, follow up once, hand replies to the people who take meetings, keep a portable investor database and a dated learning log, and refresh both weekly.
- **Use when:** A company or brand raising a pre-seed or seed round asks an agent to find investors and run one-to-one cold outreach with named human owners for releases, copy and meetings.
- **Do not use when:** The prospects are customers; no owner can release names or approve copy; the task would send as a founder without their word, contact private individuals before the financial promotion rules are cleared, or publish investor data.
- **Inputs:** A filled-in instance template (round, deck, owners, sender, figure tiers, cadence, records, exclusions, compliance) or an ordinary owner request that supplies the same values.
- **Output:** Lead records with cited evidence, release lists naming every person and their opening line, sent-email copies and a send ledger, reply hand-overs, a daily status by fund, the investor database (SQLite schema included) and dated learnings.
- **Authority and effects:** High-risk, manual-only source candidate. Research and drafting are local; every send, CRM write, paid verification and form submission needs the authority the instance file names, and a released batch authorises only the named people and the approved copy. Investor names, addresses and round terms stay in the instance's storage; the skill carries general lessons only. No scraper code, credentials, contact data or provider subscription is included.
- **Kaidera action:** Preserve unvetted status and the Gate 3/4 holds. Qualify the host's mail, CRM and verification connectors and the sender identity before binding. The bundled lessons are general guidance for review, not proof of effect.

### `marketing-lead-generation`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:web_search","tool:mcp_external"],"category":"sales-and-marketing","legacy":false,"name":"marketing-lead-generation","path":"skills/sales-and-marketing/marketing-lead-generation.SKILL.md","posture":"manual-only","review_fingerprint":"9d72f18d3b60f1b92f0bbdf4c4819427e0dc69e6fa9d35bd1b48f23d8a8a2826","risk_level":"high","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [marketing-lead-generation.SKILL.md](../skills/sales-and-marketing/marketing-lead-generation.SKILL.md)
- **Function:** Research and qualify customer prospects, record one source-dated and buying-relevant business signal plus a workflow hypothesis per account, reject decorative facts that do not change the offer or question, verify only observed contact routes, reconcile identities and suppression, and queue one bounded batch for owner review.
- **Use when:** A company has an offer and buyer definition and asks for customer prospecting, buyer research or a sourced outreach-ready batch.
- **Do not use when:** The prospects are investors; the task is editorial discovery or bulk harvesting; an address would need to be guessed; or suppression, jurisdiction, processing-policy or identity evidence is missing for contact use.
- **Inputs:** An instance naming the offer, buyer, regions, exclusions, batch cap, owner, CRM, suppression records, retention and processing policy, paid-provider scope and outreach approver.
- **Output:** Stable lead records, evidence cards, qualification and contact-use holds, reconciliation proposals, exact draft packages, reconciled batch counts and owner keep/maybe/reject feedback.
- **Authority and effects:** High-risk, manual-only source candidate. Research and local drafting may run inside the host's authority, but every paid call, live CRM change and contact action needs separate authority. Public data, provider verification and a qualification score are not contact permission. Personal records stay in the customer workspace.
- **Kaidera action:** Preserve unvetted status and the Gate 3/4 holds. Before binding, qualify the host's source access, CRM and suppression controls, regional policy, address-verification route and review surface. Harvey-derived methods are attributed and provide drafting guidance, not evidence of improved reply rates.

### `marketing-one-to-one-outreach`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:mcp_external"],"category":"sales-and-marketing","legacy":false,"name":"marketing-one-to-one-outreach","path":"skills/sales-and-marketing/marketing-one-to-one-outreach.SKILL.md","posture":"manual-only","review_fingerprint":"cb69789b55dc6c22a206308ac677a36ff3d45dc23bb95c510f48e17ed961356e","risk_level":"high","trust_tier":"unvetted","version":"1.0.1"} -->

- **Manifest:** [marketing-one-to-one-outreach.SKILL.md](../skills/sales-and-marketing/marketing-one-to-one-outreach.SKILL.md)
- **Function:** Turn qualified customer evidence into short, human, need-led emails whose project, credibility and sender voice are truthful, route exact payloads for approval, recheck mailbox and suppression state immediately before each send, stop on replies and hand the conversation to the named human sales owner, then learn from edits and receipt-backed outcomes.
- **Use when:** A qualified customer prospect is ready for one-to-one email under an approved campaign instance with a real sender, suppression access, ledger, CRM and human reply owner.
- **Do not use when:** The task is a newsletter, bulk campaign, investor outreach or autonomous negotiation; the address was guessed; the sender is unhealthy; or the exact recipient, sender, text and timing lack authority.
- **Inputs:** An instance naming the campaign, regions and policy record, sender and postal identity, sequence and caps, approval owner, human sales owner, suppression sources, CRM, ledger and mailbox connector; qualified lead evidence from the paired lead-generation skill.
- **Output:** Exact review digests, payload hashes and approval references, sent-message and readback receipts, held-item reasons, reply classifications and human hand-overs, sequence and suppression updates, and bounded outcome reports.
- **Authority and effects:** High-risk, manual-only source candidate. A campaign brief permits drafting only. Every external send remains scoped to the exact authorised payload; any real reply, booking, hard bounce, opt-out, complaint or company-colleague reply stops the applicable sequence. The skill never negotiates or sets commercial terms.
- **Kaidera action:** Preserve unvetted status and the Gate 3/4 holds. Before binding, qualify the host's sender identity, deliverability, suppression and idempotency controls, provider readback, reply classifier, ledger and human hand-off route. Harvey-derived methods are attributed and should be tested as bounded hypotheses.

### `social-media-ops`

<!-- kaidera-skill-catalog-entry {"capabilities_required":["tool:file_read","tool:file_write","tool:web_search","tool:mcp_external","tool:code_interpreter"],"category":"sales-and-marketing","legacy":false,"name":"social-media-ops","path":"skills/sales-and-marketing/social-media-ops.SKILL.md","posture":"manual-only","review_fingerprint":"8b22bcf16dfbaf4e936e0a6f8d2adc10623c58599d1b3b5bd4b4ae9a300905ba","risk_level":"high","trust_tier":"unvetted","version":"1.0.4"} -->

- **Manifest:** [social-media-ops.SKILL.md](../skills/sales-and-marketing/social-media-ops.SKILL.md)
- **Function:** Run a brand's social channels and market listening on official routes only: publish approved posts to LinkedIn, X, Instagram, Threads and Bluesky through their APIs with the approved picture and alt text and a read-back before anything counts as published; ask fixed buyer questions of web-grounded AI answer engines weekly and record who is named and cited; read prospects' own job boards weekly for AI, data and digital roles; and vet third-party scrapers, extensions and auto-posters without running them.
- **Use when:** A company or brand asks an agent to post its approved copy across channels, to measure whether AI assistants recommend it, to watch target accounts' hiring for buying signals, or to judge a scraping or automation repository someone has sent.
- **Do not use when:** The task needs a login session, a stored password, a proxy, a CAPTCHA solver, a social network's search or a page robots.txt closes; no owner has approved the post, the picture or the spend; or the aim is collecting people's profiles.
- **Inputs:** A filled-in instance template (owners and gates, channels, scopes and accounts, picture rules, visibility questions, engines and competitors, hiring-signal accounts) or an ordinary owner request that supplies the same values; environment credentials for the bundled tools.
- **Output:** Published posts with their read-back URLs and send-log lines, weekly visibility results (named, rank, competitors named, cited domains, cost), weekly hiring-signal lists with source health, and vetting write-ups with the ideas worth keeping.
- **Authority and effects:** High-risk, manual-only source candidate. Every post and every paid call needs the authority the instance names, and an approval covers only the copy and picture shown; the bundled tools post only with `--live`. Results, accounts, tokens and market lists stay in the instance's storage. The tools are standard-library Python outside Gate 1 and Gate 2, listed by hash in the manifest; no scraper code, credentials or provider subscription is included.
- **Kaidera action:** Preserve unvetted status and the Gate 3/4 holds. Qualify the host's platform apps, scopes, token storage and approval surface before binding, and read the bundled tools before running them. The lessons are general guidance for review, not proof of effect.

## Security skills

One current-source skill, and it designs a test rather than running one: a read-only
checklist for a skill-content injection boundary, with no declared capabilities and
no payloads embedded. The EnGenAI-era security checklists and runbooks are filed
under `legacy/`. Kaidera's operational scanning and pentesting capability is consumed
from third-party skills that this repository does not publish.

### `prompt-injection-test-design`

<!-- kaidera-skill-catalog-entry {"capabilities_required":[],"category":"security","legacy":false,"name":"prompt-injection-test-design","path":"skills/security/prompt-injection-test-design.SKILL.md","posture":"reference-only","review_fingerprint":"5c9b9c7c346bc9d59231ce5fa9343908d8ab0f72f50fc159a725a62311f0b81b","risk_level":"low","trust_tier":"unvetted","version":"2.0.1"} -->

- **Manifest:** [prompt-injection-test-design.SKILL.md](../skills/security/prompt-injection-test-design.SKILL.md)
- **Function:** Defines threat categories, non-injectable corpus custody,
  rejection properties, evidence receipts, and regression expectations for a
  separately controlled prompt-injection boundary harness.
- **Use when:** Designing or reviewing the test contract without embedding live
  attack content in an ordinary skill.
- **Do not use when:** Executing attacks, inspecting production audit data,
  mutating a runtime, or storing literal/encoded payloads inside this skill.
- **Inputs and output:** No parameters/tools; produces a non-executing design
  checklist.
- **Authority and effects:** Read-only; corpus access and runtime execution stay
  outside this skill under separate provenance and access control.
- **Kaidera action:** Retain as a non-executing reference. Gate 2 pattern success
  remains bounded and must not be marketed as semantic injection proof.


## Common usage examples

These examples express routing intent only. They do not bypass the trust and
capability gates.

| Request | Expected route |
|---|---|
| “Review my staged change and give me only reproducible defects.” | `open-code-review`, target `staged` |
| “Audit this entire authentication module for health and architecture debt.” | `ultrareview`, in review mode; leave `fix_mode` off |
| “Does this pricing default make sense, independent of whether the code works?” | `assumption-validation` |
| “Write a research brief comparing three provider strategies.” | `research-brief` |
| “Record what we learned from the completed provider comparison.” | `research-document` |
| “Find decision makers matching our customer profile and return a sourced list here.” | `marketing-web-research`, with a separately approved host workflow |
| “Find seed investors who back our sector and start writing to them.” | `investor-lead-gen`, with an instance file naming who releases names, approves copy and sends |
| “Find ten customer prospects in this segment and show why each account is relevant now.” | `marketing-lead-generation`, with an instance naming policy, suppression, CRM and review ownership |
| “Write the approved first email to each qualified customer and stop when anyone replies.” | `marketing-one-to-one-outreach`, with exact-payload approval, mailbox readback and a named human reply owner |
| “Post today's approved update on LinkedIn and X with the picture, then tell me whether ChatGPT-style assistants mention us.” | `social-media-ops`, with an instance file naming the approver, the channels and the visibility questions |
| “Use the EnGenAI security checklist while reviewing this patch.” | No automatic route; reverify individual legacy checks under `open-code-review` |
| “Show the historical branch and PR conventions.” | No runtime route; consult `git-workflow` only as quarantined historical evidence pending rework |
| “Deploy this to dev now.” | No automatic skill route; separately authorised deployment workflow required |
| “Shut down the compromised worker fleet.” | No automatic skill route; current incident commander and controlled runbook required |
| “Design a test for whether this loader rejects injected policy text.” | `prompt-injection-test-design` for non-executing design; separate controlled harness for execution |

## Portfolio overlaps and collision rules

### Gavel and Jev lead moments

Install either Gavel or the Jev lead wrappers `jev-return-triage`, `jev-handoff-check` and `jev-backlog-rank` for a project, not both. Jev wrappers require the `jev` core installed into the same project; `npx skills add --skill <wrapper>` does not install it transitively. Gavel uses `JEV_API_KEY` and its own helper; Jev uses only process `TYPESAFE_API_KEY` and its project-owned transfer policy. Merely copying either does not grant runtime binding or resolve the open CC-BY/Apache licence precedence hold.

### Context versus execution

The two current context skills help check ownership and scope for GUARDED work. They grant no execution authority. The six
historical environment references are filed under `legacy/`. A development, DevOps,
or security skill may consult legacy context as evidence, but context never grants
execution authority and never outranks current source or runtime facts.

### Design versus implementation

`api-design`, `api-test`, `database-migration`, `container-build` and `k8s-deploy`
are pattern references, and all five are filed under `legacy/`. A sixth,
`terraform-module`, was archived out of this repository on 2026-10-07 because its
entire subject was GCP Terraform, which standing cloud policy no longer permits. They do not authorise file changes, tests, builds, cluster actions,
database operations, or infrastructure apply. Future implementation skills should be
separate, current-source, and declare the exact write/execution boundary rather than
expanding these reference manifests silently.

### Review versus remediation

Review and audit skills remain read-only. A review request does not imply
permission to fix findings. `ultrareview` currently exposes `fix_mode`; that is
one reason it is classified rework-before-use. Kaidera should use a separate
implementation/remediation workflow with its own authority, target, tests, and
readback.

### Security support versus verdict authority

Supporting security context can raise questions and propose candidate checks,
but the selected primary reviewer owns evidence, deduplication, coverage, and
the verdict. This prevents `code-review`, `open-code-review`, `ultrareview`, and
`security-review-checklist` from issuing irreconcilable conclusions for one target.

## Lifecycle from source to runtime

| Stage | Required evidence | Current state |
|---|---|---|
| Source candidate | Exact file, author, licence, attribution, version, manifest | Present for all 45 published skills |
| Gate 1 | Strict YAML/frontmatter/path/category/capability/domain validation | Implemented subset |
| Gate 2 | Bounded injection/credential pattern scan | Implemented subset |
| Static contract evaluation | Deterministic routing/collision/ceiling fixtures | Implemented for 3 skills only |
| Gate 3 | Real model plus filesystem/process/network/tool sandbox evidence | HOLD |
| Gate 4 | Human approval, trusted reviewer root, signature, provenance | HOLD |
| Loader binding | Source-qualified identity, collision resolution, least capability | HOLD |
| Runtime use | Host verifies evidence again and records invocation receipt | Not established by this repository |
| Evolution | Versioned change, regression evaluation, reapproval, rollback | Target policy only |

The three static-evaluated skills are `open-code-review`,
`assumption-validation`, and `research-brief`. Their evaluator claim is exactly
`STATIC_CONTRACT_ONLY`; it does not exercise a model, host loader, tool, network,
write path, or sandbox.

## Known portfolio debt

### Legacy identity and architecture

The 21 entries under `legacy/` collectively still name the retired product, fixed sprint
numbers, old roles, legacy repository paths, branches and deployed controls. Their named
people, hostnames, and project and registry identifiers are now placeholders — see
Redaction of legacy material below. Twenty still name the product outright; `code-review`
never did, and `deploy-to-dev` no longer does, because redaction removed its only product
reference.

Filing them in one category stops a router from treating them as current, but it does
not migrate them. They should be migrated only after reviewing the owning Kaidera
source; a global word replacement would destroy useful history and can create false
current-state claims.

The legacy sources also disagree with one another. `container-build` and
`k8s-deploy` use `europe-west2` and platform/marketing services, while
`deploy-to-dev` uses `us-central1` and API/App/ShareDB services. Separately,
`backend-context` names migration head `026` while `database-migration` presents
`027`. No combined legacy runbook or context bundle is coherent current-state
evidence; resolve each fact against its owning source.

### Redaction of legacy material

On 2026-10-07 the 14 `legacy/` bodies that carried them, and four references in this
catalogue, were redacted. Thirteen of those bodies are still here; the fourteenth,
`terraform-module`, was archived out of this repository the same day and its redacted
copy is preserved in the owning organisation's internal historical archive of personal data and reachable infrastructure identifiers. This is
a deliberate, bounded edit and not the global word replacement this catalogue forbids. The
boundary is stated here because it is the rule any future redaction should follow.

Removed:

- **Named people**, replaced by the role they held — the release authority, the CTO, the
  CPO, the backend agent, the frontend agent, the second maintainer, or `(name redacted)`
  where the text was an organisation-chart entry. Five names appeared across ten files, nine of which are still in this repository.
- **Reachable hostnames**, replaced with RFC 2606 reserved names that cannot resolve:
  `legacy-dev.invalid`, `legacy-api.invalid`, `legacy-root.invalid`. The matching
  `allowed_domains` entries changed with them, so each manifest still agrees with its body.
- **Project, registry, namespace, bucket, service-account and deployment identifiers**, in
  both their development and their production forms, replaced with `REDACTED-PROJECT`,
  `REDACTED-PROJECT-PROD`, `REDACTED-REPO`, `REDACTED-ORG`, `REDACTED-APP` and
  `REDACTED-NAMESPACE`. That includes the container-registry path, the Terraform state
  bucket name, and the naming grammar that would let a reader reconstruct any of them.

The completeness check is derived from the token, not from the substitution list. The
historical product name is always capitalised, so **any lowercase occurrence of it inside a
`legacy/` body is an infrastructure identifier by construction**, and must be either
redacted or consciously retained. A residual grep built out of the rules just applied proves
that the rules ran; it cannot find an identifier nobody thought to enumerate. The first pass
here missed the production project, namespace and cluster names for exactly that reason, and
the lowercase sweep is what caught them. Re-run that sweep after any future redaction.

Retained deliberately:

- **The historical product name.** It is provenance, not personal data and not live
  infrastructure. Removing it is exactly the global replacement that destroys useful
  history and creates false current-state claims.
- **Component and service names, and cloud regions.** The disagreement recorded above —
  `europe-west2` in two files against `us-central1` in a third — is the evidence that no
  combined legacy bundle is coherent, and redacting the regions would destroy it.
- **Document filenames** such as `docs/ENGENAI_MASTER_DESIGN.md`. A redacted filename is a
  broken historical reference rather than a protected one.
- **Copyright and attribution notices** elsewhere in this repository, which name their
  rights holder by design.
- **The product's root domain**, in one legacy organisation-chart entry. `LICENSE` and
  `NOTICE` already publish it as the copyright holder's domain, which those files must do,
  so retaining it in a legacy body adds no exposure this repository does not already make.
  Ruled on explicitly rather than left to a case-sensitivity accident.
- **Product-name-derived code identifiers**, such as a legacy design-token class prefix.
  These name the product rather than a host, project, bucket or account, and resolve to
  nothing.

Each redacted file carries a comment saying so at the top of its body, and each took a
patch version bump because its instructions changed. Redaction is not migration: the stale
product assumptions, the capability/body mismatches below, and the unsafe ordering in
`incident-response` are all still inside these files. `legacy/` quarantines them; it does
not repair them.

**Redaction is not remediation, and this is the part that needs acting on.** The edit above
applies to the current tree only. This repository's history retains the original text, and
anyone can recover every identifier removed here with `git log -p` — the production project,
cluster and namespace names, the Terraform state bucket name, the container-registry path,
the project-prefix grammar, both deployment hostnames, and all five personal names. They
have been recoverable since those files were first committed. Rewriting history is not the
remedy: this repository is public and has forks, and a rewrite would invalidate every clone
and every open pull request reference.

So the identifiers and names must be treated as **known**, and the remaining work is on the
infrastructure side rather than in this repository. One framing point matters more than the
list: every identifier above belongs to a **retired** cloud estate, not to current
infrastructure, so the first question is whether that estate still exists at all.

1. Confirm the retired estate is decommissioned — the cloud project, the Terraform state
   bucket, and both deployment hostnames. If it is gone, the identifiers resolve to nothing
   and this item closes on that confirmation alone. If any part of it still exists, check the
   state bucket's access control and consider renaming it: a state bucket name is only ever as
   safe as the bucket's IAM, because the name was never meaningfully secret and Terraform
   state routinely holds credentials in plaintext.
2. Check whether any credential, service-account key or token was committed alongside these
   identifiers, in these files or anywhere else in this repository's history. This one is
   worth running whether or not the estate is gone, because a live credential outlives the
   infrastructure it was issued for.

There is also a third option, and it was taken for one file: `terraform-module` was
archived out of this repository entirely on 2026-10-07, because its whole subject was GCP
Terraform and standing cloud policy is AWS-only with existing GCP resources exit-only.
Several other `legacy/` files are GCP-flavoured but are about Kubernetes, containers or
GitOps rather than Terraform, so they stay quarantined; archiving the whole retired cloud
estate is a larger decision and was not made here. Quarantine is reversible and preserves history; deletion is not, and
the catalogue's own rule against destroying useful history is the argument for waiting.

A redaction diff answers "does the current tree publish this?". It does not answer "is this
exposure remediated?", and reading it as though it does is the one misreading in this
section that has a consequence rather than a cosmetic cost.

`skills/documentation/EXAMPLES.md`, the `human-voice` skill's worked example, uses invented
people, companies, stories and figures only. Keep it that way: an example does not need a
real subject to teach why checkable specifics beat puffery.

### Capability/body mismatches

The current strict manifest validator checks declared fields but does not prove
that every instruction in every body stays inside those declarations. Confirmed
examples include:

- `performance-profiling`: bearer-token HTTP, live Kubernetes, process
  profiling, database queries, Redis access, installs, and index creation while
  declaring low risk and no tools;
- `dependency-audit`: registry-backed scanners, package installation, `npx`,
  report writes, dependency edits, and test execution while declaring low risk
  and no tools;
- `code-review`: merge, sprint-log, and external state postconditions plus stale
  product controls under a no-tool/read-only manifest;
- `sprint-context`, `database-migration`, `git-workflow`, and `tdd-workflow`:
  Git, database, code-write, deploy, or test execution described by no-tool
  reference manifests; and
- `deploy-to-dev`, `sprint-closing`, and `incident-response`: operational mutation
  described by no-tool reference manifests. `terraform-module` carried the same defect and
  was in this list until it was archived out of the repository on 2026-10-07.

The posture labels in this guide prevent those gaps from being hidden, but they
are not runtime enforcement. Complete body-to-capability reconciliation remains
a prerequisite for binding any catalogue skill.

### Licensing and attribution

The root repository is CC-BY-4.0 while individual manifests may say
Apache-2.0 or another licence. Donor attribution is recorded for Alibaba
OpenCodeReview and David Ondrej sources, but maintainers must ratify which
licence controls each redistributed skill and supporting file before external
publication.

### Naming and router precision

Several skills share vocabulary such as review, security, tests, deployment,
and research. Runtime selection needs positive, abstention, collision, and
safety-boundary evaluations. Same-name skills from different repositories need
source-qualified IDs, not first-match filename resolution.

### Bundled tooling is outside both static gates

Two directory-form skills ship helper code alongside their manifest: `gavel` and
`jev`. On the current default branch that is eight Python files totalling 1,054
lines under `skills/development/gavel/tools/` and `skills/development/jev/tools/`,
plus eight JSON configuration files under `skills/development/jev/config/`.

Neither static gate sees any of it. `generate-marketplace.js` collects only files
ending `.SKILL.md`; `security-scan.py` scopes itself in its own docstring to
"Gate 2 injection pattern scan for SKILL.md files"; CI runs
`find skills -name '*.SKILL.md' -print0 | xargs -0 python scripts/security-scan.py`.
`npm audit` covers the repository root's `package.json`, not a lockfile inside a
skill directory. So bundled tooling is unvalidated, unscanned, and can carry its own
transitive dependency tree.

The contrast shows this is fixable rather than inherent: `render-development-workflow.js
--check` runs first in `npm test` and verifies an in-repo canonical directory's
`content_sha256` on every build, and `render-glossary.js --check` now does the same for
the glossary. Bundled tooling has no equivalent. Until it does, a skill's `tools/`
directory sits outside the vetting pipeline that its own manifest sits inside, and
Gate 3 capability isolation — currently HOLD — is the only thing that would constrain
what it does at runtime.

The README's "the format carries no executable code and this repository runs none"
was false while that code shipped, and has been narrowed to the flat manifest with an
explicit pointer here.

## Recommended portfolio roadmap

1. Keep `open-code-review`, `assumption-validation`, and `research-brief` as the
   first bounded candidates; do not promote them until Gate 3/4.
2. Repair `ultrareview` as a strictly read-only whole-codebase audit and move
   all fix behaviour to a separate implementation skill.
3. Rebuild `dependency-audit` as distinct inventory, offline evidence,
   licence-review, and remediation workflows with pinned tools and schemas.
4. Replace `incident-response` with a minimal human-gated index and controlled
   runbooks that preserve evidence before containment mutations.
5. Replace the `legacy/` set with current repository-bound Kaidera context. The separate
   preservation half of this item is done: the 22 entries are quarantined in `legacy/`,
   labelled in the manifest, the marketplace record and the path, and the category agrees
   with the reviewed marker by assertion. What remains is the replacement — the EnGenAI text
   is still inside them, and no current Kaidera-native equivalent exists for any of the 22.
6. Create one `systematic-diagnosis` skill after proving it does not collide
   with performance profiling, incident response, or review routes.
7. Consolidate overlapping planning donors into one manual `decision-gate`
   rather than adding several near-identical skills.
8. Consider a bounded `learning-workspace` only after upstream attribution and
   data/privacy boundaries are settled.
9. Build real behavioural and capability-isolation evaluation before importing
   additional public catalogues.
10. Bring bundled skill tooling inside the static gates, or state in each manifest that
    its `tools/` directory is out of scope for Gate 1 and Gate 2. Until one of those is
    true, the narrowed README claim is the only thing telling a reader that 1,054 lines
    of shipped Python are unscanned.

## Maintaining this canonical catalogue

Every skill addition, removal, rename, version/category/trust/risk/capability
change, or substantial routing change must update this document in the same
commit.

Each detailed entry contains one machine-readable
`kaidera-skill-catalog-entry` comment. Its `review_fingerprint` is the SHA-256 of
the canonical complete generated marketplace record, binding the body hash,
description, parameters, safety constraints, attribution, domains, and all
manifest metadata. `scripts/test-skills-catalog.js` regenerates those records
from the carried skills and fails when:

- a skill is missing or duplicated;
- an unknown skill is documented;
- path, version, category, trust, risk, or capability metadata drifts;
- the visible summary posture, risk, or capability cells drift;
- the declared total/category/trust/legacy counts drift;
- a posture or legacy classification differs from the reviewed policy baseline;
- ownership, licence, domain, attribution, local links, or README discovery
  drifts;
- an unsupported posture is used; or
- the required operating, lifecycle, debt, and maintenance sections disappear.

The test proves generated-contract/inventory synchronization and required prose
shape, not raw-byte identity or the semantic truth of prose judgements. A
person can still edit a function summary into a false sentence without changing
its shape. Reviewers must validate functional summaries, posture changes,
legacy claims, and routing boundaries against the fingerprint-bound skill body
and Kaidera source of truth.

Run:

```sh
npm test
node scripts/test-skills-catalog.js
node scripts/generate-marketplace.js --dry-run
```

## Related canonical and evidence documents

- [Kaidera Skills Glossary](SKILLS-GLOSSARY.md)
- [Skill format and trust policy](../spec/SKILL_FORMAT.md)
- [Generated marketplace](../.claude-plugin/marketplace.json)
- [Static skill evaluations](static-skill-evaluations.md)
- [Open-code-review report schema](../spec/open-code-review-report.schema.json)
- [David Ondrej portfolio review](reviews/2026-08-24-davidondrej-skills.md)
- [Contributing guide](../CONTRIBUTING.md)
