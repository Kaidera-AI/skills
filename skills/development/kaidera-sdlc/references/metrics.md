# Metrics

Applies to leads, for all lanes. Track two numbers only (page, section 7):

1. Time from idea to shipped.
2. Tokens per shipped item.

Read them from timestamps that already exist: the idea list, git, the coordination store's handoffs (`created_at`, `claimed_at`, returned), and the harness's token counts. Build no dashboard before the numbers exist. One owner per number. A number nobody reads is deleted. A number that never moves is replaced. Report a number with its source line, not as prose.
