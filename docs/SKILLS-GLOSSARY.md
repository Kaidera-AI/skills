# Kaidera Skills Glossary

Status: **human-facing index; the manifests and the catalogue remain authoritative**

Published skills covered: **65**

Rendered by `scripts/render-glossary.js` from the built marketplace, the catalogue
markers and the authored prose in `scripts/glossary-prose.json`. Skill names, categories
and postures are read from the manifests and the markers in the same tree, never
retyped; only the prose is authored here. `npm test` runs this script with `--check` and
fails on drift. The enclosing commit is the receipt, so this file does not
self-reference a SHA it cannot know.

One row per skill: what it does, and why you would reach for it. This is the fast
index. It carries no authority. For posture definitions, capability meanings,
licensing, attribution, routing rules and migration debt read the
[Kaidera Skills Catalogue and Operating Guide](KAIDERA-SKILLS-CATALOG.md). For the
machine-readable record read the [generated marketplace](../.claude-plugin/marketplace.json).

A glossary entry is a summary of a manifest. If this file and a manifest disagree,
the manifest wins and this file is stale — fix it in the same commit.

---

## Portfolio shape

| Category | Published |
|---|---:|
| `context/` | 2 |
| `development/` | 27 |
| `devops/` | 3 |
| `documentation/` | 3 |
| `legacy/` | 21 |
| `research/` | 4 |
| `security/` | 1 |
| `sales-and-marketing/` | 4 |
| **Total** | **65** |

| Posture | Published |
|---|---:|
| Bounded candidate | 22 |
| Reference-only | 17 |
| Manual-only | 16 |
| Rework before use | 10 |

Legacy entries: **21** of 65 are filed under `legacy/`. 19 of them still name the retired product or its domains outright; the other 2 (`code-review` and `deploy-to-dev`) do not, and are legacy for stale escalation, kill-switch, organisation-scope and sprint-log controls, or because redaction removed their only product reference.

None of the 21 declares any capability, yet several bodies describe installs,
live production diagnostics, database and cluster access, Git mutation or deployment.
Personal names and reachable infrastructure identifiers were redacted from these files;
the product name, component names and cloud regions were kept, because they are
provenance and the catalogue records their disagreement as evidence.

`legacy` is machine-readable in the manifest, in the generated marketplace record and
in the path, so a loader can filter or down-rank on it; whether any current router does
is unevaluated, which is the same Gate 3 hold the catalogue states. Filing them
separately also keeps the good names free for the Kaidera-native skills that replace them.

In flight: **5 pull requests** carrying **6** candidate skills.

Consumed third-party, published by their owners elsewhere: **8**.

---

## Naming

Names describe the job. Lowercase, hyphenated, short, stable. Never name a skill after
an ordinal, a date, a version, a person, a personality or a superlative. A vendor prefix
is correct only when the skill is that vendor's own work, kept verbatim.

Three rules do most of the work:

1. **A name must not promise an authority the manifest does not grant.** A skill that
   designs a test is not a `*-test`; a checklist is not a `*-review`; a policy document
   is not a gate.
2. **One job, one name.** Where two skills compete for the same words, the router picks
   the shorter one, and the shorter one is usually the weaker skill.
3. **A family prefix must identify a real shared core.** `jev-*` qualifies: every wrapper
   calls one bundled helper. A prefix that only names a topic does not qualify. A
   projected skill inherits its family from its canonical source, not from this
   repository, so renaming one member of a family that lives elsewhere desynchronises it
   from its siblings and is overwritten at the next render.

Renames are not cosmetic, and renaming source does not rename a runtime. A rename in
this repository moves:

1. the manifest file, and any canonical directory of the same name;
2. the catalogue entry, its local links and its review fingerprint;
3. the static-routing fixtures that name the skill;
4. the generated marketplace, which CI reproduces and fails on drift;
5. the posture policy and legacy sets in `scripts/test-skills-catalog.js`.

A second, separately approved migration then moves every live consumer: agent
registrations, bindings, version and body pins, sibling dependencies, emitted boot
pointers, and project invocation records. Inventory consumers freeze their pins, test
the new route and its exact resources, update through the supported API, and regenerate
pointers. Do not hand-edit a generated pointer, and do not create a second live alias to
soften the cutover. Keep rollback to the old binding set until the migration is
accepted. Historical review records and protocol identifiers keep their original names.

### Rename register

| Current name | Proposed | Why | Status |
|---|---|---|---|
| `code-review-security` | `security-review-checklist` | Says “checklist” so no router mistakes it for a verdict engine, and drops the `code-review` stem that collides with the review family. | applied in this tree |
| `prompt-injection-test` | `prompt-injection-test-design` | The skill designs a test harness and executes nothing; the bare name reads as a runnable test. | applied in this tree |
| `open-code-review` | `evidence-code-review` | Removes a live identity collision: Alibaba ships a different skill under this exact name, and agent trees have installed both. States the evidence contract the skill actually enforces. | carried by #23 |
| `ultrareview` | `codebase-audit` | A branded superlative says nothing about scope. The new name states whole-repository scope and separates it from bounded-change review. | carried by #23 |
| `unlazy` | `completion-evidence` | A personality label. The new name states the outcome the skill produces. | carried by #23 |
| `cloud-agnostic-policy` | `cloud-portability-gate` | **Withdrawn after execution.** Two facts the owner did not have when approving it: the mandate this gate enforces is itself named “Cloud-Agnostic, Fully-Portable, Upstream-OSS-Only”, so the new name drops the word the mandate leads with; and four prose cross-references in the consuming agent tree cite the old name. The rename would manufacture a third identity for one control rather than resolve the two that already exist. The sibling-`-gate` consistency argument is real, and weaker than both. | withdrawn |
| `marketing-web-research` | `account-and-contact-research` | **Withdrawn.** This manifest is a projection: it carries `kaidera.source` and is regenerated from a canonical directory in another repository, so a rename applied here is overwritten at the next render and desynchronises the skill from the family it belongs to. A projected skill inherits its name from its source owner. | withdrawn |
| `code-review` | `retire, or fold into evidence-code-review` | Retirement declined by the owner on 2026-10-07. The name stays; the skill is now filed under `legacy/`, which is what stops a router from preferring it over the evidence-gated reviewer. | declined 2026-10-07 |
| `deploy-to-dev` | `retire with the legacy set` | Retirement declined by the owner on 2026-10-07. The name stays; the skill is now filed under `legacy/`. | declined 2026-10-07 |
| `gated-deck-web-page` | `deck-landing-page` | “Gated” describes the form, not the artifact. A landing page is what it builds. | advisory, unmerged candidate (#20) |
| `linkedin-navigator` | `linkedin-follow-checklist` | “Navigator” does not say what it produces, and the name sits next to `social-channel-research`, which covers the same platform read-only. The split that matters is research versus account action. | advisory, unmerged candidate (#15) |
| `model-fitness` | `worker-model-selection` | “Fitness” is a metaphor; the job is choosing which model each worker runs. | advisory, unmerged candidate (#16) |

`applied in this tree` means the manifest, catalogue, marketplace and static fixtures here
already use the new name. `carried by #23` means another open pull request owns it.
`advisory` means the skill is still an unmerged candidate, so the name is not yet reserved
and the rename should be applied by that pull request's author. `withdrawn` and `declined`
are recorded so the same proposal is not raised twice without new evidence.

Retiring a skill is also a naming decision, because it frees the name. Two retirements were
proposed and declined; the `legacy/` category is the cheaper answer to the same problem, since
it removes the router ambiguity without destroying the identity.

---

## Glossary

Alphabetical across all published categories; the Category column carries the current
versus `legacy` split. `Posture` and `legacy` come from the catalogue markers; both are
portfolio judgements, separate from the manifest's `trust_tier`, and every skill here is
`unvetted`.

| Skill | Category | What it does | Why you reach for it | Posture |
|---|---|---|---|---|
| [`agent-platform-context`](../skills/legacy/agent-platform-context.SKILL.md) | `legacy` | EnGenAI agent-runtime internals: executor, mailbox messaging, lead/worker teams, Celery lifecycle. | Background reading for legacy platform code; it is not current Kaidera truth. | Reference-only, legacy |
| [`agent-skill-onboarding`](../skills/development/agent-skill-onboarding.SKILL.md) | `development` | Boot-to-qualification procedure: role, task, SOP authority, pinned skill selection and evidence. | Prevents copied skill files or a successful boot from being mistaken for runtime readiness. | Manual-only |
| [`api-design`](../skills/legacy/api-design.SKILL.md) | `legacy` | Legacy FastAPI conventions for URLs, request/response schemas, auth, pagination, errors and OpenAPI. | Pattern reference in a repository that already matches; verify against current source first. | Reference-only, legacy |
| [`api-test`](../skills/legacy/api-test.SKILL.md) | `legacy` | Legacy FastAPI contract and integration test structure, AsyncClient use, auth fixtures, async DB mocks. | Test-shape ideas only; it runs nothing and never supports a coverage claim. | Reference-only, legacy |
| [`assert-fact-gate`](../skills/development/assert-fact-gate.SKILL.md) | `development` | An evidence technique under kaidera-sdlc. It explains what each source or check proves. | Use before reporting a fact about a command, commit, build, deployment, or result. | Manual-only |
| [`assumption-validation`](../skills/development/assumption-validation.SKILL.md) | `development` | Separates “the code is correct” from “this costly, customer-visible assumption is supported”. | Run before ranking, pricing, quota, default or migration changes that tests cannot judge. | Bounded candidate |
| [`backend-context`](../skills/legacy/backend-context.SKILL.md) | `legacy` | Legacy FastAPI service-layer, async DB access, authentication, middleware and security conventions. | Orientation inside old backend code; resolve every fact against the owning repository. | Reference-only, legacy |
| [`cairn`](../skills/documentation/cairn.SKILL.md) | `documentation` | Keeps a project current on Cairn, the project map: its contract files, the documentarian as the one writer, enrolment, the update loop and the checks. | Every team updates Cairn the same way, from files on the machine, so the dashboards never drift or get typed by hand. | Bounded candidate |
| [`clear-english`](../skills/documentation/clear-english.SKILL.md) | `documentation` | Rules and invented before-and-after examples for technical English that someone acts on. | Orders, warnings, steps, reports and product messages say one thing and keep every condition. | Reference-only |
| [`cloud-agnostic-policy`](../skills/devops/cloud-agnostic-policy.SKILL.md) | `devops` | Reviews infrastructure choices for portability and blocks undeclared provider-specific managed primitives. | Apply before architecture locks in; enforces portable, upstream-OSS-only infrastructure. | Manual-only |
| [`code-review`](../skills/legacy/code-review.SKILL.md) | `legacy` | Legacy two-stage checklist: specification compliance, then code quality, ending in a verdict. | Historical reference only; its merge and log postconditions exceed its no-tool contract. | Rework before use, legacy |
| [`container-build`](../skills/legacy/container-build.SKILL.md) | `legacy` | Legacy multi-stage image builds, non-root UID, hardening, CI build pipeline and registry push. | Hardening ideas; note it disagrees with `k8s-deploy` on region and service names. | Reference-only, legacy |
| [`database-migration`](../skills/legacy/database-migration.SKILL.md) | `legacy` | Legacy Alembic and PostgreSQL migration naming, safe practice, rollback, data migration and RLS patterns. | Pattern reference; its migration head disagrees with `backend-context`. | Rework before use, legacy |
| [`dependency-audit`](../skills/legacy/dependency-audit.SKILL.md) | `legacy` | Legacy CVE scanning, supply-chain verification, dependency pinning and remediation workflow. | Installs and runs scanners while declaring no tools; split into separate workflows before reuse. | Rework before use, legacy |
| [`deploy-gate`](../skills/devops/deploy-gate.SKILL.md) | `devops` | Check authorisation, recovery, and evidence for a GUARDED release or deployment. | Use for GUARDED releases, publication, and changes to protected or live destinations. | Manual-only |
| [`deploy-to-dev`](../skills/legacy/deploy-to-dev.SKILL.md) | `legacy` | Legacy GitOps runbook: sprint-branch push triggers CI, image build, gitops update and ArgoCD sync. | Names one retired product's environment; its hostnames and project identifiers are now placeholders. Do not generalise it. | Manual-only, legacy |
| [`design-selection`](../skills/development/design-selection.SKILL.md) | `development` | Select the owning design workflow for UI, motion, native interaction or exported video. | Choosing design capabilities or resolving UI versus video workflow ownership. | Reference-only |
| [`development-workflow`](../skills/development/development-workflow.SKILL.md) | `development` | Earlier portable delivery profile for software teams. | Use where a project has adopted this profile. Kaidera SDLC is the newer three-lane method. | Bounded candidate |
| [`flow-of-work`](../skills/development/flow-of-work.SKILL.md) | `development` | A short guide to pulling work from one ordered list, handing it over, and routing questions. | Use when choosing the next ready item, handing over unfinished work, or waiting on a blocker. | Manual-only |
| [`folder-structure`](../skills/development/folder-structure.SKILL.md) | `development` | Use the project’s work and document locations named in AGENTS.md. | Read the Folders section before placing files, creating a worktree, cleaning up, or moving project material. | Manual-only |
| [`frontend-context`](../skills/legacy/frontend-context.SKILL.md) | `legacy` | Legacy Next.js 14 App Router, React Flow, Tailwind, Zustand and strict-TypeScript conventions. | Orientation inside old frontend code only. | Reference-only, legacy |
| [`gavel`](../skills/development/gavel.SKILL.md) | `development` | Optional advisory checks on returns, draft handoffs, and backlog order for a lead. | Use for a GUARDED return or handoff, or when a lead wants an extra opinion. | Bounded candidate |
| [`git-workflow`](../skills/legacy/git-workflow.SKILL.md) | `legacy` | Legacy conventional commits, branch strategy, sprint branching, pull-request process and merge rules. | Describes Git mutation under a no-tool manifest; rework before use. | Rework before use, legacy |
| [`gsd-core`](../skills/development/gsd-core.SKILL.md) | `development` | GSD planning, working slices, and resumption under kaidera-sdlc. | Use the GSD method when work needs a plan or when you resume an interrupted slice. | Bounded candidate |
| [`hotspot-first-rust`](../skills/development/hotspot-first-rust.SKILL.md) | `development` | Plans and carries out an approved conversion to Rust slice by slice, from the measured hotspots on. | Use when the conversion is decided; every slice is compared with the original before the next one. | Bounded candidate |
| [`human-voice`](../skills/documentation/human-voice.SKILL.md) | `documentation` | Drafts, rewrites or audits public prose so it carries checkable specifics and a named person’s voice. | Removes machine-generic copy from posts, articles, email, decks, newsletters and web pages. | Reference-only |
| [`hyperframes`](../skills/development/hyperframes.SKILL.md) | `development` | Author and locally render deterministic HTML video compositions and motion graphics. | An exported film, motion graphic or operation on an existing HyperFrames composition. | Bounded candidate |
| [`incident-response`](../skills/legacy/incident-response.SKILL.md) | `legacy` | Legacy incident runbook: classification, blast-radius containment, kill switch, evidence, post-incident review. | Its containment-before-preservation ordering is unsafe; rebuild human-gated before any use. | Rework before use, legacy |
| [`infra-naming-gate`](../skills/devops/infra-naming-gate.SKILL.md) | `devops` | A reusable lowercase, hyphen-separated naming rule for infrastructure. | Use when naming a resource. Use GUARDED controls when the change affects live data, credentials, spend, or public resources. | Manual-only |
| [`infrastructure-context`](../skills/legacy/infrastructure-context.SKILL.md) | `legacy` | Legacy GKE, ArgoCD GitOps, Terraform, Helm, CI/CD pipeline and hardening overview. | Orientation inside old infrastructure code only. | Reference-only, legacy |
| [`investor-lead-gen`](../skills/sales-and-marketing/investor-lead-gen.SKILL.md) | `sales-and-marketing` | Finds investors for an early-stage round, writes to each person one to one, follows up once and hands replies to the owners. | Investor lead generation with a portable investor database and a weekly learning loop. Research never authorises a send. | Manual-only |
| [`jev`](../skills/development/jev.SKILL.md) | `development` | Reference for the shared Jev core, project transfer policy, CLI, result statuses and the four wrappers. | Setup and troubleshooting. It is not an automatic decision-moment router; install wrappers separately. | Reference-only |
| [`jev-backlog-rank`](../skills/development/jev-backlog-rank.SKILL.md) | `development` | Checks an accountable lead’s backlog ordering against stated gate dependencies and delay risk. | Catches mis-sequenced dispatch waves early; the human keeps priority authority. | Bounded candidate |
| [`jev-handoff-check`](../skills/development/jev-handoff-check.SKILL.md) | `development` | Inspects a drafted worker handoff’s receipt contract, gate, exclusions and blocked protocol before sending. | Stops dispatches that no worker could ever prove completion against. | Bounded candidate |
| [`jev-option-decision`](../skills/development/jev-option-decision.SKILL.md) | `development` | Examines one bounded implementation or architecture choice with named candidates, evidence and requirements. | Structured option comparison for a decision that is genuinely open; the accountable person decides. | Bounded candidate |
| [`jev-return-triage`](../skills/development/jev-return-triage.SKILL.md) | `development` | Advisory receipt-based triage of an arrived worker return, handback or consult. | Separates acceptable work from rework before the lead rules on it. | Bounded candidate |
| [`k8s-deploy`](../skills/legacy/k8s-deploy.SKILL.md) | `legacy` | Legacy Kubernetes manifests, resource limits, health probes, ArgoCD workflow, Helm charts and GKE config. | Pattern reference; contradicts `container-build` on region and services. | Reference-only, legacy |
| [`kaidera-sdlc`](../skills/development/kaidera-sdlc.SKILL.md) | `development` | One page for choosing a risk lane and moving work from an ordered list to a checked result. | Choose FAST for reversible work inside one task, BUILD for work that needs a short plan, and GUARDED for work with sensitive or external effects. | Bounded candidate |
| [`marketing-lead-generation`](../skills/sales-and-marketing/marketing-lead-generation.SKILL.md) | `sales-and-marketing` | Researches and qualifies customer prospects, builds source-dated evidence cards and queues a reviewable batch. | Customer prospecting before outreach, with observed contact routes and separate qualification, policy and approval gates. | Manual-only |
| [`marketing-one-to-one-outreach`](../skills/sales-and-marketing/marketing-one-to-one-outreach.SKILL.md) | `sales-and-marketing` | Writes, sends and measures short evidence-led customer emails with exact-payload approval and reply stops. | One-to-one sales outreach after qualification, with suppression checks, human hand-off and bounded learning. | Manual-only |
| [`marketing-web-research`](../skills/research/marketing-web-research.SKILL.md) | `research` | Researches companies, current decision makers and professional profiles from public and authorised sessions. | Market mapping, leadership lists and follow reconciliation. Research never authorises contact. | Manual-only |
| [`motion-3d-production`](../skills/development/motion-3d-production.SKILL.md) | `development` | Deterministic motion and 3D scene craft with actual encoded-export inspection. | Preserves the selected local renderer and reusable source; no tool installation or generation spend. | Bounded candidate |
| [`open-code-review`](../skills/development/open-code-review.SKILL.md) | `development` | Diff-first, evidence-gated review of a bounded change: exact receipt, diagnostics, impact, challenge, coverage. | The portfolio’s change-review contract. Strictly read-only. Collides by name with Alibaba’s distinct skill. | Bounded candidate |
| [`performance-profiling`](../skills/legacy/performance-profiling.SKILL.md) | `legacy` | Legacy Python async, PostgreSQL, Kubernetes and Redis profiling for latency-regression diagnosis. | Runs live production diagnostics while declaring no tools; rework before use. | Rework before use, legacy |
| [`presentation-design`](../skills/development/presentation-design.SKILL.md) | `development` | Presentation narrative, reusable slide systems, editable output and full export QA. | Separates deck craft from format tooling and protects approved copy and manual edits. | Bounded candidate |
| [`prompt-injection-test-design`](../skills/security/prompt-injection-test-design.SKILL.md) | `security` | Read-only design checklist for testing a skill-content injection boundary: threats, corpus, rejection criteria. | Designs a separately controlled harness; it embeds no payloads and executes nothing. | Reference-only |
| [`prompt-master`](../skills/development/prompt-master.SKILL.md) | `development` | Vendored verbatim from the donor: writes one optimised prompt for a named AI tool from a rough request. | Only on an explicit prompt-engineering request. Donor name, licence and attribution are preserved. | Reference-only |
| [`research-brief`](../skills/research/research-brief.SKILL.md) | `research` | Turns an ambiguous research request into a self-contained, decision-led brief with a source plan. | Drafts the mission. It performs no research, invokes no vendor, spends nothing, contacts nobody. | Bounded candidate |
| [`research-document`](../skills/research/research-document.SKILL.md) | `research` | Documents completed research with a recommendation, sources, alternatives and open checks. | Give a decision owner a record they can use and verify after the research is done. | Bounded candidate |
| [`route-handoff-gate`](../skills/context/route-handoff-gate.SKILL.md) | `context` | Check the receiving project, owner, and risk lane for a GUARDED handoff. | Use for GUARDED handoffs across project or data boundaries and handoffs that carry reserved authority. | Manual-only |
| [`scope-work-gate`](../skills/context/scope-work-gate.SKILL.md) | `context` | Check the authority and scope of GUARDED work. | Use when GUARDED work might cross a project, role, or lane boundary. | Manual-only |
| [`security-context`](../skills/legacy/security-context.SKILL.md) | `legacy` | Legacy threat model, OWASP Top 10 checklist, forbidden patterns and required security controls. | Reference lens; its control claims are unverified against current source. | Reference-only, legacy |
| [`security-review-checklist`](../skills/legacy/security-review-checklist.SKILL.md) | `legacy` | Legacy product security checklist covering auth, secrets, tenant isolation and supply chain. | A supporting lens under an evidence-gated review; never a competing verdict. | Rework before use, legacy |
| [`social-media-ops`](../skills/sales-and-marketing/social-media-ops.SKILL.md) | `sales-and-marketing` | Publishes approved posts through each platform's official API with read-back, runs weekly AI answer visibility and hiring-signal checks, and vets scraping or automation tools. | Social channels and market listening for any brand without scraping, login automation or block evasion. A dry run never posts. | Manual-only |
| [`sprint-closing`](../skills/legacy/sprint-closing.SKILL.md) | `legacy` | Legacy six-phase sprint closure: documentation, commit, push and pull-request procedure. | Names one individual as approver and one product as scope; not portable. | Manual-only, legacy |
| [`sprint-context`](../skills/legacy/sprint-context.SKILL.md) | `legacy` | Legacy three-file sprint pattern, TASK_STATUS protocol, definition of done and quality gates. | Workflow assumptions no longer match Kaidera delivery; rework before use. | Rework before use, legacy |
| [`tdd-workflow`](../skills/legacy/tdd-workflow.SKILL.md) | `legacy` | Legacy red-green-refactor loop with a five-step verification requirement before “done”. | Describes test execution under a no-tool manifest; the discipline is sound, the contract is not. | Rework before use, legacy |
| [`ui-design-engineering`](../skills/development/ui-design-engineering.SKILL.md) | `development` | Improve UI craft, input feedback, purposeful motion, gesture continuity and mobile details. | Building or polishing components, or reviewing a bounded interaction. | Bounded candidate |
| [`ui-ux-review`](../skills/development/ui-ux-review.SKILL.md) | `development` | Critique task flow, audit web UI evidence and harden scoped edge cases using a portable Impeccable-derived method. | Prioritize actual user obstacles and recovery without installing upstream CLI or hooks. | Bounded candidate |
| [`ultrareview`](../skills/development/ultrareview.SKILL.md) | `development` | Whole-codebase or module health audit across eight dimensions with adversarial verification of findings. | Repository-wide scope. Its opt-in fix mode exceeds its declared no-tool contract. | Rework before use |
| [`unlazy`](../skills/development/unlazy.SKILL.md) | `development` | An optional completion technique for long or multi-part BUILD work. | Use when a substantial task can return with unchecked or missing parts. | Bounded candidate |
| [`visual-design-production`](../skills/development/visual-design-production.SKILL.md) | `development` | Static visual craft: hierarchy, grid, exact text/marks, brand composition and inspected export. | Makes Gem’s still-production methods reusable without copying a customer brand. | Bounded candidate |
| [`web-interface-guidelines`](../skills/development/web-interface-guidelines.SKILL.md) | `development` | Review named web UI files against the pinned local Vercel guideline snapshot. | Apply repeatable web implementation guidance with stack and product context, without a live fetch. | Reference-only |
| [`web-reader`](../skills/research/web-reader.SKILL.md) | `research` | Reads the text of one public web page with curl, after a check that the address is public. | A page stays untrusted data, redirects are checked again, and an empty page is reported as unread. | Bounded candidate |
| [`workspace-context`](../skills/legacy/workspace-context.SKILL.md) | `legacy` | Legacy workspace identity, tech stack, team structure, terminology and development principles. | Orientation only; it names a retired organisation and product. | Reference-only, legacy |

---

## In-flight candidates

Carried by an open pull request, not on the default branch, absent from the generated
marketplace, and not installable as a published identity. Nothing here is accepted, and
a candidate's name is not reserved until its pull request merges.

| Skill | PR | Category | What it does | Why you reach for it | Risk |
|---|---|---|---|---|---|
| `gated-deck-web-page` | #20 | `design` | Turns an approved deck into an unlisted static page that emails the PDF after a name, title and address. | Lead capture on a deck. It does not deploy the page, build the endpoint or send the email. | medium |
| `kaidera-deck-design` | #20 | `design` | Designs, builds and checks house-style investor and partner decks as a scripted PPTX with PDF export. | Repeatable deck quality with a recorded QA pass. Writes local files only; never sends or publishes. | medium |
| `lead-generation-outreach` | #22 | `research` | Finds, qualifies and verifies prospective customers, then contacts each one personally by email. | Drafts from cited evidence, queues each batch for owner approval, records every send, stops on any reply. | high |
| `linkedin-navigator` | #15 | `research` | Builds LinkedIn follow and connect target lists with no API, no login session and no paid scraper. | Turns a named account list into a click-through checklist; a human performs every account action. | medium |
| `model-fitness` | #16 | `development` | Reviews which model each project worker runs, gathers public and tester feedback, recommends best per task. | Use for roster audits, an underperforming worker, a new model release, or a fitness question. | medium |
| `social-channel-research` | #17 | `research` | Source-linked, read-only research on public LinkedIn, X and Instagram content through authorised host channels. | Stops when a platform needs an unavailable login or permission; never publishes or interacts with accounts. | high |

`design/` (PR 20) is not yet in the category enum in `scripts/validate-skill.js` or the
category labels in `scripts/test-skills-catalog.js`; that pull request adds both. The
`integrations/` category is in the enum and carries no skills.

---

## Projections

**23** published skills are generated rather than authored here: they carry
`kaidera.source` or a generation marker, and are re-rendered from a canonical source
instead of being edited in place.

22 of them keep their canonical directory inside this repository (`agent-skill-onboarding`, `design-selection`, `development-workflow`, `flow-of-work`, `folder-structure`, `gavel`, `gsd-core`, `hyperframes`, `investor-lead-gen`, `jev`, `jev-backlog-rank`, `jev-handoff-check`, `jev-option-decision`, `jev-return-triage`, `kaidera-sdlc`, `motion-3d-production`, `presentation-design`, `social-media-ops`, `ui-design-engineering`, `ui-ux-review`, `visual-design-production`, `web-interface-guidelines`): the flat manifest is generated from
the directory of the same name, and `npm test` fails if the two drift.

The other 1 are projected from a canonical directory in `Kaidera-AI/kaideraos`: `marketing-web-research`.

Three consequences, and they are the reason the rename register above withdraws one
proposal:

1. **A projection is renamed at its source, not here.** Editing the name in this
   repository is overwritten at the next render and desynchronises the skill from the
   family it belongs to.
2. **A projection inherits its family prefix from its source.** A prefix that looks
   topical here may identify a real shared core upstream, which is exactly when the
   naming convention says to keep it.
3. **A `content_sha256` pin is only as good as the source it points at.** If the
   canonical directory is not resolvable by a reviewer, the pin is an assertion, not
   evidence. Provenance that cannot be checked is a release hold, not a guarantee.

---

## Consumed third-party skills

Installed into agent trees from their owners' repositories, not published here. Listed
so a reader can tell “Kaidera does not have a skill for this” apart from “Kaidera
consumes someone else's”. Every one of them must be pinned in the consuming project's
`skills-lock.json` with its source, ref and content hash; an unpinned third-party skill
is an unreproducible dependency.

| Skill | Owner | Licence | What it does |
|---|---|---|---|
| `ci-security-scanning-with-strix` | Strix (usestrix) | Apache-2.0 | Diff-scoped AI pentest as a CI/CD pre-merge gate, with SARIF to code scanning. |
| `fix-security-vulnerabilities-with-strix` | Strix (usestrix) | Apache-2.0 | Root-cause remediation of validated Strix findings, re-scanned to prove closure. |
| `managed-pentesting-with-strix` | Strix (usestrix) | Apache-2.0 | Pentest-as-a-service through the hosted API: schedules, webhooks, auditor-ready reports. |
| `penetration-testing-with-strix` | Strix (usestrix) | Apache-2.0 | Autonomous pentest that exploits and proves vulnerabilities instead of flagging them. |
| `pr` | Matt Pocock | MIT | Pull-request body writing. Pinned in the consuming project’s skills lockfile. |
| `retro` | Matt Pocock | MIT | Coding-session retrospective, on explicit request only. Pinned in the lockfile. |
| `typesafe-ai` | TypeSafe AI | MIT | Typed AI primitives (System One models) for routing, ranking, extraction and verification in product code. |
| `writing-for-agents` | Matt Pocock | MIT | Writing documents that agents consume: skills, AGENTS.md, CLAUDE.md. Pinned in the lockfile. |

---

## Maintaining this glossary

This file is rendered, not edited. To change it, change `scripts/glossary-prose.json` or
the manifests, then run `node scripts/render-glossary.js`. `npm test` runs the same
renderer with `--check` and fails if the committed file is not what the current tree
produces, so a rename, a category move, a posture change, an addition or a removal
cannot leave this file silently stale.

The renderer fails rather than guessing when a published skill has no prose entry, and
when prose exists for a skill this tree does not carry. In-flight candidates and the
rename register are authored here rather than derived, because neither is in the
marketplace yet; a candidate whose pull request merges must be moved into `prose` in the
same commit, and one that is closed without merging must be deleted.

Version numbers are deliberately absent. They drift on every bump and the marketplace
already carries them. If a row needs a version to be understood, the row is describing
a release, not a skill.

Keep each `what` to one line and each `why` to one line. The moment a row needs a
paragraph, the content belongs in the catalogue entry, not here.

## Related documents

- [Kaidera Skills Catalogue and Operating Guide](KAIDERA-SKILLS-CATALOG.md) — authority, posture, routing, debt
- [Skill format and trust policy](../spec/SKILL_FORMAT.md) — the manifest schema
- [Static skill evaluations](static-skill-evaluations.md) — routing evidence for the evaluated skills
- [Generated marketplace](../.claude-plugin/marketplace.json) — machine-readable record
- [Contributing guide](../CONTRIBUTING.md) — submission and review process
