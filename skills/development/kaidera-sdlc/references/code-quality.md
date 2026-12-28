# Code quality: keep policy and plumbing apart

Applies to BUILD and GUARDED. FAST changes need only the page's "least code" rule (section 4). This file is about shape; linters own style.

## Tool and language choices

Follow the project's language default for new code, tests and automation, including disposable worker scripts. Give the lead the reason and the evidence before you ship in another language. Use the file editor or patch tool for routine document edits and read the result back. Use existing authorised components through their supported interfaces while they are in use.

## 1. Policy and plumbing

- **Policy** is what a flow means to the product: the business rule, who may do it, which state follows which, how a failure is classified, what the person is told. It lives in the domain and in the routes, commands and handlers that drive it.
- **Plumbing** is how an operation is carried out dependably: calling a provider or SDK, running a command, waiting for readiness, parsing, reading and writing. It lives behind a port, in an adapter or a shared helper.

Policy calls plumbing. Plumbing never decides policy and never writes domain state. If one bug fix must be made in three places, plumbing was copied instead of shared, or policy leaked into it.

Good plumbing:
- Is small functions that each do one operation.
- Takes everything it needs as arguments. No global state, no database lookups for context. The one exception is looking up a credential by name at the adapter's edge.
- Returns a result the caller can branch on, and reports failure instead of absorbing it.
- Uses one convention for arguments and errors across a module.

## 2. When to share code

Rule of three: duplicate rather than adopt a wrong abstraction. Share when a third caller appears, or sooner only when two copies have already drifted and caused a defect. Declared ports are exempt. To share: write the flow where it is used, move the one operational piece, switch one call site and prove it, then switch the rest. Finish with the type check, the linter and the tests of every flow you touched.

## 3. Smells

- **Everything-function**: the whole flow in one call, so nothing can be reused.
- **Plumbing that writes policy state**: a change for one flow breaks another.
- **Every call its own dialect**: argument order, naming and errors differ function to function.
- **Abstraction ahead of need**: a helper or interface with one user, outside the declared ports.
- **Second implementation**: one fact computed in two places. Delete one.
- **Baked value**: a model id constant in an execution path. Configuration decides; with none set, the program passes no model and the provider's default applies. Hosts, paths, buckets and keys have no default: fail closed.
- **Silent default**: configuration declared but never read, losing to a constant. Prove the effect.
- **Swallowed failure**: a dropped exit code or exception, so the next step reports success with nothing delivered.

## 4. The smallest change that works

Use what exists first: the standard library, a platform feature, a dependency already installed. No scaffolding for later. Logic with a branch, a loop or a parser leaves one runnable check that fails when it breaks. None of this permits dropping input validation at a trust boundary, error handling that prevents data loss, a security measure, or anything that was asked for.
